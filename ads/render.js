// Renders the ad creatives to files.
//   node ads/render.js            -> all ads
//   node ads/render.js video1     -> one ad (match by file-name prefix)
// Needs Playwright + Chromium and ffmpeg. Output goes to ads/out/.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const DIR = __dirname;
const OUT = path.join(DIR, 'out');
const FPS = 30;
const JOBS = [
  { file: 'video1-hook.html', w: 1080, h: 1920, out: 'video1-clipping-seekhna-hai_9x16.mp4' },
  { file: 'video2-demo.html', w: 1080, h: 1920, out: 'video2-long-video-to-clip_9x16.mp4' },
  { file: 'image1-square.html', w: 1080, h: 1080, out: 'image1-phone-se-clipping_1x1.png' },
  { file: 'image2-portrait.html', w: 1080, h: 1350, out: 'image2-1-ghante-ki-video_4x5.png' },
];

async function renderVideo(page, job) {
  const dur = await page.evaluate(() => window.DURATION);
  const frames = Math.round(dur * FPS);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
    '-map', '0:v', '-map', '1:a', '-shortest',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', path.join(OUT, job.out)], { stdio: ['pipe', 'inherit', 'inherit'] });
  const stage = await page.$('.stage');
  for (let i = 0; i < frames; i++) {
    await page.evaluate(t => window.render(t), i / FPS);
    const buf = await stage.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg exit ' + c))));
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const only = process.argv[2];
  const browser = await chromium.launch();
  for (const job of JOBS.filter(j => !only || j.file.startsWith(only))) {
    const page = await browser.newPage({ viewport: { width: job.w, height: job.h }, deviceScaleFactor: 1 });
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto('file://' + path.join(DIR, job.file) + '?record');
    await page.evaluate(() => document.fonts.ready);
    const t0 = Date.now();
    if (job.out.endsWith('.mp4')) await renderVideo(page, job);
    else await (await page.$('.stage')).screenshot({ path: path.join(OUT, job.out) });
    console.log(`${job.out}  ${((Date.now() - t0) / 1000).toFixed(1)}s${errors.length ? '  ERRORS: ' + errors.join('; ') : ''}`);
    await page.close();
  }
  await browser.close();
})();
