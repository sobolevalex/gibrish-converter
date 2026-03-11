#!/bin/bash
# Build macOS .icns from a 2048×2048 source PNG using sips and iconutil.
# Usage: ./build_mac_icon.sh [path_to_2048.png]
# Default source: icon.iconset/gibrish-icon.png
# Output: icon.icns in project root
#
# Run from Terminal (e.g. ./build_mac_icon.sh). If iconutil reports "Invalid Iconset",
# run the script from the project folder in Terminal instead of from an IDE.

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

SRC="${1:-icon.iconset/gibrish-icon.png}"
ICONSET_DIR="icon_build.iconset"
OUT_ICNS="icon.icns"
OUT_ICNS_FULL="$(pwd)/$OUT_ICNS"

echo "=== build_mac_icon.sh ==="
echo "Working directory: $(pwd)"
echo "Source image:      $SRC"
echo "Output .icns:      $OUT_ICNS (full path: $OUT_ICNS_FULL)"
echo ""

if [[ ! -f "$SRC" ]]; then
  echo "Error: source image not found: $SRC" >&2
  echo "  (checked from $(pwd))" >&2
  exit 1
fi
echo "[OK] Source found: $SRC"

# Create iconset directory (remove if present so we start clean)
rm -rf "$ICONSET_DIR"
mkdir -p "$ICONSET_DIR"
echo "[OK] Created temp dir: $ICONSET_DIR"

# macOS .icns requires exactly 10 files (5 base sizes + 5 @2x). No 64x64 or 1024x1024 base.
echo ""
echo "Generating icon sizes (sips) - 5 base sizes..."
for size in 16 32 128 256 512; do
  out="$ICONSET_DIR/icon_${size}x${size}.png"
  if ! sips -z "$size" "$size" "$SRC" --out "$out" >/dev/null 2>&1; then
    echo "Error: sips failed for ${size}x${size}" >&2
    exit 1
  fi
  echo "  icon_${size}x${size}.png (${size}x${size})"
done

echo ""
echo "Generating @2x variants (5 files)..."
for spec in "32:16x16@2x" "64:32x32@2x" "256:128x128@2x" "512:256x256@2x" "1024:512x512@2x"; do
  size="${spec%%:*}"
  name="${spec##*:}"
  out="$ICONSET_DIR/icon_${name}.png"
  if ! sips -z "$size" "$size" "$SRC" --out "$out" >/dev/null 2>&1; then
    echo "Error: sips failed for $name" >&2
    exit 1
  fi
  echo "  icon_${name}.png (${size}x${size})"
done

echo ""
echo "Running iconutil -c icns $ICONSET_DIR -o $OUT_ICNS ..."
if ! iconutil -c icns "$ICONSET_DIR" -o "$OUT_ICNS" 2>&1; then
  echo "Error: iconutil failed" >&2
  rm -rf "$ICONSET_DIR"
  exit 1
fi

rm -rf "$ICONSET_DIR"

if [[ -f "$OUT_ICNS" ]]; then
  echo ""
  echo "=== Done ==="
  echo "Created: $OUT_ICNS_FULL"
  echo "Size:   $(ls -la "$OUT_ICNS" | awk '{print $5}') bytes"
  echo "Use with PyInstaller: --icon=$OUT_ICNS"
else
  echo "Error: expected file not found after iconutil: $OUT_ICNS" >&2
  exit 1
fi