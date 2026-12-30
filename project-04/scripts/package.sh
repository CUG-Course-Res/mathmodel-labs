#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/build.sh
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
files=(docs/assignment/第四次上机.docx README.md requirements.txt .gitignore
       docs/report.tex docs/assets/{cug-emblem,image1,image2}.png
       src/solve.py results/input.json results/q{1,2,3}.{png,log}
       scripts/{build,package}.sh submission/第四次上机报告.pdf)
zip -q "$tmp/package.zip" "${files[@]}"
unzip -tq "$tmp/package.zip"
mv "$tmp/package.zip" submission/第四次上机提交材料.zip
