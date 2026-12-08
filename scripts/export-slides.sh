#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT/slides"
case "${1:-html}" in
  all) npm run build ;;
  html) npm run build:html ;;
  pdf|pptx) node tools/render.mjs "--${1}-only" ;;
  *) echo 'Usage: scripts/export-slides.sh [html|pdf|pptx|all]' >&2; exit 2 ;;
esac
