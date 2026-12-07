import json, os, shutil
if os.path.exists('project/slides'): shutil.rmtree('project/slides')
os.makedirs('project/slides')
B = {'avatar':'2252c380e7a1c68d53440679f127074b','threads-qr':'f2d4ae0a2a7f9030896d1fcc243fc613','icon-yourtime':'e321fca4f29ee04bea10147c8a15592f',
     'icon-shun':'c19fdbf5c37fda2bf8851881eb79045d','icon-zen':'2cecbb35ece302f157f7d3a461260f0e','game':'096b445085ed72c882fedbf7c41906af',
     'title':'68ffaf6824eed2e711dc1dcdd3d9065d','testflight-qr':'3ff52ea6fc8ffa328b0b280a6bb13f21'}
json.dump(B, open('assets.json','w'))
img = lambda k, alt, cls: f'<img class="{cls}" src="/_blob/{B[k]}" alt="{alt}">'
K = lambda t: f'<span class="key">{t}</span>'
S = []
def std(id, h, body, loc=None):
    l = f'<p class="loc">{loc}</p>\n' if loc else ''
    S.append((id, 'std', f'{l}<h2>{h}</h2>\n<div class="body">\n{body}\n</div>'))
def free(id, cls, html, foot=True): S.append((id, cls + (' std' if foot else ''), html))
def node(t, s='', on=False):
    sm = f'<p class="ns">{s}</p>' if s else ''
    return f'<div class="node{" on" if on else ""}"><h3>{t}</h3>{sm}</div>'
arrow = '<div class="arw"><x-shape kind="arrow-right" style="background:#5E6776"></x-shape></div>'
def chips(items, on):
    return '<div class="chips">' + ''.join(f'<p class="chip{" on" if i in on else ""}">{t}</p>' for i,t in enumerate(items)) + '</div>'
def ph(t, cls='ph'): return f'<div class="{cls}"><p>{t}</p></div>'
STEPS = ['① 動かせる', '② 見える', '③ 触れる']

free('cover', 'cover', f'<p class="eyebrow">Pyxel + Capacitor で作るゲームを、</p>\n<h1><span class="key">AI がテストプレイ</span><span class="rest">する</span></h1>\n<div class="who">{img("avatar","Ken.T のアイコン","av")}<p>Ken.T<span class="sep">｜</span>個人開発でiOSアプリ3本を運営</p></div>', foot=False)
free('intro', 'intro', f'''<h2>自己紹介</h2>
<div class="body row">
<div class="me">
<div class="name">{img("avatar","Ken.T のアイコン","av")}<p class="nm">Ken.T</p></div>
<p class="motto">「1%良い選択を、毎日に。」</p>
<p class="txt">個人開発でiOSアプリ3本を運営し、売上や購入後アンケートの実データを公開しています。</p>
<div class="follow">{img("threads-qr","Threads @ken.t.code の QR コード","qr")}<div><p class="txt">フォローすると、個人開発の「うまくいったこと・いかなかったこと」が両方届きます。</p><p class="mut">Threads @ken.t.code</p></div></div>
</div>
<div class="apps">
<p class="mut">運営しているiOSアプリ</p>
<div class="app">{img("icon-yourtime","Your Time のアイコン","ic")}<h3>Your Time</h3></div>
<div class="app">{img("icon-shun","旬で選ぶ買い物メモ のアイコン","ic")}<h3>旬で選ぶ買い物メモ</h3></div>
<div class="app">{img("icon-zen","Zen Timer のアイコン","ic")}<h3>Zen Timer</h3></div>
</div>
</div>''')
free('game', 'game', f'''<h2>THE SAUNA は、サウナ施設を経営するゲーム</h2>
<div class="body row">
{img("game","THE SAUNA のプレイ画面","shot")}
<div class="side">
{img("title","THE SAUNA のタイトル画面","title")}
<p class="lead">サウナ経営シミュレーション</p>
<p class="txt">サウナ室や水風呂の温度を決めて施設を育て、5年以内に年1回の賞「ムシュラン」入りを目指す。</p>
<p class="mut">※ 開発中の画面です</p>
</div>
</div>''')
std('agenda', '今日話すこと', f'<ol>\n<li>Pyxel + Capacitor で作って{K("気づいたこと")}</li>\n<li>AI にゲームを{K("プレイさせて")}、難易度を調整する方法</li>\n<li>技術スタックを選ぶときの{K("基準")}</li>\n</ol>')
free('question', 'center', f'<h1 class="q">AI が書いたゲーム、<br>誰が遊んで確かめていますか？</h1>', foot=False)
std('aruaru', '書くのは AI、遊んで確かめるのは自分', f'<div class="flow">\n{node("書く","AI")}\n{arrow}\n{node("ビルドする","自分",True)}\n{arrow}\n{node("遊んで確かめる","自分",True)}\n{arrow}\n{node("直す","AI")}\n</div>\n<p class="con">確かめる作業が、{K("自分に残っている")}</p>')
std('swift', '前のアプリは Swift で作った', f'<ul>\n<li>ビルドには {K("Mac")} と Xcode（Apple の開発ツール）が要る</li>\n<li>AI エージェントの作業環境では、アプリを{K("起動できない")}</li>\n<li>画面の確認は、毎回自分の手元でやっていた</li>\n</ul>')
free('cannot-see', 'statement', '<h1>AI は、自分が書いたものを<br>見られない</h1>\n<p class="sub">確かめる作業は、人の手に残ったままだった</p>', foot=False)
std('stack', 'THE SAUNA は Pyxel + Capacitor で作った', f'<div class="flow">\n{node("Pyxel","Python の<br>レトロゲームエンジン")}\n{arrow}\n{node("Web 版","ブラウザで動く",True)}\n{arrow}\n{node("Capacitor","Web アプリを<br>スマホアプリにする")}\n{arrow}\n{node("iOS アプリ","TestFlight へ")}\n</div>\n<p class="con">使ってみて気づいた。{K("ブラウザで動く")}なら、AI も動かせる</p>', loc='今回の選択')
std('frame', 'AI との相性は「動かせる・見える・触れる」で決まる', f'<div class="flow gap">\n{node("① 動かせる","AI の作業環境で<br>ビルド・実行できる",True)}\n{node("② 見える","AI が画面を<br>キャプチャできる",True)}\n{node("③ 触れる","AI が入力を送って<br>操作できる",True)}\n</div>\n<p class="con">3つそろうと、AI が{K("自分で確かめられる")}</p>', loc='判断基準')
std('compare', 'Pyxel + Capacitor は、3つともブラウザで満たせる', f'<table>\n<tr><th></th><th>Swift（前のアプリ）</th><th>Pyxel + Capacitor（THE SAUNA）</th></tr>\n<tr><td class="rh">① 動かせる</td><td>Mac がないとビルドできない</td><td class="g">ブラウザで実行できる</td></tr>\n<tr><td class="rh">② 見える</td><td>シミュレータ（端末の再現環境）が要る</td><td class="g">ブラウザのスクリーンショットで済む</td></tr>\n<tr><td class="rh">③ 触れる</td><td>操作させるのが難しい</td><td class="g">Playwright（ブラウザ自動操作）で操作できる</td></tr>\n</table>', loc='判断基準')
std('see', 'AI が画面をキャプチャして、表示を自分で確かめる', chips(STEPS,[1]) + f'\n<div class="row2">\n{ph("[AI が撮ったスクリーンショット]")}\n{ph("[それを見た AI とのやり取り]<br>気づいた点と直した内容")}\n</div>', loc='実例 ｜ 見える')
std('play', 'プッシュのたびに、AI が約10回テストプレイする', chips(STEPS,[2]) + f'\n<ul>\n<li>サウナ室や水風呂の温度などの設定を、{K("乱数")}で決める</li>\n<li>AI エージェントが自分で {K("Playwright")} を動かしてプレイする</li>\n<li>5年以内にムシュランに入れたかを、{K("約10回")}ぶん記録する</li>\n</ul>\n<p class="note">※ テストは AI エージェントが作業中に自分で走らせる</p>', loc='実例 ｜ 触れる')
std('measure', '3つのステージごとに、ムシュランに届いた割合を測る', '<table>\n<tr><th>ステージ</th><th>5年以内にムシュランに入れた割合</th><th>狙い</th></tr>\n' + ''.join(f'<tr><td class="rh">ステージ{i}</td><td class="tbd">[__回 / 約10回]</td><td class="tbd">[狙いの到達率]</td></tr>\n' for i in (1,2,3)) + '</table>\n<p class="note">※ 設定（サウナ室の温度、水風呂の温度など）を乱数で決めたテストプレイでの値</p>', loc='実例 ｜ 触れる')
std('tune', '到達率を見て、難易度設定を調整する', ph('[調整前と調整後の到達率（ステージごと）]<br>何を見て、どの値を、どう変えたかを1例', 'ph wide'), loc='実例 ｜ 触れる')
std('build', 'iOS のビルドは、GitHub Actions の Mac ランナーに任せる', f'<div class="flow">\n{node("プッシュ")}\n{arrow}\n{node("GitHub Actions","Mac ランナー<br>（クラウド上の Mac）",True)}\n{arrow}\n{node("TestFlight","Apple のテスト配信")}\n</div>\n<p class="con">約{K("5分")}で TestFlight に届く。手元に Mac は要らない</p>\n<p class="note c">※ 詳しくは前回の「MacなしでiOSアプリを開発する」で話しました。所要時間は体感値</p>', loc='残る Mac の出番')
std('summary', 'まとめ', f'<ul>\n<li>{K("ブラウザで動く")}技術スタックは、AI も動かせる</li>\n<li>AI に{K("プレイさせて測る")}と、難易度を数字で調整できる</li>\n<li>技術スタックは「{K("動かせる・見える・触れる")}」で選ぼう</li>\n</ul>')
free('next', 'center', f'<p class="eyebrow g">次の一歩</p>\n<h1 class="q">自分の技術スタックを<br>「動かせる・見える・触れる」で点検しよう</h1>\n<p class="sub m">AI が触れないところから、ブラウザで動く形に寄せていく</p>', foot=False)
free('closing', 'statement', '<p class="pre">あなたのプロダクト、</p>\n<h1>AI は触れますか？</h1>', foot=False)
free('beta', 'beta', f'<div class="row">\n<h1 class="b">「THE SAUNA」の<br>ベータ版を<br>{K("遊んで")}ください</h1>\n<div class="tf">{img("testflight-qr","TestFlight のベータ版参加用 QR コード","qr2")}<h3>TestFlightでベータ版に参加</h3><p class="mut">読み取ると、開発中のサウナ経営シム「THE SAUNA」をひと足先に試せます。</p></div>\n</div>')
std('appendix', 'Appendix：次に試すこと', f'<ul>\n<li>{K("Phaser")}（ブラウザ向けゲームエンジン）で作り、Pyxel と比べる</li>\n<li>{K("Pyxel Cube")}（Pyxel 3.0 の 3D 機能）で 3D ゲームを作る</li>\n<li>どちらも「動かせる・見える・触れる」で評価する</li>\n</ul>\n<div class="follow">{img("threads-qr","Threads @ken.t.code の QR コード","qr s")}<div><h3>Threads @ken.t.code</h3><p class="mut">試した結果は Threads で公開します。</p></div></div>')

F = 'Ken.T<span class="sep">｜</span>個人開発でiOSアプリ3本を運営'
for n,(id,cls,html) in enumerate(S,1):
    foot = f'\n<div class="foot"><p>{F}</p><p>{n}</p></div>' if 'std' in cls.split() else ''
    open(f'project/slides/{id}.html','w').write(f'<section id="{id}" class="{cls}">\n{html}{foot}\n</section>\n')

T = 'プッシュのたびに AI がテストプレイする　Pyxel + Capacitor で作る THE SAUNA'
json.dump({"v":5,"createdOnFiles":{"v":1,"at":"2026-12-07T10:38:36Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},
 "title":T,"cover":"cover","order":[s[0] for s in S],
 "sections":{"s1":{"description":"表紙、自己紹介、THE SAUNA の紹介、今日話すこと。","start":"cover"},
  "s2":{"description":"AI が書いたゲームを誰が確かめるのかという問いと、Swift のアプリでのつまずき。","start":"question"},
  "s3":{"description":"Pyxel + Capacitor を採用して気づいた「動かせる・見える・触れる」という基準。","start":"stack"},
  "s4":{"description":"AI が画面を見て、約10回テストプレイして、到達率で難易度を調整する実例。","start":"see"},
  "s5":{"description":"iOS のビルド、まとめ、次の一歩、締めの一言、ベータ版の案内、Appendix。","start":"build"}},
 "faces":{"noto-sans-jp":{"family":"Noto Sans JP","href":"https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap"}},
 "designSystems":[]}, open('project/deck.json','w'), ensure_ascii=False, indent=1)
shutil.copy('deck.css','project/deck.css')
print(len(S))
