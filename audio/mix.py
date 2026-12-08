#!/usr/bin/env python3
"""Score, foley and narration for Works Town Ep. 2, "Wittenoom: The Asbestos Town Australia Advertised" → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (original, written in code; B-flat major / G minor, 76 BPM; one score at a time):
  the jingle — a bright 1950s advertising tune (B♭–D–F, G–F–D, E♭–D–C), heard with each advertisement and thinner each time:
               1950: a full brass band (tuba oompah, trombones, muted trumpet tune, glockenspiel); 1969: muted trumpet and piano only;
               now: one distant muted trumpet, in G minor. Under the warning sign the music stops and a low wind blows.
  cold open — uneasy piano and cellos; the band plays the jingle under the sunny photographs; cut to wind for the sign
  before    — harp and open fifths in the low strings, sparse, no tune (Banjima Country: space, no pastiche)
  1937      — G minor: piano and clarinet, a slow pulse
  1951      — bassoon and clarinet staccato, a travelling pulse in G minor
  1961      — harp, flute and violas; the jingle softly on flute
  1966      — low strings held, a repeated piano note (the mine kept running); no tune
  1988      — cellos and piano, sparse;  2022 — solo piano
  now       — the jingle once more, distant and in minor; then horn and strings in respect for Banjima Country; piano under the credits
Sound marks (synthesised): low wind under the warning signs; the Works Town ident; series foley (soft shutter, paper, stamp thump, board nailed), room tone.
Balance: narration lines levelled alike; score evened (−4/+3 dB) and ducked under the voice; nothing jumps out."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
from scipy.signal import fftconvolve
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(55); np.random.seed(55)
BPM = 76; BEAT = 60 / BPM; BAR = 4 * BEAT
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'Bb': ('Bb1', ['F3', 'Bb3', 'D4']), 'Gm': ('G1', ['G3', 'Bb3', 'D4']), 'Eb': ('Eb2', ['G3', 'Bb3', 'Eb4']), 'F': ('F1', ['F3', 'A3', 'C4']),
      'Cm': ('C2', ['G3', 'C4', 'Eb4']), 'D': ('D2', ['A3', 'D4', 'F#4'])}
TUNE = [(0, 'Bb4', 1), (1, 'D5', 1), (2, 'F5', 2), (4, 'G5', 1), (5, 'F5', 1), (6, 'D5', 2), (8, 'Eb5', 1), (9, 'D5', 1), (10, 'C5', 2), (12, 'Bb4', 3)]
TUNE_MIN = [(0, 'G4', 1), (1, 'Bb4', 1), (2, 'D5', 2), (4, 'Eb5', 1), (5, 'D5', 1), (6, 'Bb4', 2), (8, 'C5', 1), (9, 'Bb4', 1), (10, 'A4', 2), (12, 'G4', 3)]
TUNE_CH = ['Bb', 'Gm', 'Cm', 'Bb']; TUNE_CH_MIN = ['Gm', 'Eb', 'D', 'Gm']
OV = {}; GRID = [0.0]; REC = [False]
def C_(t, ch): k = int(round(t * 10)); return OV.get(k, OV.get(k - 1, OV.get(k + 1, ch)))
def EE(*a, **k):
    if REC[0]: E(*a, **k)
def tune(t0, inst, v=.45, g=.2, pan=0, tr=0, minor=False):
    g0 = GRID[0]; kb = max(0, int(np.ceil((t0 - g0 - .05) / BAR))); t0 = g0 + kb * BAR
    for j, ch in enumerate(TUNE_CH_MIN if minor else TUNE_CH): OV[int(round((t0 + j * BAR) * 10))] = ch
    for b, p, n in (TUNE_MIN if minor else TUNE): EE(t0 + b * BEAT, inst, oc(p, tr) if tr else p, n * BEAT * .95, v, pan, g)
    return t0
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
def bars_in(a, b):
    t, i = a, 0
    while t < b - .5: yield t, i; t += BAR; i += 1
title = next(s for s in SC if s['type'] == 'title'); endcard = next(s for s in SC if s['type'] == 'end')
tags = [s for s in SC if s['type'] == 'tag']; NAMES = ['ban', 'c37', 'c50', 'c51', 'c61', 'warn', 'c69', 'c88', 'c22', 'now']
spans = [('hook', 0.0, title['t0'])] + [(NAMES[i], s['t0'], tags[i + 1]['t0'] if i + 1 < len(tags) else DUR) for i, s in enumerate(tags)]
PROG = ['Bb', 'Gm', 'Eb', 'F']; PROG_M = ['Gm', 'Eb', 'Cm', 'D']
def band(a, b, full=True):   # the 1950s advertising band: oompah under the jingle
    for t, i in bars_in(a, b):
        ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
        if full:
            EE(t, 'tuba_stac', low(bb), BEAT * .6, .4, 0, .16); EE(t + 2 * BEAT, 'tuba_stac', oc(cc[0], -1), BEAT * .6, .36, 0, .14)
            for k in (1, 3): [EE(t + k * BEAT, 'trombone_stac', p, BEAT * .5, .3, .15 * (j - 1), .07) for j, p in enumerate(cc)]
        else:
            for k in (0, 2): EE(t + k * BEAT, 'piano', low(bb)[:-1] + '2' if k == 0 else cc[0], BEAT * .8, .26, -.1, .1)
            for k in (1, 3): [EE(t + k * BEAT, 'piano', p, BEAT * .4, .2, .1, .06) for p in cc]
VW = lambda i: VO[i]['t']
WIND = []   # (start, end) of low wind
for PASS in (0, 1):
  REC[0] = bool(PASS); ev.clear(); WIND.clear()
  for idx, (name, a, b) in enumerate(spans):
    m0 = a + 2.9 if name != 'hook' else VW('h01') + .2
    GRID[0] = m0
    if name != 'hook': EE(a + .45, 'piano', 'G1', 3.0, .3, 0, .12)   # a low G under each board being nailed
    if name == 'hook':
        for t, i in bars_in(m0, VW('h03') - .3):
            ch = C_(t, PROG_M[i % 2]); bb, cc = CH[ch]; EE(t, 'cellos', low(bb), BAR + .3, .26, -.2, .09, attack=1.0); EE(t + 2 * BEAT, 'piano', cc[2], BEAT * 2, .22, .15, .08)
        GRID[0] = VW('h03') - .1; t1 = VW('h04') - .25; band(GRID[0], t1); tune(GRID[0], 'trumpet_mute', v=.5, g=.16, pan=.1)
        WIND.append((VW('h04') - .2, VW('h05') + 1.5))
        for t, i in bars_in(VW('h05') + .4, title['t0'] - .8):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]; EE(t, 'cellos', low(bb), BAR + .3, .26, -.2, .09, attack=1.0)
            EE(t, 'piano', low(bb)[:-1] + '2', BAR, .24, 0, .1); EE(t + 2 * BEAT, 'piano', cc[1], BEAT * 1.6, .2, .2, .07)
    elif name == 'ban':
        for t, i in bars_in(m0, b - .5):
            EE(t, 'contrabass', 'G1', BAR + .3, .28, 0, .09, attack=1.2); EE(t, 'cellos', 'D2', BAR + .3, .24, -.2, .08, attack=1.2)
            for k, p in enumerate(['G2', 'D3', 'A3', 'Bb3'] if i % 2 == 0 else ['G2', 'D3', 'G3', 'A3']): EE(t + k * BEAT * .75, 'harp', p, BEAT * 3, .3, .2, .1)
    elif name in ('c37', 'c88'):
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]
            EE(t, 'cellos', low(bb), BAR + .3, .28, -.2, .09, attack=.8); EE(t, 'piano', low(bb)[:-1] + '2', BAR, .26, 0, .1)
            EE(t + 2 * BEAT, 'piano', cc[1], BEAT * 1.5, .2, .2, .07)
        if name == 'c37': tune(m0 + BAR * 4, 'clarinet', v=.38, g=.12, minor=True)
    elif name == 'c50':   # the first advertisement: the whole band
        band(m0, b - .5); tune(m0 + BAR, 'trumpet_mute', v=.52, g=.16, pan=.1)
        tq = tune(m0 + BAR * 6, 'trumpet_mute', v=.5, g=.15, pan=-.1)
        for b_, p, n in TUNE: EE(tq + b_ * BEAT, 'glockenspiel' if False else 'flute', oc(p, 1), n * BEAT * .6, .3, .2, .05)
    elif name == 'c51':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]
            for k in range(8): EE(t + k * BEAT / 2, 'bassoon_stac' if k % 2 == 0 else 'clarinet_stac', (low(bb)[:-1] + '2') if k % 4 == 0 else cc[k % 3], BEAT * .4, .26, .1 * (k % 2 * 2 - 1), .07)
            EE(t, 'contrabass', low(bb), BAR, .26, 0, .07, attack=.4)
        tune(m0 + BAR * 4, 'clarinet', v=.38, g=.12, minor=True)
    elif name == 'c61':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            for k, p in enumerate([low(bb)[:-1] + '3'] + cc): EE(t + k * BEAT * .5, 'harp', p, BEAT * 2.5, .28, .2, .09)
            EE(t, 'violas', cc[1], BAR + .3, .2, -.2, .05, attack=1.0)
        tune(m0 + BAR * 2, 'flute', v=.4, g=.12, pan=-.1)
    elif name == 'warn':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, ['Gm', 'Eb', 'Gm', 'D'][i % 4]); bb, cc = CH[ch]
            EE(t, 'contrabass', low(bb), BAR + .3, .28, 0, .09, attack=1.0); EE(t, 'cellos', cc[0][:-1] + '3', BAR + .3, .26, -.2, .08, attack=1.0)
            for k in range(4): EE(t + k * BEAT, 'piano', 'D4', BEAT * .5, .16, .2, .045)   # the mine kept running
    elif name == 'c69':   # the second advertisement: thinner
        band(m0, b - .5, full=False); tune(m0 + BAR, 'trumpet_mute', v=.44, g=.13, pan=.1)
    elif name == 'c22':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]
            EE(t, 'piano', low(bb)[:-1] + '2', BAR * 1.3, .24, 0, .09)
            if i % 2 == 0: EE(t + 2 * BEAT, 'piano', cc[2], BEAT * 2.5, .2, .15, .07)
    elif name == 'now':
        n2, n3 = VW('n02'), VW('n03'); WIND.append((n2 - .4, n3 + 2))
        GRID[0] = n3 + 2; tune(n3 + 2.5, 'trumpet_mute', v=.3, g=.07, pan=.3, minor=True)   # the jingle, the third time: far off, in minor
        for t, i in bars_in(n3 + 2.5, VW('n11') - .5):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]; EE(t, 'cellos', low(bb), BAR + .3, .24, -.2, .08, attack=1.0)
        GRID[0] = VW('n11') - .2
        for t, i in bars_in(GRID[0], endcard['t0'] - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            EE(t, 'cellos', low(bb), BAR + .3, .28, -.2, .09, attack=.9); EE(t, 'violas', cc[0], BAR + .3, .22, .15, .06, attack=1.0)
            EE(t, 'piano', cc[2], BEAT * 2, .2, .2, .07)
        tune(VW('n12'), 'horn', v=.42, g=.15, tr=-1)
        te = endcard['t0'] + 2.0; GRID[0] = te; tune(te, 'piano', v=.36, g=.15)
        for p in ('Bb1', 'F3', 'Bb3', 'D4'): EE(te + 16 * BEAT, 'piano', p, 7, .3, .1, .12)

bounds = [(a, b) for _, a, b in spans]
def inside(t):
    for a, b in bounds:
        if a <= t < b: return b
    return DUR
ev = [e for e in ev if e['t'] < DUR - 1]
for e in ev: bnd = inside(e['t']); e['dur'] = max(.1, min(e['dur'], bnd - e['t'] - .15))
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.65, mix=.24)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (3 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
i0 = int((title['t0'] - .02) * SR); mus[i0:int((title['t0'] + 8.0) * SR)] = 0           # the cold open's music stops dead at the title
for s in tags:                                                                           # each chapter: the music breathes out into the tag
    i0, i1 = int((s['t0'] - 1.2) * SR), int((s['t0'] - .05) * SR)
    mus[i0:i1] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, i1 - i0)))[:, None]

# ── sound marks and foley ──
fx = np.zeros((N, 2), np.float32)
def distance(y, wet=.5):
    ir = np.zeros(int(SR * 2.4)); ir[0] = 1
    for d, g in [(.03, .45), (.061, .32), (.1, .25), (.55, .14), (1.1, .08)]: ir[int(d * SR)] += g
    r = np.random.default_rng(3); ir[int(.2 * SR):] += .04 * r.standard_normal(len(ir) - int(.2 * SR)) * np.exp(-np.arange(len(ir) - int(.2 * SR)) / SR / .6)
    return lp(fftconvolve(y, ir)[:len(y) + int(SR * 2.4)], 1800)
def ship_horn(d=3.2):   # a liner's horn far off across the water: two low tones, a beat between them
    t = np.arange(int(d * SR)) / SR; e = np.clip(t / .25, 0, 1) * np.clip((d - .6 - t) / .5, 0, 1)
    y = sum(a * np.sign(np.sin(2 * np.pi * f * t)) * .3 + a * np.sin(2 * np.pi * f * t) for f, a in [(98, 1), (123.5, .7)])
    z = distance(lp(y, 700) * e); return (z / np.abs(z).max() * .3).astype(np.float32)
def siren(d=6.0):   # the works siren winding up and down, far off
    t = np.arange(int(d * SR)) / SR; up = 1 - np.exp(-t / .7); dn = np.where(t < 3.0, 1, np.cos(np.clip((t - 3.0) / 2.6, 0, 1) * np.pi / 2) ** 2)
    f0 = 110 + 260 * up * dn; ph = 2 * np.pi * np.cumsum(f0) / SR; y = sum((1 / k) * np.sin(k * ph) for k in range(1, 7)) * up * dn
    z = distance(lp(y, 1300)); return (z / np.abs(z).max() * .25).astype(np.float32)
def clink(v=1.0):   # the brass tag catching on its nail
    n = int(1.2 * SR); tt = np.arange(n) / SR; r = np.random.default_rng(7); s = np.zeros(n)
    for f, a, dc in [(1870, 1.0, .5), (3240, .7, .34), (4960, .5, .24), (6710, .3, .16), (2410, .35, .4)]: s += a * np.sin(2 * np.pi * f * tt + r.uniform(0, 6)) * np.exp(-tt / dc)
    s += 1.4 * hp(r.standard_normal(n), 3000) * np.exp(-tt / .004); return (s / np.abs(s).max() * v).astype(np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
def wind(d):   # a low, slow wind over open ground: brown noise, band-limited, with gusts
    n = int(d * SR); r = np.random.default_rng(11); y = lp(brown(d)[:n], 500) + .3 * bp(r.standard_normal(n), 300, 1200)
    g = .55 + .45 * np.sin(np.linspace(0, d * .9, n)) * np.sin(np.linspace(0, d * .37, n) + 1); fade = np.minimum(1, np.minimum(np.arange(n) / (1.2 * SR), (n - np.arange(n)) / (1.5 * SR)))
    z = y * g * fade; return (z / (np.abs(z).max() + 1e-9) * .5).astype(np.float32)
for a_, b_ in WIND:
    w = wind(b_ - a_); add(fx, w, a_, .5, -.25); add(fx, wind(b_ - a_)[::-1].copy(), a_, .4, .25)
for a_, b_ in WIND: mus[int(a_ * SR):int(b_ * SR)] *= .0   # the music stops under the sign
for c in CU['cues']:
    if c['k'] == 'tag': add(fx, thump(.5, 90), c['t'] + .05, .12, 0); add(fx, clink(.4), c['t'] + .12, .05, .1)   # the board lands, a nail
    elif c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
I_, isr = sf.read(os.path.join(D, '../workstown-title/audio/ident.wav')); I_ = soxr.resample(I_, isr, SR) if isr != SR else I_
I_ = I_.astype(np.float32) if I_.ndim == 2 else np.repeat(I_[:, None], 2, 1).astype(np.float32)
add(fx, I_[:, 0], title['t0'], .42, -.1); add(fx, I_[:, 1], title['t0'], .42, .1)
fx += np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
# ── narration ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
h7 = VO['h07']; i0, i1 = int(h7['t'] * SR), int((h7['t'] + h7['d'] + .2) * SR); fx[i0:i1] *= .55   # the ident under "This is Works Town."
out = mus * 14.0 + fx * .7 + voc
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('parts under voice: music', round(db((mus * 14)[vm]), 1), 'fx', round(db((fx * .7)[vm]), 1)); print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 14 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 14)[~vm]), 1))
