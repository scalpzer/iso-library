#!/usr/bin/env bash
set -euo pipefail

LANG_CHOICE="en"
while [[ $# -gt 0 ]]; do
    case "$1" in
        --lang)
            LANG_CHOICE="${2:-en}"
            shift 2
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="$ROOT_DIR/src/extensions"

CANDIDATES=(
    "$HOME/.config/inkscape/extensions"
    "$HOME/snap/inkscape/current/.config/inkscape/extensions"
    "$HOME/.var/app/org.inkscape.Inkscape/config/inkscape/extensions"
)

TARGET_DIR=""
for dir in "${CANDIDATES[@]}"; do
    if [ -d "$(dirname "$dir")" ]; then
        TARGET_DIR="$dir"
        break
    fi
done

[ -z "$TARGET_DIR" ] && TARGET_DIR="${CANDIDATES[0]}"

mkdir -p "$TARGET_DIR"
cp -f "$SRC_DIR"/*.py "$SRC_DIR"/*.inx "$TARGET_DIR/"
chmod +x "$TARGET_DIR"/*.py 2>/dev/null || true

echo "Installed to: $TARGET_DIR (selected lang: $LANG_CHOICE)"
echo "Restart Inkscape if .inx files were created or edited."