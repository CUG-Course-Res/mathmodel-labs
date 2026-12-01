#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p submission
cd docs
latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir="$tmp" report.tex
cp "$tmp/report.pdf" "$root/submission/第四次上机报告.pdf"
