#!/usr/bin/env bash
# Cập nhật nhanh URL GitHub Pages cho toàn bộ thẻ og:url, og:image trong docs/ và SupabaseConfig.cs
# Ví dụ: ./docs/set-pages-url.sh https://<github-user>.github.io/<repo-name>

set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage: $0 https://<github-username>.github.io/<repo-name>"
  exit 1
fi

NEW_BASE="${1%/}"
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
OLD_BASE="$(grep -oE 'https://[A-Za-z0-9._-]+\.github\.io/[A-Za-z0-9._-]+' "$ROOT_DIR/docs/index.html" | head -n 1 || true)"

if [ -z "$OLD_BASE" ]; then
  echo "Could not detect current GitHub Pages base URL in docs/index.html"
  exit 1
fi

echo "Replacing: $OLD_BASE -> $NEW_BASE"
for f in \
  "$ROOT_DIR/docs/index.html" \
  "$ROOT_DIR/docs/share/celebration.html" \
  "$ROOT_DIR/docs/share/mascot.html" \
  "$ROOT_DIR/Assets/Scripts/Online/SupabaseConfig.cs"; do
  if [ -f "$f" ]; then
    perl -pi -e "s|\Q$OLD_BASE\E|$NEW_BASE|g" "$f"
    echo "  Updated $f"
  fi
done

echo "Done! Next: push to GitHub, enable Pages (main / docs), and Scrape Again in Facebook Sharing Debugger."
