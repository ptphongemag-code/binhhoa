#!/usr/bin/env bash
# Dựng video: ./build-video.sh [file-xuat.mp4]
set -euo pipefail
out=$(realpath -m "${1:-$(dirname "$0")/../output/video-tgdd-binh-hoa-v4.mp4}")
cd "$(dirname "$0")"
python3 video.py
python3 sound.py &
node render-video.js
wait $!
ffmpeg -y -loglevel error -framerate 30 -i fr/%04d.jpg -i m.wav -shortest \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k -ac 2 -movflags +faststart "$out"
