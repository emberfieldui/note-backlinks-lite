import argparse
from .core import scan_notes, build_backlinks, write_outputs


def main():
    parser = argparse.ArgumentParser(description="Build backlinks for Markdown notes")
    parser.add_argument("--notes", required=True, help="Path to notes directory")
    parser.add_argument("--out", required=True, help="Output directory for backlinks")
    parser.add_argument("--no-per-note", action="store_true", help="Do not emit per-note backlink files")
    args = parser.parse_args()

    notes = scan_notes(args.notes)
    graph = build_backlinks(notes)
    write_outputs(graph, args.out, per_note=not args.no_per_note)


if __name__ == "__main__":
    main()
