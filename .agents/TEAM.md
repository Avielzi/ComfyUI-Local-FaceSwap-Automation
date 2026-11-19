# Dedicated Agent Team: ComfyUI-Local-FaceSwap-Automation

**Branch:** `antigravity/dev` (from `origin/master` @ `4c172f8`)
**Hub Sync:** `../SYNC_BOARD.md` | **Claude Config:** None in repo

## Active Roster

| Agent | Role | Tools | Owned Scope |
|---|---|---|---|
| `comfy-scripts-engineer` | Windows PS/BAT automation & security | read, edit, write, run | `scripts/setup_safe.ps1`, `scripts/run_ui.bat`, installer defaults |
| `comfy-workflow-architect` | ComfyUI JSON workflows & visualizer | read, edit, write, run | `workflows/*.json`, `docs/index.html` |
| `comfy-docs-bilingual` | EN/HE documentation & changelog | read, edit, write | `README.md`, `README.he.md`, `CHANGELOG.md`, `CONTRIBUTING.md` |
| `comfy-qa-reviewer` | Read-only PS/JSON/security verifier | read, run | PowerShell AST check, JSON validity, security & blind review |
| `comfy-security-supplychain` | Read-only Windows PS/BAT localhost & supply-chain guard | read, run | `setup_safe.ps1`, `run_ui.bat`, localhost bind defaults, model origin/SHA256 |

## Local Verification Gate
1. Parse `scripts/*.ps1` with `[System.Management.Automation.Language.Parser]::ParseFile`.
2. Parse `workflows/*.json` with `ConvertFrom-Json`.
3. Verify no unresolved placeholders (like `{{INSTALL_PATH}}`), no unsafe default `0.0.0.0` exposure, and valid links/paths across `README*.md`.

## Dynamic Recruitment Triggers
Use `hub-recruiter` (`.agents/skills/recruit-agent/SKILL.md`) to add:
- `comfy-docker-linux` when implementing v2.0.0 cross-platform Docker / Linux / macOS support.
- `comfy-gpu-benchmark` when building CUDA detection and performance benchmarking tools.
