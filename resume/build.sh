#!/usr/bin/env bash
set -euo pipefail

# Build all resume PDFs from markdown via pandoc + xelatex.
# Each resume/<name>.md is built to ../<name>.pdf at the repo root, where
# GitHub Pages serves it (e.g. resume.md -> /resume.pdf).
#
# Usage: ./build.sh            # build every *.md in this folder
#        ./build.sh resume.md  # build just one source

cd "$(dirname "$0")"

# Ensure xelatex from BasicTeX/MacTeX is on PATH
if [ -d "/usr/local/texlive/2025basic/bin/universal-darwin" ]; then
  export PATH="/usr/local/texlive/2025basic/bin/universal-darwin:$PATH"
fi

if ! command -v pandoc >/dev/null 2>&1; then
  echo "Error: pandoc not found. Install with: brew install pandoc" >&2
  exit 1
fi

if ! command -v xelatex >/dev/null 2>&1; then
  echo "Error: xelatex not found. Install BasicTeX with: brew install --cask basictex" >&2
  exit 1
fi

# Sources: explicit args, or every markdown file in this folder.
if [ "$#" -gt 0 ]; then
  sources=("$@")
else
  sources=(*.md)
fi

for SRC in "${sources[@]}"; do
  OUT="../${SRC%.md}.pdf"
  echo "Building $OUT from $SRC..."
  pandoc "$SRC" -o "$OUT" --pdf-engine=xelatex
  # Report the page count. resume.md is the internal master and can run long;
  # every other variant should fit on one page.
  if command -v pdfinfo >/dev/null 2>&1; then
    pages=$(pdfinfo "$OUT" | awk '/^Pages:/ {print $2}')
    echo "  $OUT: $pages page(s)"
    if [ "$SRC" != "resume.md" ] && [ "$pages" -gt 1 ]; then
      echo "  WARNING: $SRC runs past one page. Review before cutting anything." >&2
    fi
  fi
done

echo "Done."
