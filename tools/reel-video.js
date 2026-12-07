// リール動画用の HTML（guidelines/reel.md 6-1）を、1コマずつ撮って MP4 にする。
// 使い方: node tools/reel-video.js <HTMLファイル> <出力.mp4> [check]
//   check を付けると動画は作らず、場面ごとのはみ出しと、確認用の画像（<出力>-check.png の元になるコマ）だけを出す。
// 必要なもの: playwright、ffmpeg
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

(async () => {
  const [src, out, mode] = process.argv.slice(2);
  if (!src || !out) {
    console.error('使い方: node tools/reel-video.js <HTMLファイル> <出力.mp4> [check]');
    process.exit(1);
  }
  const FPS = 30;
  const dir = path.dirname(path.resolve(src));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.resolve(src) + '?render');
  await page.evaluate(() => document.fonts.ready);

  // 映像の連番があるかを調べる。なければ静止画で撮る
  const frameDirs = await page.$$eval('img[data-frames]', (els) => [...new Set(els.map((e) => e.dataset.frames))]);
  const missing = frameDirs.filter((d) => !fs.existsSync(path.join(dir, d, '001.jpg')));
  if (missing.length) {
    console.log('映像の連番がないので、静止画で撮る: ' + missing.join(', '));
    await page.evaluate(() => { window.NO_FRAMES = true; });
  }

  // 時刻 t の画面にして、映像のコマを差し替え終わるまで待つ
  const seek = (t) => page.evaluate(async (t) => {
    window.setT(t);
    for (const e of document.querySelectorAll('img[data-frames]')) {
      if (e.getAttribute('src') !== e.dataset.want) { e.src = e.dataset.want; await e.decode(); }
    }
  }, t);

  // 場面ごとに、中身（.in）の枠から右と下にどれだけはみ出したかを測る
  const over = await page.evaluate(() => [...document.querySelectorAll('.scene')].map((s, i) => {
    const box = s.querySelector('.in').getBoundingClientRect();
    let right = 0, bottom = 0;
    for (const k of s.querySelectorAll('.in *')) {
      const q = k.getBoundingClientRect();
      if (!q.width) continue;
      right = Math.max(right, q.right - box.right);
      bottom = Math.max(bottom, q.bottom - box.bottom);
    }
    return { scene: i + 1, from: +s.dataset.from, to: +s.dataset.to, right: Math.round(right), bottom: Math.round(bottom) };
  }));
  for (const o of over) {
    console.log((o.right > 0 || o.bottom > 0 ? 'OVER' : 'ok  '), '場面' + o.scene, o.from + '〜' + o.to + '秒', '右 ' + o.right + 'px', '下 ' + o.bottom + 'px');
  }

  const duration = await page.evaluate(() => window.DURATION);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'reel-'));

  if (mode === 'check') {
    // 各場面の終わり際（全部の要素が出た状態）を1コマずつ撮る
    const base = out.replace(/\.mp4$/, '');
    for (const o of over) {
      const t = Math.min(o.to, duration) - 0.1;
      await seek(t);
      const name = base + '-check-' + String(o.scene).padStart(2, '0') + '.png';
      await page.screenshot({ path: name });
      console.log(name);
    }
    await browser.close();
    return;
  }

  const total = Math.round(duration * FPS);
  for (let i = 0; i < total; i++) {
    await seek(i / FPS);
    await page.screenshot({ path: path.join(tmp, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 95 });
  }
  await browser.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.jpg'),
    '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '18', '-movflags', '+faststart', out]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(out + ' を書き出した（1080×1920、' + duration + '秒、' + FPS + 'fps、音なし）');
})();
