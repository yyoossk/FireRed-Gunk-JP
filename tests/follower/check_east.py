"""大きいポケモン7ひきの連れ歩きを、ゲームを自動で動かして確かめる（ファイアレッド改良パッチ・後期版あいての番地）

使い方： sh build.sh で gbah を作ってから
         python3 check_big_follower.py <パッチを当てたROM> <画面の出力先.png>
新しいゲームを始め → 手持ちの先頭を入れかえ → マサラタウンを 右・上・左・下 に歩いて 画面をとる。
64x64 の部品（OAM）で出ていれば OK、出ていなければ NG と表示する。画面も必ず目で見ること。
"""
import os, struct, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gba import GBA
from PIL import Image

# 日本版（後期版）の番地
RUN_SCRIPT = 0x0806934D      # ScriptContext_SetupScript
SCRIPT_BUF = 0x02021E88      # gStringVar4 の うしろのほう
SAVE1_PTR = 0x03004FA8
PARTY, PARTY_COUNT = 0x020241E4, 0x02023F89
CB2, CB2_OVERWORLD = 0x03003094, 0x08055E51

# (ゲームの中の番号, 名前, 64x64 か)
MONS = [(64, 'ユンゲラー', 0), (83, 'カモネギ', 0), (104, 'カラカラ', 0), (110, 'マタドガス', 0), (376, 'アブソル', 0), (25, 'ピカチュウ', 0), (150, 'ミュウツー', 0)] if 1 else [(25, 'ピカチュウ', 0), (208, 'ハガネール', 1), (249, 'ルギア', 1), (250, 'ホウオウ', 1),
        (314, 'ホエルオー', 1), (404, 'カイオーガ', 1), (405, 'グラードン', 1), (406, 'レックウザ', 1)]


def script(g, b):
    b = bytes(b) + b'\2' * (4 - len(b) % 4)
    for i in range(0, len(b), 4):
        g.w32(SCRIPT_BUF + i, int.from_bytes(b[i:i + 4], 'little'))
    g.call(RUN_SCRIPT, SCRIPT_BUF)


def warp(g, group, num, x, y):
    script(g, bytes([0x39, group, num, 255]) + struct.pack('<HH', x, y) + b'\x27\x02')
    g.run(260)


def mon(species, level=50):
    pid = 24 * 70001
    d = (struct.pack('<HHIBBH', species, 0, level ** 3, 0, 200, 0) + struct.pack('<4H4B', 33, 0, 0, 0, 20, 0, 0, 0)
         + bytes(12) + struct.pack('<BBHII', 0, 88, level | (4 << 11), 0x3FFFFFFF, 0))
    ck = sum(struct.unpack('<24H', d)) & 0xFFFF
    nick = b'\x01\x02\x03' + b'\xff' * 7
    b = struct.pack('<II', pid, pid) + nick + bytes([1, 2]) + b'\x01' + b'\xff' * 6 + b'\0' + struct.pack('<HH', ck, 0) + d
    return b + struct.pack('<IBBHHHHHHH', 0, level, 0xFF, 250, 250, 200, 180, 190, 210, 185)


def big_sprites(g):
    """画面に出ている 64x64 の部品の数"""
    o = g.read(0x07000000, 1024)
    n = 0
    for i in range(128):
        a0, a1 = struct.unpack_from('<HH', o, i * 8)
        if a0 & 0x300 != 0x200 and a0 >> 14 == 0 and a1 >> 14 == 3:
            n += 1
    return n


def main(rom, out):
    tmp = tempfile.mkdtemp()
    g = GBA(rom)
    g.run(900)
    g.press('A', 3, 200)
    for i in range(200):
        if g.r32(CB2) == CB2_OVERWORLD:
            break
        g.press('A' if i % 5 else 'Start', 4, 40)
    else:
        sys.exit('ゲームを始められなかった')
    g.run(200)
    warp(g, 3, 0, 10, 8)                       # マサラタウン
    st = tmp + '/s.ss'
    g.save_state(st)
    sheet = Image.new('RGB', (960, 160 * len(MONS)))
    ng = 0
    for row, (sp, name, big) in enumerate(MONS):
        g.load_state(st)
        m = mon(sp)
        for k in range(0, 100, 4):
            g.w32(PARTY + k, int.from_bytes(m[k:k + 4], 'little'))
        g.w8(PARTY_COUNT, 1)
        warp(g, 3, 0, 8, 10)
        n = []
        for col, (d, t) in enumerate((('Right', 72), ('Up', 40), ('Left', 72), ('Down', 40))):
            g.hold(d); g.run(t); g.hold('none'); g.run(24)
            n.append(big_sprites(g))
            g.shot(tmp + '/a.png')
            sheet.paste(Image.open(tmp + '/a.png').convert('RGB'), (240 * col, 160 * row))
        ok = all(x == 1 for x in n) if big else not any(n)
        ng += not ok
        print('OK' if ok else 'NG', name, '64x64 の部品の数', n)
    sheet.save(out)
    print('ぜんぶ OK' if not ng else 'NG が %d ひき' % ng, '／画面：', out)


main(*sys.argv[1:3])
