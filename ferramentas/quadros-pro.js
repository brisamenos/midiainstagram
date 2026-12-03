const { chromium } = require('playwright'); const path=require('path')
const [PAG, PFX, TS] = process.argv.slice(2)
;(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}})
await p.goto('file://'+path.resolve(PAG));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500)
for(const t of TS.split(',')){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`${PFX}-${t}.jpg`,type:'jpeg',quality:80})}
await b.close()})()
