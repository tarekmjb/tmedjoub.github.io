/* Homepage: animated network mesh, expertise explorer, resource center */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── 1. hero mesh: drifting nodes linked when close ── */
  const cv = $('#mesh');
  if (cv && cv.getContext) {
    const ctx = cv.getContext('2d');
    let W = 0, H = 0, dpr = 1, nodes = [], run = true, raf;
    const N = () => Math.round(Math.min(70, Math.max(28, W * H / 22000)));
    const size = () => {
      const r = cv.getBoundingClientRect(); dpr = Math.min(2, devicePixelRatio || 1);
      W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      nodes = Array.from({ length: N() }, () => ({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .25, vy: (Math.random() - .5) * .25, r: Math.random() * 1.6 + 1 }));
    };
    const draw = () => {
      ctx.clearRect(0, 0, W, H);
      const D = 150;
      for (let i = 0; i < nodes.length; i++) {
        const a = nodes[i];
        for (let j = i + 1; j < nodes.length; j++) {
          const b = nodes[j], dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy);
          if (d < D) { ctx.strokeStyle = `rgba(96,190,255,${(1 - d / D) * .28})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
        }
      }
      for (const n of nodes) { ctx.fillStyle = 'rgba(140,210,255,.75)'; ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, 7); ctx.fill(); }
      for (const p of pkts) {
        const a = nodes[p.a], b = nodes[p.b]; if (!a || !b) continue;
        const x = a.x + (b.x - a.x) * p.t, y = a.y + (b.y - a.y) * p.t;
        const g = ctx.createRadialGradient(x, y, 0, x, y, 9); g.addColorStop(0, 'rgba(120,220,255,.95)'); g.addColorStop(1, 'rgba(120,220,255,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, 9, 0, 7); ctx.fill();
        ctx.fillStyle = '#e6f7ff'; ctx.beginPath(); ctx.arc(x, y, 2, 0, 7); ctx.fill();
      }
    };
    let pkts = [];
    const near = i => { const a = nodes[i]; let best = [], D = 150; nodes.forEach((b, j) => { if (j !== i && Math.hypot(a.x - b.x, a.y - b.y) < D) best.push(j); }); return best; };
    const spawn = () => { const a = Math.floor(Math.random() * nodes.length), n = near(a); return n.length ? { a, b: n[Math.floor(Math.random() * n.length)], t: 0, s: .008 + Math.random() * .01 } : null; };
    const movePkts = () => {
      pkts = pkts.map(p => { p.t += p.s; if (p.t >= 1) { const n = near(p.b).filter(j => j !== p.a); if (!n.length || Math.random() < .15) return spawn(); return { a: p.b, b: n[Math.floor(Math.random() * n.length)], t: 0, s: p.s }; } return p; }).filter(Boolean);
      while (pkts.length < 9) { const p = spawn(); if (!p) break; pkts.push(p); }
    };
    const step = () => {
      for (const n of nodes) { n.x += n.vx; n.y += n.vy; if (n.x < 0 || n.x > W) n.vx *= -1; if (n.y < 0 || n.y > H) n.vy *= -1; }
      movePkts(); draw(); if (run) raf = requestAnimationFrame(step);
    };
    size(); pkts = []; draw();
    addEventListener('resize', () => { size(); pkts = []; draw(); });
    if (!reduce) {
      new IntersectionObserver(es => { const v = es[0].isIntersecting; if (v && !run) { run = true; step(); } else if (!v) { run = false; cancelAnimationFrame(raf); } }).observe(cv);
      step();
    }
  }

  /* ── counters: count up hero stats when visible ── */
  const counters = $$('[data-count]');
  if (counters.length && !reduce && 'IntersectionObserver' in window) {
    const FRL = document.documentElement.lang === 'fr';
    const fmtN = (v, d) => FRL ? v.toFixed(d).replace('.', ',') : v.toFixed(d);
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return; io.unobserve(en.target);
      const el = en.target, end = +el.dataset.count, d = +(el.dataset.dec || 0), pre = el.dataset.pre || '', suf = el.dataset.suf || '', t0 = performance.now(), dur = 1100;
      const tick = now => { const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = pre + fmtN(end * e, d) + suf; if (k < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    }), { threshold: .6 });
    counters.forEach(c => io.observe(c));
  }

  /* ── sticky section nav: active link + reading progress ── */
  const sub = $('.subnav');
  if (sub) {
    const links = $$('.subnav-links a', sub), prog = $('.subnav-prog', sub);
    const secs = links.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
    const upd = () => {
      const y = scrollY + 160; let cur = null;
      secs.forEach(s => { if (s.offsetTop <= y) cur = s.id; });
      links.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + cur));
      const h = document.documentElement; prog.style.transform = `scaleX(${Math.min(1, h.scrollTop / (h.scrollHeight - h.clientHeight))})`;
      sub.classList.toggle('stuck', sub.getBoundingClientRect().top <= 72);
    };
    addEventListener('scroll', upd, { passive: true }); upd();
  }

  /* ── live demo: shown on demand ── */
  const fig = $('#topoFig'), launch = $('#demoLaunch'), teaser = $('#demoTeaser');
  if (fig && launch) {
    const start = () => {
      fig.hidden = false; if (teaser) teaser.hidden = true;
      launch.setAttribute('aria-expanded', 'true'); launch.hidden = true;
      fig.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      const b = $('#failIsp1'); b && setTimeout(() => b.focus({ preventScroll: true }), 400);
    };
    launch.addEventListener('click', start);
    teaser && teaser.addEventListener('click', start);
  }

  /* ── 2. expertise explorer (tabs, deep-linkable: #expertise-security) ── */
  const tabs = $$('.xt'), panels = $$('.xp');
  const showX = (id, scroll) => {
    if (!panels.some(p => p.id === id)) return false;
    panels.forEach(p => (p.hidden = p.id !== id));
    tabs.forEach(b => { const on = b.getAttribute('aria-controls') === id; b.classList.toggle('on', on); b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; });
    if (scroll) $('#expertise').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    return true;
  };
  tabs.forEach((b, i) => {
    b.addEventListener('click', () => { showX(b.getAttribute('aria-controls')); history.replaceState(null, '', '#' + b.getAttribute('aria-controls')); });
    b.addEventListener('keydown', e => {
      const k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!k) return;
      e.preventDefault(); const n = tabs[(i + k + tabs.length) % tabs.length]; n.click(); n.focus();
    });
  });
  const fromHash = () => { const h = location.hash.slice(1); if (h.startsWith('expertise-')) showX(h, true); };
  addEventListener('hashchange', fromHash); fromHash();
  document.addEventListener('click', e => {   // links to #expertise-x from tiles / menu on the same page
    const a = e.target.closest('a[href*="#expertise-"]'); if (!a) return;
    const id = a.getAttribute('href').split('#')[1];
    if (showX(id, true)) { e.preventDefault(); history.replaceState(null, '', '#' + id); }
  });

  /* ── 3. resource center: filter + "show all" ── */
  const grid = $('#resGrid'), more = $('#resMore'), LIMIT = 6;
  if (grid) {
    let f = 'all', expanded = grid.hasAttribute('data-all');
    const apply = () => {
      let shown = 0, total = 0;
      $$('.res', grid).forEach(c => {
        const match = f === 'all' || c.dataset.k === f;
        if (match) total++;
        const vis = match && (expanded || f !== 'all' || shown < LIMIT);
        if (vis) shown++;
        c.hidden = !vis;
      });
      if (more) more.parentElement.hidden = expanded || f !== 'all' || total <= LIMIT;
    };
    $('.res-filter').addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('.res-filter button').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
      f = b.dataset.f; apply();
    });
    more && more.addEventListener('click', () => { expanded = true; apply(); });
    apply();
  }
})();

/* ── stack explorer: rotates on its own; a click shows that tab, then rotation resumes ── */
(() => {
  const root = document.querySelector('.sx'); if (!root) return;
  const tabs = [...root.querySelectorAll('.sx-tab')], panels = [...root.querySelectorAll('.sx-p')];
  const bar = root.querySelector('.sx-tabs'), body = root.querySelector('.sx-body');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const DUR = 4500, IDLE = 9000; let i = 0, start = performance.now(), hold = 0;
  const show = (n, focus) => {
    i = (n + tabs.length) % tabs.length;
    tabs.forEach((b, k) => { const on = k === i; b.classList.toggle('on', on); b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; b.style.setProperty('--p', 0); });
    panels.forEach((p, k) => { p.hidden = k !== i; p.classList.remove('in'); if (k === i) { void p.offsetWidth; p.classList.add('in'); } });
    const tb = tabs[i]; if (bar.scrollWidth > bar.clientWidth) bar.scrollTo({ left: tb.offsetLeft - (bar.clientWidth - tb.offsetWidth) / 2, behavior: reduce ? 'auto' : 'smooth' });
    if (focus) tb.focus({ preventScroll: true });
    start = performance.now();
  };
  const fit = () => { body.style.minHeight = ''; let h = 0; panels.forEach(p => { const was = p.hidden; p.hidden = false; h = Math.max(h, p.offsetHeight); p.hidden = was; }); body.style.minHeight = h + 'px'; };
  const tick = now => {
    if (now < hold) { tabs[i].style.setProperty('--p', 0); start = now; }
    else {
      const p = Math.min(1, (now - start) / DUR);
      tabs[i].style.setProperty('--p', p);
      if (p >= 1) show(i + 1);
    }
    requestAnimationFrame(tick);
  };
  const pick = (k, focus) => { show(k, focus); hold = performance.now() + IDLE; };
  tabs.forEach((b, k) => {
    b.addEventListener('click', () => pick(k));
    b.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); pick(i + d, true); } });
  });
  fit(); addEventListener('resize', fit);
  show(0);
  if (!reduce) requestAnimationFrame(tick); else root.classList.add('manual');
})();

/* ── SD-WAN failover calculator ── */
(() => {
  const root = document.querySelector('.fo'); if (!root) return;
  const FR = document.documentElement.lang === 'fr', t = (en, fr) => (FR ? fr : en);
  const $ = id => document.getElementById(id);
  const ids = ['foInt', 'foFail', 'foRec', 'foLat', 'foLoss'], units = { foInt: ' ms', foLat: ' ms', foLoss: ' %' };
  let sc = 'cut';
  const fmt = ms => ms >= 1000 ? (FR ? (ms / 1000).toFixed(1).replace('.', ',') : (ms / 1000).toFixed(1)) + ' s' : Math.round(ms) + ' ms';
  const v = id => +$(id).value;
  const calc = () => {
    const iv = v('foInt'), f = v('foFail'), r = v('foRec'), lat = v('foLat'), loss = v('foLoss');
    const det = iv * f, back = iv * r;
    let trig = true, why = '';
    if (sc === 'deg') { trig = 180 > lat || 8 > loss; why = 180 > lat ? t('latency 180 ms > threshold', 'latence 180 ms > seuil') : t('loss 8 % > threshold', 'pertes 8 % > seuil'); }
    if (sc === 'brown') { trig = 60 > lat || 3 > loss; why = 3 > loss ? t('loss 3 % > threshold', 'pertes 3 % > seuil') : t('latency 60 ms > threshold', 'latence 60 ms > seuil'); }
    return { iv, f, r, lat, loss, det, back, trig, why };
  };
  const render = () => {
    ids.forEach(id => { $(id + 'Out').textContent = $(id).value + (units[id] || ''); });
    const c = calc();
    $('foDet').textContent = c.trig ? fmt(c.det) : '—';
    $('foImp').textContent = !c.trig ? t('ongoing', 'continu') : sc === 'cut' ? '≈' + fmt(c.det) : t('degraded ', 'dégradé ') + fmt(c.det);
    $('foBack').textContent = c.trig ? fmt(c.back) : '—';
    // verdict
    let cls = 'ok', msg;
    if (!c.trig) { cls = 'bad'; msg = sc === 'brown' ? t('The SLA never fails: users suffer the brownout with no failover. Lower the loss threshold (for example to 2 %) for voice and video.', 'La SLA ne tombe jamais : les utilisateurs subissent les micro-coupures sans bascule. Baissez le seuil de pertes (par exemple 2 %) pour la voix et la vidéo.') : t('The SLA never fails: traffic stays on the degraded link. Tighten the latency or loss threshold.', 'La SLA ne tombe jamais : le trafic reste sur le lien dégradé. Resserrez le seuil de latence ou de pertes.'); }
    else if (c.det < 1000 && c.f < 3) { cls = 'warn'; msg = t('Very aggressive: one or two lost probes on a busy link can trigger a failover and make paths flap. Keep at least 3 lost probes, or add BFD.', 'Très agressif : une ou deux sondes perdues sur un lien chargé peuvent déclencher une bascule et faire osciller les chemins. Gardez au moins 3 sondes perdues, ou ajoutez BFD.'); }
    else if (c.det > 5000) { cls = 'warn'; msg = t('Slow detection: voice calls and VPN sessions will likely drop before the failover. Aim for 1–3 s.', 'Détection lente : les appels voix et les sessions VPN risquent de tomber avant la bascule. Visez 1 à 3 s.'); }
    else if (c.r < c.f) { cls = 'warn'; msg = t('Fail-back is faster than detection: a flapping ISP-1 could pull traffic back too early. Use more recovery probes than lost probes.', 'Le retour est plus rapide que la détection : un ISP-1 instable pourrait récupérer le trafic trop tôt. Prévoyez plus de sondes de retour que de sondes perdues.'); }
    else msg = t('Balanced: fast enough for voice, with enough probes to avoid false alarms.', 'Équilibré : assez rapide pour la voix, avec assez de sondes pour éviter les fausses alertes.') + (c.iv === 500 && c.f === 3 && c.r === 5 && c.lat === 100 && c.loss === 2 ? t(' This matches the values validated in the EVE-NG lab.', ' Ce sont les valeurs validées dans le lab EVE-NG.') : '') + (sc !== 'cut' ? ' (' + c.why + ')' : '');
    const vd = $('foVerdict'); vd.className = 'fo-verdict ' + cls; vd.textContent = msg;
    // timeline events
    const ev = [];
    if (sc === 'cut') ev.push([0, t('ISP-1 stops forwarding', 'ISP-1 ne transmet plus'), 'er']);
    else ev.push([0, sc === 'deg' ? t('ISP-1 degrades: 180 ms, 8 % loss', 'ISP-1 se dégrade : 180 ms, 8 % de pertes') : t('ISP-1 brownout: 3 % loss', 'Micro-coupures ISP-1 : 3 % de pertes'), 'er']);
    if (c.trig) {
      ev.push([c.iv, sc === 'cut' ? t('First probe lost', 'Première sonde perdue') : t('First probe out of SLA', 'Première sonde hors SLA'), 'wn']);
      ev.push([c.det, sc === 'cut' ? t(`${c.f} probes lost → ISP-1 marked dead`, `${c.f} sondes perdues → ISP-1 déclaré mort`) : t(`SLA failed on ${c.f} probes → ISP-1 out of SLA`, `SLA en échec sur ${c.f} sondes → ISP-1 hors SLA`), 'wn']);
      ev.push([c.det, t('SD-WAN rule steers sessions to ISP-2', 'La règle SD-WAN bascule les sessions vers ISP-2'), 'ok']);
    } else ev.push([c.iv * 6, t('Probes stay within SLA → no failover', 'Les sondes restent dans la SLA → pas de bascule'), 'er']);
    const end = Math.max(...ev.map(e => e[0])) || 1;
    $('foEv').innerHTML = ev.map(([ms, txt, k]) => `<li class="${k}" style="--x:${(ms / end) * 100}%"><span>T+${fmt(ms)}</span>${txt}</li>`).join('');
    // config
    const cfg =
`config system sdwan
    config health-check
        edit "SLA_INTERNET"
            set server "8.8.8.8" "1.1.1.1"
            set protocol ping
            set interval ${c.iv}
            set failtime ${c.f}
            set recoverytime ${c.r}
            set members 1 2
            config sla
                edit 1
                    set latency-threshold ${c.lat}
                    set packetloss-threshold ${c.loss}
                next
            end
        next
    end
end`;
    $('foCfg').innerHTML = cfg.split('\n').map(l => l.replace(/"([^"]*)"/g, '\u0001$1\u0002').replace(/^(\s*)(config|edit|set|next|end)\b/, '$1<span class="kw">$2</span>').replace(/\u0001([^\u0002]*)\u0002/g, '<span class="s">"$1"</span>')).join('\n');
    $('foCfg').dataset.raw = cfg;
    play();
  };
  let raf;
  const play = () => {
    cancelAnimationFrame(raf);
    const items = [...$('foEv').children], fill = $('foFill'), t0 = performance.now(), D = 1800;
    items.forEach(li => li.classList.remove('on'));
    const step = now => {
      const p = Math.min(1, (now - t0) / D); fill.style.width = (p * 100) + '%';
      items.forEach(li => { if (parseFloat(li.style.getPropertyValue('--x')) / 100 <= p + 0.001) li.classList.add('on'); });
      if (p < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  };
  ids.forEach(id => $(id).addEventListener('input', render));
  root.querySelectorAll('.fo-sc button').forEach(b => b.addEventListener('click', () => {
    sc = b.dataset.sc; root.querySelectorAll('.fo-sc button').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-checked', x === b); }); render();
  }));
  $('foPlay').addEventListener('click', play);
  root.querySelector('.fo-code button').addEventListener('click', e => {
    const b = e.currentTarget, raw = $('foCfg').dataset.raw;
    (navigator.clipboard ? navigator.clipboard.writeText(raw) : Promise.reject()).then(() => { b.textContent = t('copied ✓', 'copié ✓'); setTimeout(() => (b.textContent = t('copy', 'copier')), 1600); }).catch(() => {});
  });
  render();
})();

/* ── project explorer: changes on its own until the visitor picks a project ── */
(() => {
  const root = document.getElementById('px'); if (!root) return;
  const tabs = [...root.querySelectorAll('.px-t')], panels = [...root.querySelectorAll('.px-p')];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const DUR = 7000; let i = 0, start = performance.now(), manual = reduce, vis = true;
  const show = n => {
    i = (n + tabs.length) % tabs.length;
    tabs.forEach((b, k) => { const on = k === i; b.classList.toggle('on', on); b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; b.style.setProperty('--p', 0); });
    panels.forEach((p, k) => { p.hidden = k !== i; p.classList.remove('in'); if (k === i) { void p.offsetWidth; p.classList.add('in'); } });
    const list = root.querySelector('.px-list');
    if (list.scrollWidth > list.clientWidth) list.scrollTo({ left: tabs[i].offsetLeft - 24, behavior: reduce ? 'auto' : 'smooth' });
    start = performance.now();
  };
  tabs.forEach((b, k) => {
    b.addEventListener('click', () => { manual = true; root.classList.add('manual'); show(k); });
    b.addEventListener('keydown', e => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); manual = true; root.classList.add('manual'); show(i + d); tabs[i].focus(); } });
  });
  if ('IntersectionObserver' in window) new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis) start = performance.now() - (start ? 0 : 0); }).observe(root);
  const tick = now => {
    if (!manual && vis) { const p = Math.min(1, (now - start) / DUR); tabs[i].style.setProperty('--p', p); if (p >= 1) show(i + 1); }
    else if (!vis) start = now - (parseFloat(tabs[i].style.getPropertyValue('--p')) || 0) * DUR;
    requestAnimationFrame(tick);
  };
  show(0); if (!manual) requestAnimationFrame(tick); else root.classList.add('manual');
})();

/* ── hero SD-WAN simulation: cut provider 1, traffic moves to provider 2 after 1.5 s ── */
(() => {
  const live = document.getElementById('live'); if (!live) return;
  const FR = document.documentElement.lang === 'fr', t = (en, fr) => (FR ? fr : en), $ = id => document.getElementById(id);
  const rows = [...live.querySelectorAll('.dh-r')], base = { A: [28, 41], B: [33, 47], C: [46, 58] };
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let state = 'ok', timer, vis = true;
  const pts = Array.from({ length: 40 }, () => 28 + Math.random() * 5);
  const status = (cls, pill, btn, say) => {
    $('lvPill').className = 'dh-pill ' + cls; $('lvPill').lastElementChild.textContent = pill;
    $('lvCut').textContent = btn; $('lvSay').textContent = say;
  };
  const draw = () => {
    const d = pts.map((v, i) => (i ? 'L' : 'M') + (i * 300 / 39).toFixed(1) + ' ' + (60 - Math.min(v, 130) / 130 * 60).toFixed(1)).join('');
    $('lvLine').setAttribute('d', d); $('lvArea').setAttribute('d', d + 'L300 60L0 60Z');
  };
  const paint = () => rows.forEach(r => {
    const [a, b] = base[r.dataset.site], s = r.querySelector('.dh-sla'), down = state === 'down';
    r.querySelector('[data-i="1"]').className = 'dh-m ' + (state === 'ok' ? 'act' : 'down');
    r.querySelector('[data-i="2"]').className = 'dh-m' + (state === 'moved' ? ' act' : '');
    r.querySelector('.dh-l').textContent = down ? '—' : Math.round((state === 'ok' ? a : b) + Math.random() * 4 - 2) + ' ms';
    s.className = 'dh-sla ' + (down ? 'bad' : 'ok'); s.textContent = down ? t('Lost', 'Perdu') : 'OK';
  });
  const tick = () => { pts.push(state === 'down' ? 126 : (state === 'ok' ? 28 : 41) + Math.random() * 6 - 1); pts.shift(); draw(); };
  const CUT = t('Cut provider 1', 'Couper l’opérateur 1'), FIX = t('Restore provider 1', 'Rétablir l’opérateur 1');
  $('lvCut').addEventListener('click', () => {
    clearTimeout(timer);
    if (state !== 'ok') {
      state = 'ok'; live.classList.remove('failed');
      status('ok', t('Everything is online', 'Tout est en ligne'), CUT, t('Provider 1 is back and carries the traffic again.', 'L’opérateur 1 est rétabli, le trafic y est revenu.'));
    } else {
      state = 'down';
      status('bad', t('Provider 1 down', 'Opérateur 1 coupé'), FIX, t('Detecting the failure…', 'Détection de la panne…'));
      timer = setTimeout(() => {
        state = 'moved'; live.classList.add('failed');
        status('warn', t('Traffic on backup', 'Trafic sur le secours'), FIX, t('Switched in 1.5 s (measured in the lab), versus 3 to 5 min before.', 'Basculé en 1,5 s (mesuré en lab), contre 3 à 5 min avant.'));
        paint();
      }, 1500);
    }
    paint();
  });
  paint(); draw();
  if (still) return;
  if ('IntersectionObserver' in window) new IntersectionObserver(es => { vis = es[0].isIntersecting; }).observe(live);
  setInterval(() => { if (vis) tick(); }, 300);
  setInterval(() => { if (vis && state !== 'down') paint(); }, 1500);
})();
