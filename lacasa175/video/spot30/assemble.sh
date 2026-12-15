#!/usr/bin/env bash
# Assemble the Lacasa 175 TV spot: two Higgsfield clips + Spanish VO + supers + end card.
set -euo pipefail
cd /tmp/claude-0/s/998741169377/scratchpad/film
OUT=${1:-spot.mp4}
VO_DELAY=600   # ms

ffmpeg -y -hide_banner -loglevel error \
  -i a.mp4 -i b.mp4 -i vo.mp3 \
  -loop 1 -t 30 -i label.png \
  -loop 1 -t 30 -i s1.png -loop 1 -t 30 -i s2.png \
  -loop 1 -t 30 -i s3.png -loop 1 -t 30 -i s4.png \
  -loop 1 -t 30 -i endcard.png \
  -filter_complex "
  [0:v]scale=1920:1080:flags=lanczos,setsar=1,fps=24,format=yuv420p[va];
  [1:v]scale=1920:1080:flags=lanczos,setsar=1,fps=24,format=yuv420p[vb];
  [va][vb]concat=n=2:v=1:a=0,trim=0:30,setpts=PTS-STARTPTS[base];
  [4:v]format=rgba,fade=in:st=3.3:d=0.3:alpha=1,fade=out:st=5.9:d=0.3:alpha=1[o1];
  [5:v]format=rgba,fade=in:st=6.4:d=0.3:alpha=1,fade=out:st=8.2:d=0.3:alpha=1[o2];
  [6:v]format=rgba,fade=in:st=8.8:d=0.3:alpha=1,fade=out:st=14.4:d=0.3:alpha=1[o3];
  [7:v]format=rgba,fade=in:st=15.4:d=0.3:alpha=1,fade=out:st=21.8:d=0.3:alpha=1[o4];
  [8:v]format=rgba,fade=in:st=24.0:d=0.8:alpha=1[oe];
  [3:v]format=rgba[lab];
  [base][lab]overlay=0:0[v0];
  [v0][o1]overlay=0:0[v1];[v1][o2]overlay=0:0[v2];[v2][o3]overlay=0:0[v3];
  [v3][o4]overlay=0:0[v4];[v4][oe]overlay=0:0,fade=out:st=29.4:d=0.6,format=yuv420p[vout];
  [0:a][1:a]concat=n=2:v=0:a=1,atrim=0:30,asetpts=PTS-STARTPTS,volume=0.32[mus];
  [2:a]adelay=${VO_DELAY}|${VO_DELAY},apad=whole_dur=30,volume=1.25[vo];
  [mus][vo]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=29.0:d=1.0,alimiter=limit=0.95[aout]
  " \
  -map "[vout]" -map "[aout]" -t 30 \
  -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
echo "built $OUT"
