#!/usr/bin/env bash
# Extract text from a PDF. Prefers poppler's pdftotext; falls back to macOS PDFKit.
# Usage: extract_pdf_text.sh <file.pdf> > out.txt
set -euo pipefail
pdf="${1:?usage: extract_pdf_text.sh <file.pdf>}"
here="$(cd "$(dirname "$0")" && pwd)"
abs="$(cd "$(dirname "$pdf")" && pwd)/$(basename "$pdf")"
if command -v pdftotext >/dev/null 2>&1; then
  pdftotext -layout "$abs" -
elif [[ "$(uname)" == "Darwin" ]]; then
  osascript -l JavaScript "$here/pdftext.js" "$abs"
else
  echo "No extractor found: install poppler-utils (pdftotext)." >&2
  exit 1
fi
