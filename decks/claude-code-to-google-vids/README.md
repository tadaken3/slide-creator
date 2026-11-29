# 過去の登壇資料15本から、自分の型でスライドを作らせる

スライドの作り方そのもの（過去資料から型を取り出す → Claude Code でスライドを作る → Google Vids で動画にする）をまとめた資料。23枚。

| ファイル | 内容 |
| --- | --- |
| [slides.html](slides.html) | スライド本体。各ページの `aside.notes` がナレーション原稿 |
| `png/` | 1枚ずつの画像（1920×1080） |
| `slides.pptx` | Google スライドで開くためのファイル。画像1枚＋スピーカーノート（ナレーション原稿） |
| `notes.json` | ナレーション原稿の一覧 |

## 作り直す

```bash
node export.js
```

```bash
python3 make_pptx.py
```

## Google Vids で動画にする

実際の動画は、同じ内容を Claude のアーティファクト（スライド）で作り、そこから Google スライドに書き出して作成した。`slides.pptx` を使う場合の手順は次のとおり。

1. `slides.pptx` を Google ドライブに置き、Google スライドで開く
2. 「ファイル ＞ 動画に変換」を選ぶ
3. 原稿にスピーカーノートを使うよう選び、内容を確認して取り込む
4. Google Vids で確認し、MP4 として書き出す

Google Vids 側の手順と条件は、Google ヘルプと Google Workspace Updates の記載をもとにしている（資料の Appendix を参照）。
