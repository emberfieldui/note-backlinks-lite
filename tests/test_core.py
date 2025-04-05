from note_backlinks_lite.core import scan_notes, build_backlinks
from pathlib import Path


def test_scan_and_backlinks(tmp_path: Path):
    d = tmp_path
    (d/"a.md").write_text("links [[b]] and [c](c.md)\n", encoding="utf-8")
    (d/"b.md").write_text("ref [[a]]\n", encoding="utf-8")
    (d/"c.md").write_text("nothing\n", encoding="utf-8")

    notes = scan_notes(d)
    g = build_backlinks(notes)
    assert set(g["forward"]["a"]) == {"b", "c"}
    assert set(g["backlinks"]["a"]) == {"b"}

