# מפת הריפו (REPO_MAP)

> קובץ שנוצר אוטומטית. לא עורכים ידנית. מריצים מחדש:
> `python3 .claude/repo-map/repo_map.py`
> הגרסה ל-Claude: [`repo-map.json`](./repo-map.json). הגלובוס האינטראקטיבי: [`repo-map.html`](./repo-map.html) (מורידים ופותחים בדפדפן).

**14 קבצים, 8 קשרים, 1 הפניות שבורות.**

## תרשים

חץ מלא: קישור Markdown. חץ מקווקו: אזכור נתיב בתוך `backticks`. חץ עבה: import בקוד. צבע לפי `status`: ירוק approved, צהוב experimental, כתום draft, אפור deprecated, לבן בלי סטטוס. החצים שיוצאים מ-`INDEX.md` ומ-`README.md` לא מצוירים כי הם מפנים כמעט לכל קובץ. הם מופיעים בטבלאות וב-JSON.

```mermaid
flowchart LR
  n__gitattributes[".gitattributes"]
  n__gitignore[".gitignore"]
  n_CHANGELOG_md["CHANGELOG.md"]
  n_CONTRIBUTING_md["CONTRIBUTING.md"]
  n_LICENSE["LICENSE"]
  n_README_he_md["README.he.md"]
  n_README_md["README.md"]
  subgraph n_dir__claude[".claude/"]
    n__claude_settings_json["settings.json"]
  end
  subgraph n_dir_docs["docs/"]
    n_docs_index_html["index.html"]
    n_docs_visualizer_preview_png["visualizer-preview.png"]
  end
  subgraph n_dir_scripts["scripts/"]
    n_scripts_run_ui_bat["run_ui.bat"]
    n_scripts_setup_safe_ps1["setup_safe.ps1"]
  end
  subgraph n_dir_workflows["workflows/"]
    n_workflows_basic_faceswap_json["basic_faceswap.json"]
    n_workflows_video_faceswap_json["video_faceswap.json"]
  end
  n_CHANGELOG_md --> n_CONTRIBUTING_md
  n_README_he_md --> n_README_md
  n_README_he_md --> n_workflows_basic_faceswap_json
  n_README_he_md --> n_workflows_video_faceswap_json
```

## הקבצים המרכזיים

הקבצים שהכי הרבה קבצים אחרים מפנים אליהם.

| קובץ | נכנסים | יוצאים | סטטוס |
|---|---|---|---|
| [`workflows/basic_faceswap.json`](./workflows/basic_faceswap.json) | 2 | 0 | - |
| [`workflows/video_faceswap.json`](./workflows/video_faceswap.json) | 2 | 0 | - |
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) | 1 | 0 | - |
| [`README.he.md`](./README.he.md) | 1 | 3 | - |
| [`README.md`](./README.md) | 1 | 4 | - |
| [`docs/visualizer-preview.png`](./docs/visualizer-preview.png) | 1 | 0 | - |

## כל הקבצים

| קובץ | סוג | סטטוס | נכנסים | יוצאים | כותרת |
|---|---|---|---|---|---|
| [`.claude/settings.json`](./.claude/settings.json) | config | - | 0 | 0 |  |
| [`.gitattributes`](./.gitattributes) | asset | - | 0 | 0 |  |
| [`.gitignore`](./.gitignore) | asset | - | 0 | 0 |  |
| [`CHANGELOG.md`](./CHANGELOG.md) | doc | - | 0 | 1 | Changelog |
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) | doc | - | 1 | 0 | Contributing to ComfyUI Local Face Swap Automation |
| [`LICENSE`](./LICENSE) | asset | - | 0 | 0 |  |
| [`README.he.md`](./README.he.md) | doc | - | 1 | 3 | 🎭 ComfyUI אוטומציה מקומית להחלפת פנים |
| [`README.md`](./README.md) | doc | - | 1 | 4 | 🎭 ComfyUI Local Face Swap Automation |
| [`docs/index.html`](./docs/index.html) | asset | - | 0 | 0 |  |
| [`docs/visualizer-preview.png`](./docs/visualizer-preview.png) | asset | - | 1 | 0 |  |
| [`scripts/run_ui.bat`](./scripts/run_ui.bat) | asset | - | 0 | 0 |  |
| [`scripts/setup_safe.ps1`](./scripts/setup_safe.ps1) | asset | - | 0 | 0 |  |
| [`workflows/basic_faceswap.json`](./workflows/basic_faceswap.json) | config | - | 2 | 0 |  |
| [`workflows/video_faceswap.json`](./workflows/video_faceswap.json) | config | - | 2 | 0 |  |

## בריאות הריפו

### הפניות שבורות

| מקור | הפניה |
|---|---|
| `CONTRIBUTING.md` | `docs/` |

### קבצים ששום קובץ לא מפנה אליהם

- `CHANGELOG.md`
