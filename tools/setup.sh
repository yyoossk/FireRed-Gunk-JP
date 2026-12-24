#!/bin/bash
# 作業用の環境を 一から 組み直す（コンテナが 新しくなったとき用）
# 使い方： bash tools/setup.sh <ROM の フォルダ>
#   ROM の フォルダには 次の 3つ（.gba か、それを 入れた .zip）を おく（著作権が あるので GitHub には 置かない）
#     Pocket Monsters - FireRed (Japan).gba           （初期版 CRC32 3B2056E9）
#     Pocket Monsters - FireRed (Japan) (Rev 1).gba   （後期版 CRC32 BB640DF7）
#     Pokemon - FireRed Version (USA, Europe) (Rev 1).gba
# できあがり： /home/claude/{agbcc,pret,gunk,frlgplus,port,tools,work,roms,emu,mgba}
#   このあと tools/mk.sh（通常版）・tools/mk151.sh（151匹揃う版）で 組める
#   v1.12.2 の ソースから 組むと CRC32 が 0E6AB546・2B0E81C6（リリースと 同じ）に なることを 確かめた
set -e
REPO=$(cd "$(dirname "$0")/.." && pwd)
ROMSRC=${1:?ROM の フォルダを 指定する}
H=/home/claude
apt-get update -q >/dev/null
apt-get install -y -q gcc-arm-none-eabi binutils-arm-none-eabi libpng-dev zlib1g-dev cmake unzip >/dev/null
pip install --break-system-packages -q pillow numpy 2>/dev/null || true

mkdir -p $H/tools $H/work $H/roms $H/emu
cp -r $REPO/tools/* $H/tools/
cp $REPO/symbols/*.pkl $H/work/
cp $REPO/emu/gbarun.c $H/emu/
cd $H/roms
for f in "$ROMSRC"/*; do case "$f" in *.zip) unzip -o -q "$f";; *.gba) cp "$f" .;; esac; done
ls -la $H/roms

# 取ってくる 版（コミット）を 決めておく
[ -d $H/agbcc ]    || git clone -q https://github.com/pret/agbcc $H/agbcc
[ -d $H/pret ]     || git clone -q https://github.com/pret/pokefirered $H/pret
[ -d $H/gunk ]     || git clone -q https://github.com/OnionGunk/pokemon-gunks-firered $H/gunk
[ -d $H/frlgplus ] || git clone -q https://github.com/Deokishisu/FRLG-Plus $H/frlgplus
[ -d $H/mgba ]     || git clone -q --depth 1 -b 0.10.3 https://github.com/mgba-emu/mgba $H/mgba
git -C $H/pret checkout -q ce6406d8c2eaf46d543c8a2606de0c3cb1951982
git -C $H/gunk checkout -q da541c9fa7d6bd2ce75c8b110db464e6aae5bc6d
git -C $H/gunk apply $REPO/gunk-jp.patch
git -C $H/frlgplus checkout -q f198fb944256778dd022946ba4be6675b287472f

cd $H/agbcc && ./build.sh >/dev/null 2>&1 && ./install.sh $H/pret >/dev/null && ./install.sh $H/gunk >/dev/null
cd $H/pret && make -j$(nproc) firered_rev1 >/tmp/pretmake.log 2>&1
arm-none-eabi-nm $H/pret/pokefirered_rev1.elf > $H/work/us.nm
# Gunk は ヘッダーの 自動生成だけ 使う（リンクは とおらなくて よい）
cd $H/gunk && make -j$(nproc) tools >/dev/null 2>&1 && (make -j$(nproc) >/tmp/gunkmake.log 2>&1 || true)

rm -rf $H/port && cp -a $H/pret $H/port && cp -a $REPO/port-overlay/. $H/port/
mkdir -p $H/port/pb $H/port/pb151
cd $H && python3 -I tools/gen_master.py   # work/master_place.json（port の 中身と 同じものが できる）

# mGBA（テスト用の gbarun）
cd $H/mgba && mkdir -p build && cd build && [ -f libmgba.a ] || { cmake .. -DCMAKE_BUILD_TYPE=Release -DBUILD_QT=OFF -DBUILD_SDL=OFF -DBUILD_SHARED=OFF -DBUILD_STATIC=ON -DUSE_FFMPEG=OFF -DUSE_ZLIB=ON -DUSE_PNG=ON -DUSE_LIBZIP=OFF -DUSE_MINIZIP=OFF -DUSE_SQLITE3=OFF -DUSE_ELF=OFF -DUSE_LUA=OFF -DUSE_EDITLINE=OFF -DM_CORE_GB=OFF -DUSE_EPOXY=OFF -DBUILD_GL=OFF -DBUILD_GLES2=OFF -DBUILD_GLES3=OFF -DENABLE_SCRIPTING=OFF -DUSE_DISCORD_RPC=OFF >/dev/null && make -j$(nproc) mgba >/dev/null; }
cd $H/emu && cc -O2 -DmColor=color_t -o gbarun gbarun.c -I$H/mgba/include -I$H/mgba/build/include -DM_CORE_GBA -DUSE_PNG -DUSE_ZLIB $H/mgba/build/libmgba.a -lpng -lz -lm -lpthread
sh $REPO/tests/follower/build.sh $H/mgba >/dev/null
echo SETUP_OK
