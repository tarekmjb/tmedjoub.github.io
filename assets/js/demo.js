/* demo.html: one failure, two networks. Real time for the first seconds, then the long wait is sped up (and says so). */
(() => {
  'use strict';
  const $ = i => document.getElementById(i), T = JSON.parse($('cutTxt').textContent);
  const A = $('callA'), B = $('callB'), msg = $('msg'), intro = msg.textContent;
  const part = (c, s) => c.querySelector(s);
  const LIVE = 3.6, FAST = 5;                    // seconds shown in real time, then seconds used to reach 3 minutes
  let timers = [], raf = 0, line = 0, typing = 0;

  const state = (c, s) => { c.dataset.s = s; part(c, '.st').textContent = T[s]; };
  const clock = (c, v, why) => { part(c, '.clk').textContent = v; part(c, '.why').textContent = why; };
  const cap = (c, v) => { part(c, '.cap').textContent = v; };
  const at = (s, f) => timers.push(setTimeout(f, s * 1000));
  const fmt = s => s < 60 ? s.toFixed(1).replace('.', T.dec) + ' s' : Math.floor(s / 60) + ' min ' + String(Math.floor(s % 60)).padStart(2, '0');

  // subtitles of the call, typed word by word, identical on both sides until the failure
  const talk = who => {
    clearInterval(typing);
    let words = [], n = 0, hold = 0;
    const next = () => { words = T.say[line++ % T.say.length].split(' '); n = 0; hold = 0; };
    next();
    typing = setInterval(() => {
      if (n < words.length) { n++; who.forEach(c => cap(c, words.slice(0, n).join(' '))); }
      else if (++hold > 6) next();
    }, 230);
  };

  const stop = () => { timers.forEach(clearTimeout); timers = []; cancelAnimationFrame(raf); clearInterval(typing); };
  const buttons = on => { $('cut').hidden = $('slow').hidden = on; $('again').hidden = !on; if (on) $('again').focus({ preventScroll: true }); };
  const reset = () => {
    stop();
    [A, B].forEach(c => { state(c, 'ok'); c.dataset.l = ''; c.dataset.r = '1'; clock(c, T.zero, T.off); });
    line = 0; talk([A, B]);
  };

  const cut = () => {
    stop(); buttons(true); msg.textContent = T.cut0;
    [A, B].forEach(c => { state(c, 'down'); c.dataset.l = 'cut'; cap(c, (part(c, '.cap').textContent.split(' ').slice(0, 2).join(' ') || '') + '…'); });
    const t0 = performance.now(); let bDone = false;
    const tick = now => {
      const s = (now - t0) / 1000;
      if (!bDone) clock(B, fmt(Math.min(s, 1.5)), T.off);
      const p = Math.min(1, Math.max(0, (s - LIVE) / FAST));
      clock(A, fmt(s < LIVE ? s : LIVE + (180 - LIVE) * p * p), T.off);
      if (p < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    at(1.5, () => { bDone = true; state(B, 'back'); B.dataset.r = '2'; clock(B, T.fin, T.auto); cap(B, T.sayB); msg.textContent = T.cut1; });
    at(LIVE, () => { msg.textContent = T.fast; line = 3; talk([B]); });
    at(LIVE + FAST + .1, () => { cancelAnimationFrame(raf); state(A, 'back'); A.dataset.r = '2'; clock(A, T.long, T.manual); cap(A, T.sayA); msg.textContent = T.cut2; });
  };

  const slow = () => {
    stop(); buttons(true); msg.textContent = T.slow0;
    [A, B].forEach(c => { state(c, 'slow'); c.dataset.l = 'slow'; clock(c, '…', ''); cap(c, '… c…fir… l…'); });
    at(2.4, () => { state(B, 'back'); B.dataset.r = '2'; clock(B, T.sw, T.swWhy); cap(B, T.sayB); msg.textContent = T.slow1; });
    at(5.2, () => { clock(A, T.none, T.noneWhy); msg.textContent = T.slow2; line = 3; talk([B]); });
  };

  $('cut').addEventListener('click', cut);
  $('slow').addEventListener('click', slow);
  $('again').addEventListener('click', () => { buttons(false); msg.textContent = intro; reset(); $('cut').focus({ preventScroll: true }); });
  reset();
})();
