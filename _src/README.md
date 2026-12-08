# サイトの生成プログラム

- `python3 _src/build.py` で全ページを作り直す（必要: `pip install budoux pillow`）
- `feeds.py` が note / YouTube の新着を取り込む。載せたくないものは `exclude.txt` に書く
- `.github/workflows/monthly.yml` が毎月1日 9:00（日本時間）に自動で実行して公開する
