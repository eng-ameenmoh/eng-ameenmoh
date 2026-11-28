// Usage: node render.js preview <outdir> t1 t2 ...   |  node render.js video <out.mp4> [audio.wav]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const [mode, out, ...rest] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.resolve(__dirname, process.env.PAGE||'intro.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  if (mode === 'preview') {
    for (const t of rest) {
      await page.evaluate(t => render(t), parseFloat(t));
      await page.screenshot({ path: `${out}/t${t}.jpg`, type: 'jpeg', quality: 80 });
    }
  } else {
    const fps = 30, dur = await page.evaluate(() => DUR), n = Math.round(dur * fps);
    const args = ['-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-'];
    if (rest[0]) args.push('-i', rest[0], '-c:a', 'aac', '-b:a', '192k', '-shortest');
    args.push('-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out);
    const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'ignore', 'inherit'] });
    for (let i = 0; i < n; i++) {
      await page.evaluate(t => render(t), i / fps);
      const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 150 === 0) console.log(`frame ${i}/${n}`);
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
  }
  await browser.close();
})();
