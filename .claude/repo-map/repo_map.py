#!/usr/bin/env python3
"""repo_map.py - builds a repo map for Claude and for humans.

Standard library only. Reads files, never runs them.

Outputs (at the repo root):
  REPO_MAP.md    - Mermaid diagram + tables. GitHub renders it in the browser.
  repo-map.json  - the full graph, for Claude to query without re-reading files.
  repo-map.html  - interactive 3D globe of the graph. One file, own code, no
                   libraries and no network requests. Open it in a browser.

Usage:
  python3 repo_map.py [REPO_ROOT]               # write the three files (only if changed)
  python3 repo_map.py [REPO_ROOT] --check       # exit 1 if stale
  python3 repo_map.py [REPO_ROOT] --hook        # write, then print a short summary
                                                # (for a Claude Code SessionStart hook)
  python3 repo_map.py [REPO_ROOT] --query PATH  # what PATH links to and what links to it

Source of truth: skills/repo-map/ in the claude-knowledge-base repo. Copies in
other repos (.claude/repo-map/) are updated from there, not edited in place.
"""
from __future__ import annotations

import ast
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

SCHEMA_VERSION = 1
SCRIPT_REL = "skills/repo-map/repo_map.py"  # set in main() from where the script lives
SKILL_NOTE = ""
SELF_DIR = ""  # a vendored copy's own folder, left out of the map
OUT_MD = "REPO_MAP.md"
OUT_JSON = "repo-map.json"
OUT_HTML = "repo-map.html"
OUTPUTS = (OUT_MD, OUT_JSON, OUT_HTML)
TEMPLATE = Path(__file__).with_name("template.html")

SKIP_DIRS = {".git", "node_modules", "dist", "build", ".next", "out", "coverage",
             "__pycache__", ".venv", "venv", ".turbo", ".cache", "vendor"}
TEXT_EXT = {".md", ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".json",
            ".yml", ".yaml", ".toml", ".sh", ".patch", ".sql", ".html", ".css"}
CODE_JS = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"}
MAX_BYTES = 1_000_000
# Index files point at everything; drawing their arrows hides the rest.
HUBS = {"INDEX.md", "README.md", "index.md"}
# Above this many files the diagram switches to folder level.
MAX_FILE_NODES = 70

MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BACKTICK = re.compile(r"`([^`\s]+)`")
JS_IMPORT = re.compile(
    r"""(?:import\s[^'"]*?from\s*|import\s*\(\s*|require\s*\(\s*|export\s[^'"]*?from\s*)['"]([^'"]+)['"]""")
FENCE = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def list_files(root: Path) -> list[str]:
    out = []
    for p in root.rglob("*"):
        rel = p.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if SELF_DIR and rel.as_posix().startswith(SELF_DIR + "/"):
            continue
        if p.is_symlink():
            continue  # never follow links out of the repo
        if p.is_file() and rel.as_posix() not in OUTPUTS:
            out.append(rel.as_posix())
    return sorted(out)


def read_text(root: Path, rel: str) -> str | None:
    p = root / rel
    if p.suffix.lower() not in TEXT_EXT:
        return None
    try:
        if p.stat().st_size > MAX_BYTES:
            return None
        return p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def parse_frontmatter(text: str) -> dict[str, str]:
    m = FRONTMATTER.match(text)
    if not m:
        return {}
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t", "#")):
            k, v = line.split(":", 1)
            v = v.split(" #", 1)[0].strip().strip("'\"")
            meta[k.strip()] = v
    return meta


def norm(path: str) -> str | None:
    """Collapse ./ and ../ in a posix path. None if it escapes the root."""
    parts: list[str] = []
    for part in PurePosixPath(path).parts:
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                return None
            parts.pop()
        else:
            parts.append(part)
    return "/".join(parts)


def resolve_ref(ref: str, src: str, files: set[str], dirs: set[str]) -> str | None:
    """Resolve a reference from file src to a repo file, or None."""
    ref = ref.split("#", 1)[0].split("?", 1)[0].rstrip("/")
    ref = re.sub(r":\d+(?:-\d+)?$", "", ref)  # file.md:12 line references
    if not ref or "://" in ref or ref.startswith(("mailto:", "#")):
        return None
    base = str(PurePosixPath(src).parent)
    candidates = [ref] if ref.startswith("/") else [f"{base}/{ref}", ref]
    for c in candidates:
        n = norm(c.lstrip("/"))
        if n and n in files:
            return n
        if n and n in dirs:
            for idx in ("README.md", "SKILL.md", "index.md"):
                if f"{n}/{idx}" in files:
                    return f"{n}/{idx}"
    return None


def looks_like_local_path(ref: str, top_dirs: set[str]) -> bool:
    first = ref.lstrip("./").split("/", 1)[0]
    return "/" in ref and first in top_dirs and PurePosixPath(ref).suffix != "" \
        and "*" not in ref and "<" not in ref


def py_imports(text: str, src: str, files: set[str]) -> list[str]:
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return []
    pkg = PurePosixPath(src).parent
    mods: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods += [a.name.replace(".", "/") for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = pkg
            for _ in range(max(node.level - 1, 0)):
                base = base.parent
            mod = (node.module or "").replace(".", "/")
            prefix = (str(base) + "/") if node.level and str(base) != "." else ""
            mods.append(prefix + mod if mod else prefix.rstrip("/"))
            mods += [prefix + (mod + "/" if mod else "") + a.name for a in node.names]
    out = []
    for m in mods:
        for c in (f"{m}.py", f"{m}/__init__.py", f"{pkg}/{m}.py"):
            n = norm(c)
            if n in files:
                out.append(n)
                break
    return out


def js_imports(text: str, src: str, files: set[str]) -> list[str]:
    out = []
    base = PurePosixPath(src).parent
    for spec in JS_IMPORT.findall(text):
        if not spec.startswith("."):
            continue
        stem = norm(f"{base}/{spec}")
        if stem is None:
            continue
        for c in [stem] + [stem + e for e in CODE_JS] + [f"{stem}/index{e}" for e in CODE_JS]:
            if c in files:
                out.append(c)
                break
    return out


def kind_of(rel: str, meta: dict[str, str]) -> str:
    if meta.get("type"):
        return meta["type"]
    ext = PurePosixPath(rel).suffix.lower()
    if ext == ".md":
        return "doc"
    if ext in CODE_JS or ext == ".py" or ext == ".sh":
        return "code"
    if ext in (".json", ".yml", ".yaml", ".toml"):
        return "config"
    return "asset"


def build(root: Path) -> dict:
    files = list_files(root)
    fset = set(files)
    # Generated files are valid link targets even though they are not nodes.
    targets = fset | set(OUTPUTS)
    dirs = {str(PurePosixPath(f).parent) for f in files}
    dirs |= {"/".join(PurePosixPath(f).parts[:i]) for f in files
             for i in range(1, len(PurePosixPath(f).parts))}
    top_dirs = {PurePosixPath(f).parts[0] for f in files if "/" in f}

    nodes, edges, broken = [], set(), set()
    for rel in files:
        text = read_text(root, rel)
        meta = parse_frontmatter(text) if text and rel.endswith(".md") else {}
        title = ""
        if text and rel.endswith(".md"):
            body = FRONTMATTER.sub("", text, count=1)
            m = re.search(r"^#\s+(.+)$", body, re.M)
            title = m.group(1).strip() if m else ""
        nodes.append({
            "id": rel,
            "folder": str(PurePosixPath(rel).parent) if "/" in rel else ".",
            "kind": kind_of(rel, meta),
            "status": meta.get("status", ""),
            "name": meta.get("name") or meta.get("id", ""),
            "title": title,
            "description": meta.get("description", "")[:200],
            "last_verified": meta.get("last_verified", ""),
        })
        if not text:
            continue
        ext = PurePosixPath(rel).suffix.lower()
        if ext == ".md":
            body = FENCE.sub("", FRONTMATTER.sub("", text, count=1))
            for ref in MD_LINK.findall(BACKTICK.sub("", body)):
                tgt = resolve_ref(ref, rel, targets, dirs)
                if tgt in OUTPUTS:
                    continue
                if tgt and tgt != rel:
                    edges.add((rel, tgt, "link"))
                elif tgt is None and "://" not in ref and not ref.startswith(("#", "mailto:")):
                    broken.add((rel, ref))
            for ref in BACKTICK.findall(body):
                tgt = resolve_ref(ref, rel, targets, dirs)
                if tgt in OUTPUTS:
                    continue
                if tgt and tgt != rel:
                    edges.add((rel, tgt, "mention"))
                elif tgt is None and looks_like_local_path(ref, top_dirs):
                    broken.add((rel, ref))
        elif ext == ".py":
            for tgt in py_imports(text, rel, fset):
                if tgt != rel:
                    edges.add((rel, tgt, "import"))
        elif ext in CODE_JS:
            for tgt in js_imports(text, rel, fset):
                if tgt != rel:
                    edges.add((rel, tgt, "import"))

    # A link beats a mention between the same pair.
    linked = {(s, t) for s, t, k in edges if k == "link"}
    edges = {(s, t, k) for s, t, k in edges if not (k == "mention" and (s, t) in linked)}

    return {
        "schema_version": SCHEMA_VERSION,
        "generator": SCRIPT_REL,
        "nodes": nodes,
        "edges": [{"source": s, "target": t, "kind": k} for s, t, k in sorted(edges)],
        "broken_refs": [{"source": s, "ref": r} for s, r in sorted(broken)],
    }


# ---------- rendering ----------

STATUS_STYLE = {
    "approved": "fill:#d7f0dc,stroke:#2e7d4f",
    "experimental": "fill:#fff1c9,stroke:#a77b00",
    "draft": "fill:#ffe0cc,stroke:#b3541e",
    "deprecated": "fill:#eeeeee,stroke:#888888,stroke-dasharray:4 3",
}


def mid(s: str) -> str:
    return "n_" + re.sub(r"[^A-Za-z0-9]", "_", s)


def mlabel(s: str) -> str:
    return s.replace('"', "#quot;")


def mermaid_files(g: dict) -> str:
    lines = ["flowchart LR"]
    by_folder: dict[str, list[dict]] = defaultdict(list)
    for n in g["nodes"]:
        by_folder[n["folder"]].append(n)
    for folder in sorted(by_folder):
        indent = "  "
        if folder != ".":
            lines.append(f'  subgraph {mid("dir_" + folder)}["{mlabel(folder)}/"]')
            indent = "    "
        for n in by_folder[folder]:
            label = mlabel(PurePosixPath(n["id"]).name)
            lines.append(f'{indent}{mid(n["id"])}["{label}"]')
        if folder != ".":
            lines.append("  end")
    arrow = {"link": "-->", "mention": "-.->", "import": "==>"}
    for e in g["edges"]:
        if e["source"] in HUBS:
            continue
        lines.append(f'  {mid(e["source"])} {arrow[e["kind"]]} {mid(e["target"])}')
    for status, style in STATUS_STYLE.items():
        ids = [mid(n["id"]) for n in g["nodes"] if n["status"] == status]
        if ids:
            lines.append(f"  classDef {status} {style}")
            lines.append(f"  class {','.join(ids)} {status}")
    return "\n".join(lines)


def mermaid_folders(g: dict) -> str:
    folder_of = {n["id"]: n["folder"] for n in g["nodes"]}
    counts = Counter(n["folder"] for n in g["nodes"])
    pairs = Counter((folder_of[e["source"]], folder_of[e["target"]]) for e in g["edges"]
                    if folder_of[e["source"]] != folder_of[e["target"]])
    lines = ["flowchart LR"]
    for f in sorted(counts):
        lines.append(f'  {mid("dir_" + f)}["{mlabel(f)}/ ({counts[f]})"]')
    for (a, b), c in sorted(pairs.items()):
        lines.append(f'  {mid("dir_" + a)} -->|{c}| {mid("dir_" + b)}')
    return "\n".join(lines)


def cell(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def render_md(g: dict) -> str:
    nodes = g["nodes"]
    inc, out = Counter(), Counter()
    for e in g["edges"]:
        out[e["source"]] += 1
        inc[e["target"]] += 1
    big = len(nodes) > MAX_FILE_NODES
    diagram = mermaid_folders(g) if big else mermaid_files(g)

    md = [
        "# מפת הריפו (REPO_MAP)",
        "",
        "> קובץ שנוצר אוטומטית. לא עורכים ידנית. מריצים מחדש:",
        f"> `python3 {SCRIPT_REL}`",
        "> הגרסה ל-Claude: [`repo-map.json`](./repo-map.json). הגלובוס האינטראקטיבי: [`repo-map.html`](./repo-map.html) (מורידים ופותחים בדפדפן)." + SKILL_NOTE,
        "",
        f"**{len(nodes)} קבצים, {len(g['edges'])} קשרים, {len(g['broken_refs'])} הפניות שבורות.**",
        "",
        "## תרשים",
        "",
        ("התרשים ברמת תיקייה (יותר מ-%d קבצים). המספר על החץ הוא כמות הקשרים." % MAX_FILE_NODES) if big else
        "חץ מלא: קישור Markdown. חץ מקווקו: אזכור נתיב בתוך `backticks`. חץ עבה: import בקוד. "
        "צבע לפי `status`: ירוק approved, צהוב experimental, כתום draft, אפור deprecated, לבן בלי סטטוס. "
        "החצים שיוצאים מ-`INDEX.md` ומ-`README.md` לא מצוירים כי הם מפנים כמעט לכל קובץ. הם מופיעים בטבלאות וב-JSON.",
        "",
        "```mermaid",
        diagram,
        "```",
        "",
        "## הקבצים המרכזיים",
        "",
        "הקבצים שהכי הרבה קבצים אחרים מפנים אליהם.",
        "",
        "| קובץ | נכנסים | יוצאים | סטטוס |",
        "|---|---|---|---|",
    ]
    status_of = {n["id"]: n["status"] for n in nodes}
    for f, c in sorted(inc.items(), key=lambda x: (-x[1], x[0]))[:10]:
        md.append(f"| [`{f}`](./{f}) | {c} | {out[f]} | {status_of[f] or '-'} |")

    md += ["", "## כל הקבצים", "", "| קובץ | סוג | סטטוס | נכנסים | יוצאים | כותרת |", "|---|---|---|---|---|---|"]
    for n in nodes:
        t = cell(n["title"] or n["name"])[:80]
        md.append(f"| [`{n['id']}`](./{n['id']}) | {n['kind']} | {n['status'] or '-'} | "
                  f"{inc[n['id']]} | {out[n['id']]} | {t} |")

    md += ["", "## בריאות הריפו", ""]
    md.append("### הפניות שבורות")
    md.append("")
    if g["broken_refs"]:
        md += ["| מקור | הפניה |", "|---|---|"]
        md += [f"| `{b['source']}` | `{cell(b['ref'])}` |" for b in g["broken_refs"]]
    else:
        md.append("אין.")
    md.append("")

    index = next((n["id"] for n in nodes if n["id"] in ("INDEX.md", "index.md")), None)
    if index:
        listed = {e["target"] for e in g["edges"] if e["source"] == index}
        missing = [n["id"] for n in nodes if n["id"].endswith(".md") and n["id"] != index
                   and n["id"] not in listed and not n["id"].startswith(".claude/")]
        md += [f"### קבצי Markdown שלא מופיעים ב-`{index}`", ""]
        md += [f"- `{m}`" for m in missing] or ["אין."]
        md.append("")

    orphans = [n["id"] for n in nodes if inc[n["id"]] == 0 and n["kind"] not in ("asset", "config")]
    md += ["### קבצים ששום קובץ לא מפנה אליהם", ""]
    md += [f"- `{o}`" for o in orphans] or ["אין."]
    md.append("")
    return "\n".join(md)


def github_blob_base(root: Path) -> str:
    """https://github.com/owner/repo/blob/<default branch>/ from .git, or ''."""
    cfg = root / ".git" / "config"
    if not cfg.is_file():
        return ""
    m = re.search(r'\[remote "origin"\][^\[]*?url\s*=\s*(\S+)', cfg.read_text(encoding="utf-8", errors="ignore"))
    if not m:
        return ""
    m2 = re.search(r"github\.com[:/]+([^/\s]+)/([^/\s]+?)(?:\.git)?/?$", m.group(1))
    if not m2:
        return ""
    branch = "main"  # the default branch, from origin/HEAD when the clone has it
    head = root / ".git" / "refs" / "remotes" / "origin" / "HEAD"
    if head.is_file():
        m3 = re.match(r"ref: refs/remotes/origin/(\S+)", head.read_text(encoding="utf-8", errors="ignore"))
        if m3:
            branch = m3.group(1)
    return f"https://github.com/{m2.group(1)}/{m2.group(2)}/blob/{branch}/"


def render_html(g: dict, repo_url: str) -> str:
    data = json.dumps(g, ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/").replace("<!", "<\\u0021").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    html = TEMPLATE.read_text(encoding="utf-8")
    return (html.replace("/*__DATA__*/null", data, 1)
                .replace('/*__REPO_URL__*/""', json.dumps(repo_url), 1))


def safe(name: str, limit: int = 80) -> str:
    """A file name as it may appear in Claude's context: printable, short."""
    name = "".join(ch if ch.isprintable() else "?" for ch in name)
    return name if len(name) <= limit else name[:limit - 3] + "..."


def summary(g: dict) -> str:
    """Short text for a SessionStart hook: what is where, without reading files."""
    inc = Counter(e["target"] for e in g["edges"])
    folders = Counter(n["id"].split("/", 1)[0] if "/" in n["id"] else "." for n in g["nodes"])
    lines = [
        f"Repo map ({len(g['nodes'])} files, {len(g['edges'])} links, {len(g['broken_refs'])} broken refs). "
        f"Before broad Grep/Glob or reading many files, look up files here: "
        f"`python3 {SCRIPT_REL} --query <path>` (links in and out), or grep repo-map.json. "
        f"Humans: REPO_MAP.md, repo-map.html.",
        "Top folders: " + ", ".join(f"{safe(f)}/ ({c})" for f, c in folders.most_common(12)),
        "Most referenced: " + ", ".join(f"{safe(f)} ({c})" for f, c in sorted(inc.items(), key=lambda x: (-x[1], x[0]))[:8]),
    ]
    status = Counter(n["status"] for n in g["nodes"] if n["status"])
    if status:
        lines.append("Doc status: " + ", ".join(f"{k} {v}" for k, v in sorted(status.items())))
    return "\n".join(lines)


def query(g: dict, paths: list[str]) -> str:
    by_id = {n["id"]: n for n in g["nodes"]}
    out = []
    for q in paths:
        q = q.removeprefix("./")
        if not q.strip("./"):
            out.append("give a file path or part of one")
            continue
        hits = [q] if q in by_id else [i for i in by_id if q in i]
        if not hits:
            out.append(f"{q}: not in the map")
            continue
        for h in hits[:20]:
            n = by_id[h]
            meta = ", ".join(f"{k}={n[k]}" for k in ("kind", "status", "last_verified") if n[k])
            out.append(f"{h} [{meta}]" + (f" - {n['title']}" if n["title"] else ""))
            for e in g["edges"]:
                if e["source"] == h:
                    out.append(f"  -> {e['target']} ({e['kind']})")
            for e in g["edges"]:
                if e["target"] == h:
                    out.append(f"  <- {e['source']} ({e['kind']})")
        if len(hits) > 20:
            out.append(f"  ... {len(hits) - 20} more matches")
    return "\n".join(out)


REPO_URL_LINE = re.compile(r'const REPO_URL = "[^"\n]*";')


def main(argv: list[str]) -> int:
    global SCRIPT_REL, SKILL_NOTE, SELF_DIR
    if "--query" in argv:
        k = argv.index("--query")
        paths, argv = argv[k + 1:], argv[:k]
        # Accept the root after --query too: an existing directory is the root.
        dirs_given = [a for a in paths if Path(a).is_dir() and (Path(a) / ".git").exists()]
        if dirs_given and not [a for a in argv if not a.startswith("--")]:
            argv.append(dirs_given[0])
            paths.remove(dirs_given[0])
    else:
        paths = []
    args = [a for a in argv if not a.startswith("--")]
    check, hook = "--check" in argv, "--hook" in argv
    root = Path(args[0] if args else ".").resolve()
    here = Path(__file__).resolve()
    try:
        SCRIPT_REL = here.relative_to(root).as_posix()
    except ValueError:
        SCRIPT_REL = here.name
    skill = here.with_name("SKILL.md")
    SKILL_NOTE = ""
    SELF_DIR = "" if skill.exists() or SCRIPT_REL == here.name else Path(SCRIPT_REL).parent.as_posix()
    if skill.exists() and SCRIPT_REL != here.name:
        SKILL_NOTE = f" ההסבר: [`{Path(SCRIPT_REL).parent.as_posix()}/SKILL.md`](./{Path(SCRIPT_REL).parent.as_posix()}/SKILL.md)."
    g = build(root)
    if paths:
        print(query(g, paths))
        return 0
    new_json = json.dumps(g, ensure_ascii=False, indent=1) + "\n"
    new_md = render_md(g)
    new_html = render_html(g, github_blob_base(root))
    outputs = ((OUT_JSON, new_json), (OUT_MD, new_md), (OUT_HTML, new_html))
    if check:
        def same(name: str, content: str) -> bool:
            p = root / name
            if not p.exists():
                return False
            old = p.read_text(encoding="utf-8")
            if name == OUT_HTML:  # the GitHub URL depends on the clone's remote, not on the repo
                old, content = REPO_URL_LINE.sub("", old), REPO_URL_LINE.sub("", content)
            return old == content
        stale = [name for name, content in outputs if not same(name, content)]
        if stale:
            print("stale: " + ", ".join(stale) + f" - run python3 {SCRIPT_REL}")
            return 1
        print("repo map is up to date")
        return 0
    changed = []
    for name, content in outputs:
        p = root / name
        if not p.exists() or p.read_text(encoding="utf-8") != content:
            p.write_text(content, encoding="utf-8")
            changed.append(name)
    if hook:
        print(summary(g))
        return 0
    print(f"repo map {'updated: ' + ', '.join(changed) if changed else 'unchanged'} ({len(g['nodes'])} nodes, {len(g['edges'])} edges, "
          f"{len(g['broken_refs'])} broken refs)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
