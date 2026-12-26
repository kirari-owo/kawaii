// usage: node render.js in.svg out.png W H [in2.svg out2.png W H ...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const a = process.argv.slice(2), b = await chromium.launch();
  for (let i = 0; i < a.length; i += 4) {
    const [svg, png, W, H] = [a[i], a[i + 1], +a[i + 2], +a[i + 3]];
    const pg = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
    await pg.setContent(`<html><body style="margin:0">${fs.readFileSync(svg, 'utf8')}</body></html>`);
    await pg.screenshot({ path: png });
    await pg.close();
    console.log('wrote', png);
  }
  await b.close();
})();
