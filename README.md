# ファイアレッド Gunk 移植版（日本版ファイアレッド用）のソース

## 次の リリース：v1.12.4（準備ずみ・まだ 公開していない）
「リリース」と 言われたら、このリポジトリの 最新を 取り込んで、次の 1行を 動かす。IPS の zip と、版・CRC・更新履歴を 新しくした HTML が /home/claude/out/release/ に できる。

```
bash tools/release.sh 今のブログ用HTML
```

作業用の 環境が 残っていなければ、先に `bash tools/setup.sh ROMの置き場所`。更新履歴の 文は `docs/next_release.txt`、CRC は `docs/crc.txt`。リリースが 終わったら、この節を 消す。

Pokémon Gunk's FireRed（OnionGunk/pokemon-gunks-firered v1.4）の機能を、日本版ファイアレッドに移植した改造のソース一式です。FireRed & LeafGreen+（Deokishisu）の一部の機能も入っています。

日本版のデコンプは無いため、日本版後期版（Rev1）のROMに直接手を入れる方式です。

- 海外版用のソース（pret/pokefirered と Gunk のソース）を部分的にコンパイルします。
- できたプログラムを、日本版の空き領域や使われていない関数の場所に置きます。
- 日本版の関数から、置いたプログラムへ飛ぶようにつなぎます。

ROMのデータそのものは含んでいません。

## 中身

| フォルダ・ファイル | 内容 |
| --- | --- |
| `port-overlay/` | pret/pokefirered に上書き・追加するファイル。日本版用のフック（`src/hooks/`）、スクリプト（`data/hooks/`）、連れ歩き、使う Gunk の関数の一覧（`gx/features.cfg`）など |
| `gunk-jp.patch` | Gunk のソースへの変更。ボックスを69バイトで詰めて16箱を元の大きさに収める変更、自転車ギアのB切り替えなど |
| `tools/` | 対応表づくり（`match.py`・`propagate2.py`・`datawalk.py`・`syms.py`）、Gunk の関数の取り出し（`extract.py`・`gxbuild.py`）、リンク（`build_port.py`）、ROMへの書き込み（`patch_port.py`）、IPS作成（`mkips.py`）、一括ビルド（`mk.sh`）、比較テスト（`cmprun.py`・`boxtest.py`） |
| `symbols/` | 海外版と日本版の関数・データのアドレス対応表 |
| `emu/gbarun.c` | テスト用の mGBA ハーネス |
| `tests/` | 海外版 Gunk と見比べるテストの操作手順 |
| `bugnotes.txt` | 直したバグのメモ |

## 組み立て方

**かんたんな方法**：`bash tools/setup.sh <ROM のフォルダ>` を実行すると、下の 1〜5 を全部やる（コンパイラーなどの インストール、pret・Gunk・FRLG+・agbcc・mGBA を 決まった版で 取ってくる、絵の 変換）。ROM は 著作権が あるので リポジトリには 入れていない。

### 手で やる場合

1. pret/pokefirered をコミット `ce6406d8c2eaf46d543c8a2606de0c3cb1951982` で `/home/claude/port` に置き、agbcc を入れます。
2. `port-overlay/` の中身を上書きします。
3. Gunk（OnionGunk/pokemon-gunks-firered、コミット `da541c9fa7d6bd2ce75c8b110db464e6aae5bc6d`）を `/home/claude/gunk` に置き、`gunk-jp.patch` を当てます。
4. 対応表を `/home/claude/work/amap.pkl` に置きます。
5. 次の2つを置きます。
   - 日本版後期版のROM：`/home/claude/roms/Pocket Monsters - FireRed (Japan) (Rev 1).gba`
   - pret でビルドした海外版のROM
6. `tools/mk.sh` を実行すると（はじめに `tools/gfx.sh` で 絵を 変換する）、`/home/claude/work/port.gba` ができます。

ツールのパスは上の置き場所を前提にしています。

## 151匹揃う版（別版）
- ビルド: `tools/mk151.sh`（通常版と同じ物＋`port-overlay/v151`。通常版の中身は変わらない）
- リーフグリーンの野生（草むら・なみのり・いわくだき・つり）が半分の確率で出る／ぶんぷにも出る
- 交換専用のカモネギ・ベロリンガ・ルージュラ・バリヤードを野生に追加
- フシギダネ・ヒトカゲ・ゼニガメ（Lv10）を3人のNPCがくれる、イーブイ3匹、サワムラー・エビワラー両方、カセキ両方
- ミュウ Lv50（ポケモンやしき B1F の日記、捕まえるまで何度でも）、ゲームコーナーにカイロス（2500枚）、タマムシ4Fでつきのいし（2100円）
- 151匹の入手方法: `docs/151_table.md`（`tools/check151.py` で作成、もれなし）

## テスト（連れ歩き）
- `tests/follower/`：`sh build.sh` で gbah を 作り、`check_big_follower.py`（大きい 7ひき）・`check_east.py`（右むきの 絵が ある 17ひき）・`scen.py`（色・入れかえ・タマムシ・ドア・段差・なみのり）
