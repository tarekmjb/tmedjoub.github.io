/* Interactive SD-WAN + hybrid-cloud topology with a live SLA graph (homepage hero) */
(() => {
  'use strict';
  const svg = document.getElementById('topo'); if (!svg) return;
  const $ = s => document.querySelector(s);
  const FR = document.documentElement.lang === 'fr';
  const t = (en, fr) => (FR ? fr : en);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const NS = 'http://www.w3.org/2000/svg';
  const mk = (tag, attrs, parent) => { const el = document.createElementNS(NS, tag); for (const k in attrs) el.setAttribute(k, attrs[k]); parent && parent.appendChild(el); return el; };

  const N = {
    A: { x: 95, y: 70, label: 'SITE-A', sub: 'FG-100F · spoke', ic: 'fw' },
    B: { x: 95, y: 210, label: 'SITE-B', sub: 'FG-100F · spoke', ic: 'fw' },
    C: { x: 95, y: 350, label: 'SITE-C', sub: 'FG-60F · spoke', ic: 'fw' },
    I1: { x: 285, y: 110, label: 'ISP-1', sub: t('Primary · 100 Mb/s', 'Principal · 100 Mb/s'), cls: 'isp' },
    I2: { x: 285, y: 310, label: 'ISP-2', sub: t('Backup · 20 Mb/s', 'Secours · 20 Mb/s'), cls: 'isp' },
    HUB: { x: 465, y: 210, label: 'HQ-HUB', sub: 'FG-200E · AS65001', cls: 'hub', ic: 'fw', w: 170 },
    AZ: { x: 702, y: 105, label: 'Azure', sub: 'VPN Gateway', cls: 'cloud az', ic: 'cl' },
    AWS: { x: 702, y: 315, label: 'AWS', sub: 'Transit Gateway', cls: 'cloud aws', ic: 'cl' }
  };
  const spokes = ['A', 'B', 'C'], clouds = ['AZ', 'AWS'];
  const L = [];
  spokes.forEach(s => {
    L.push({ id: s + '1', a: s, b: 'HUB', via: 'I1', kind: 'isp1', up: true, site: s, name: 'ISP-1' });
    L.push({ id: s + '2', a: s, b: 'HUB', via: 'I2', kind: 'isp2', up: true, site: s, name: 'ISP-2' });
  });
  clouds.forEach(c => L.push({ id: c, a: 'HUB', b: c, kind: 'tun', up: true, site: c, name: 'IPsec/BGP' }));

  const gL = $('#links'), gP = $('#pkts'), gN = $('#nodes');
  const NW = n => n.w || 150;
  const pathD = l => {
    const A = N[l.a], B = N[l.b];
    if (l.via) {
      const I = N[l.via], si = spokes.indexOf(l.site), off = (si - 1) * 9, hy = B.y + (l.kind === 'isp1' ? -12 : 12) + off * .5;
      const ax = A.x + NW(A) / 2, ix1 = I.x - 46, ix2 = I.x + 46, bx = B.x - NW(B) / 2, iy = I.y + off;
      return `M${ax},${A.y} C${ax + 60},${A.y} ${ix1 - 50},${iy} ${ix1},${iy} L${ix2},${iy} C${ix2 + 50},${iy} ${bx - 50},${hy} ${bx},${hy}`;
    }
    const ax = A.x + NW(A) / 2, bx = B.x - NW(B) / 2;
    return `M${ax},${A.y} C${ax + 50},${A.y} ${bx - 50},${B.y} ${bx},${B.y}`;
  };
  L.forEach(l => {
    const d = pathD(l);
    const hit = mk('path', { d, class: 'hit', tabindex: 0, role: 'button' }, gL);
    l.el = mk('path', { d, class: 'lnk ' + l.kind }, gL);
    l.len = l.el.getTotalLength();
    const act = () => toggle(l);
    hit.addEventListener('click', act);
    hit.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } });
    hit.addEventListener('mouseenter', () => l.el.classList.add('hover'));
    hit.addEventListener('mouseleave', () => l.el.classList.remove('hover'));
    mk('title', {}, hit).textContent = `${N[l.a].label} → ${l.name} → ${N[l.b].label}: ${t('click to cut / restore', 'cliquer pour couper / rétablir')}`;
  });
  const ICON = {
    fw: 'M3 5h18v14H3zM3 9.7h18M3 14.3h18M9 5v4.7M15 9.7v4.6M9 14.3V19',
    cl: 'M7 18h10a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.1 9.2 4.5 4.5 0 0 0 7 18z'
  };
  Object.entries(N).forEach(([k, n]) => {
    if (n.cls === 'isp') {
      const g = mk('g', { class: 'node isp', transform: `translate(${n.x},${n.y})` }, gN);
      mk('path', { d: 'M-40,14 h80 a16,16 0 0 0 2,-31.8 a24,24 0 0 0 -45,-8 a17,17 0 0 0 -30,11 a14.5,14.5 0 0 0 -7,28.8z', class: 'isp-cloud' }, g);
      mk('text', { x: 0, y: 2, class: 'isp-l' }, g).textContent = n.label;
      mk('text', { x: 0, y: 32, class: 'isp-s' }, g).textContent = n.sub;
      n.el = g; n.st = mk('circle', { cx: 34, cy: -14, r: 4, class: 'st', fill: '#10b981' }, g);
      return;
    }
    const w = NW(n), h = 52;
    const g = mk('g', { class: 'node ' + (n.cls || ''), transform: `translate(${n.x - w / 2},${n.y - h / 2})` }, gN);
    mk('rect', { width: w, height: h, rx: 12, class: 'card' }, g);
    mk('rect', { x: 9, y: 9, width: 34, height: 34, rx: 9, class: 'ict' }, g);
    mk('path', { d: ICON[n.ic], transform: 'translate(14,14) scale(1)', class: 'icp' }, g);
    mk('text', { x: 52, y: 23, class: 'lbl' }, g).textContent = n.label;
    mk('text', { x: 52, y: 39, class: 'sub' }, g).textContent = n.sub;
    n.st = mk('circle', { cx: w - 13, cy: 13, r: 4, class: 'st', fill: n.cls && n.cls.includes('cloud') ? '#7c3aed' : '#10b981' }, g);
    n.el = g;
  });

  const flows = [];
  [...spokes, ...clouds].forEach((s, i) => {
    for (let j = 0; j < 2; j++) flows.push({
      site: s, t: (i * .23 + j * .5) % 1, dir: j ? -1 : 1, speed: .28 + (i % 3) * .04,
      el: mk('circle', { r: 3.6, class: 'pkt ' + (clouds.includes(s) ? 'pv' : 'pb') }, gP)
    });
  });
  const activeLink = site => { const ls = L.filter(l => l.site === site && l.up); return ls.find(l => l.kind === 'isp1' && !l.deg) || ls.find(l => l.kind === 'isp2') || ls[0] || null; };

  /* log */
  const logEl = $('#log');
  let simT = 0;
  const log = (msg, cls = 'in', dt = 0) => {
    simT += dt;
    const row = document.createElement('div');
    row.innerHTML = `<span class="ts">T+${simT.toFixed(1).padStart(5, '\u2007')} s</span> <span class="${cls}">${msg}</span>`;
    logEl.appendChild(row); logEl.scrollTop = logEl.scrollHeight;
    while (logEl.children.length > 40) logEl.firstChild.remove();
  };

  const refresh = () => {
    let issues = 0;
    L.forEach(l => {
      l.el.classList.toggle('down', !l.up);
      l.el.classList.toggle('standby', l.up && l.kind !== 'tun' && activeLink(l.site) !== l);
      l.el.classList.toggle('deg', l.up && !!l.deg);
    });
    spokes.forEach(s => {
      const up = L.filter(l => l.site === s && l.up), n = N[s];
      n.el.classList.toggle('isolated', up.length === 0);
      n.el.classList.toggle('degraded', up.length === 1);
      n.st.setAttribute('fill', up.length === 2 ? '#10b981' : up.length ? '#f59e0b' : '#ef4444');
      if (up.length < 2) issues++;
    });
    ['I1', 'I2'].forEach(k => {
      const ls = L.filter(l => l.via === k), dn = ls.filter(l => !l.up).length, dg = ls.filter(l => l.up && l.deg).length;
      N[k].st.setAttribute('fill', dn === ls.length ? '#ef4444' : dn || dg ? '#f59e0b' : '#10b981');
      N[k].el.classList.toggle('isolated', dn === ls.length);
    });
    clouds.forEach(c => {
      const up = L.find(l => l.site === c).up;
      N[c].st.setAttribute('fill', up ? '#7c3aed' : '#ef4444');
      N[c].el.classList.toggle('isolated', !up);
      if (!up) issues++;
    });
    const st = $('#topoState');
    if (st) {
      const down = L.filter(l => l.kind === 'isp1' && !l.up).length, deg = L.filter(l => l.kind === 'isp1' && l.up && l.deg).length;
      st.textContent = issues === 0 && !deg ? t('Normal state: every branch uses ISP-1, ISP-2 is on standby. Click a link or use the buttons below.', 'État normal : chaque agence utilise ISP-1, ISP-2 est en secours. Cliquez sur un lien ou utilisez les boutons.')
        : deg && !down ? t('ISP-1 is up but fails the SLA (latency over 100 ms, loss): SD-WAN steers traffic to ISP-2 even though no link is down.', 'ISP-1 est actif mais hors SLA (latence > 100 ms, pertes) : le SD-WAN bascule vers ISP-2 alors qu’aucun lien n’est coupé.')
        : t('Degraded state: affected branches run on their backup path. Restore to return to the preferred paths.', 'État dégradé : les agences touchées passent par leur chemin de secours. Rétablissez pour revenir aux chemins préférés.');
    }
    const lt = $('#liveTxt');
    const dg = L.filter(l => l.up && l.deg).length;
    lt.textContent = issues ? `${issues} ${t('degraded', 'dégradé(s)')}` : dg ? `${dg} ${t('out of SLA', 'hors SLA')}` : t('all paths up', 'tous les chemins actifs');
    lt.parentElement.style.color = issues || dg ? '#f59e0b' : '#10b981';
  };

  const toggle = (l, quiet) => {
    l.up = !l.up;
    if (!quiet) {
      const site = N[l.site].label;
      if (l.kind === 'tun') {
        log(l.up ? `${site}: ${t('IPsec SA up, BGP Established', 'SA IPsec active, BGP Established')}` : `${site}: ${t('IPsec tunnel down, BGP routes withdrawn', 'tunnel IPsec tombé, routes BGP retirées')}`, l.up ? 'ok' : 'er');
      } else {
        const other = L.find(x => x.site === l.site && x !== l);
        if (!l.up && other.up) log(`${site}: ${t('SLA failed on', 'SLA en échec sur')} ${l.name} → ${t('steered to', 'bascule vers')} ${other.name}`, 'wn');
        else if (!l.up) log(`${site}: ${t('all SD-WAN members down, site isolated', 'tous les membres SD-WAN tombés, site isolé')}`, 'er');
        else if (l.kind === 'isp1') log(`${site}: ${l.name} ${t('SLA recovered → preferred path restored', 'SLA rétabli → chemin préféré restauré')}`, 'ok');
        else log(`${site}: ${l.name} ${t('back up (standby)', 'rétabli (secours)')}`, 'ok');
      }
    }
    refresh();
  };

  $('#failIsp1').onclick = () => {
    simT = 0;
    L.filter(l => l.kind === 'isp1' && l.up).forEach(l => toggle(l, true));
    log(t('[sim] ISP-1 outage injected on all branches', '[sim] panne ISP-1 injectée sur toutes les agences'), 'er');
    log(t('[sim] first SLA probe lost (interval 500 ms)', '[sim] première sonde SLA perdue (intervalle 500 ms)'), 'wn', 0.5);
    log(t('[sim] 3rd consecutive probe lost → ISP-1 marked dead', '[sim] 3e sonde perdue d’affilée → ISP-1 déclaré mort'), 'wn', 1.0);
    spokes.forEach(s => { if (L.find(l => l.site === s && l.kind === 'isp2').up) log(`${N[s].label}: ${t('traffic steered to ISP-2', 'trafic basculé vers ISP-2')}`, 'wn'); });
    log(t('Reference: ≈1.5 s measured in the EVE-NG lab (static routes: 3–5 min)', 'Référence : ≈1,5 s mesuré dans le lab EVE-NG (routes statiques : 3–5 min)'), 'ok');
  };
  const dg = $('#degIsp1');
  if (dg) dg.onclick = () => {
    simT = 0;
    L.filter(l => l.kind === 'isp1').forEach(l => { l.up = true; l.deg = true; });
    refresh();
    log(t('[sim] ISP-1 degraded: +120 ms latency, 8 % loss', '[sim] ISP-1 dégradé : +120 ms de latence, 8 % de pertes'), 'wn');
    log(t('[sim] SLA threshold (100 ms) exceeded on 3 probes → ISP-2 preferred', '[sim] seuil SLA (100 ms) dépassé sur 3 sondes → ISP-2 préféré'), 'wn', 1.5);
  };
  $('#restore').onclick = () => { L.forEach(l => { l.up = true; l.deg = false; }); refresh(); log(t('All links restored, back on preferred paths', 'Tous les liens rétablis, retour sur les chemins préférés'), 'ok'); };

  log(t('SD-WAN overlay up: 3 spokes × 2 ISPs → HQ hub', 'Overlay SD-WAN actif : 3 agences × 2 FAI → hub HQ'), 'ok');
  log(t('BGP over IPsec established with Azure VPN GW and AWS TGW', 'BGP sur IPsec établi avec Azure VPN GW et AWS TGW'), 'in');
  refresh();

  /* SLA graph: latency of ISP-1 and ISP-2 for the selected site */
  const slaSvg = $('#slaSvg'), sel = $('#slaSite');
  const W = 400, H = 56, MAXMS = 160, PTS = 60, THR = 100;
  const p1 = mk('polyline', { class: 'l1' }, slaSvg), p2 = mk('polyline', { class: 'l2' }, slaSvg);
  mk('line', { x1: 0, x2: W, y1: H - THR / MAXMS * H, y2: H - THR / MAXMS * H, class: 'thr' }, slaSvg);
  const series = {}; spokes.forEach(s => (series[s] = { a: Array(PTS).fill(null), b: Array(PTS).fill(null) }));
  const base = { A: [28, 41], B: [33, 47], C: [46, 58] };
  const sample = (s, k) => {
    const l = L.find(x => x.site === s && x.kind === (k ? 'isp2' : 'isp1'));
    if (!l.up) return MAXMS; // probe timeout drawn at the top
    if (l.deg) return 118 + Math.random() * 28;
    return base[s][k] + Math.random() * 9 - 3 + (Math.random() < .04 ? 25 : 0);
  };
  const pts = arr => arr.map((v, i) => v == null ? null : `${(i / (PTS - 1) * W).toFixed(1)},${(H - Math.min(v, MAXMS) / MAXMS * H + 1).toFixed(1)}`).filter(Boolean).join(' ');
  const draw = () => {
    const s = sel.value, sr = series[s];
    p1.setAttribute('points', pts(sr.a)); p2.setAttribute('points', pts(sr.b));
    const la = sr.a[PTS - 1], lb = sr.b[PTS - 1];
    $('#slaV1').textContent = la == null ? '—' : la >= MAXMS ? t('timeout', 'perte') : la.toFixed(0) + ' ms';
    $('#slaV2').textContent = lb == null ? '—' : lb >= MAXMS ? t('timeout', 'perte') : lb.toFixed(0) + ' ms';
  };
  const tickSla = () => { spokes.forEach(s => { const sr = series[s]; sr.a.push(sample(s, 0)); sr.a.shift(); sr.b.push(sample(s, 1)); sr.b.shift(); }); draw(); };
  for (let i = 0; i < PTS; i++) tickSla();
  sel.addEventListener('change', draw);
  if (!reduce) setInterval(() => { if (!document.hidden && onScreen) tickSla(); }, 500);

  /* packets */
  const place = f => {
    const l = activeLink(f.site);
    if (!l) { f.el.style.opacity = 0; return; }
    f.el.style.opacity = 1;
    const p = f.dir > 0 ? f.t : 1 - f.t, pt = l.el.getPointAtLength(p * l.len);
    f.el.setAttribute('cx', pt.x); f.el.setAttribute('cy', pt.y);
  };
  let onScreen = true;
  if ('IntersectionObserver' in window) new IntersectionObserver(es => { onScreen = es[0].isIntersecting; }).observe(svg);
  if (reduce) flows.forEach(place);
  else {
    let last = performance.now();
    const tick = now => {
      const dt = Math.min(.05, (now - last) / 1000); last = now;
      if (!document.hidden && onScreen) flows.forEach(f => { f.t = (f.t + dt * f.speed) % 1; place(f); });
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }
})();

/* Full-screen mode for the demo (Fullscreen API, with a CSS fallback for iPhone) */
(() => {
  const fig = document.getElementById('topoFig'), btn = document.getElementById('fsBtn');
  if (!fig || !btn) return;
  const FR = document.documentElement.lang === 'fr';
  const label = btn.querySelector('span');
  const native = !!(fig.requestFullscreen || fig.webkitRequestFullscreen);
  const isFull = () => !!(document.fullscreenElement || document.webkitFullscreenElement) || fig.classList.contains('is-full');
  const sync = () => {
    const on = isFull();
    fig.classList.toggle('full-on', on);
    btn.setAttribute('aria-pressed', on);
    label.textContent = on ? (FR ? 'Quitter' : 'Exit') : (FR ? 'Plein écran' : 'Full screen');
    btn.title = btn.getAttribute('aria-label') ;
    document.body.style.overflow = fig.classList.contains('is-full') ? 'hidden' : '';
  };
  const enter = () => {
    if (native) (fig.requestFullscreen || fig.webkitRequestFullscreen).call(fig).catch?.(() => { fig.classList.add('is-full'); sync(); });
    else { fig.classList.add('is-full'); sync(); }
  };
  const exit = () => {
    if (document.fullscreenElement || document.webkitFullscreenElement) (document.exitFullscreen || document.webkitExitFullscreen).call(document);
    fig.classList.remove('is-full'); sync();
  };
  btn.addEventListener('click', () => (isFull() ? exit() : enter()));
  document.addEventListener('fullscreenchange', sync);
  document.addEventListener('webkitfullscreenchange', sync);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && fig.classList.contains('is-full')) exit(); });
})();
