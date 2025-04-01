import argparse
from .core import scan_notes, build_backlinks, write_outputs


def main():
    parser = argparse.ArgumentParser(description="Build backlinks for Markdown notes")
    parser.add_argument("--notes", required=True, help="Path to notes directory")
    parser.add_argument("--out", required=True, help="Output directory for backlinks")
    args = parser.parse_args()

    notes = scan_notes(args.notes)
    graph = build_backlinks(notes)
    write_outputs(graph, args.out)


if __name__ == "__main__":
    main()

