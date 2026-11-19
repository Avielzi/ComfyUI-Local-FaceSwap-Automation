# ComfyUI Local Face Swap Automation - Antigravity Rules

A Windows-focused, sandboxed venv installer/launcher (`scripts/`) and static interactive workflow visualizer (`docs/index.html`, GitHub Pages) for ComfyUI + ReActor + VideoHelperSuite (VHS).

## Branch & Scope Rules
- Work ONLY on `antigravity/*` branches (currently `antigravity/dev`). NEVER commit to, merge into, or push to `master`.
- Keep changes 100% local, privacy-first, and zero-cost (`$0`).
- Bind ComfyUI to `127.0.0.1` by default; never default to `--listen` (`0.0.0.0`) unless explicitly gated behind an opt-in parameter (`-BindLan`).
- Keep English (`README.md`) and Hebrew (`README.he.md`) documentation and responsible-use sections synchronized without duplicate concatenated blocks.
- Keep `scripts\` paths and `avielzi.github.io` URLs accurate.

## Team & Verification
- Dedicated team charter and roles: `.agents/TEAM.md`.
- Dynamic recruitment: escalate to `hub-recruiter` per `../.agents/skills/recruit-agent/SKILL.md`.
- Local verification before marking done:
  - PowerShell AST syntax check on `scripts/*.ps1`
  - JSON validation on `workflows/*.json`
  - Path/link and localhost-default check on `README*.md` and `scripts/*`
  - Final blind review by `comfy-qa-reviewer` or `hub-reviewer`.
