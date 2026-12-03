#!/usr/bin/env python3
"""Score, foley and narration for "What Happened to Zenith and RCA? The Last TVs Made in America" → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (the plan: "warmth first, then a slow tightening as the number falls, then respect"), 66 BPM, one score at a time:
  cold open   — upright piano and vibraphone, F major, warm; stops dead at the title cut (the clip carries the whistle)
  31 (×2)     — the living-room sound: vibraphone, upright piano, brushed jazz bass, F major
  27          — the same, fullest: violas join, a clarinet states the tune
  18          — the tune again, darker chords (D minor / B♭), the bass walks less
  12 → 6      — D minor, cellos and low piano; the vibraphone thins out
  5 → 1       — the court: low strings, one held note under the quote cards
  1, 0        — solo piano and bowed vibraphone, very sparse
  today       — respect: horn and strings restate the tune in F major, quietly; piano alone under the credits
The tune ("the warm-up"): C–F–A–C | B♭–A–G — a rising figure, like a set coming on. Melodies sit on the accompaniment's bar lines.
Signature: on each NUMBER CARD a vibraphone note, a step lower each chapter as the count falls, over a soft picture-tube warm-up
(relay click, a faint high whine, the hum swelling) — synthesised, quiet. Series foley: soft shutter on photo cut-ins, paper for cards.
Balance: every narration line is levelled to the same loudness; the score is evened (±3 dB) and ducked under the voice; nothing jumps out."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(8); np.random.seed(8)
BPM = 66; BEAT = 60 / BPM; BAR = 4 * BEAT
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'F': ('F2', ['A3', 'C4', 'F4']), 'Dm': ('D2', ['A3', 'D4', 'F4']), 'Bb': ('A#1', ['A#3', 'D4', 'F4']), 'C': ('C2', ['G3', 'C4', 'E4']),
      'Gm': ('G1', ['A#3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4']), 'Am': ('A1', ['A3', 'C4', 'E4']), 'C7': ('C2', ['A#3', 'C4', 'E4'])}
TUNE = [(0, 'C4', 1), (1, 'F4', 1), (2, 'A4', 1), (3, 'C5', 3), (6, 'A#4', 1), (7, 'A4', 1), (8, 'G4', 4)]
TUNE_CH = ['F', 'Bb', 'C']; TUNE_CH_MIN = ['Dm', 'Bb', 'C']
OV = {}; GRID = [0.0]
def C_(t, ch): k = int(round(t * 10)); return OV.get(k, OV.get(k - 1, OV.get(k + 1, ch)))
REC = [False]
def EE(*a, **k):
    if REC[0]: E(*a, **k)
def tune(t0, inst, v=.45, g=.2, pan=0, tr=0, minor=False):
    g0 = GRID[0]; kb = max(0, int(np.ceil((t0 - g0 - .05) / BAR))); t0 = g0 + kb * BAR
    for j, ch in enumerate(TUNE_CH_MIN if minor else TUNE_CH): OV[int(round((t0 + j * BAR) * 10))] = ch
    for b, p, n in TUNE: EE(t0 + b * BEAT, inst, oc(p, tr) if tr else p, n * BEAT * .95, v, pan, g)
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
def bars_in(a, b):
    t, i = a, 0
    while t < b - .5: yield t, i; t += BAR; i += 1
def line(i): return VO[i]['t'], VO[i]['t'] + VO[i]['d']
title = next(s for s in SC if s['type'] == 'title'); endcard = next(s for s in SC if s['type'] == 'end')
cards = [s for s in SC if s['type'] == 'count']
spans = [('hook', 0.0, title['t0'])] + [(s['line'][:0] + ['c31a', 'c31b', 'c27', 'c18', 'c12', 'c5', 'c1', 'c0'][i], s['t0'], cards[i + 1]['t0'] if i + 1 < len(cards) else next(x for x in SC if x.get('line') == 'm01')['t0']) for i, s in enumerate(cards)]
spans.append(('end', next(x for x in SC if x.get('line') == 'm01')['t0'], DUR))
CARD_NOTE = ['A5', 'G5', 'F5', 'E5', 'D5', 'C5', 'A4', 'F4']   # a step lower each chapter

for PASS in (0, 1):
  REC[0] = bool(PASS); ev.clear()
  for idx, (name, a, b) in enumerate(spans):
    m0 = a + 2.6 if name != 'hook' else VO['h01']['t'] + .3   # after the number card has switched on
    GRID[0] = m0
    if name != 'hook' and name != 'end':
        ci = [s for s, _, _ in spans].index(name) - 1
        EE(a + .95, 'vibraphone', CARD_NOTE[ci], 3.5, .5, 0, .22)   # the number's note
    if name == 'hook':
        for t, i in bars_in(m0, title['t0'] - 1.0):
            ch = C_(t, ['F', 'Dm', 'Bb', 'C'][i % 4]); bb, cc = CH[ch]
            EE(t, 'upright', low(bb)[:-1] + '3', BAR * 1.05, .3, -.15, .14)
            for k, p in enumerate(cc): EE(t + BEAT * (1 + k), 'upright', p, BEAT * 1.5, .24, .1, .09)
            if i % 2 == 0: EE(t, 'vibraphone', cc[2], BAR, .3, .25, .08)
        tune(line('h04')[0], 'vibraphone', v=.42, g=.16, pan=.15)
    elif name in ('c31a', 'c31b', 'c27'):
        full = name == 'c27'
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, ['F', 'Dm', 'Bb', 'C'][i % 4]); bb, cc = CH[ch]
            EE(t, 'jazz_bass', low(bb), BEAT * 1.8, .4, 0, .2); EE(t + 2 * BEAT, 'jazz_bass', low(bb)[:-1] + str(int(low(bb)[-1])), BEAT * 1.5, .34, 0, .16)
            for k in (1, 3): EE(t + k * BEAT, 'upright', cc[0], BEAT * .9, .22, -.2, .08); EE(t + k * BEAT, 'upright', cc[1], BEAT * .9, .22, .2, .08)
            if i % 2 == 0: EE(t, 'vibraphone', cc[2], BAR * 1.5, .28, .3, .08)
            if full: EE(t, 'violas', cc[0], BAR + .3, .26, -.1, .06, attack=.8)
        tune(m0 + BAR * 2, 'clarinet' if full else 'vibraphone', v=.42, g=.16 if full else .15, pan=-.1)
        if full: tune(m0 + BAR * 9, 'vibraphone', v=.4, g=.14, pan=.2)
    elif name == 'c18':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, ['Dm', 'Bb', 'F', 'C'][i % 4]); bb, cc = CH[ch]
            EE(t, 'jazz_bass', low(bb), BAR * .9, .36, 0, .17)
            EE(t + BEAT, 'upright', cc[1], BEAT * 2, .22, .2, .08); EE(t + 3 * BEAT, 'upright', cc[0], BEAT, .2, -.2, .07)
            EE(t, 'cellos', low(bb), BAR + .3, .28, -.2, .08, attack=.9)
        tune(m0 + BAR * 2, 'vibraphone', v=.38, g=.13, minor=True)
    elif name == 'c12':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, ['Dm', 'Gm', 'Bb', 'A'][i % 4]); bb, cc = CH[ch]
            EE(t, 'cellos', low(bb), BAR + .3, .32, -.2, .11, attack=.8); EE(t, 'piano', low(bb)[:-1] + '2' if low(bb)[-1] != '1' else low(bb), BAR, .26, 0, .1)
            EE(t + 2 * BEAT, 'piano', cc[1], BEAT * 1.5, .2, .2, .07)
        tune(m0 + BAR * 3, 'piano', v=.34, g=.12, minor=True)
    elif name == 'c5':
        qs = [s for s in SC if s['type'] in ('paper', 'card') and a <= s['t0'] < b]
        quiet = [(q['t0'] - .3, q['t1'] + .2) for q in qs]
        for t, i in bars_in(m0, b - .5):
            if any(q0 - .5 < t + BAR and t < q1 for q0, q1 in quiet): continue
            ch = C_(t, ['Dm', 'Bb', 'Gm', 'A'][i % 4]); bb, cc = CH[ch]
            EE(t, 'contrabass', low(bb), BAR + .3, .32, 0, .1, attack=1.0); EE(t, 'cellos', cc[0][:-1] + '3', BAR + .3, .3, -.2, .1, attack=.9)
            if i % 2 == 0: EE(t, 'violas', cc[1], BAR * 2, .22, .2, .06, attack=1.2)
        for q0, q1 in quiet: EE(q0, 'cellos', 'D2', q1 - q0 + .4, .26, 0, .09, attack=1.0)
    elif name in ('c1', 'c0'):
        qs = [s for s in SC if s['type'] == 'card' and a <= s['t0'] < b]
        quiet = [(q['t0'] - .3, q['t1'] + .2) for q in qs]
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, ['Dm', 'Bb', 'Gm', 'A'][i % 4]); bb, cc = CH[ch]
            inq = any(q0 - .5 < t + BAR and t < q1 for q0, q1 in quiet)
            EE(t, 'piano', low(bb)[:-1] + '3' if not low(bb).endswith('1') else low(bb), BAR * 1.2, .24, 0, .09)
            if not inq and i % 2 == 0: EE(t + 2 * BEAT, 'piano', cc[1], BEAT * 2, .2, .15, .07)
            if i % 4 == 0: EE(t, 'vibraphone_bowed', cc[2], BAR * 2, .26, .2, .07)
    elif name == 'end':
        for t, i in bars_in(m0, endcard['t0'] - .5):
            ch = C_(t, ['F', 'Dm', 'Bb', 'C'][i % 4]); bb, cc = CH[ch]
            EE(t, 'cellos', low(bb), BAR + .3, .3, -.2, .1, attack=.9); EE(t, 'violas', cc[0], BAR + .3, .24, .15, .06, attack=1.0)
            EE(t, 'upright', cc[2], BEAT * 2, .22, .2, .07)
        tune(m0 + BAR * 2, 'horn', v=.42, g=.15, tr=-1)
        te = endcard['t0'] + 2.0; GRID[0] = te; tune(te, 'upright', v=.36, g=.15)
        for p in ('F2', 'A3', 'C4', 'F4'): EE(te + 12 * BEAT, 'upright', p, 7, .3, .1, .12)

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
# even the score: 2 s loudness pulled toward its median within −4/+3 dB (no horn or chord jumps out)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (3 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
# the hook's music stops dead at the title cut; nothing under the title clip; each chapter: the music breathes out into the number card
i0 = int((title['t0'] - .02) * SR); mus[i0:int((title['t0'] + 8.0) * SR)] = 0
for s in cards:
    f0, f1 = s['t0'] - 1.2, s['t0'] - .05; i0, i1 = int(f0 * SR), int(f1 * SR)
    mus[i0:i1] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, i1 - i0)))[:, None]
    # keep only the number's vibraphone note in the card's first 2.6 s (the chapter's bed starts after)

fx = np.zeros((N, 2), np.float32)
def crt(d=1.5, v=1.0):   # picture-tube warm-up: relay click, faint high whine, the hum swelling; all quiet
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    c = hp(noise(.03), 1500) * env_exp(.03, .004); y[:len(c)] += c * .5
    wh = np.sin(2 * np.pi * 15734 * t) * .012 * np.clip(t / .3, 0, 1) * np.exp(-np.maximum(0, t - .6) * 2.5); y += wh
    hum = (np.sin(2 * np.pi * 60 * t) * .5 + np.sin(2 * np.pi * 120 * t) * .3) * .02 * np.clip((t - .1) / .9, 0, 1) * np.exp(-np.maximum(0, t - 1.1) * 3); y += hum
    st = bp(noise(d), 2000, 9000)[:n] * .006 * np.clip((t - .5) / .5, 0, 1) * np.exp(-np.maximum(0, t - 1.0) * 4); y += st
    return (y * v).astype(np.float32)
for c in CU['cues']:
    if c['k'] == 'crt': y = crt(1.6, 1.0); add(fx, y, c['t'] + .02, 1.0, -.05); add(fx, y, c['t'] + .03, 1.0, .05)
    if c['k'] == 'crtlong': y = crt(2.6, 1.2); add(fx, y, c['t'], 1.0, -.05); add(fx, y, c['t'] + .01, 1.0, .05)
W_, wsr = sf.read(os.path.join(D, '../title-sequence/audio/whistle.wav')); W_ = soxr.resample(W_, wsr, SR) if wsr != SR else W_
W_ = W_.astype(np.float32) if W_.ndim == 2 else np.repeat(W_[:, None], 2, 1).astype(np.float32)
add(fx, W_[:, 0], title['t0'], .38, -.1); add(fx, W_[:, 1], title['t0'], .38, .1)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
for c in CU['cues']:
    if c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
fx += np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
# ── narration: every line levelled to the same loudness (RMS of its voiced part) ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
h7 = VO['h07']; i0, i1 = int(h7['t'] * SR), int((h7['t'] + h7['d'] + .2) * SR); fx[i0:i1] *= .55   # whistle under "This is Mill Town."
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
print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 14 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 14)[~vm]), 1))
