#!/bin/sh
# Open-source fonts used in the film (SIL OFL). Noto Sans CJK comes from the system:
#   Debian/Ubuntu: apt install fonts-noto-cjk fonts-noto-cjk-extra
set -e
cd "$(dirname "$0")/.."; mkdir -p fonts "$HOME/.fonts"
B=https://raw.githubusercontent.com/google/fonts/main/ofl
for u in yomogi/Yomogi-Regular.ttf kleeone/KleeOne-SemiBold.ttf delagothicone/DelaGothicOne-Regular.ttf; do
  curl -fsSL -o "fonts/$(basename $u)" "$B/$u"
done
cp fonts/*.ttf "$HOME/.fonts/"; fc-cache -f
fc-list | grep -E "Yomogi|Klee One|Dela Gothic One|Noto Sans CJK SC" | cut -d: -f2 | sort -u
