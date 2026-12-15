#!/usr/bin/env bash
# Burn Arabic subtitles onto a video.
# usage: add_subtitles.sh input.mp4 subtitles.srt output.mp4 [font.ttf]
set -euo pipefail

IN="${1:?input video required}"
SRT="${2:?subtitle file required}"
OUT="${3:?output file required}"
FONT="${4:-Visuals/fonts/Cairo-Bold.ttf}"

command -v ffmpeg >/dev/null || { echo "ffmpeg not installed"; exit 1; }
[ -f "$IN" ] || { echo "missing input: $IN"; exit 1; }
[ -f "$SRT" ] || { echo "missing subtitles: $SRT"; exit 1; }

# subtitles filter needs escaped paths inside the filtergraph
SRT_ESC=$(printf '%s' "$SRT" | sed 's/:/\\:/g')

ffmpeg -y -i "$IN" \
  -vf "subtitles='${SRT_ESC}':force_style='FontName=Cairo,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=40'" \
  -c:v libx264 -preset medium -crf 20 -c:a copy \
  "$OUT"

echo "wrote $OUT"
