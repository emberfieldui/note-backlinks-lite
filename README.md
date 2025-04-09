# note-backlinks-lite

Small CLI to build backlinks for Markdown notes. It scans a directory of `.md` files, finds `[[WikiLinks]]` and standard `[text](path.md)` links, and produces a simple backlinks index per file.

## Why
- Keep a lightweight workflow without a heavy note app
- Make relationships between notes visible in plain text

## Quick Start
```
python -m note_backlinks_lite --notes ./notes --out ./backlinks
```

Or if installed via `pip` in editable mode:
```
note-backlinks-lite --notes ./notes --out ./backlinks
```

## Features (initial)
- Parse `[[WikiLink]]` style
- Parse relative Markdown links
- Generate `backlinks.json` and per-note backlinks files

## Roadmap
- Graph export (mermaid / JSON)
- Simple TUI for browsing
- Config file support
- Watch mode for live updates

## License
Personal project; see repository for details.
