# System changelog (this fork)

## 0.990 — 2026-12-30 (security)
- Removed `/repl`, `/system/cmd`, the AI chat (`/f/ai`, `/ai/*`), the file manager (`/system/fm*`) and `/settingsx`, plus their menu entries.
- `repository_url` and `repository_file` can no longer be changed from the web page.
- `/?delete=` only accepts an installed app's folder name.
- First-start cleanup in `main.py` of the removed files and `v0.989`.
- Removed `tools/push.py` and `tools/README.md`.
- See `docs/security-0.990.md`.

## 0.989
- Upstream MatrixBOX system as forked (2026-11-15). Not modified until 0.990.
