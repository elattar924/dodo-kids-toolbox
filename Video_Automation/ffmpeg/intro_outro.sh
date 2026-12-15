#!/usr/bin/env bash
# Put an intro before the main clip and an outro after it.
# usage: intro_outro.sh intro.mp4 main.mp4 outro.mp4 output.mp4
set -euo pipefail

INTRO="${1:?intro required}"
MAIN="${2:?main clip required}"
OUTRO="${3:?outro required}"
OUT="${4:?output required}"

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# normalise all three to the same size, fps and audio format first
for f in "$INTRO" "$MAIN" "$OUTRO"; do
  base=$(basename "$f" .mp4)
  ffmpeg -y -i "$f" \
    -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30" \
    -c:v libx264 -preset veryfast -crf 20 \
    -c:a aac -ar 48000 -ac 2 "$TMP/$base.norm.mp4"
done

cat > "$TMP/list.txt" <<LIST
file '$(basename "$INTRO" .mp4).norm.mp4'
file '$(basename "$MAIN" .mp4).norm.mp4'
file '$(basename "$OUTRO" .mp4).norm.mp4'
LIST

ffmpeg -y -f concat -safe 0 -i "$TMP/list.txt" -c copy "$OUT"
echo "wrote $OUT"
