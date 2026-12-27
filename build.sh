#!/bin/sh
# ./build.sh song.mp3 [out.mp4]   draws the whole film and adds the song
set -e
[ -n "$1" ] || { echo "usage: ./build.sh song.mp3 [out.mp4]"; exit 1; }
python3 "$(dirname "$0")/src/film.py" render
python3 "$(dirname "$0")/src/film.py" mux "$1" "${2:-Butter-Fly.mp4}"
