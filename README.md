# slide-creator

スライド作成のガイドライン。

現場の問いから入り、自分が試したことを、聞き手が使える判断基準に変えて返す。

## ガイドライン

| ファイル | 内容 |
| --- | --- |
| [guidelines/story.md](guidelines/story.md) | ストーリー構成：全体の骨格、本論の組み立て、タイトル、見出しと言葉、締め方、聞き手の印象の確認 |
| [guidelines/design.md](guidelines/design.md) | デザイン：色の役割、文字、ページの種類、図解、実物の見せ方 |
| [guidelines/reel.md](guidelines/reel.md) | リール用の素材：縦 9:16 の大きさ、文字を置ける範囲、動画として見られる前提での絞り方、最初の2秒のフック、冒頭フックの12の型、告知、締め、動画にする手順、書き出し |
| [CLAUDE.md](CLAUDE.md) | Claude がスライドを作るときの手順と決まり、このリポジトリを直すときの決まり |
| [profiles/ken-t.md](profiles/ken-t.md) | Ken.T（個人開発・副業の名義）：自己紹介の文面、アイコン、配色、語り口、告知、リンクとQRコード |
| [examples/slides.html](examples/slides.html) | 完成例：標準ページと図解ページ（画像は `examples/standard.png`、`examples/diagram.png`） |
| [examples/ken-t-slides.html](examples/ken-t-slides.html) | 完成例：Ken.T 名義の型になる5枚。表紙、自己紹介、循環の図、呼びかけ、Appendix（画像は `examples/ken-t-cover.png`、`ken-t-profile.png`、`ken-t-loop.png`、`ken-t-next.png`、`ken-t-appendix.png`） |
| [examples/ken-t-reel.html](examples/ken-t-reel.html) | 完成例：Ken.T 名義のリール用（縦 9:16）7枚（一覧の画像は `examples/ken-t-reel.png`、ゲーム画面は `examples/ken-t-reel-sauna.png`） |
| [examples/ken-t-reel-video.html](examples/ken-t-reel-video.html) | 完成例：Ken.T 名義のリール動画（縦 9:16、約28秒、音なし、6場面。場面ごとの画像は `examples/ken-t-reel-video.png`） |
| [tools/reel-video.js](tools/reel-video.js) | リール動画用の HTML を1コマずつ撮って、1080×1920 の MP4 に書き出すスクリプト |
| [tools/reel-shots.js](tools/reel-shots.js) | リール用の HTML から、カードを1枚ずつ 1080×1920 の画像に書き出すスクリプト |
| [examples/ken-t-dark.png](examples/ken-t-dark.png) | 完成例：Ken.T 名義の暗い地の資料（9枚の抜粋） |

スライドを作るときは、先にストーリー構成を固め、その後でデザインを当てる。

## もとにした資料

- `sources/`：最初に書いたガイドと、各AIがまとめたスライドの特徴（原文のまま保存）
- [sources/05-kojin-ban-henkan-no-kiroku.md](sources/05-kojin-ban-henkan-no-kiroku.md)：会社用の資料を個人用に作り替えたときの改善点の記録
- [sources/06-reel-ban-no-kiroku.md](sources/06-reel-ban-no-kiroku.md)：スライドをリール用に作り替えたときの記録
- [sources/07-boutou-hook-12sen.md](sources/07-boutou-hook-12sen.md)：受け取った「冒頭フック12選」の控え（reel.md 3-4 の根拠）
- [sources/08-play-guide-no-shiteki.md](sources/08-play-guide-no-shiteki.md)：プレイガイドを作ったときに受けた指摘（story.md 3-3 の根拠）
- [sources/09-note-no-mae-ni-slide-no-shiteki.md](sources/09-note-no-mae-ni-slide-no-shiteki.md)：「noteを書く前に、スライドを作る」の資料で受けた指摘（design.md 5、profiles/ken-t.md の根拠）
- [sources/README.md](sources/README.md)：各決まりがどの資料で確認できたかの一覧
- 過去の登壇資料：[speakerdeck.com/tadaken3](https://speakerdeck.com/tadaken3)（12本）、[speakerdeck.com/kent_code3](https://speakerdeck.com/kent_code3)（3本）

デザインガイドは、所属先や場ごとに異なる配色・ロゴ・背景を除き、資料をまたいで共通していた決まりだけを残している。
