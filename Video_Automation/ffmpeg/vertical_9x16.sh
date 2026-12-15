#!/usr/bin/env bash
# Make a 1080x1920 vertical cut for Reels, Shorts and TikTok.
# usage: vertical_9x16.sh input.mp4 output.mp4
set -euo pipefail

IN="${1:?input required}"
OUT="${2:?output required}"

ffmpeg -y -i "$IN" \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" \
  -c:v libx264 -preset medium -crf 21 -c:a aac -b:a 192k \
  "$OUT"

echo "wrote $OUT"
