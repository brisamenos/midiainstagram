// node quadros.js pagina.html prefixo t1,t2,...  -> prefixo-t.jpg
const { chromium } = require('playwright'); const path = require('path')
const [PAG, PRE, TS] = process.argv.slice(2)
;(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } })
  await p.goto('file://' + path.resolve(PAG)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600)
  for (const t of TS.split(',').map(Number)) { await p.evaluate(t => render(t), t); await p.screenshot({ path: `${PRE}-${t}.jpg`, type: 'jpeg', quality: 85 }) }
  await b.close() })()
