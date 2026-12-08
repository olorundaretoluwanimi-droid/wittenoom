// ── this episode's motion graphics: Wittenoom, "three advertisements and a warning sign" ──
// Chapter years are painted boards nailed to a corrugated-iron wall (a rail of small boards below marks the three "signs").
// The blue fibres: a drift of fine blue-grey strands over the pictures, "what was in the air", thicker as the years go on.
// The advertisement frame (used three times), the route map, the contract slips, the 1961 census in dots, the warnings timeline,
// the company split, the town wound down on its own topographic map, and the declared area on Banjima Country.
function fibres(amt, X = 0, Y = 0, w = W, h = H, seed = 7) {   // fine curved strands drifting slowly; deterministic in NOW
  if (!amt || amt <= 0) return; const R = rnd(seed), n = Math.floor(amt * 160 * (w * h) / (W * H)); x.save(); x.beginPath(); x.rect(X, Y, w, h); x.clip(); x.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const sp = .4 + R(), ph = R() * 6.28, L = 14 + R() * 60, px = X + ((R() * w + NOW * 9 * sp) % w), py = Y + ((R() * h + Math.sin(NOW * .3 * sp + ph) * 30 + NOW * 4 * sp) % h);
    const an = ph + NOW * .25 * sp, bend = (R() - .5) * L * .6, a = (.18 + R() * .35) * clamp(amt * 1.6);
    x.strokeStyle = `rgba(${150 + R() * 40 | 0},${172 + R() * 30 | 0},${205 + R() * 30 | 0},${a})`; x.lineWidth = .6 + R() * 1.1;
    const dx = Math.cos(an) * L / 2, dy = Math.sin(an) * L / 2; x.beginPath(); x.moveTo(px - dx, py - dy); x.quadraticCurveTo(px - dy * bend / L, py + dx * bend / L, px + dx, py + dy); x.stroke();
  }
  x.globalAlpha = clamp(amt) * .08; x.fillStyle = '#7f95ad'; x.fillRect(X, Y, w, h); x.restore();
}
function iron(seed = 3) {   // a corrugated-iron wall, a little rust
  const g = x.createLinearGradient(0, 0, 44, 0); g.addColorStop(0, '#2b2a27'); g.addColorStop(.5, '#46443e'); g.addColorStop(1, '#2b2a27');
  x.save(); x.fillStyle = g; x.translate(-((NOW * 2) % 44), 0); x.fillRect(0, 0, W + 44, H); x.restore();
  const R = rnd(seed); x.save(); for (let i = 0; i < 14; i++) { const cx = R() * W, cy = R() * H, r = 60 + R() * 220, rg = x.createRadialGradient(cx, cy, 0, cx, cy, r);
    rg.addColorStop(0, 'rgba(120,62,28,.28)'); rg.addColorStop(1, 'rgba(120,62,28,0)'); x.fillStyle = rg; x.fillRect(cx - r, cy - r, r * 2, r * 2); } x.restore();
  for (let y = 0; y < H; y += 360) hair(0, y + 20, W, y + 20, 'rgba(0,0,0,.35)', 3);
}
function board(X, Y, w, h, k, rot = 0, fill = C.paper) {   // a painted board, nailed at the corners as it lands
  x.save(); x.translate(X + w / 2, Y + h / 2 - (1 - eback(k)) * 60); x.rotate(rot * Math.PI / 180); x.globalAlpha *= clamp(k * 3);
  x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 36; x.shadowOffsetY = 10; x.fillStyle = fill; x.fillRect(-w / 2, -h / 2, w, h); x.shadowBlur = 0; x.shadowOffsetY = 0;
  x.globalAlpha *= .12; x.globalCompositeOperation = 'multiply'; x.fillStyle = GRAIN[2]; x.fillRect(-w / 2, -h / 2, w, h); x.restore();
}
const RAIL = ['BEFORE', '1937', '1950', '1951', '1961', '1966', '1969', '1988', '2022', 'NOW'], SIGNS = { 2: 'FIRST AD', 6: 'SECOND AD', 9: 'THE SIGN' };
const FIB = [0, .05, .3, .5, .7, .8, .55, .45, .4, .4];
function sTag(t, s) {   // chapter card: the year is painted on a board and nailed to the iron
  const l = t - s.t0, k = seg(l, .2, .7); iron(s.idx + 2); shade(0, 0, W, H, .45);
  const v = x.createRadialGradient(W / 2, 420, 200, W / 2, 420, 1000); v.addColorStop(0, 'rgba(20,19,17,0)'); v.addColorStop(1, 'rgba(20,19,17,.85)'); x.fillStyle = v; x.fillRect(0, 0, W, H);
  const bw = 860, bh = 340, bx = (W - bw) / 2, by = 150, rot = [-1.2, .8, -.6, 1, -.9, .7, -1.1, .5, -.7, 1.2][s.idx % 10];
  board(bx, by, bw, bh, k, rot, s.idx === 9 ? '#e8e2d2' : C.paper);
  if (k > .6) { x.save(); x.translate(W / 2, by + bh / 2); x.rotate(rot * Math.PI / 180);
    txt(s.year, 0, 52, { s: s.year.length > 4 ? 150 : 190, f: 'Adv', c: s.idx === 9 ? '#9c2f1f' : C.ink, al: 'center', ls: 10, a: seg(l, .45, .75), id: 'yr' });
    for (const [a, b] of [[-bw / 2 + 26, -bh / 2 + 26], [bw / 2 - 26, -bh / 2 + 26], [-bw / 2 + 26, bh / 2 - 26], [bw / 2 - 26, bh / 2 - 26]]) nailAt(a, b, 7, seg(l, .5, .55)); x.restore(); }
  drop(s.title.toUpperCase(), W / 2, 600, t, s.t0 + .8, { s: 60, al: 'center', ls: 6, id: 'ct', sh: 'rgba(0,0,0,.9)' });
  if (SIGNS[s.idx]) txt(s.idx === 9 ? 'THE THIRD SIGN' : SIGNS[s.idx], W / 2, 664, { s: 24, f: 'Adv', ls: 8, c: C.brass, al: 'center', a: seg(l, 1.2, 1.7) });
  const x0 = 384, dx = 128, y = 820; hair(x0 - 60, y + 46, x0 + dx * 9 + 60, y + 46, 'rgba(0,0,0,.5)', 4);
  RAIL.forEach((yr, i) => { const X = x0 + i * dx, past = i < s.idx, cur = i === s.idx, kk = cur ? seg(l, 1.0, 1.4) : 1;
    if (!past && !cur) { x.save(); x.strokeStyle = 'rgba(238,231,216,.18)'; x.setLineDash([4, 5]); x.strokeRect(X - 50, y - 20, 100, 52); x.restore(); }
    else { x.save(); x.globalAlpha = kk * (past ? .75 : 1); x.fillStyle = i === 9 ? '#e8e2d2' : SIGNS[i] ? C.tagb : '#cfc6b2'; x.fillRect(X - 50, y - 20 - (1 - eo(kk)) * 20, 100, 52); x.restore();
      txt(yr, X, y + 16, { s: 24, f: 'Adv', c: i === 9 ? '#9c2f1f' : C.ink, al: 'center', a: kk }); }
    if (SIGNS[i]) txt(SIGNS[i], X, y + 84, { s: 14, f: 'Adv', ls: 2, c: i <= s.idx ? C.brass : C.faint, al: 'center' }); });
  fibres(FIB[s.idx] * .7);
}
// the advertisement frame: mode 'gov' (the 1950s–60s photos with their own captions as copy), 'tour' (the tourist bureau ad), 'sign', 'three'
function adFrame(X, Y, w, h, k, t, o = {}) {
  x.save(); x.globalAlpha *= clamp(k * 2); x.translate(0, (1 - eo(k)) * 40); x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; paperCard(X, Y, w, h, t); x.shadowBlur = 0;
  x.strokeStyle = C.ink; x.lineWidth = 4; x.strokeRect(X + 18, Y + 18, w - 36, h - 36); x.lineWidth = 1.5; x.strokeRect(X + 28, Y + 28, w - 56, h - 56); x.restore();
}
function sAd(t, s) {
  const l = t - s.t0; iron(9); shade(0, 0, W, H, .6);
  if (s.mode === 'three') {   // the three signs side by side
    const P = [['c_main', 'FOR WORKERS', '1950s–60s'], ['c_ad', 'FOR TOURISTS', '1960s'], ['c_warn', 'KEEP OUT', 'NOW']];
    P.forEach(([img, lab, yr], i) => { const a0 = AT(s, s.ats?.[i] ?? (.2 + i * .25)) - s.t0, k = seg(l, a0, a0 + .5), X = 110 + i * 590, Y = 170, w = 520, h = 600;
      if (k <= 0) return; adFrame(X, Y, w, h, k, t); x.save(); x.globalAlpha *= k; cover(IM[img === 'c_main' ? 'n11660800' : img], X + 48, Y + 48, w - 96, h - 210, { grade: img === 'c_warn' ? 'm' : 'b', still: 1 }); x.restore();
      txt(lab, X + w / 2, Y + h - 88, { s: 40, f: 'Adv', ls: 4, c: i === 2 ? '#9c2f1f' : C.ink, al: 'center', a: k, id: 'ad3' + i }); txt(yr, X + w / 2, Y + h - 46, { s: 22, f: 'Mono', w: 600, ls: 3, c: C.ink2, al: 'center', a: k }); });
    fibres(.35 * seg(l, 1, 3)); srcTag(s.tag, 60, 58, .8); return; }
  const w = 1480, h = 860, X = (W - w) / 2, Y = 90, k = seg(l, .1, .6); adFrame(X, Y, w, h, k, t);
  if (k < .3) return;
  if (s.mode === 'gov') {   // three photos, each with its government caption, quoted exactly
    drop('WITTENOOM GORGE · WESTERN AUSTRALIA', W / 2, Y + 110, t, s.t0 + .4, { s: 40, al: 'center', ls: 6, c: C.ink, id: 'adh' });
    const ph = [['n11660800', 0], ['n11456004', 1], ['n11660801', 2]];
    ph.forEach(([img, i]) => { const a0 = s.t0 + 1.0 + i * 2.6, kk = seg(t, a0, a0 + .4); if (kk <= 0) return; const px = X + 70 + i * 455, pw = 420, phh = 360;
      x.save(); x.globalAlpha *= kk; cover(IM[img], px, Y + 160, pw, phh, { grade: 'b', still: 1 }); flashBox(1 - seg(t, a0, a0 + .12), px, Y + 160, pw, phh); x.restore();
      wrapTxt(s.q[i], px, Y + 580, pw, { s: 27, it: 1, c: C.ink, a: seg(t, a0 + .3, a0 + .8) }, 36); });
    txt(s.src || '', W / 2, Y + h - 48, { s: 16, f: 'Mono', w: 600, ls: 1, c: C.ink2, al: 'center', a: seg(l, 1.5, 2) });
  } else if (s.mode === 'tour') {   // the tourist bureau ad itself, with its own words beside it
    const [pw, phh] = fitBox('c_ad', 820, 560); cover(IM.c_ad, X + 70, Y + 120, pw, phh, { grade: 'm', still: 1 }); flashBox(1 - seg(l, .3, .42), X + 70, Y + 120, pw, phh);
    s.q.forEach((ln, i) => txt(ln, X + 70 + pw + 50, Y + 190 + i * 62, { s: i === s.q.length - 1 ? 40 : 34, it: 1, c: C.ink, a: seg(l, 1 + i * .9, 1.5 + i * .9), id: 'aq' + i }));
    txt('WESTERN AUSTRALIAN GOVERNMENT TOURIST BUREAU · 1960s', X + 70, Y + h - 120, { s: 22, f: 'Adv', ls: 3, c: C.ink, a: seg(l, 1, 1.5) });
    txt(s.src || '', X + 70, Y + h - 70, { s: 16, f: 'Mono', w: 600, ls: 1, c: C.ink2, a: seg(l, 1, 1.5) });
    if (s.stampAt != null) stamp('£77/10/0', X + 70 + pw - 120, Y + 120 + phh - 70, t, AT(s, s.stampAt), { s: 70, rot: -8, c: '#9c2f1f' });
  } else if (s.mode === 'sign') {   // the third advertisement: the warning sign in the same frame
    cover(IM.c_warn, X + 60, Y + 60, w - 120, h - 120, { z: lerp(1.02, 1.1, LK(t, s)), grade: 'm', fx: .45, fy: .45 }); flashBox(1 - seg(l, .3, .42), X + 60, Y + 60, w - 120, h - 120);
    capPill('Wittenoom, WA · photo 2011', X + 80, Y + h - 80, seg(l, .6, 1.1));
  }
  fibres((s.fib ?? .25) * seg(l, 1.5, 4), X, Y, w, h, 11); srcTag(s.tag, 60, 58, .8); items(t, s, s.items);
}
function wrapTxt(s, X, Y, w, o, lh) { const words = s.split(' '); let line = '', yy = Y; for (const wd of words) { const tl = line ? line + ' ' + wd : wd; if (measure(tl, o) > w && line) { txt(line, X, yy, o); line = wd; yy += lh; } else line = tl; } if (line) txt(line, X, yy, o); }
// maps
function proj(v) { return ([lo, la]) => [lerp(v[4], v[6], (lo - v[0]) / (v[2] - v[0])), lerp(v[7], v[5], (la - v[1]) / (v[3] - v[1]))]; }
function landPath(rings, P) { x.beginPath(); for (const r of rings) { r.forEach((p, i) => { const [a, b] = P(p); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.closePath(); } }
function pathLen(Q) { let L = [0]; for (let i = 1; i < Q.length; i++) L.push(L[i - 1] + Math.hypot(Q[i][0] - Q[i - 1][0], Q[i][1] - Q[i - 1][1])); return L; }
function partial(Q, L, k) { const tot = L[L.length - 1] * k; x.beginPath(); x.moveTo(Q[0][0], Q[0][1]); for (let i = 1; i < Q.length; i++) { if (L[i] <= tot) x.lineTo(Q[i][0], Q[i][1]); else { const u = (tot - L[i - 1]) / (L[i] - L[i - 1]); const p = [lerp(Q[i - 1][0], Q[i][0], u), lerp(Q[i - 1][1], Q[i][1], u)]; x.lineTo(p[0], p[1]); return p; } } return Q[Q.length - 1]; }
const PL = { wit: [118.33, -22.24, 'WITTENOOM'], hedland: [118.6, -20.31, 'PORT HEDLAND'], roebourne: [117.15, -20.78, 'ROEBOURNE'], darwin: [130.84, -12.46, 'DARWIN'],
  perth: [115.86, -31.95, 'PERTH'], fremantle: [115.75, -32.05, 'FREMANTLE'], italy: [12.5, 41.9, 'ITALY'], europe: [16, 48, 'EUROPE'] };
function dot(a, b, k, hl, nm, o = {}) { if (k <= 0) return; x.save(); x.globalAlpha = k; x.fillStyle = hl ? C.brass : C.cream; x.beginPath(); x.arc(a, b, hl ? 11 : 7, 0, 7); x.fill(); x.restore();
  txt(nm, a + (o.left ? -18 : 18), b + 9 + (o.dy || 0), { s: hl ? 34 : 24, f: 'Adv', ls: 3, c: hl ? C.brass : C.cream, al: o.left ? 'right' : 'left', a: k, sh: 'rgba(0,0,0,.9)', id: 'pl' + nm }); }
function sMap(t, s) {
  const l = t - s.t0; x.fillStyle = '#0c1013'; x.fillRect(0, 0, W, H);
  if (s.mode === 'pilbara') {   // the Pilbara: Banjima Country, the Hamersley Range, the Tropic of Capricorn, Perth far to the south
    const v = [112.8, -27.2, 124.2, -18.3, 260, 40, 1660, 1040], P = proj(v);
    x.save(); x.fillStyle = '#3b3126'; landPath(MAP.local, P); x.fill(); x.clip();
    const [hx, hy] = P([118.2, -22.4]), rg = x.createRadialGradient(hx, hy, 10, hx, hy, 260); rg.addColorStop(0, 'rgba(110,58,30,.55)'); rg.addColorStop(1, 'rgba(110,58,30,0)'); x.fillStyle = rg; x.fillRect(0, 0, W, H); x.restore();
    x.strokeStyle = '#4a4236'; x.lineWidth = 2; landPath(MAP.local, P); x.stroke();
    txt('INDIAN OCEAN', ...P([114.2, -20.4]), { s: 24, f: 'Adv', ls: 8, c: C.faint, al: 'center' });
    txt('HAMERSLEY RANGE', ...P([117.6, -22.75]), { s: 24, f: 'Adv', ls: 6, c: C.dim, al: 'center', a: seg(l, .3, .8) });
    if (s.banjima != null) { const kk = seg(l, AT(s, s.banjima) - s.t0, AT(s, s.banjima) - s.t0 + 1.2); txt('BANJIMA COUNTRY', ...P([119.5, -21.45]), { s: 64, f: 'Adv', ls: 18, c: C.brass, al: 'center', a: kk * .9, id: 'bc', sh: 'rgba(0,0,0,.8)' }); }
    if (s.tropic != null) { const a0 = AT(s, s.tropic) - s.t0, kk = eio(seg(l, a0, a0 + 1.4)), [ax, ay] = P([112.8, -23.44]), [bx] = P([124.2, -23.44]);
      x.save(); x.strokeStyle = C.brass; x.lineWidth = 3; x.setLineDash([14, 10]); hair(ax, ay, lerp(ax, bx, kk), ay, C.brass, 3); x.restore();
      txt('TROPIC OF CAPRICORN', bx - 20, ay + 40, { s: 24, f: 'Adv', ls: 5, c: C.brass, al: 'right', a: seg(l, a0 + 1, a0 + 1.5) });
      txt('NORTH', bx - 20, ay - 24, { s: 20, f: 'Adv', ls: 5, c: C.dim, al: 'right', a: seg(l, a0 + 1.2, a0 + 1.7) }); }
    for (const p of s.places || []) { const [lo, la, nm] = PL[p.id], [a, b] = P([lo, la]); dot(a, b, seg(l, AT(s, p.at) - s.t0, AT(s, p.at) - s.t0 + .4), p.hl, nm, p); }
    if (s.perth != null) { const kk = seg(l, AT(s, s.perth) - s.t0, AT(s, s.perth) - s.t0 + .6), [a] = P([115.86, -27]);
      txt('↓  PERTH · ABOUT 1,400 KM', a, 1010, { s: 26, f: 'Adv', ls: 4, c: C.cream, al: 'center', a: kk, id: 'pp' }); }
  } else if (s.mode === 'route') {   // Europe → Darwin → Wittenoom, and the label that changed on the way
    const v = [-5, -40, 150, 58, 70, 40, 1850, 1040], P = proj(v);
    x.fillStyle = '#3b3126'; landPath(MAP.world, P); x.fill(); x.strokeStyle = '#4d4538'; x.lineWidth = 1.2; x.stroke();
    const A = [[12.5, 41.9], [32, 31], [44, 12.5], [72, 8], [100, 0], [120, -8], [130.84, -12.46]].map(P), B = [[130.84, -12.46], [125, -17], [118.33, -22.24]].map(P);
    const LA = pathLen(A), LB = pathLen(B), ka = eio(seg(l, .6, 4.6)), kb = eio(seg(l, AT(s, s.on) - s.t0, AT(s, s.on) - s.t0 + 1.6));
    x.save(); x.strokeStyle = C.cream; x.globalAlpha = .9; x.lineWidth = 3; x.setLineDash([10, 8]); const pa = partial(A, LA, ka); x.stroke(); x.restore();
    if (kb > 0) { x.save(); x.strokeStyle = C.brass; x.lineWidth = 4; x.setLineDash([10, 8]); partial(B, LB, kb); x.stroke(); x.restore(); }
    dot(...P([12.5, 41.9]), seg(l, .2, .6), 0, 'EUROPE', { left: 1 }); dot(...P([130.84, -12.46]), seg(ka, .95, 1), 0, 'DARWIN'); dot(...P([118.33, -22.24]), seg(kb, .9, 1), 1, 'WITTENOOM', { left: 1 });
    if (ka < 1 && ka > 0) { x.save(); x.fillStyle = C.cream; x.beginPath(); x.arc(pa[0], pa[1], 9, 0, 7); x.fill(); x.restore(); }
    // the contract label: what he signed for, then what it was
    const cx = 330, cy = 820, kl = seg(l, .4, .9), flip = seg(l, AT(s, s.flip) - s.t0, AT(s, s.flip) - s.t0 + .5);
    x.save(); x.globalAlpha = kl; paperCard(cx, cy - 140, 640, 200, t); txt('CONTRACT · 2 YEARS · 1951', cx + 30, cy - 92, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.ink2 });
    txt('HYDRO-ELECTRIC PLANT?', cx + 30, cy - 30, { s: 44, f: 'Adv', c: C.ink, a: 1 - flip * .55, id: 'h1' });
    if (flip > 0) { x.save(); x.strokeStyle = '#9c2f1f'; x.lineWidth = 6; hair(cx + 24, cy - 46, cx + 24 + 560 * flip, cy - 46, '#9c2f1f', 6); x.restore(); }
    x.restore(); if (flip > 0) stamp('ASBESTOS MINE, WITTENOOM', cx + 330, cy + 40, t, AT(s, s.flip) + .4, { s: 48, rot: -4, c: '#9c2f1f' });
  } else if (s.mode === 'zone') {   // the declared area on the 1:100,000 topographic sheet, drawn approximately
    cover(IM.c_topo, 0, 0, W, H, { z: lerp(1.05, 1.15, LK(t, s)), grade: 's' }); shade(0, 0, W, H, .45);
    const kk = eio(seg(l, AT(s, s.zone) - s.t0, AT(s, s.zone) - s.t0 + 1.6)), cx = 900, cy = 520, R = 420 * kk;
    if (R > 1) { x.save(); x.beginPath(); for (let i = 0; i <= 64; i++) { const a = i / 64 * 6.283, r = R * (1 + .12 * Math.sin(a * 3 + 1) + .07 * Math.cos(a * 5)); i ? x.lineTo(cx + Math.cos(a) * r * 1.1, cy + Math.sin(a) * r * .85) : x.moveTo(cx + Math.cos(a) * r * 1.1, cy + Math.sin(a) * r * .85); }
      x.closePath(); x.fillStyle = 'rgba(156,47,31,.28)'; x.fill(); x.strokeStyle = '#c0533c'; x.lineWidth = 4; x.setLineDash([16, 10]); x.stroke(); x.clip();
      x.globalAlpha = .25; for (let d = -1200; d < 1200; d += 26) hair(cx + d, cy - 600, cx + d + 600, cy + 600, '#c0533c', 2); x.restore(); }
    fibres(.5 * kk); txt('DECLARED AREA (SHOWN APPROXIMATELY)', 80, 120, { s: 30, f: 'Adv', ls: 5, c: C.cream, a: seg(l, .3, .8), sh: 'rgba(0,0,0,.9)' });
  }
  srcTag(s.mode === 'zone' ? 'MAP: GEOSCIENCE AUSTRALIA 1:100,000 SHEET 2553 WITTENOOM (CC BY 4.0)' : 'MAP: NATURAL EARTH (PUBLIC DOMAIN)' + (s.mode === 'route' ? ' · ROUTE ILLUSTRATIVE' : ''), 80, 1000 - 56, .7); items(t, s, s.items);
}
function sSlips(t, s) {   // contract slips on a board: Perth 6 months, Europe 2 years; four in ten tear off and fall
  const l = t - s.t0; iron(5); shade(0, 0, W, H, .5); const R = rnd(4), fall = s.fall != null ? AT(s, s.fall) - s.t0 : 1e9;
  for (let i = 0; i < 10; i++) { const c = i % 5, r = Math.floor(i / 5), X = 230 + c * 300, Y = 210 + r * 330, a0 = .2 + i * .12, k = seg(l, a0, a0 + .35); if (k <= 0) continue;
    const go = [1, 4, 6, 8].includes(i), fk = go ? seg(l, fall + R() * .8, fall + R() * .8 + 1.2) : 0; R();
    x.save(); x.translate(X + 120, Y + 130 + fk * fk * 900); x.rotate((go ? fk * (i % 2 ? 30 : -25) : (R() - .5) * 3) * Math.PI / 180); x.globalAlpha = k * (1 - seg(fk, .7, 1));
    x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 20; paperCard(-120, -130, 240, 270, t); x.shadowBlur = 0;
    const eu = i % 2 === 0; txt('CONTRACT', 0, -80, { s: 26, f: 'Adv', ls: 4, c: C.ink, al: 'center' });
    txt(eu ? 'EUROPE' : 'PERTH', 0, -36, { s: 20, f: 'Mono', w: 600, ls: 3, c: C.ink2, al: 'center' }); txt(eu ? '2 YEARS' : '6 MONTHS', 0, 30, { s: 40, f: 'Adv', c: eu ? '#8a6630' : C.ink, al: 'center' });
    hair(-90, 90, 90, 90, '#b9ac90', 2); txt('SIGNED', -90, 116, { s: 14, f: 'Mono', w: 600, ls: 2, c: C.ink2 }); x.restore(); nailAt(X + 120, Y + 10, 6, k * (1 - fk)); }
  if (l > fall) { stamp('40%+', 1640, 520, t, s.t0 + fall + 1.4, { s: 120, rot: -6 }); txt('STAYED LESS THAN 3 MONTHS', 1640, 640, { s: 24, f: 'Adv', ls: 3, al: 'center', a: seg(l, fall + 1.7, fall + 2.2), sh: 'rgba(0,0,0,.9)' }); }
  fibres(.35); srcTag(s.tag || 'FIGURES: AUSTRALIAN ASBESTOS NETWORK', 60, 58, .8); items(t, s, s.items);
}
function sDots(t, s) {   // the 1961 census: 881 people, one dot each (brass: males, cream: females); then about 12,000 over the town's life
  const l = t - s.t0, big = s.big != null ? eio(seg(l, AT(s, s.big) - s.t0, AT(s, s.big) - s.t0 + 2.2)) : 0;
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: 1.1, grade: 'b' }); shade(0, 0, W, H, .86); }
  const cols = 41, sp = lerp(24, 10, big), ox = W / 2 - (cols - 1) * sp / 2, oy = 330 - big * 140, fill = seg(l, .6, 4.5);
  for (let i = 0; i < 881; i++) { if (i / 881 > fill) break; const c = i % cols, r = Math.floor(i / cols); x.fillStyle = i < 601 ? C.brass : C.cream; x.beginPath(); x.arc(ox + c * sp, oy + r * sp, lerp(8, 3.4, big), 0, 7); x.fill(); }
  if (big > 0) { const R = rnd(9), n = Math.floor(11119 * big); x.save(); x.globalAlpha = .55; x.fillStyle = C.dim; for (let i = 0; i < n; i++) { const c = (i + 881) % 150, r = Math.floor((i + 881) / 150); const X = W / 2 - 149 * 5.5 + c * 11 + (R() - .5) * 2, Y = 190 + r * 11; if (Y > 960) break; x.fillRect(X, Y, 3, 3); } x.restore(); }
  const k0 = seg(l, .6, 1.1); txt('30 JUNE 1961', 160, 180, { s: 30, f: 'Adv', ls: 5, a: k0 * (1 - big), id: 'cd' });
  const n = Math.round(881 * fill); txt(num(n), W - 160, 200, { s: 130, f: 'Adv', c: C.brass, al: 'right', a: k0 * (1 - big), sh: 'rgba(0,0,0,.9)', id: 'cn' });
  txt('● 601 MALES   ● 280 FEMALES', W - 160, 250, { s: 22, f: 'Adv', ls: 3, c: C.dim, al: 'right', a: seg(l, 4, 4.6) * (1 - big) });
  if (big > 0) { txt('ABOUT 12,000', W / 2, 1000, { s: 70, f: 'Adv', c: C.brass, al: 'center', a: seg(big, .6, 1), sh: 'rgba(0,0,0,.95)', sb: 20, id: 'b12' }); }
  srcTag(s.tag, 60, 58, .8); items(t, s, s.items);
}
function sTimeline(t, s) {   // what was known (pins above the line) against the mine running (the bar below)
  const l = t - s.t0, y0 = 1890, y1 = 1975, X0 = 140, X1 = 1780, PX = y => lerp(X0, X1, (y - y0) / (y1 - y0)), base = 560;
  x.fillStyle = C.bg; x.fillRect(0, 0, W, H); hair(X0, base, X1, base, C.faint, 2);
  for (let y = 1900; y <= 1970; y += 10) { hair(PX(y), base - 8, PX(y), base + 8, C.faint, 2); txt(String(y), PX(y), base + 44, { s: 20, f: 'Mono', w: 600, c: C.faint, al: 'center' }); }
  txt('WHAT WAS KNOWN', X0, 150, { s: 28, f: 'Adv', ls: 6, c: C.cream, a: seg(l, .2, .6) }); txt('THE MINE', X0, 760, { s: 28, f: 'Adv', ls: 6, c: C.brass, a: seg(l, .2, .6) });
  const lab = [[1900, 'DANGERS RECOGNISED'], [1927, 'ASBESTOSIS NAMED'], [1933, 'FIRST AUSTRALIAN CASE'], [1959, 'SIX CASES OF LUNG DAMAGE'], [1962, 'FIRST MESOTHELIOMA'], [1966, 'CRITICAL REPORT']];
  lab.forEach(([y, tx], i) => { const at = s.pins?.[i]; if (at == null) return; const a0 = AT(s, at) - s.t0 - (s.pre || 0), kk = seg(l, a0, a0 + .4); if (kk <= 0) return; const X = PX(y), hy = base - 70 - (i % 3) * 110;
    x.save(); x.globalAlpha = kk; hair(X, base, X, hy, C.cream, 2); x.fillStyle = '#c0533c'; x.beginPath(); x.arc(X, base, 9, 0, 7); x.fill(); x.restore();
    txt(String(y), X + 10, hy + 6, { s: 30, f: 'Adv', c: C.cream, a: kk, id: 'ty' + i }); txt(tx, X + 10, hy + 36, { s: 18, f: 'Adv', ls: 2, c: C.dim, a: kk, id: 'tl' + i }); });
  if (s.run != null) { const a0 = AT(s, s.run) - s.t0, stop = s.stop != null ? AT(s, s.stop) - s.t0 : 1e9, yr = Math.min(1943 + Math.max(0, l - a0) * 4.5, 1966, l > stop ? 1966 : 1e4);
    if (l > a0) { const g = x.createLinearGradient(PX(1943), 0, PX(yr), 0); g.addColorStop(0, '#8a6630'); g.addColorStop(1, C.brass); x.fillStyle = g; x.fillRect(PX(1943), base + 80, PX(yr) - PX(1943), 46);
      txt('1943', PX(1943), base + 160, { s: 22, f: 'Adv', c: C.brass, al: 'center' }); fibres(.35 * seg(l, a0, a0 + 3), PX(1943) - 40, base + 60, PX(yr) - PX(1943) + 80, 120, 5); } }
  if (s.stop != null && l > AT(s, s.stop) - s.t0) stamp('CLOSED 1966', PX(1966) - 20, base + 220, t, AT(s, s.stop) + .6, { s: 60, rot: -6, c: '#c0533c' });
  if (s.why != null) { const a0 = AT(s, s.why) - s.t0; txt('NOT THE DUST.', W / 2, 960, { s: 44, f: 'Adv', ls: 6, c: C.cream, al: 'center', a: seg(l, a0, a0 + .4), id: 'w1' });
    stamp('FALLING PROFITS', W / 2 + 470, 950, t, AT(s, s.why) + 1.4, { s: 50, rot: -4 }); }
  srcTag('SOURCES: NATIONAL ARCHIVES OF AUSTRALIA · ASBESTOS SAFETY AND ERADICATION AGENCY · ASBESTOS DISEASES SOCIETY', 80, 1040, .6); items(t, s, s.items);
}
function sSplit(t, s) {   // who holds what: CSR → Australian Blue Asbestos; 2010 the sugar goes to Wilmar; 2024 CSR Limited to Saint-Gobain
  const l = t - s.t0; x.fillStyle = C.bg; x.fillRect(0, 0, W, H);
  const B = [['csr', 960, 170, 'CSR', 'COLONIAL SUGAR REFINING CO.'], ['aba', 960, 380, 'AUSTRALIAN BLUE ASBESTOS', 'SUBSIDIARY · WITTENOOM, 1943'],
    ['sugar', 520, 620, 'SUGAR', 'SOLD 2010 → WILMAR INTERNATIONAL'], ['ltd', 1400, 620, 'CSR LIMITED', 'BUILDING PRODUCTS · ASBESTOS LIABILITIES'], ['sg', 1400, 860, 'SAINT-GOBAIN', 'TOOK OVER CSR LIMITED, JULY 2024']];
  const LN = [['csr', 'aba'], ['csr', 'sugar'], ['csr', 'ltd'], ['ltd', 'sg']], pos = Object.fromEntries(B.map(b => [b[0], b]));
  const at = id => s.at?.[id] != null ? AT(s, s.at[id]) - s.t0 : null;
  for (const [a, b] of LN) { const t0 = at(b); if (t0 == null) continue; const k = eio(seg(l, t0 - .3, t0 + .3)); const A = pos[a], Bb = pos[b];
    x.save(); x.strokeStyle = b === 'sg' || b === 'ltd' ? C.brass : C.faint; x.lineWidth = 3; x.beginPath(); x.moveTo(A[1], A[2] + 60); x.lineTo(lerp(A[1], Bb[1], k), lerp(A[2] + 60, Bb[2] - 60, k)); x.stroke(); x.restore(); }
  for (const [id, X, Y, a, b] of B) { const t0 = at(id); if (t0 == null) continue; const k = seg(l, t0, t0 + .4); if (k <= 0) continue; const hl = id === 'ltd' || id === 'sg', w = Math.max(measure(a, { s: 40, f: 'Adv' }), measure(b, { s: 18, f: 'Mono', w: 600 })) + 80;
    x.save(); x.globalAlpha = k; x.fillStyle = hl ? '#2a2318' : '#1e1c19'; x.fillRect(X - w / 2, Y - 60, w, 120); x.strokeStyle = hl ? C.brass : C.line; x.lineWidth = 2; x.strokeRect(X - w / 2, Y - 60, w, 120); x.restore();
    txt(a, X, Y + 4, { s: 40, f: 'Adv', c: hl ? C.brass : C.cream, al: 'center', a: k, id: 'sb' + id }); txt(b, X, Y + 40, { s: 18, f: 'Mono', w: 600, ls: 1, c: C.dim, al: 'center', a: k }); }
  srcTag('SOURCES: CSR LIMITED (ASX, 2010 & 2024) · INVESTING.COM', 80, 1040, .6); items(t, s, s.items);
}
function sErase(t, s) {   // the town wound down: its own map darkens; the head count steps down to none
  const l = t - s.t0; cover(IM.c_topo, 0, 0, W, H, { z: lerp(1.6, 1.7, LK(t, s)), fx: .62, fy: .38, grade: 's' });
  const steps = s.steps || [], cur = steps.filter(p => l >= AT(s, p.at) - s.t0), k = cur.length / Math.max(1, steps.length);
  shade(0, 0, W, H, lerp(.25, .85, k)); fibres(.3);
  cur.forEach((p, i) => { if (i < cur.length - 1) return; stamp(p.v, W / 2, 470, t, AT(s, p.at), { s: 210, rot: -3, seed: i + 1, c: p.v === '0' ? '#c0533c' : C.brass });
    txt(p.lab, W / 2, 640, { s: 34, f: 'Adv', ls: 6, al: 'center', a: seg(l, AT(s, p.at) - s.t0 + .2, AT(s, p.at) - s.t0 + .5), sh: 'rgba(0,0,0,.9)', id: 'el' + i }); });
  txt('PEOPLE LIVING IN WITTENOOM', W / 2, 190, { s: 30, f: 'Adv', ls: 6, al: 'center', a: seg(l, .2, .6), sh: 'rgba(0,0,0,.9)' });
  srcTag('MAP: GEOSCIENCE AUSTRALIA 1:100,000 SHEET 2553 WITTENOOM (CC BY 4.0) · FIGURES: WA GOVERNMENT, VIA WIKIPEDIA', 80, 1040, .7); items(t, s, s.items);
}
