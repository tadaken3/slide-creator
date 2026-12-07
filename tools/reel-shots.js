// リール用の HTML（guidelines/reel.md）から、カードを1枚ずつ 1080×1920 の PNG に書き出す。
// 使い方: node tools/reel-shots.js <HTMLファイル> <出力フォルダ> [safe]
//   safe を付けると、リールの画面で隠れる範囲の斜線を入れた確認用の画像になる。
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [src, out, mode] = process.argv.slice(2);
  if (!src || !out) {
    console.error('使い方: node tools/reel-shots.js <HTMLファイル> <出力フォルダ> [safe]');
    process.exit(1);
  }
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  // カードは画面の高さに合わせて伸びる。操作の帯の分を足して、カードの幅が 1080px になる高さにしている
  const page = await browser.newPage({ viewport: { width: 1400, height: 2006 } });
  await page.goto('file://' + path.resolve(src));
  await page.addStyleTag({ content: '.scroller{scroll-behavior:auto!important}' });
  await page.evaluate(() => document.fonts.ready);
  if (mode === 'safe') await page.evaluate(() => document.body.classList.add('show-safe'));

  const ids = await page.$$eval('.card', (els) => els.map((e) => e.id));
  let over = 0;
  for (let i = 0; i < ids.length; i++) {
    const card = page.locator('#' + ids[i]);
    await card.scrollIntoViewIfNeeded();
    await page.waitForTimeout(200);
    // 中身（.in）の枠から、右と下にどれだけはみ出したかを測る
    const m = await card.evaluate((e) => {
      const box = e.querySelector('.in').getBoundingClientRect();
      let right = 0, bottom = 0;
      for (const k of e.querySelectorAll('.in *')) {
        const q = k.getBoundingClientRect();
        right = Math.max(right, q.right - box.right);
        bottom = Math.max(bottom, q.bottom - box.bottom);
      }
      const r = e.getBoundingClientRect();
      return { w: Math.round(r.width), h: Math.round(r.height), right: Math.round(right), bottom: Math.round(bottom) };
    });
    const name = String(i + 1).padStart(2, '0') + '-' + ids[i] + '.png';
    await card.screenshot({ path: path.join(out, name) });
    if (m.right > 0 || m.bottom > 0) {
      over++;
      console.log('OVER', name, '右 ' + m.right + 'px', '下 ' + m.bottom + 'px');
    } else {
      console.log('ok  ', name, m.w + '×' + m.h);
    }
  }
  console.log(ids.length + '枚を書き出した。はみ出し ' + over + '枚');
  await browser.close();
})();
