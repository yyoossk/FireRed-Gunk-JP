#!/bin/bash
# 絵の変換（.png → .4bpp・.pal → .gbapal）。mk.sh・mk151.sh の さいしょに うごく
# - 連れ歩き：ふつうは 32x32 の ならび。大きい 7ひき（絵が 384x64）は 64x64 の ならびで 変換する
# - 「！」「？」の ふきだし（Gunk の emoticons.png）
# - ナナシマの いえの ちかの タイルセット（FRLG+ の pokemon_center）
set -e
cd /home/claude/port
G=tools/gbagfx/gbagfx
BIG=" groudon ho_oh kyogre lugia rayquaza steelix wailord "
for d in graphics/gunk_followers/*/; do
  n=$(basename $d)
  if [[ "$BIG" == *" $n "* ]]; then m="-mwidth 8 -mheight 8"; else m="-mwidth 4 -mheight 4"; fi
  # ならびを まちがえた 古い .4bpp が のこっていても なおるよう、毎回 変換する（386ひきで 数秒）
  $G $d/overworld.png $d/overworld.4bpp $m
  for p in normal shiny; do [ $d/overworld_$p.gbapal -nt $d/overworld_$p.pal ] || $G $d/overworld_$p.pal $d/overworld_$p.gbapal; done
done
[ -f graphics/misc/emoticons_gunk.4bpp ] || $G /home/claude/gunk/graphics/misc/emoticons.png graphics/misc/emoticons_gunk.4bpp -mwidth 2 -mheight 2
S=/home/claude/frlgplus/data/tilesets/secondary/pokemon_center
R=data/hooks/room2ts
[ -f $R/tiles.4bpp.lz ] || { $G $S/tiles.png $R/tiles.4bpp; $G $R/tiles.4bpp $R/tiles.4bpp.lz; }
for i in $(seq -w 0 15); do [ -f $R/$i.gbapal ] || $G $S/palettes/$i.pal $R/$i.gbapal; done
