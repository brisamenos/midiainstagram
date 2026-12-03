// node gravar.js pagina.html saida.mp4 duracao  -> 1080x1920, 30fps, H.264 (sem áudio)
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs'); const path = require('path')
const [PAG, OUT, DUR] = process.argv.slice(2); const TMP = OUT.replace(/\.mp4$/, '.parcial.mp4'), FPS = 30, D = +DUR
;(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } })
  await p.goto('file://' + path.resolve(PAG)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600)
  const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',String(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',String(FPS),'-movflags','+faststart',TMP], { stdio: ['pipe','inherit','inherit'] })
  const N = Math.round(FPS * D)
  for (let i = 0; i < N; i++) { await p.evaluate(t => render(t), i / FPS); const buf = await p.screenshot({ type: 'jpeg', quality: 92 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)) }
  ff.stdin.end(); const code = await new Promise(r => ff.on('close', r)); await b.close()
  if (code === 0) { fs.renameSync(TMP, OUT); console.log('ok', OUT) } else { console.log('ffmpeg saiu com', code); process.exit(1) } })()
