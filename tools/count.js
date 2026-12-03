// ── Episode 8 · "What Happened to Zenith and RCA? The Last TVs Made in America" — the countdown ──────────────────────
// Series look kept (dark warm ground, Plex, Source Serif italic quotes, red only for dates and numbers, 47 px captions, mono source tags).
// This episode's motion graphics: number cards that switch on like a picture tube (dot → line → raster) and tick down from the last number;
// a row of 31 small TV sets that go dark as makers leave; a corner counter; a schematic map of the towns and the moves south;
// the Space Command's sound rings; then-and-now aerial wipes; the 1986 opinion with the Court's sentence marked; the digital signal.

function polyLen(P) { let L = 0; for (let i = 1; i < P.length; i++) L += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); return L; }
function yearChip(y, X, Y, a = 1, al = 'left', label) {
  x.save(); x.globalAlpha *= a; const s = String(y), w = measure(s, { s: 44, f: 'Mono', w: 600 }) + 36, X0 = al === 'right' ? X - w : X;
  shade(X0, Y - 50, w, 64, .82); x.fillStyle = C.red; x.fillRect(X0, Y - 50, 5, 64); txt(s, X0 + 20, Y, { s: 44, f: 'Mono', w: 600, c: C.cream, id: 'yc' + s });
  if (label) txt(label, al === 'right' ? X0 + w : X0, Y + 34, { s: 18, f: 'Mono', w: 600, ls: 2, c: C.cream, al, sh: 'rgba(0,0,0,.95)' });
  x.restore();
}
function outline(poly, k, o = {}) {   // a dashed red outline of a plant
  if (!poly || k <= 0) return; x.save(); x.globalAlpha *= o.a ?? 1; x.strokeStyle = C.red; x.lineWidth = o.lw || 4; x.setLineDash([16, 10]); x.lineDashOffset = -NOW * 20;
  x.shadowColor = 'rgba(0,0,0,.9)'; x.shadowBlur = 8; const P = poly.concat([poly[0]]), L = polyLen(P);
  x.beginPath(); x.moveTo(P[0][0], P[0][1]); let left = L * k;
  for (let i = 1; i < P.length && left > 0; i++) { const sl = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]), kk = Math.min(1, left / sl); x.lineTo(lerp(P[i - 1][0], P[i][0], kk), lerp(P[i - 1][1], P[i][1], kk)); left -= sl; }
  x.stroke(); x.restore();
  if (o.label && k >= 1) { const cx = poly.reduce((a, p) => a + p[0], 0) / poly.length, top = Math.min(...poly.map(p => p[1]));
    txt(o.label, cx, top - 18, { s: 24, f: 'Mono', w: 600, ls: 3, c: C.cream, al: 'center', sh: 'rgba(0,0,0,.95)', a: o.la ?? 1, id: 'ol' }); }
}

// ── the picture tube switching on: a bright dot, a line, then the raster opens (also the number cards' entrance) ──
function crtOn(k, X, Y, w, h, fn) {   // k: 0..1 over ~0.9 s; fn draws the content into the opened area
  if (k <= 0) return;
  const dot = seg(k, 0, .22), line = seg(k, .18, .45), open = eio(seg(k, .42, 1));
  x.save(); x.beginPath(); x.rect(X, Y + h / 2 - (h / 2) * open - 2, w, h * open + 4); x.clip(); if (open > 0) fn(); x.restore();
  if (open < 1) {   // the glowing line / dot
    const lw = lerp(6, w, eo(line)), gl = (1 - open) * (line > 0 ? 1 : dot);
    x.save(); x.globalCompositeOperation = 'lighter'; const cx = X + w / 2, cy = Y + h / 2;
    const g = x.createRadialGradient(cx, cy, 0, cx, cy, Math.max(40, lw / 2)); g.addColorStop(0, `rgba(255,250,235,${.9 * gl})`); g.addColorStop(1, 'rgba(255,250,235,0)');
    x.fillStyle = g; x.fillRect(cx - lw / 2 - 40, cy - 40, lw + 80, 80);
    x.fillStyle = `rgba(255,252,240,${gl})`; x.fillRect(cx - lw / 2, cy - lerp(3, 1.5, line) * (1 + 6 * open), lw, lerp(6, 3, line) * (1 + 6 * open)); x.restore();
  }
}
function scan(X, Y, w, h, a = .1) {   // faint scan lines
  x.save(); x.globalAlpha = a; x.fillStyle = '#000'; for (let yy = Y; yy < Y + h; yy += 4) x.fillRect(X, yy, w, 2); x.restore();
}

// ── a small TV set icon (the 31): cabinet, screen; lit = cream screen glow, dark = brown ──
function tvIcon(X, Y, s, lit, a = 1) {
  x.save(); x.globalAlpha *= a; x.translate(X, Y); x.scale(s, s);
  x.fillStyle = lit ? '#5a4330' : '#2a221b'; rr(-22, -18, 44, 32, 4); x.fill();
  x.strokeStyle = lit ? '#b9a98c' : '#3B3229'; x.lineWidth = 1.5 / s; x.stroke();
  x.fillStyle = lit ? '#efe2c4' : '#15110D'; rr(-17, -14, 26, 22, 5); x.fill();
  if (lit) { const g = x.createRadialGradient(-4, -3, 1, -4, -3, 22); g.addColorStop(0, 'rgba(255,248,230,.65)'); g.addColorStop(1, 'rgba(255,248,230,0)'); x.fillStyle = g; x.fillRect(-30, -26, 52, 46); }
  x.fillStyle = lit ? '#b9a98c' : '#3B3229'; x.beginPath(); x.arc(15, -8, 2.6, 0, 7); x.fill(); x.beginPath(); x.arc(15, 0, 2.6, 0, 7); x.fill();
  hair(-14, 14, -18, 22, lit ? '#8a7656' : '#3B3229', 2 / s); hair(14, 14, 18, 22, lit ? '#8a7656' : '#3B3229', 2 / s);
  x.restore();
}
function tvRow(n, from, k, X, Y, cols, sp, s = 1, a = 1) {   // 31 sets; 'from' were lit before, n are lit after (k = 0..1 progress of going dark)
  for (let i = 0; i < 31; i++) {
    const c = i % cols, r = Math.floor(i / cols), px = X + c * sp, py = Y + r * sp * .82;
    const goingDark = i >= n && i < from, kk = goingDark ? seg(k, (i - n) / Math.max(1, from - n) * .7, (i - n) / Math.max(1, from - n) * .7 + .3) : 0;
    const lit = i < n || (goingDark && kk < .5);
    let aa = a; if (goingDark) aa *= kk < .5 ? 1 : lerp(1, .55, (kk - .5) * 2);
    tvIcon(px, py, s, lit, i < from || i < n ? aa : a * .55);
    if (goingDark && kk > 0 && kk < 1) { x.save(); x.globalAlpha = (1 - kk) * .8; x.fillStyle = '#fffaf0'; x.fillRect(px - 17 * s, py - 1.5, 26 * s * (1 - kk), 3); x.restore(); }   // the picture collapsing
  }
}

// ── the number card ──
function sCount(t, s) {
  const l = t - s.t0, from = s.from ?? s.n, n = s.n;
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.05, 1.12, LK(t, s)), grade: s.grade || 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .86); }
  const on = seg(l, .05, .95), tick = seg(l, 1.0, 1.0 + (s.tick ?? 1.6));
  const v = Math.round(lerp(from, n, eo(tick))), str = String(v);
  crtOn(on, 360, 170, 1200, 560, () => {
    x.fillStyle = '#0c0907'; x.fillRect(360, 170, 1200, 560);
    const g = x.createRadialGradient(960, 450, 50, 960, 450, 640); g.addColorStop(0, 'rgba(255,240,210,.07)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(360, 170, 1200, 560);
    txt(str, 960, 610, { s: 400, w: 700, c: '#FBF6EA', al: 'center', sh: 'rgba(255,240,210,.35)', sb: 30, id: 'num' });
    scan(360, 170, 1200, 560, .14);
  });
  if (on >= 1) { x.save(); x.strokeStyle = C.line; x.lineWidth = 2; x.strokeRect(360.5, 170.5, 1199, 559); x.restore(); }
  const kl = seg(l, 1.0, 1.6);
  txt('AMERICAN COMPANIES MAKING TVs', 960, 790, { s: 24, f: 'Mono', w: 600, ls: 5, c: C.dim, al: 'center', a: kl, id: 'cl' });
  if (s.place) txt(s.place, 960, 846, { s: 40, w: 500, c: C.cream, al: 'center', a: seg(l, 1.4, 2.0), id: 'cp' });
  if (s.years) txt(s.years, 960, 892, { s: 28, f: 'Mono', w: 600, c: C.red, al: 'center', a: seg(l, 1.7, 2.3), id: 'cy' });
  tvRow(n, from, tick, 960 - 15 * 34 + 17, 64, 31, 34, .62, seg(l, .6, 1.2) * .9);
  srcTag(s.tag, 60, 1000, seg(l, 1.6, 2.2));
}
// the corner counter during chapters
function counter(s, t) {
  if (s.cnt == null || ['count', 'title', 'end'].includes(s.type)) return;
  const k = 1; x.save(); x.globalAlpha = .92; shade(W - 300, 24, 276, 58, .82); x.fillStyle = C.red; x.fillRect(W - 300, 24, 4, 58);
  txt(String(s.cnt), W - 280, 70, { s: 42, f: 'Mono', w: 600, c: C.cream });
  txt('AMERICAN', W - 200, 48, { s: 15, f: 'Mono', w: 600, ls: 2, c: C.dim }); txt('TV MAKERS', W - 200, 70, { s: 15, f: 'Mono', w: 600, ls: 2, c: C.dim }); x.restore();
}

// ── the 31 as a grid with names: the ones that left go dark, their names listed ──
function sGrid(t, s) {
  const l = t - s.t0, k = seg(l, AT(s, s.at ?? .8) - s.t0, AT(s, s.at ?? .8) - s.t0 + (s.dur ?? 2.4));
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.04, 1.1, LK(t, s)), grade: s.grade || 'b' }); shade(0, 0, W, H, .84); }
  const cols = 8, sp = 150, X = s.names ? 230 : 960 - (cols - 1) * sp / 2, Y = 250;
  tvRow(s.n, s.from ?? s.n, k, X, Y, cols, sp, 2.3, seg(l, 0, .5));
  const v = Math.round(lerp(s.from ?? s.n, s.n, eo(k)));
  txt(String(v), s.names ? 1500 : 960, s.names ? 330 : 800, { s: 150, f: 'Mono', w: 600, c: C.red, al: 'center', sh: 'rgba(0,0,0,.9)', id: 'gv' });
  txt(s.label || 'AMERICAN TV MAKERS', s.names ? 1500 : 960, s.names ? 380 : 850, { s: 22, f: 'Mono', w: 600, ls: 4, c: C.cream, al: 'center', a: seg(l, .3, .8) });
  if (s.names) s.names.forEach((nm, i) => { const kk = seg(l, AT(s, s.namesAt ?? 1.2) - s.t0 + i * .32, AT(s, s.namesAt ?? 1.2) - s.t0 + i * .32 + .4);
    if (kk > 0) { txt(nm, 1330, 470 + i * 46, { s: 30, w: 500, c: C.cream, a: kk, id: 'gn' + i }); x.save(); x.globalAlpha = kk; hair(1328, 470 + i * 46 - 10, 1328 + measure(nm, { s: 30, w: 500 }) * eo(seg(l, AT(s, s.namesAt ?? 1.2) - s.t0 + i * .32 + .3, AT(s, s.namesAt ?? 1.2) - s.t0 + i * .32 + .7)), 470 + i * 46 - 10, C.red, 3); x.restore(); } });
  if (s.foot) txt(s.foot, s.names ? 1330 : 960, s.names ? 470 + s.names.length * 46 + 30 : 900, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.dim, al: s.names ? 'left' : 'center', a: seg(l, 2, 2.6) });
  srcTag(s.tag || 'COUNT: IEEE SPECTRUM, "THE DAY THE U.S. TV INDUSTRY DIED"', 60, 60, .8); items(t, s, s.items);
}

// ── a schematic map of the towns (equirectangular, no outlines but the U.S.–Mexico border) ──
const MAPV = { lon0: -110, lon1: -80, lat0: 23, lat1: 45 };   // default view
function mxy(lon, lat, v) { v = v || MAPV; return [lerp(160, 1760, (lon - v.lon0) / (v.lon1 - v.lon0)), lerp(980, 100, (lat - v.lat0) / (v.lat1 - v.lat0))]; }
const BORDER = [[-117.1, 32.53], [-114.72, 32.72], [-111.07, 31.33], [-108.21, 31.33], [-108.21, 31.78], [-106.53, 31.78], [-106.2, 31.45], [-104.9, 30.6], [-104.4, 29.55],
  [-103.1, 28.97], [-102.4, 29.76], [-101.4, 29.77], [-100.5, 28.7], [-99.5, 27.5], [-99.1, 26.4], [-98.3, 26.1], [-97.15, 25.95]];
const PLACES = { chicago: [-87.63, 41.88, 'CHICAGO'], melrose: [-87.86, 41.9, 'MELROSE PARK'], bloomington: [-86.53, 39.17, 'BLOOMINGTON'], springfield: [-93.29, 37.21, 'SPRINGFIELD'],
  memphis: [-90.05, 35.15, 'MEMPHIS'], juarez: [-106.42, 31.69, 'JUÁREZ'], reynosa: [-98.3, 26.08, 'REYNOSA'], matamoros: [-97.5, 25.87, 'MATAMOROS'], mcallen: [-98.23, 26.2, 'McALLEN'],
  glenview: [-87.79, 42.07, 'GLENVIEW'], camden: [-75.12, 39.93, 'CAMDEN'], washington: [-77.04, 38.9, 'WASHINGTON'] };
function sMap(t, s) {
  const l = t - s.t0, v = s.view || MAPV;
  x.save(); x.strokeStyle = 'rgba(174,159,134,.12)'; x.lineWidth = 1;
  for (let lo = Math.ceil(v.lon0 / 5) * 5; lo <= v.lon1; lo += 5) { const a = mxy(lo, v.lat0, v), b = mxy(lo, v.lat1, v); hair(a[0], a[1], b[0], b[1], 'rgba(174,159,134,.10)', 1); }
  for (let la = Math.ceil(v.lat0 / 5) * 5; la <= v.lat1; la += 5) { const a = mxy(v.lon0, la, v), b = mxy(v.lon1, la, v); hair(a[0], a[1], b[0], b[1], 'rgba(174,159,134,.10)', 1); }
  x.restore();
  // the border
  const kb = seg(l, .1, 1.2); if (s.border !== false) { x.save(); x.strokeStyle = C.dim; x.lineWidth = 2.5; x.setLineDash([10, 8]); x.beginPath();
    const P = BORDER.map(p => mxy(p[0], p[1], v)), L = polyLen(P); let left = L * kb; x.moveTo(P[0][0], P[0][1]);
    for (let i = 1; i < P.length && left > 0; i++) { const sl = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]), kk = Math.min(1, left / sl); x.lineTo(lerp(P[i - 1][0], P[i][0], kk), lerp(P[i - 1][1], P[i][1], kk)); left -= sl; }
    x.stroke(); x.restore(); const lb = mxy(-103.5, 30.4, v); txt('UNITED STATES', lb[0] + 40, lb[1] - 40, { s: 20, f: 'Mono', w: 600, ls: 6, c: C.faint, a: kb });
    txt('MEXICO', lb[0] - 40, lb[1] + 60, { s: 20, f: 'Mono', w: 600, ls: 6, c: C.faint, a: kb }); }
  // places
  (s.places || []).forEach((p, i) => { const P = PLACES[p.id] || p, [px, py] = mxy(P[0], P[1], v), a0 = AT(s, p.at ?? (.4 + i * .3)) - s.t0, k = seg(l, a0, a0 + .5); if (k <= 0) return;
    const r = 9 + 26 * (1 - eo(seg(l, a0, a0 + .9))); x.save(); x.globalAlpha = k; x.fillStyle = p.c === 'dim' ? C.dim : C.red;
    x.beginPath(); x.arc(px, py, 9, 0, 7); x.fill(); x.strokeStyle = p.c === 'dim' ? C.dim : C.red; x.lineWidth = 2; x.globalAlpha = k * (1 - seg(l, a0, a0 + .9)); x.beginPath(); x.arc(px, py, r, 0, 7); x.stroke(); x.restore();
    txt(p.label || P[2], px + (p.al === 'right' ? -20 : 20), py + 8 + (p.dy || 0), { s: p.s || 28, f: 'Mono', w: 600, ls: 2, c: C.cream, al: p.al || 'left', a: k, sh: 'rgba(0,0,0,.95)', id: 'mp' + i });
    if (p.sub) txt(p.sub, px + (p.al === 'right' ? -20 : 20), py + 40 + (p.dy || 0), { s: 20, f: 'Mono', w: 600, c: C.red, al: p.al || 'left', a: k, id: 'ms' + i }); });
  // moves: dashed arcs from → to
  (s.moves || []).forEach((m, i) => { const A_ = PLACES[m.from] || m.from, B_ = PLACES[m.to] || m.to, a0 = AT(s, m.at ?? 1.2) - s.t0, k = eio(seg(l, a0, a0 + (m.dur || 1.6)));
    const A = mxy(A_[0], A_[1], v), B = m.off ? [m.off[0], m.off[1]] : mxy(B_[0], B_[1], v);
    route(A, B, k, { bend: m.bend ?? .2, lw: 4, head: (a, b) => { x.save(); x.fillStyle = C.red; x.beginPath(); x.arc(a, b, 7, 0, 7); x.fill(); x.restore(); } });
    if (m.label && k > .6) { const Q = arcPath(A, B, m.bend ?? .2)(.5); txt(m.label, Q[0] + (m.lx || 0), Q[1] + (m.ly || -18), { s: 26, f: 'Mono', w: 600, c: C.red, al: 'center', a: seg(k, .6, 1), sh: 'rgba(0,0,0,.95)', id: 'mv' + i }); }
    if (m.off && k >= 1 && m.offLabel) txt(m.offLabel, B[0] - 10, B[1] - 20, { s: 26, f: 'Mono', w: 600, c: C.cream, al: 'right', sh: 'rgba(0,0,0,.95)' }); });
  if (s.title) txt(s.title, 60, 80, { s: 24, f: 'Mono', w: 600, ls: 4, c: C.dim, a: seg(l, .2, .8) });
  items(t, s, s.items);
}

// ── Space Command: the sound rings over the remote ──
function rings(X, Y, t, a0, o = {}) { const l = t - a0; if (l < 0) return;
  for (let i = 0; i < 5; i++) { const ph = ((l * (o.rate || .9)) + i / 5) % 1, r = 20 + ph * (o.R || 420);
    x.save(); x.globalAlpha = (1 - ph) * .7 * seg(l, 0, .5); x.strokeStyle = C.cream; x.lineWidth = 3; x.beginPath(); x.arc(X, Y, r, (o.a0 ?? -.9), (o.a1 ?? .9)); x.stroke(); x.restore(); }
  if (o.label) txt(o.label, X + (o.lx || 60), Y + (o.ly || -170), { s: 26, f: 'Mono', w: 600, ls: 2, c: C.cream, sh: 'rgba(0,0,0,.95)', a: seg(l, .3, .8) });
}

// ── digital signal: eight levels, a stream of symbols ──
function sSignal(t, s) {
  const l = t - s.t0;
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.0, 1.08, LK(t, s)), fx: s.fx, fy: s.fy, grade: 'm' }); shade(0, 0, W, H, .55); }
  const X0 = 140, X1 = 1780, Y = 620, hgt = 300, R = rnd(11), N = 96, kk = seg(l, .5, 3.5);
  for (let lv = 0; lv < 8; lv++) { const yy = Y - hgt / 2 + lv * hgt / 7; hair(X0, yy, X1, yy, 'rgba(174,159,134,.16)', 1); }
  const shift = l * 6; x.save(); x.strokeStyle = C.red; x.lineWidth = 4; x.shadowColor = 'rgba(229,81,47,.6)'; x.shadowBlur = 10; x.beginPath();
  for (let i = 0; i < N; i++) { const lvl = Math.floor(rnd(1000 + Math.floor(i + shift))() * 8), xx = lerp(X0, X1, (i - (shift % 1)) / (N - 1)); if (xx > lerp(X0, X1, kk)) break;
    const yy = Y - hgt / 2 + lvl * hgt / 7; if (i === 0) x.moveTo(Math.max(X0, xx), yy); else x.lineTo(xx, yy); x.lineTo(xx + (X1 - X0) / (N - 1), yy); }
  x.stroke(); x.restore();
  txt(s.head || '8 LEVELS · ONE SYMBOL AT A TIME', X0, Y - hgt / 2 - 40, { s: 22, f: 'Mono', w: 600, ls: 4, c: C.cream, a: seg(l, .3, .9) });
  srcTag(s.tag, 60, 60, .85); items(t, s, s.items);
}

// ── scenes kept from the series engine ──
function sThenNow(t, s) {   // THEN → NOW, same ground; wipe from left to right, then hold on NOW
  const l = t - s.t0, A = s.a, B = s.b, cam = camAt(s, t);
  const w0 = AT(s, s.wipe ?? -.35) - s.t0, wd = s.wipeDur || 2.6, k = eio(seg(l, w0, w0 + wd)), wx = k * W;
  withCam(cam, () => {
    cover(IM[A.img], 0, 0, W, H, { grade: A.grade || 'b', still: 1 });
    if (s.lines) s.lines.forEach(L => outline(L.poly, seg(l, AT(s, L.at) - s.t0, AT(s, L.at) - s.t0 + 1.4), L));
    if (k > 0) { x.save(); x.beginPath(); x.rect(0, 0, wx, H); x.clip(); cover(IM[B.img], 0, 0, W, H, { grade: B.grade || 'm', still: 1 });
      if (s.lines) s.lines.forEach(L => L.keep && outline(L.poly, 1, L)); x.restore(); }
  });
  if (k > 0 && k < 1) { x.save(); x.shadowColor = 'rgba(0,0,0,.9)'; x.shadowBlur = 14; hair(wx, 0, wx, H, C.cream, 4); x.restore(); }
  yearChip(A.year, 60, 150, 1 - seg(k, .85, 1), 'left', A.label); if (k > 0) yearChip(B.year, W - 60, 150, seg(k, .05, .3), 'right', B.label);
  srcTag(k < .5 ? A.tag : B.tag, 60, 50, .85); items(t, s, s.items);
}
function sLapse(t, s) {   // many years of the same ground, one after another, with a ticking year
  const l = t - s.t0, F = s.frames, cam = camAt(s, t), per = s.per || 1.3, st = AT(s, s.start ?? .3) - s.t0;
  const pos = clamp((l - st) / per, 0, F.length - 1), i = Math.floor(pos), f = pos - i, hold = s.fade ?? .35, kk = clamp((f - (1 - hold)) / hold);
  withCam(cam, () => {
    cover(IM[F[i].img], 0, 0, W, H, { grade: F[i].grade || 'b', still: 1 });
    if (kk > 0 && F[i + 1]) { x.save(); x.globalAlpha = kk; cover(IM[F[i + 1].img], 0, 0, W, H, { grade: F[i + 1].grade || 'b', still: 1 }); x.restore(); }
    if (s.poly) outline(s.poly, seg(l, .4, 1.8), { label: s.polyLabel, a: .9 });
  });
  const cur = kk > .5 && F[i + 1] ? F[i + 1] : F[i];
  yearChip(cur.year, 60, 150, 1, 'left', cur.note);
  const n = F.length, sw = Math.min(140, 1500 / n), x0 = W / 2 - n * sw / 2;
  F.forEach((q, j) => { const on = q === cur; txt(String(q.year), x0 + j * sw + sw / 2, 940, { s: on ? 26 : 20, f: 'Mono', w: 600, c: on ? C.red : C.dim, al: 'center', sh: 'rgba(0,0,0,.95)' }); });
  srcTag(cur.tag || s.tag, 60, 50, .8); items(t, s, s.items);
}
function sPaper(t, s) {   // a document page: find the passage, mark the quoted lines; quote card beside
  const l = t - s.t0, P = (FILM.papers || {})[s.paper]; if (!P) return ground();
  const im = IM[s.paper]; const sc = Math.min(1500 / P.w, 860 / P.h);
  const bx = (s.hl || []).flatMap(h => P.boxes[h] || []);
  const foc = bx.length ? bx.map(b => [b[0], b[1], b[0] + b[2], b[1] + b[3]]).reduce((a, b) => [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])]) : [0, 0, P.w, P.h];
  const fcx = (foc[0] + foc[2]) / 2, fcy = (foc[1] + foc[3]) / 2, zEnd = Math.min(5, (s.card ? 820 : 1400) / ((foc[2] - foc[0]) * sc + 80), (s.card ? 640 : 700) / ((foc[3] - foc[1]) * sc + 60));
  const kz = eio(seg(l, s.zAt ?? .6, (s.zAt ?? .6) + (s.zDur ?? 2.6))), pageX = s.card ? lerp(W / 2, 520, kz) : W / 2, pageY = lerp(500, 470, kz);
  x.save(); x.translate(pageX, pageY); x.scale(lerp(1, zEnd, kz), lerp(1, zEnd, kz)); x.translate(-lerp(P.w / 2, fcx, kz) * sc, -lerp(P.h / 2, fcy, kz) * sc);
  x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 40; x.fillStyle = '#e8e0cc'; x.fillRect(0, 0, P.w * sc, P.h * sc); x.shadowBlur = 0;
  if (im) { x.filter = 'sepia(.25) contrast(1.08)'; x.drawImage(im, 0, 0, P.w * sc, P.h * sc); x.filter = 'none'; }
  const h0 = AT(s, s.hlAt ?? 2.6) - s.t0, per = s.hlPer ?? .7;
  bx.forEach((b, i) => { const k = eo(seg(l, h0 + i * per, h0 + (i + 1) * per)); if (k <= 0) return;
    x.save(); x.globalCompositeOperation = 'multiply'; x.fillStyle = 'rgba(229,81,47,.42)'; x.fillRect(b[0] * sc - 3, b[1] * sc, (b[2] * sc + 6) * k, b[3] * sc); x.restore(); });
  x.restore();
  capBand(); shade(0, 0, W, 90, .88); srcTag(s.src, 60, 58, .9);
  if (s.card) { const k = seg(l, AT(s, s.cardAt ?? 3.4) - s.t0, AT(s, s.cardAt ?? 3.4) - s.t0 + .6);
    const cw = Math.max(700, ...s.card.q.map(q => measure(q, { s: s.card.fs || 44, it: 1 }))) + 110;
    if (k > 0) quoteCard(s.card, W - cw - 50, 200, cw, k, t); }
  items(t, s, s.items);
}
function quoteCard(c, X, Y, w, k, t) {   // paper card, Source Serif italic quote, mono source
  const lines = c.q, fs = c.fs || 50, lh = fs * 1.32, h = 120 + lines.length * lh + (c.who ? 140 : 60);
  x.save(); x.globalAlpha *= clamp(k * 1.5); x.translate(0, (1 - eo(k)) * 24);
  x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 30; paperCard(X, Y, w, h, t); x.shadowBlur = 0;
  if (c.head) txt(c.head.toUpperCase(), X + 50, Y + 64, { s: 20, f: 'Mono', w: 600, ls: 2, c: C.ink2 });
  lines.forEach((ln, i) => txt(ln, X + 50, Y + 120 + i * lh + (c.head ? 20 : 0), { s: fs, it: 1, c: C.ink, id: 'q' + i }));
  if (c.who) { const yy = Y + 120 + lines.length * lh + (c.head ? 20 : 0); hair(X + 50, yy, X + 130, yy, C.red, 3);
    txt(c.who, X + 50, yy + 46, { s: 28, w: 700, c: C.ink, id: 'qw' }); if (c.role) txt(c.role, X + 50, yy + 80, { s: 17, f: 'Mono', w: 600, ls: 1, c: C.ink2 });
    if (c.src) txt(c.src.toUpperCase(), X + 50, yy + 108, { s: 15, f: 'Mono', w: 600, ls: 1, c: C.ink2 }); }
  x.restore();
}
function sCard(t, s) {   // a quote card held in silence; a dim picture (or clip) behind
  const l = t - s.t0;
  if (s.clip) { clipFrame(s.clip, 0, 0, W, H, l, { z: 1.08, grade: s.grade || 'b' }); shade(0, 0, W, H, .74); }
  else if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.06, 1.12, LK(t, s)), grade: s.grade || 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .72); }
  const lines = s.q, fs = 54, lh = 72, w = Math.max(...lines.map(q => measure(q, { s: fs, it: 1 }))) + 160, h = 150 + lines.length * lh + 150, X = (W - w) / 2, Y = (H - h) / 2 - 30;
  quoteCard({ q: lines, fs, who: s.who, role: s.role, src: s.src }, X, Y, w, seg(l, .2, .9), t);
}
function sWall(t, s) {   // photographs pinned to a board, one after another
  const l = t - s.t0, ph = s.photos, cam = camAt(s, t);
  withCam(cam, () => ph.forEach((p, i) => { const a0 = AT(s, p.at) - s.t0, k = seg(l, a0, a0 + .35); if (k <= 0) return;
    x.save(); x.translate(p.x, p.y + (1 - eo(k)) * 40); x.rotate((p.r || 0) * Math.PI / 180); x.globalAlpha = k;
    x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 24; x.fillStyle = '#efe6d2'; x.fillRect(-p.w / 2 - 14, -p.h / 2 - 14, p.w + 28, p.h + 60); x.shadowBlur = 0;
    cover(IM[p.img], -p.w / 2, -p.h / 2, p.w, p.h, { grade: p.grade || 's', still: 1, fx: p.fx, fy: p.fy });
    const f = 1 - seg(l, a0, a0 + .12); if (f > 0) { x.globalAlpha = f * .8; x.fillStyle = '#fff'; x.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); x.globalAlpha = k; }
    if (p.cap) txt(p.cap, -p.w / 2, p.h / 2 + 36, { s: 18, f: 'Mono', w: 600, ls: 1, c: C.ink2 });
    x.fillStyle = C.red; x.beginPath(); x.arc(0, -p.h / 2 - 2, 7, 0, 7); x.fill(); x.restore(); }));
  srcTag(s.tag, 60, 60, .85); items(t, s, s.items);
}
function capBand() { const gb = x.createLinearGradient(0, 930, 0, H); gb.addColorStop(0, 'rgba(21,17,13,0)'); gb.addColorStop(.45, 'rgba(21,17,13,.85)'); gb.addColorStop(1, 'rgba(21,17,13,.95)'); x.fillStyle = gb; x.fillRect(0, 930, W, 150); }
function sPage(t, s) {   // a document / advertisement on paper, tilted, slow push
  const im = IM[s.img]; if (!im) return; const cam = camAt(s, t), sc = Math.min(1500 / im.width, 900 / im.height) * (s.sc || 1);
  withCam(cam, () => { x.save(); x.translate(W / 2, 520); x.rotate((s.rot ?? -1.2) * Math.PI / 180); x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 40;
    x.fillStyle = '#e9dfc8'; x.fillRect(-im.width * sc / 2, -im.height * sc / 2, im.width * sc, im.height * sc); x.shadowBlur = 0;
    x.filter = s.nofilter ? 'none' : 'sepia(.2) contrast(1.04)'; x.drawImage(im, -im.width * sc / 2, -im.height * sc / 2, im.width * sc, im.height * sc); x.filter = 'none'; x.restore(); });
  capBand(); srcTag(s.tag, 60, 60, .85); items(t, s, s.items);
}
function portrait(img, X, Y, w, k, name, life) {
  const im = IM[img]; if (!im || k <= 0) return; const h = w * im.height / im.width;
  x.save(); x.globalAlpha *= clamp(k * 2); x.translate(0, (1 - eo(k)) * 20); x.shadowColor = 'rgba(0,0,0,.8)'; x.shadowBlur = 26;
  x.fillStyle = '#efe6d2'; x.fillRect(X - w / 2 - 14, Y - h / 2 - 14, w + 28, h + 92); x.shadowBlur = 0;
  x.filter = 'grayscale(1) sepia(.4) contrast(1.05)'; x.drawImage(im, X - w / 2, Y - h / 2, w, h); x.filter = 'none';
  txt(name, X, Y + h / 2 + 40, { s: 22, f: 'Mono', w: 600, ls: 1, c: C.ink, al: 'center', id: 'pn' }); if (life) txt(life, X, Y + h / 2 + 68, { s: 18, f: 'Mono', w: 400, c: C.ink2, al: 'center' });
  x.restore();
}
function items(t, s, list) {
  for (const it of list || []) {
    const a0 = AT(s, it.at), k = seg(t, a0, a0 + (it.dur || .5));
    if (t < a0) continue;
    switch (it.k) {
      case 'drop': drop(it.text, it.x, it.y, t, a0, { s: it.s || 80, al: it.al || 'left', c: it.c, sh: 'rgba(0,0,0,.9)', id: it.id || 'dr' }); break;
      case 'stamp': stamp(it.text, it.x, it.y, t, a0, { s: it.s || 90, rot: it.rot ?? -4, seed: it.seed || 1, id: it.id || 'st' }); break;
      case 'typed': typed(it.text, it.x, it.y, t, a0, it.dur || .8, { s: it.s || 40, c: it.c, al: it.al, id: it.id || 'ty' }); break;
      case 'txt': txt(it.text, it.x, it.y, { s: it.s || 40, w: it.w || 500, it: it.it, f: it.f, c: it.c || C.cream, al: it.al, a: k, sh: 'rgba(0,0,0,.85)', id: it.id || 'tx' }); break;
      case 'count': { const v = lerp(it.from || 0, it.to, eo(seg(t, a0, a0 + (it.dur || 1.6)))); txt((it.pre || '') + num(v, it.d || 0) + (it.post || ''), it.x, it.y, { s: it.s || 140, f: 'Mono', w: 600, c: it.c || C.red, al: it.al || 'center', sh: 'rgba(0,0,0,.9)', id: it.id || 'ct' });
        if (it.label) txt(it.label, it.x, it.y + 56, { s: 30, w: 500, al: it.al || 'center', a: seg(t, a0 + .3, a0 + .7), sh: 'rgba(0,0,0,.95)', id: (it.id || 'ct') + 'l' }); break; }
      case 'cap': capPill(it.text, it.x, it.y, k); break;
      case 'outline': { const ko = seg(t, a0, a0 + 1.4); const cam = s.cam ? camAt(s, t) : null; if (cam && !it.screen) withCam(cam, () => outline(it.poly, eio(ko), it)); else outline(it.poly, eio(ko), it); break; }
      case 'portrait': portrait(it.img, it.x, it.y, it.w || 300, seg(t, a0, a0 + .6), it.name, it.life); break;
      case 'rings': rings(it.x, it.y, t, a0, it); break;
      case 'ring': { x.save(); x.strokeStyle = C.red; x.lineWidth = 5; x.beginPath(); x.ellipse(it.x, it.y, it.r * (it.sx || 1), it.r, 0, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * eo(k)); x.stroke(); x.restore(); break; }
    }
  }
}
function sTitle(t, s) { ground(); }   // the Mill Town title clip is spliced over this at the finish
function sEnd(t, s) {
  const l = t - s.t0; if (s.clip) clipFrame(s.clip, 0, 0, W, H, l, { z: 1.04, grade: 'm' }); else cover(IM[s.img], 0, 0, W, H, { z: lerp(1, 1.05, LK(t, s)), grade: 'm' });
  shade(0, 0, W, H, lerp(.35, .9, seg(l, 3, 5)));
  const L = FILM.credits || []; L.forEach((c, i) => txt(c, W / 2, 200 + i * 48, { s: i === 0 ? 42 : 22, f: i === 0 ? 'Sans' : 'Mono', w: i === 0 ? 700 : 600, c: i === 0 ? C.cream : C.dim, al: 'center', a: seg(l, 3.5 + i * .15, 4.2 + i * .15), id: 'cr' + i }));
}
function sType(t, s) {   // big type on the ground with an optional dim picture behind
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.08, 1.16, LK(t, s)), fx: s.fx, fy: s.fy, grade: s.grade }); shade(0, 0, W, H, s.dim ?? .78); }
  const n = s.lines.length, y0 = 540 - (n - 1) * 70, b0 = AT(s, s.at ?? .1);
  s.lines.forEach((ln, i) => drop(ln, W / 2, y0 + i * 140, t, b0 + i * (s.step ?? .5), { s: s.s || 110, al: 'center', id: 'ty' + i, c: i === s.redLine ? C.red : C.cream }));
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}
function sAer(t, s) {   // an aligned aerial, full frame, camera move
  const cam = camAt(s, t); withCam(cam, () => cover(IM[s.img], 0, 0, W, H, { grade: s.grade || 'b', still: 1 }));
  if (s.cap) capPill(s.cap, 60, 1000); srcTag(s.tag, 60, 50, .85); items(t, s, s.items);
}
function sTube(t, s) {   // the warm-up: a film clip of the picture opening inside a CRT, or a still switching on in a TV-shaped frame
  const l = t - s.t0, Wd = 1240, Hd = 900, X = (W - Wd) / 2, Y = 60, onT = AT(s, s.on ?? .2) - s.t0;
  if (s.pre && l < onT) {   // first the set in its room (a film clip), then we go into the screen as it switches on
    clipFrame(s.pre, 0, 0, W, H, l, { z: lerp(1, 1.12, seg(l, 0, onT)), grade: 'm' }); const kd = seg(l, onT - .7, onT); if (kd > 0) shade(0, 0, W, H, kd);
    srcTag(s.preTag, 60, 1000, .8); return; }
  x.save(); x.fillStyle = '#2b2018'; rr(X - 40, Y - 30, Wd + 80, Hd + 60, 40); x.fill(); x.restore();
  crtOn(seg(l, AT(s, s.on ?? .2) - s.t0, AT(s, s.on ?? .2) - s.t0 + (s.onDur || 2.4)), X, Y, Wd, Hd, () => {
    x.save(); rr(X, Y, Wd, Hd, 70); x.clip();
    if (s.clip) clipFrame(s.clip, X, Y, Wd, Hd, l, { z: 1.0, grade: s.grade || 'b' }); else cover(IM[s.img], X, Y, Wd, Hd, { grade: s.grade || 'b', z: lerp(1, 1.05, LK(t, s)) });
    scan(X, Y, Wd, Hd, .12); const v = x.createRadialGradient(W / 2, Y + Hd / 2, 200, W / 2, Y + Hd / 2, 760); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.6)'); x.fillStyle = v; x.fillRect(X, Y, Wd, Hd); x.restore();
  });
  srcTag(s.tag, 60, 1000, .8); items(t, s, s.items);
}
const SCN = { aer: sAer, hero: sHero, pair: sPair, clip: sClip, thennow: sThenNow, lapse: sLapse, paper: sPaper, card: sCard, wall: sWall, page: sPage,
  title: sTitle, end: sEnd, type: sType, count: sCount, grid: sGrid, map: sMap, signal: sSignal, tube: sTube };

// ── frame ───────────────────────────────────────────────────────────────────────────────────────────────
function drawScene(s, t) { ERA = s.era || 'm'; ground(); (SCN[s.type] || ground)(t, s); }
function render(t) {
  NOW = t; x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.filter = 'none'; ground();
  const i = FILM.scenes.findIndex(s => t >= s.t0 && t < s.t1), s = FILM.scenes[i] || FILM.scenes[FILM.scenes.length - 1]; if (!s) return;
  const p = FILM.scenes[i - 1];
  if (p && s.xf && t < s.t0 + s.xf) { drawScene(p, t); const k = seg(t, s.t0, s.t0 + s.xf); x.save(); x.globalAlpha = k; drawScene(s, t); x.restore(); }
  else drawScene(s, t);
  counter(s, t);
  // dim into each number card
  const nx = FILM.scenes[i + 1]; if (nx && nx.type === 'count' && t > s.t1 - .8) { const k = eio(seg(t, s.t1 - .8, s.t1)); x.save(); x.globalAlpha = k * .95; x.fillStyle = C.bg; x.fillRect(0, 0, W, H); x.restore(); }
  subs(t);
}
window.render = render;
window.TEXTS = t => { REC = []; render(t); const r = REC; REC = null; return r; };
(async () => {
  await Promise.all(['400 40px Sans', '500 40px Sans', '700 40px Sans', '400 40px Mono', '600 40px Mono', 'italic 400 40px SerifI'].map(f => document.fonts.load(f)));
  try { FILM = await (await fetch('film.json')).json(); } catch (e) { console.warn('no film.json'); }
  SIZES = await (await fetch('assets/sizes.json')).json(); CLIPN = await (await fetch('assets/clips.json')).json();
  SPECK = makeSpeck(); makeGrain();
  const names = new Set(); JSON.stringify(FILM, (k, v) => { if (typeof v === 'string' && /^[a-z0-9_]+$/.test(v) && v.length > 2) names.add(v); return v; });
  const L = [];
  for (const n of names) {
    if (SIZES[n]) L.push(load(`assets/${n}.jpg`).then(im => { if (im) { im._n = n; IM[n] = im; } }));
    if (CLIPN[n]) { CLIP[n] = []; for (let i = 1; i <= CLIPN[n]; i++) L.push(load(`assets/film/${n}/${String(i).padStart(3, '0')}.jpg`).then(im => { CLIP[n][i - 1] = im; })); }
  }
  await Promise.all(L);
  window.DUR = FILM.dur; window.READY = true; render(0);
})();
</script></body></html>
