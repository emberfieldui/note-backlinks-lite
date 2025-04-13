#!/usr/bin/env bash
set -euo pipefail

python -m note_backlinks_lite --notes notes/example --out backlinks
echo "Backlinks generated under ./backlinks"

