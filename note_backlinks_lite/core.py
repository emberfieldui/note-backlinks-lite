from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Set, Tuple


WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
MDLINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+\.md)\)")


@dataclass
class Note:
    path: Path
    title: str
    links: Set[str]


def normalize_key(p: Path) -> str:
    stem = p.stem.lower()
    return stem


def scan_notes(root: str | Path) -> Dict[str, Note]:
    root = Path(root)
    notes: Dict[str, Note] = {}
    for p in root.rglob("*.md"):
        text = p.read_text(encoding="utf-8", errors="ignore")
        title = p.stem
        links: Set[str] = set()
        for m in WIKILINK_RE.finditer(text):
            links.add(m.group(1).strip().lower())
        for m in MDLINK_RE.finditer(text):
            links.add(Path(m.group(1)).stem.lower())
        key = normalize_key(p)
        notes[key] = Note(path=p, title=title, links=links)
    return notes


def build_backlinks(notes: Dict[str, Note]):
    forward: Dict[str, Set[str]] = {k: set(v.links) for k, v in notes.items()}
    backlinks: Dict[str, Set[str]] = {k: set() for k in notes}
    for src, links in forward.items():
        for dst in links:
            if dst in backlinks:
                backlinks[dst].add(src)
    return {"forward": {k: sorted(v) for k, v in forward.items()},
            "backlinks": {k: sorted(v) for k, v in backlinks.items()},
            "titles": {k: n.title for k, n in notes.items()},
            "paths": {k: str(n.path) for k, n in notes.items()},}


def write_outputs(graph, out_dir: str | Path, *, per_note: bool = True):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "backlinks.json").write_text(json.dumps(graph, indent=2, ensure_ascii=False), encoding="utf-8")
    if per_note:
        for key, refs in graph["backlinks"].items():
            lines = [f"# Backlinks for {graph['titles'].get(key, key)}", ""]
            for r in refs:
                lines.append(f"- [[{graph['titles'].get(r, r)}]] ({graph['paths'].get(r, r)})")
            (out / f"{key}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
