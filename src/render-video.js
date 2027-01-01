// Chụp từng khung hình của v.html.
//   node render-video.js            -> fr/ (toàn bộ, 30 khung/giây)
//   node render-video.js 2.5 9 ...  -> st/ (xem thử vài giây)
const { chromium } = require('playwright'), fs = require('fs');
const PAGES = 6;
(async () => {
  const picks = process.argv.slice(2).map(Number), dir = picks.length ? 'st' : 'fr';
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir);
  const browser = await chromium.launch();
  await Promise.all([...Array(PAGES).keys()].map(async k => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    await page.goto('file://' + __dirname + '/v.html');
    const end = await page.evaluate(() => document.fonts.ready.then(() => END));
    const cdp = await page.context().newCDPSession(page);
    const times = picks.length ? picks : [...Array(Math.round(end * 30)).keys()].map(i => i / 30);
    for (let i = k; i < times.length; i += PAGES) {
      await page.evaluate(t => { seek(t); return new Promise(r => requestAnimationFrame(() => r())); }, times[i]);
      const shot = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 95, optimizeForSpeed: true });
      fs.writeFileSync(`${dir}/${String(i).padStart(4, '0')}.jpg`, Buffer.from(shot.data, 'base64'));
    }
  }));
  await browser.close();
})();
