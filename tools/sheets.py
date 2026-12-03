#!/usr/bin/env python3
"""Preview sheets of every gathered asset → research/preview/*.jpg (labelled tiles, for the user to review)."""
import os, glob, json, textwrap
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
O = 'research/preview'; os.makedirs(O, exist_ok=True)
try: FT = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 15); FH = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 26)
except Exception: FT = FH = ImageFont.load_default()

def sheet(name, title, items, cols=5, tw=340, th=240):
    """items: list of (image path, label)."""
    rows = (len(items) + cols - 1) // cols; ch = th + 58
    S = Image.new('RGB', (cols * tw + 20, rows * ch + 60), (24, 22, 20)); d = ImageDraw.Draw(S)
    d.text((12, 14), title, font=FH, fill=(242, 237, 227))
    for k, (p, lab) in enumerate(items):
        x, y = 10 + (k % cols) * tw, 56 + (k // cols) * ch
        try:
            im = Image.open(p).convert('RGB'); im.thumbnail((tw - 10, th - 6)); S.paste(im, (x + (tw - 10 - im.width) // 2, y + (th - 6 - im.height) // 2))
        except Exception as e: d.text((x, y + 40), 'cannot open', font=FT, fill=(200, 80, 60))
        for j, ln in enumerate(textwrap.wrap(f'{k + 1}. {lab}', 44)[:3]): d.text((x, y + th + j * 17), ln, font=FT, fill=(220, 210, 195))
    S.save(f'{O}/{name}.jpg', quality=88); print(name, len(items))

# 1) aerials and now
AER = {'AR1Z00000010146': 'Bloomington, 9 Dec 1941 (USGS)', 'AR1VJA000010086': 'Bloomington, 23 Feb 1955', 'AR1VALE00020030': 'Bloomington, 10 Apr 1962',
       'AR1VBFR00010099': 'Bloomington, 29 Apr 1965', 'AR1VBNX00020099': 'Bloomington, 9 Jan 1967', 'NC1NHAP830257112': 'Bloomington, 27 Nov 1986 (NHAP)',
       'N10NAPPW10843172': 'Bloomington, 5 Apr 1998 (NAPP) — 4 days after the last TV', 'AR1VXA000010187': 'Springfield, 22 Mar 1959 (before the plant)',
       'AR1VCME00010089': 'Springfield, 30 Sep 1970 (the new plant)', 'AR1VDTW00020038': 'Springfield, 23 Jan 1975', 'NC1NHAP820405165': 'Springfield, 28 Feb 1985 (NHAP)',
       'N10NAPPW08527223': 'Springfield, 1 Apr 1996 (NAPP)'}
it = [(f'research/prev/{k}.jpg', v) for k, v in AER.items()]
it += [('raw/naip/BL_2025.png', 'Bloomington today, NAIP Aug 2025 (Catalent on the RCA ground)'), ('raw/naip/SP_2024.jpg', 'Springfield today, NAIP Jul 2024 (Bass Pro on the Zenith site)'),
       ('raw/naip/BL_2012.png', 'Bloomington, NAIP 2012')]
sheet('1_aerials', 'AERIALS — public domain (USGS EarthExplorer, USDA NAIP)', it, cols=5, th=300)

# 2) Flickr downloads
src = {}
if os.path.exists('SOURCES.jsonl'):
    for ln in open('SOURCES.jsonl', encoding='utf-8'):
        try: j = json.loads(ln); src[j.get('name') or j.get('file', '')] = j
        except Exception: pass
it = []
for p in sorted(glob.glob('raw/f_*.jpg')):
    n = os.path.basename(p)[:-4]; j = src.get(n, {})
    it.append((p, f"{n[2:]} — {j.get('license', '')} · {j.get('credit', '')}".strip()))
if it: sheet('2_flickr', 'FLICKR — downloaded (CC BY / CC BY-SA / public domain)', it, cols=5)

# 3) Commons candidates, in groups of 30
rows = [l.rstrip('\n').split('\t') for l in open('research/thumbs_commons/index.txt', encoding='utf-8') if l.strip()]
it = []
for r in rows:
    k, size, lic, title = r[0], r[1], r[2], r[3]
    f = next(iter(glob.glob(f'research/thumbs_commons/{k}.*')), None)
    if f: it.append((f, f'{title[:70]} — {lic}'))
for g in range(0, len(it), 30): sheet(f'3_commons_{g // 30 + 1}', f'WIKIMEDIA COMMONS candidates ({g + 1}–{min(g + 30, len(it))} of {len(it)}) — licence shown per item', it[g:g + 30], cols=5)

# 4) films: one strip of frames per film
FILMS = {'StoryofT1956': 'The Story of Television (RCA, 1956) — public domain', 'story_of_television': 'Story of Television (longer version, with colour ending) — public domain',
         'Televisi1961': 'Television Remote Control (Tuner) (RCA Victor, c.1961, colour) — public domain', 'NewSeven1959': 'New Seven-Function Remote Control for Color (RCA Victor, 1959, colour, silent) — public domain',
         'RCAPrese1939': 'RCA Presentation: Television (c.1939) — public domain', 'rca_victor': 'RCA Victor commercial (colour) — public domain',
         'Magicint1955': 'Magic in the Air (GM, 1955) — public domain', 'tomorrow_television': 'Television Tomorrow (c.1945) — public domain',
         '200394_Work_Simplification_RCA_Bloomington_Works': 'Work Simplification, RCA Bloomington Works (c.1950, silent) — NO LICENCE SHOWN: your decision'}
for k, (fid, lab) in enumerate(FILMS.items()):
    fr = sorted(glob.glob(f'research/thumbs_films/{fid}/*.jpg'))
    if fr: sheet(f'4_film_{k + 1}_{fid[:20]}', lab, [(p, os.path.basename(p)[3:-4] + ' s') for p in fr], cols=6, tw=300, th=200)
