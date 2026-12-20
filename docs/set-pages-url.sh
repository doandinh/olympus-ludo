#!/usr/bin/env bash
# Cập nhật nhanh URL GitHub Pages cho toàn bộ docs/ (15 ngôn ngữ), build_pages.py và SupabaseConfig.cs
# Ví dụ: bash docs/set-pages-url.sh https://<github-user>.github.io/<repo-name>

set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage: $0 https://<github-username>.github.io/<repo-name>"
  exit 1
fi

NEW_BASE="${1%/}"
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
OLD_BASE="$(grep -oE 'https://[A-Za-z0-9._-]+\.github\.io/[A-Za-z0-9._-]+' "$ROOT_DIR/docs/build_pages.py" | head -n 1 || true)"

if [ -z "$OLD_BASE" ]; then
  echo "Could not detect current GitHub Pages base URL in docs/build_pages.py"
  exit 1
fi

echo "Replacing: $OLD_BASE -> $NEW_BASE"
perl -pi -e "s|\Q$OLD_BASE\E|$NEW_BASE|g" "$ROOT_DIR/docs/build_pages.py"
perl -pi -e "s|\Q$OLD_BASE\E|$NEW_BASE|g" "$ROOT_DIR/Assets/Scripts/Online/SupabaseConfig.cs"
python3 "$ROOT_DIR/docs/build_pages.py"
echo "Done! All 15-language HTML pages and SupabaseConfig.cs updated."
