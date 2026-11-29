// slides.html を1枚ずつ PNG（1920x1080）に書き出し、ナレーション原稿を notes.json に保存する。
// 使い方: node export.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const dir = __dirname;
  const out = path.join(dir, 'png');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1312, height: 800 }, deviceScaleFactor: 1.5 });
  await page.goto('file://' + path.join(dir, 'slides.html'));
  await page.addStyleTag({ content: '.slide{border:0!important}' });
  await page.evaluate(() => document.fonts.ready);
  const slides = await page.$$('.slide');
  const notes = [];
  for (let i = 0; i < slides.length; i++) {
    const n = String(i + 1).padStart(2, '0');
    await slides[i].screenshot({ path: path.join(out, `slide-${n}.png`) });
    notes.push(await slides[i].$eval('.notes', e => e.textContent.trim()).catch(() => ''));
  }
  fs.writeFileSync(path.join(dir, 'notes.json'), JSON.stringify(notes, null, 2) + '\n');
  await browser.close();
  console.log(`${slides.length} slides`);
})();
