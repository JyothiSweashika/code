// Shared helpers for the ad creatives.
// Each video page defines window.DURATION and window.render(t) (t in seconds).
// Opening a video page normally plays it on loop; render.js drives it frame by frame.
(() => {
  const petals = (r) => `<g transform="rotate(${r} 200 200)">
      <path d="M200 10 C230 70 230 110 200 140 C170 110 170 70 200 10Z"/>
      <path d="M200 90 C215 115 215 135 200 150 C185 135 185 115 200 90Z"/>
      <circle cx="200" cy="30" r="6"/></g>`;
  window.MANDALA = `<svg viewBox="0 0 400 400" width="100%" height="100%" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true">
      <circle cx="200" cy="200" r="190"/><circle cx="200" cy="200" r="150"/><circle cx="200" cy="200" r="110"/>
      <circle cx="200" cy="200" r="60"/><circle cx="200" cy="200" r="22"/>
      ${Array.from({ length: 12 }, (_, i) => petals(i * 30)).join('')}</svg>`;
  window.LOGO = (size, bg = '#C2410C', fg = '#FFF8EE') =>
    `<svg width="${size}" height="${size}" viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="7" fill="${bg}"/><path d="M9 7.5v9l7.5-4.5L9 7.5Z" fill="${fg}"/></svg>`;
  window.ICON = {
    check: (s, c) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg>`,
    x: (s, c) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>`,
    arrow: (s, c) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>`,
    scissors: (s, c) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="2.2" stroke-linecap="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4L8.1 15.9M14.5 14.5L20 20M8.1 8.1L12 12"/></svg>`
  };
  document.querySelectorAll('[data-mandala]').forEach(el => { el.innerHTML = MANDALA; });
  document.querySelectorAll('[data-logo]').forEach(el => { el.innerHTML = LOGO(+el.dataset.logo); });
  document.querySelectorAll('[data-icon]').forEach(el => {
    const [name, size, color] = el.dataset.icon.split(',');
    el.innerHTML = ICON[name](+size, color);
  });

  // Animation helpers
  window.clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  window.prog = (t, a, b) => clamp((t - a) / (b - a));
  window.easeOut = x => 1 - Math.pow(1 - x, 3);
  window.easeInOut = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  window.backOut = x => { const c = 1.6; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  window.lerp = (a, b, x) => a + (b - a) * x;
  window.$ = s => document.querySelector(s);
  window.$$ = s => [...document.querySelectorAll(s)];
  // Fade + rise in during [a,b], fade + rise out during [c,d]
  window.inOut = (t, a, b, c = 1e9, d = 1e9, rise = 50) => {
    const i = easeOut(prog(t, a, b)), o = easeInOut(prog(t, c, d));
    return { o: i * (1 - o), y: (1 - i) * rise - o * rise };
  };
  window.put = (el, o, transform = '') => { el.style.opacity = o; el.style.transform = transform; };

  // Live preview when opened in a browser (not while recording)
  window.addEventListener('load', () => {
    if (!window.render) return;
    if (new URLSearchParams(location.search).has('record')) { render(0); return; }
    const start = performance.now();
    const loop = now => { render(((now - start) / 1000) % (window.DURATION + 1)); requestAnimationFrame(loop); };
    requestAnimationFrame(loop);
  });
})();
