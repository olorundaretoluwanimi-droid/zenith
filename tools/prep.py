#!/usr/bin/env python3
"""raw/ → assets/: stills as sRGB JPEG (long side ≤ 2400), film clips as 12 fps frame sequences (assets/film/<clip>/NNN.jpg),
the Supreme Court opinion page with word boxes (research/papers.json). Then assets/sizes.json and assets/clips.json.
Aligned aerial views are written by tools/aerials.py. Run with the library Python (Pillow, pypdfium2 from tools/pylib)."""
import os, glob, json, subprocess, sys, re
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); A = 'assets'; os.makedirs(A, exist_ok=True)
sys.path.insert(0, 'tools/pylib')

def save(src, name, maxs=2400, auto=False, crop=None):
    out = f'{A}/{name}.jpg'
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src): return
    im = Image.open(src)
    if getattr(im, 'n_frames', 1) > 1: im.seek(0)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (234, 223, 198, 255)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    if crop: im = im.crop(crop)
    if auto: im = ImageOps.autocontrast(im, cutoff=.5)
    if max(im.size) > maxs: im.thumbnail((maxs, maxs), Image.LANCZOS)
    im.save(out, quality=88)

# stills: Flickr (f_*), Commons (c_k###), NAIP crops
for f in sorted(glob.glob('raw/f_*.jpg') + glob.glob('raw/c_*.*')):
    n = os.path.splitext(os.path.basename(f))[0]; save(f, n, auto=n in ('c_k040', 'c_k070'))
for f in glob.glob('raw/naip/*.png') + glob.glob('raw/naip/*.jpg'):
    n = 'naip_' + os.path.splitext(os.path.basename(f))[0]; save(f, n, maxs=3000)

# ── film clips: (clip, film, start s, end s) — all Prelinger Archives, public domain ──
CLIPS = [('k_tube', 'Magicint1955', 313, 324), ('k_warm', 'Magicint1955', 324, 362), ('k_snow', 'Magicint1955', 187, 204),
         ('k_family55', 'Magicint1955', 384, 402), ('k_console', 'Televisi1961', 24, 48), ('k_remote61', 'Televisi1961', 138, 160),
         ('k_set61', 'Televisi1961', 160, 176), ('k_colorset59', 'NewSeven1959', 126, 145), ('k_remote59', 'NewSeven1959', 90, 100),
         ('k_line', 'StoryofT1956', 796, 830), ('k_vans', 'StoryofT1956', 829, 848), ('k_antennas', 'StoryofT1956', 60, 84),
         ('k_house', 'StoryofT1956', 846, 858), ('k_colorhome', 'story_of_television', 1448, 1466), ('k_colortube', 'story_of_television', 1102, 1120),
         ('k_fair39', 'StoryofT1956', 576, 600), ('k_line2', 'story_of_television', 780, 800)]
NC = {}
for c, src, a, b in CLIPS:
    d = f'{A}/film/{c}'
    if not (os.path.isdir(d) and os.listdir(d)):
        os.makedirs(d, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-i', f'raw/films/{src}.mp4', '-t', str(b - a),
                        '-vf', 'fps=12,scale=960:-2', '-q:v', '3', f'{d}/%03d.jpg'], check=True)
    NC[c] = len(os.listdir(d))

# ── the opinion, U.S. Reports 475 U.S. 574, page 592 (pdf page 19): render at 3× and box the quoted sentence ──
import pypdfium2 as pdfium
PAP = json.load(open('research/papers.json', encoding='utf-8')) if os.path.exists('research/papers.json') else {}
if 'op592' not in PAP:
    pdf = pdfium.PdfDocument('raw/docs/USREPORTS-475-574.pdf'); pg = pdf[18]; sc = 3
    img = pg.render(scale=sc).to_pil().convert('RGB'); img.save(f'{A}/op592.jpg', quality=90)
    tp = pg.get_textpage(); n = tp.count_chars(); txt = tp.get_text_range(); H = pg.get_height()
    want = "The alleged conspiracy's failure to achieve its ends in the two decades of its asserted operation is strong evidence that the conspiracy does not in fact exist."
    # find the sentence in the char stream, ignoring whitespace/hyphen breaks
    norm = lambda s: re.sub(r'[\s\-­￾’\']', '', s).lower()
    flat, idx = '', []
    for i in range(n):
        ch = tp.get_text_range(i, 1)
        if norm(ch): flat += norm(ch); idx.append(i)
    k = flat.find(norm(want)); assert k >= 0, 'sentence not found'
    chars = idx[k:k + len(norm(want))]
    # group the chars into line boxes
    lines = {}
    for i in chars:
        l, b, r, t = tp.get_charbox(i); key = round(b / 11)
        L = lines.setdefault(key, [l, b, r, t]); L[0] = min(L[0], l); L[1] = min(L[1], b); L[2] = max(L[2], r); L[3] = max(L[3], t)
    boxes = [[round(v[0] * sc), round((H - v[3]) * sc), round((v[2] - v[0]) * sc), round((v[3] - v[1]) * sc)] for _, v in sorted(lines.items(), key=lambda kv: -kv[0])]
    PAP['op592'] = dict(w=img.width, h=img.height, boxes=dict(q=boxes))
    json.dump(PAP, open('research/papers.json', 'w', encoding='utf-8'), indent=1)

sizes = {}
for f in glob.glob(f'{A}/*.jpg'):
    with Image.open(f) as im: sizes[os.path.basename(f)[:-4]] = list(im.size)
json.dump(sizes, open(f'{A}/sizes.json', 'w'), indent=0); json.dump(NC, open(f'{A}/clips.json', 'w'))
print(len(sizes), 'stills,', len(NC), 'clips', sum(NC.values()), 'frames; op592 boxes', PAP['op592']['boxes']['q'])
