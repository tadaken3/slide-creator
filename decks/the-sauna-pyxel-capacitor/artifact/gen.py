import json, os
os.makedirs('project/slides', exist_ok=True)
F = 'Ken.T | THE SAUNA開発者'
slides = []  # (id, class, html)
def std(id, heading, body, loc=None, n=None):
    l = f'<p class="loc">{loc}</p>\n' if loc else ''
    slides.append((id, 'std', f'<div class="col">\n{l}<h2>{heading}</h2>\n<div class="body">\n{body}\n</div>\n</div>'))
def one(id, html, cls='one'):
    slides.append((id, cls, f'<div class="mid">\n{html}\n</div>'))
def arrow(label): return f'<div class="arr"><p>{label}</p><x-shape kind="arrow-right" style="background:#F4F5FA"></x-shape></div>'
def box(t, s='', acc=False):
    sm = f'<p class="bs">{s}</p>' if s else ''
    return f'<div class="box{" hot" if acc else ""}"><h3>{t}</h3>{sm}</div>'
def ph(text, style='', cls='ph'): return f'<div class="{cls}" style="{style}"><p>{text}</p></div>'
K = lambda t: f'<span class="key">{t}</span>'

one('cover', f'<h1>プッシュ<span class="pt">のたびに</span><br>{K("AI がテストプレイ")}<span class="pt">する</span></h1>\n<p class="sub">Pyxel + Capacitor で作る THE SAUNA</p>\n<p class="by">Ken.T ｜ 個人開発者　[登壇日・イベント名]</p>', 'one cover')
std('intro', '自己紹介', f'<div class="two">\n{ph("[アイコン]", "width:400px;height:400px;flex:none")}\n<ul>\n<li>{K("Ken.T")}（@kent_code3）</li>\n<li>会社員をしながら、子育てと並行して個人開発</li>\n<li>いま作っているのが {K("THE SAUNA")}</li>\n<li class="tbd">[好きなサウナ、家族や趣味の一言]</li>\n</ul>\n</div>')
std('game', 'THE SAUNA は、サウナ施設を経営するゲームです', f'<div class="two">\n{ph("[THE SAUNA の<br>実機画面]", "", "ph phone")}\n<ul>\n<li>サウナ室や水風呂の温度を{K("自分で決める")}</li>\n<li>年に1回の賞「{K("ムシュラン")}」がある</li>\n<li>目的は {K("5年以内")}のムシュラン入り</li>\n</ul>\n</div>')
std('agenda', '今日話すこと', f'<ol>\n<li>Pyxel + Capacitor で作って{K("気づいたこと")}</li>\n<li>AI にゲームを{K("プレイさせて")}、難易度を調整する方法</li>\n<li>技術スタックを選ぶときの{K("基準")}</li>\n</ol>')
one('question', f'<h1>AI が書いたゲーム、<br>{K("誰が遊んで")}確かめていますか？</h1>')
std('aruaru', '書くのは AI、遊んで確かめるのは自分', f'<div class="flow">\n{box("AI","コードを書く")}\n{arrow("渡す")}\n{box("自分","ビルドする",True)}\n{arrow("起動する")}\n{box("自分","遊んで確かめる",True)}\n{arrow("伝える")}\n{box("AI","直す")}\n</div>\n<p class="con">確かめる作業が、{K("自分に残っている")}</p>')
std('swift', '前のアプリは Swift で作った', f'<ul>\n<li>ビルドには {K("Mac")} と Xcode（Apple の開発ツール）が要る</li>\n<li>AI エージェントの作業環境では、アプリを{K("起動できない")}</li>\n<li>画面の確認は、毎回自分の手元でやっていた</li>\n</ul>')
one('cannot-see', f'<h1>AI は、自分が書いたものを<br>{K("見られない")}</h1>')
std('stack', 'THE SAUNA は Pyxel + Capacitor で作った', f'<div class="flow">\n{box("Pyxel","Python の<br>レトロゲームエンジン")}\n{arrow("書き出す")}\n{box("Web 版","ブラウザで動く",True)}\n{arrow("包む")}\n{box("Capacitor","Web アプリを<br>スマホアプリにする")}\n{arrow("ビルドする")}\n{box("iOS アプリ")}\n</div>\n<p class="con">使ってみて気づいた。{K("ブラウザで動く")}なら、AI も動かせる</p>')
std('frame', 'AI との相性は「動かせる・見える・触れる」で決まる', f'<div class="flow gap">\n{box("① 動かせる","AI の作業環境で<br>ビルド・実行できる",True)}\n{box("② 見える","AI が画面を<br>キャプチャできる",True)}\n{box("③ 触れる","AI が入力を送って<br>操作できる",True)}\n</div>\n<p class="con">3つそろうと、AI が{K("自分で確かめられる")}</p>')
std('compare', 'Pyxel + Capacitor は、3つともブラウザで満たせる', f'<table>\n<tr><th></th><th>Swift（前のアプリ）</th><th>Pyxel + Capacitor（THE SAUNA）</th></tr>\n<tr><td class="rh">① 動かせる</td><td class="old">Mac がないとビルドできない</td><td>{K("ブラウザ")}で実行できる</td></tr>\n<tr><td class="rh">② 見える</td><td class="old">シミュレータ（端末の再現環境）が要る</td><td>ブラウザの{K("スクリーンショット")}で済む</td></tr>\n<tr><td class="rh">③ 触れる</td><td class="old">操作させるのが難しい</td><td>{K("Playwright")}（ブラウザ自動操作）で操作できる</td></tr>\n</table>', loc='動かせる・見える・触れる')
std('see', 'AI が画面をキャプチャして、表示を自分で確かめる', f'<div class="two">\n{ph("[AI が撮ったスクリーンショット]", "flex:1;height:480px")}\n{ph("[それを見た AI とのやり取り]<br>気づいた点と直した内容", "flex:1;height:480px")}\n</div>', loc='② 見える')
std('play', 'プッシュのたびに、AI が約10回テストプレイする', f'<div class="flow">\n{box("設定を<br>乱数で決める","サウナ室の温度<br>水風呂の温度 など")}\n{arrow("① 始める")}\n{box("Playwright で<br>プレイする","AI エージェントが<br>自分で動かす",True)}\n{arrow("② 記録する")}\n{box("結果","5年以内にムシュランに<br>入れたか")}\n</div>\n<p class="lp">③ これを{K("約10回")}くり返す</p>\n<p class="con">うまい遊び方は探さない。{K("ばらばらな遊び方")}で難易度を測る</p>', loc='③ 触れる')
std('measure', '3つのステージごとに、ムシュランに届いた割合を測る', '<table>\n<tr><th>ステージ</th><th>5年以内にムシュランに入れた割合</th><th>狙い</th></tr>\n' + ''.join(f'<tr><td class="rh">ステージ{i}</td><td class="old">[__回 / 約10回]</td><td class="old">[狙いの到達率]</td></tr>\n' for i in (1,2,3)) + '</table>\n<p class="note">※ 設定（サウナ室の温度、水風呂の温度など）を乱数で決めたテストプレイでの値</p>', loc='③ 触れる')
std('tune', '到達率を見て、難易度設定を調整する', ph('[調整前と調整後の到達率（ステージごと）]<br>何を見て、どの値を、どう変えたかを1例', 'height:440px'), loc='③ 触れる')
std('build', 'iOS のビルドは、GitHub Actions の Mac に任せる', f'<div class="flow">\n{box("プッシュ")}\n{arrow("起動する")}\n{box("GitHub Actions","Mac ランナー<br>（クラウド上の Mac）",True)}\n{arrow("配信する")}\n{box("TestFlight","Apple のテスト配信")}\n</div>\n<p class="con">約{K("5分")}で届く。手元に Mac は要らない</p>\n<p class="note c">※ 所要時間は体感値。掲載前に実行履歴で確かめる</p>')
std('summary', 'まとめ', f'<ol>\n<li>{K("ブラウザで動く")}技術スタックは、AI も動かせる</li>\n<li>AI に{K("プレイさせて測る")}と、難易度を数字で調整できる</li>\n<li>技術スタックは「{K("動かせる・見える・触れる")}」で選ぼう</li>\n</ol>')
one('next', f'<h1>自分の技術スタックを<br>「{K("動かせる・見える・触れる")}」<br>で点検しよう</h1>\n<p class="by">[THE SAUNA の QR コード]</p>')
one('closing', f'<h1>あなたのプロダクト、<br>AI は{K("触れますか？")}</h1>')
std('appendix', '次に試すこと', f'<ul>\n<li>{K("Phaser")}（ブラウザ向けゲームエンジン）で作り、Pyxel と比べる</li>\n<li>{K("Pyxel Cube")}（Pyxel 3.0 の 3D 機能）で 3D ゲームを作る</li>\n<li>どちらも「動かせる・見える・触れる」で評価する</li>\n</ul>', loc='Appendix')

cid, ccls, chtml = slides[0]
chtml = chtml.replace('<div class="mid">', '<div class="cv">\n<div class="ct">', 1)
chtml = chtml[:chtml.rindex('</div>')] + '</div>\n' + ph('[THE SAUNA の<br>実機画面]', '', 'ph phone') + '\n</div>'
slides[0] = (cid, ccls, chtml)
for n,(id,cls,html) in enumerate(slides,1):
    foot = f'\n<div class="foot"><p>{F}</p><div class="ln"></div><p>{n}</p></div>' if 'std' in cls else ''
    open(f'project/slides/{id}.html','w').write(f'<section id="{id}" class="{cls}">\n{html}{foot}\n</section>\n')

T = 'プッシュのたびに AI がテストプレイする　Pyxel + Capacitor で作る THE SAUNA'
json.dump({"v":5,"createdOnFiles":{"v":1,"at":"2026-12-07T10:38:36Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},
 "title":T,"cover":"cover","order":[s[0] for s in slides],
 "sections":{"s1":{"description":"表紙、自己紹介、THE SAUNA の紹介、今日話すこと。","start":"cover"},
  "s2":{"description":"AI が書いたゲームを誰が確かめるのかという問いと、Swift のアプリでのつまずき。","start":"question"},
  "s3":{"description":"Pyxel + Capacitor を採用して気づいた「動かせる・見える・触れる」という基準。","start":"stack"},
  "s4":{"description":"AI が画面を見て、約10回テストプレイして、到達率で難易度を調整する実例。","start":"see"},
  "s5":{"description":"iOS のビルド、まとめ、次の接点、締めの一言、Appendix。","start":"build"}},
 "faces":{"noto-sans-jp":{"family":"Noto Sans JP","href":"https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap"}},
 "designSystems":[]}, open('project/deck.json','w'), ensure_ascii=False, indent=1)

open('project/deck.css','w').write(open('new.css').read())
print(len(slides))
