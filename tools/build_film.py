#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json (scenes, voice starts, subtitles, credits) and audio/cues.json.
Episode 8, the countdown: cold open; the Mill Town title ("This is Mill Town." starts 1.2 s into the clip, as the logo appears);
then each chapter opens on its number card (the narrator says the number as the card switches on) and the corner counter keeps the count.
Shot values: a dict (one scene for the line), or cont(...) to keep the previous scene and add items.
'at' values: seconds after the line starts, or a negative fraction of the line."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.environ.get('DURFILE') or os.path.join(D, 'audio/vo/dur.json')))
PAPERS = json.load(open(os.path.join(D, 'research/papers.json'), encoding='utf-8'))
GEO = json.load(open(os.path.join(D, 'research/geo.json'), encoding='utf-8')) if os.path.exists(os.path.join(D, 'research/geo.json')) else {}
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 16.0, 1.2
PRE_CARD, CARD_LEAD = 0.5, 0.95   # quiet before a number card; the number is said as the card has switched on
QUIET = {'h03', 'h06', 'a07', 'b06', 'c10', 'd09', 'e08', 'f08', 'g10', 'k08', 'm07'}

def I(k, **o): return dict(k=k, **o)
def hero(img, tag, **k): return dict(type='hero', img=img, tag=tag, **k)
def clipS(c, tag, **k): return dict(type='hero', clip=c, tag=tag, box=[0, 0, 1920, 1080], noflash=1, **k)
def pair(L_, R_, **k): return dict(type='pair', L=L_, R=R_, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
def cont(**k): return dict(cont=True, **k)
def aer(img, tag, **k): return dict(type='aer', img=img, tag=tag, **k)
def tn(a, b, **k): return dict(type='thennow', a=a, b=b, **k)
def grid(n, frm, **k): return dict(type='grid', n=n, **{'from': frm}, **k)
def mp(**k): return dict(type='map', **k)
def page(img, tag, **k): return dict(type='page', img=img, tag=tag, **k)
def wall(photos, tag, **k): return dict(type='wall', photos=photos, tag=tag, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=100, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def poly(name): return GEO.get('polys', {}).get(name)

USGS = lambda place, date, prog='USGS': f'{place} FROM THE AIR · {date} · {prog} (PUBLIC DOMAIN)'
NAIP = lambda place, y: f'{place} FROM THE AIR · {y} · USDA NAIP (PUBLIC DOMAIN)'
BL = 'BLOOMINGTON'; SP = 'SPRINGFIELD'
A = {  # aligned aerial frames → (img, year, tag)
 'bl41': dict(img='aer_bl_1941', year=1941, tag=USGS(BL, '9 DEC 1941')), 'bl55': dict(img='aer_bl_1955', year=1955, tag=USGS(BL, '23 FEB 1955')),
 'bl62': dict(img='aer_bl_1962', year=1962, tag=USGS(BL, '10 APR 1962')), 'bl65': dict(img='aer_bl_1965', year=1965, tag=USGS(BL, '29 APR 1965')),
 'bl67': dict(img='aer_bl_1967', year=1967, tag=USGS(BL, '9 JAN 1967')), 'bl86': dict(img='aer_bl_1986', year=1986, tag=USGS(BL, '27 NOV 1986', 'USGS NHAP')),
 'bl98': dict(img='aer_bl_1998', year=1998, tag=USGS(BL, '5 APRIL 1998', 'USGS NAPP'), label='4 DAYS AFTER THE LAST TV'),
 'blnow': dict(img='aer_bl_now', year=2025, tag=NAIP(BL, 'AUG 2025'), grade='m', label='CATALENT'),
 'sp59': dict(img='aer_sp_1959', year=1959, tag=USGS(SP, '22 MARCH 1959')), 'sp70': dict(img='aer_sp_1970', year=1970, tag=USGS(SP, '30 SEPT 1970')),
 'sp75': dict(img='aer_sp_1975', year=1975, tag=USGS(SP, '23 JAN 1975')), 'sp85': dict(img='aer_sp_1985', year=1985, tag=USGS(SP, '28 FEB 1985', 'USGS NHAP')),
 'sp96': dict(img='aer_sp_1996', year=1996, tag=USGS(SP, '1 APRIL 1996', 'USGS NAPP')), 'spnow': dict(img='aer_sp_now', year=2024, tag=NAIP(SP, 'JULY 2024'), grade='m', label='BASS PRO SHOPS'),
}
def AE(k, **o): d = dict(A[k]); d.update(o); return d
def AERS(k, **o): a = A[k]; return aer(a['img'], a['tag'], grade=a.get('grade', 'b'), cam=o.pop('cam', [[0, 960, 540, 1.0, 0], [12, 960, 540, 1.08, 0]]), **o)
PL = lambda: ([I('outline', poly=poly('bl_plant'), at=.6, label='RCA PLANT')] if poly('bl_plant') else [])
PS = lambda: ([I('outline', poly=poly('sp_plant'), at=.6, label='ZENITH PLANT')] if poly('sp_plant') else [])
FILMTAG = {'k_warm': '"MAGIC IN THE AIR" · GENERAL MOTORS, 1955 · PRELINGER ARCHIVES (PUBLIC DOMAIN)', 'k_tube': '"MAGIC IN THE AIR" · GENERAL MOTORS, 1955 · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'k_snow': '"MAGIC IN THE AIR" · GENERAL MOTORS, 1955 · PRELINGER ARCHIVES (PUBLIC DOMAIN)', 'k_family55': '"MAGIC IN THE AIR" · GENERAL MOTORS, 1955 · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'k_console': 'RCA VICTOR CONSOLE AND REMOTE · RCA FILM, c. 1961 · PRELINGER ARCHIVES (PUBLIC DOMAIN)', 'k_remote61': 'RCA VICTOR REMOTE · RCA FILM, c. 1961 · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'k_set61': 'RCA VICTOR CONSOLE · RCA FILM, c. 1961 · PRELINGER ARCHIVES (PUBLIC DOMAIN)', 'k_colorset59': 'RCA VICTOR COLOUR SET · RCA FILM, 1959 · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'k_line': 'AN RCA TELEVISION ASSEMBLY LINE · "THE STORY OF TELEVISION", RCA, 1956 · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'k_line2': 'RCA TELEVISION PRODUCTION · "THE STORY OF TELEVISION", RCA, 1956 · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'k_vans': 'TV SERVICE VANS · "THE STORY OF TELEVISION", RCA, 1956 · PRELINGER ARCHIVES (PUBLIC DOMAIN)', 'k_antennas': 'ROOFTOP ANTENNAS · "THE STORY OF TELEVISION", RCA, 1956 · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'k_colorhome': 'COLOUR TELEVISION · "THE STORY OF TELEVISION", RCA, 1956 · PRELINGER ARCHIVES (PUBLIC DOMAIN)'}
T = {  # picture tags
 'c_k015': 'ZENITH\'S PORTABLE STATION WJAZ, CHICAGO, 1924 · ZENITH PUBLICITY PHOTO (PUBLIC DOMAIN)', 'c_k019': 'ZENITH RADIO STATION, CHICAGO · POSTCARD · NEWBERRY LIBRARY (PUBLIC DOMAIN)',
 'c_k012': 'LT. CMDR. E.F. McDONALD, 8 APRIL 1925 · NATIONAL PHOTO CO., LIBRARY OF CONGRESS (PUBLIC DOMAIN)', 'c_k018': 'ZENITH MODEL 705 RADIO, c. 1934 · PHOTO: JOE HAUPT (CC BY-SA 2.0)',
 'c_k020': 'A ZENITH PICTURE-TUBE BOX · PHOTO: TPDWKOUAA (CC BY-SA 4.0)', 'c_k051': 'POST-WAR TELEVISION SETS · EARLY TELEVISION MUSEUM · PHOTO: DOGSRNICE (CC BY-SA 4.0)',
 'c_k010': 'BLOOMINGTON, INDIANA · POSTCARD · PHOTO: STEVE SHOOK (CC BY 2.0)', 'c_k028': 'MONROE COUNTY COURTHOUSE, BLOOMINGTON · PHOTO: NYTTEND (PUBLIC DOMAIN)',
 'c_k041': 'RCA VICTOR T-100, 1949 · FINNISH MUSEUM OF ... (CC BY 4.0)', 'c_k040': 'RCA CT-100 SERVICE GUIDE, 1954 (PUBLIC DOMAIN)', 'c_k034': 'RCA COLOUR PROTOTYPE, 1953–54 · PHOTO: ETHAN LONG (CC BY-SA 2.0)',
 'c_k037': 'RCA VICTOR COLOR TV ADVERTISEMENT, 1959 (PUBLIC DOMAIN)', 'c_k024': '1950s LIVING ROOM · OHIO HISTORY CENTER · PHOTO: DOGSRNICE (CC BY-SA 4.0)',
 'f_spacecmd1956': 'ZENITH SPACE COMMAND, 1956 · PHOTO: MARCIN WICHARY (CC BY 2.0)', 'f_spacecmd3': 'ZENITH SPACE COMMAND · PHOTO: JOE HAUPT (CC BY-SA 2.0)',
 'f_oldschool_zenith': 'A ZENITH DEALER\'S SIGN · PHOTO: FRANKIELEON (CC BY 2.0)', 'f_boyetts_tv': 'BOYETT\'S TV · PHOTO: STEVE SNODGRASS (CC BY 2.0)', 'f_tvcenter': 'LAURINBURG TV CENTER · PHOTO: GERRY DINCHER (CC BY-SA 2.0)',
 'f_tubetester': 'TUBE TESTER · PHOTO: WINDELL OSKAY (CC BY 2.0)', 'c_k052': 'RCA TUBE TESTER · OKLAHOMA HISTORY CENTER (PUBLIC DOMAIN)',
 'c_k070': 'RCA TAIWAN LIMITED IS HIRING · CENTRAL DAILY NEWS, DEC 1969 (PUBLIC DOMAIN)', 'c_k055': 'ZENITH CHROMACOLOR · POSTCARD, TICHNOR BROTHERS (PUBLIC DOMAIN)',
 'c_k069': 'THE SUPREME COURT OF THE UNITED STATES · PHOTO: JOE RAVI (CC BY-SA 3.0)', 'c_k076': 'THE SUPREME COURT, 1976 · ROBERT S. OAKES (PUBLIC DOMAIN)',
 'c_k077': 'JUSTICE LEWIS F. POWELL JR. · ROBERT S. OAKES (PUBLIC DOMAIN)', 'c_k065': 'THE SUPREME COURT COURTROOM · THEODOR HORYDCZAK (PUBLIC DOMAIN)',
 'c_k079': 'A ZENITH SET "ASSEMBLED IN MEXICO", 1985 · PHOTO: JOE HAUPT (CC BY-SA 2.0)', 'c_k046': 'INSIDE A PICTURE-TUBE SET · EARLY TELEVISION MUSEUM · PHOTO: DOGSRNICE (CC BY-SA 4.0)',
 'c_k002': 'ZENITH\'S HEADQUARTERS, 1000 MILWAUKEE AVE, GLENVIEW · PHOTO: BOLOTIN (CC BY-SA 3.0)', 'c_k066': 'DOWNTOWN MELROSE PARK, ILLINOIS · PHOTO: DENNISYERGER84 (CC BY-SA 4.0)',
 'c_k045': 'A PICTURE TUBE, CUT IN HALF · EARLY TELEVISION MUSEUM · PHOTO: DOGSRNICE (CC BY-SA 4.0)', 'c_k068': 'THE SQUARE, SPRINGFIELD, MISSOURI · PHOTO: BRIAN SIMS (CC BY-SA 4.0)',
 'c_k072': 'A ROOFTOP TV ANTENNA · PHOTO: HIGH CONTRAST (CC BY 3.0 DE)', 'f_atsc_antenna': 'A DIGITAL TUNER AND AN ANTENNA · PHOTO: DAVE MATHEWS (CC BY-SA 2.0)',
 'f_firstcolor_rca': '"OUR FIRST COLOR TV. MADE BY RCA." MID-1960s · PHOTO: ROBERT ASHWORTH (CC BY 2.0)', 'c_k047': 'A FAMILY WATCHING TELEVISION, 1958 · EVERT F. BAUMGARDNER, NATIONAL ARCHIVES (CC0)',
 'c_k023': 'A 1950s RCA VICTOR · OHIO HISTORY CENTER · PHOTO: DOGSRNICE (CC BY-SA 4.0)', 'f_catalent1': 'CATALENT, BLOOMINGTON · PHOTO: ITB495 (PUBLIC DOMAIN)',
 'c_k067': 'DOWNTOWN SPRINGFIELD, MISSOURI · PHOTO: PAULISAWOOF (PUBLIC DOMAIN)',
}
T['c_k041'] = 'RCA VICTOR T-100, 1949 · FINNISH TELEVISION MUSEUM (CC BY 4.0)'
H = lambda img, **k: hero(img, T[img], **k)
FULL = [0, 0, 1920, 1080]

S = {
 # ── cold open ──
 'h01': AERS('bl98', items=PL() + [ST('1 APRIL 1998', at=.4, x=1500, y=900, s=60)], cam=[[0, 960, 540, 1.0, 0], [14, 960, 560, 1.1, 0]]),
 'h02': H('c_k023', box=FULL, noflash=1, z=[1.02, 1.12], items=[CT(65000000, 'TVs BUILT IN BLOOMINGTON', at=.3, x=1360, y=860, s=110)]),
 'h03': dict(type='tube', clip='k_warm', tag=FILMTAG['k_warm'], pre='k_console', preTag=FILMTAG['k_console'], on=-.6, onDur=2.6),
 'h04': grid(31, 31, at=.3, label='AMERICAN COMPANIES MAKING TVs, 1948', tag='COUNT: IEEE SPECTRUM, "THE DAY THE U.S. TV INDUSTRY DIED"'),
 'h05': clipS('k_line', FILMTAG['k_line'], z=[1.0, 1.06]),
 'h06': H('c_k047', box=FULL, noflash=1, z=[1.0, 1.08]),
 # h07 "This is Mill Town." plays over the title sequence
 # ── 31 · Chicago ──
 'a02': H('c_k015', z=[1.0, 1.08], items=[ST('1918', at=-.5, x=1560, y=900, s=70)]),
 'a03': typ(['9ZN', 'Z-NITH → ZENITH'], s=120, step=.9, img='c_k019', redLine=0, at=.3),
 'a04': pair(dict(img='c_k012', box=[120, 110, 640, 820], tag=T['c_k012']), dict(img='c_k019', box=[840, 170, 960, 700], at=-.5, tag=T['c_k019']),
             items=[ST('1923', at=-.45, x=1580, y=930, s=64)]),
 'a05': pair(dict(img='c_k018', box=[110, 140, 820, 720], tag=T['c_k018']), dict(img='c_k020', box=[990, 140, 820, 720], at=-.55, tag=T['c_k020']),
             items=[ST('1948 · RAULAND', at=-.5, x=1400, y=900, s=52)]),
 'a06': H('c_k051', z=[1.0, 1.08], items=[CT(31, 'COMPANIES', at=-.62, x=1180, y=820, s=110), CT(103, 'MODELS', at=-.3, x=1600, y=820, s=110)]),
 'a07': mp(view=dict(lon0=-99, lon1=-79, lat0=31.5, lat1=44), border=False, places=[dict(id='chicago', at=.2, sub='ZENITH'), dict(id='bloomington', at=-.6, c='dim', label='?'), dict(id='springfield', at=-.4, c='dim', label='?', al='right')], title='WHERE WOULD THEY BUILD THEM ALL?'),
 # ── 31 · Bloomington ──
 'b02': AERS('bl41', items=[ST('1940 · RCA', at=.4, x=1500, y=900, s=60)]),
 'b03': wall([dict(img='c_k007', x=520, y=350, w=760, h=530, r=-2, at=.2, cap='CHASSIS ASSEMBLY LINE'), dict(img='c_k006', x=1380, y=330, w=600, h=420, r=2, at=-.55, cap='COIL WINDER'),
              dict(img='c_k009', x=1000, y=780, w=560, h=390, r=-1, at=-.3, cap='FINAL INSPECTION')], 'RCA VICTOR, CAMDEN, NEW JERSEY · NATIONAL ARCHIVES (PUBLIC DOMAIN)', cam=[[0, 960, 540, 1.0, 0], [14, 960, 540, 1.05, 0]]),
 'b04': clipS('k_line', FILMTAG['k_line'], items=[ST('6 SEPT 1949', at=-.55, x=1500, y=170, s=60), I('txt', text='"TV DAY"', x=1500, y=290, s=54, w=700, al='center', at=-.4)]),
 'b05': pair(dict(img='c_k034', box=[110, 120, 900, 780], tag=T['c_k034']), dict(img='c_k040', box=[1080, 90, 700, 900], at=-.45, tag=T['c_k040']),
             items=[ST('25 MARCH 1954', at=.5, x=560, y=900, s=56)]),
 'b06': page('c_k037', T['c_k037'], items=[CT(1000, 'ABOUT, 15-INCH SCREEN', pre='$', at=.3, x=1560, y=760, s=110)]),
 # ── 27 · the living room ──
 'c02': clipS('k_console', FILMTAG['k_console'], items=[I('txt', text='RCA   > 20%', x=110, y=860, s=60, w=700, f='Mono', at=-.25), I('txt', text='ZENITH > 20%', x=110, y=940, s=60, w=700, f='Mono', at=-.15)]),
 'c03': H('c_k024', box=FULL, noflash=1, z=[1.0, 1.1]),
 'c04': H('f_spacecmd1956', z=[1.0, 1.06], fy=.4, items=[ST('1956', at=.4, x=1580, y=200, s=70)]),
 'c05': H('f_spacecmd3', box=FULL, noflash=1, z=[1.04, 1.1], items=[I('rings', x=700, y=380, at=-.75, R=900, a0=-2.6, a1=-1.4, label='TOO HIGH TO HEAR', lx=-480, ly=-200)]),
 'c06': H('f_oldschool_zenith', z=[1.0, 1.06]),
 'c07': wall([dict(img='f_boyetts_tv', x=470, y=330, w=620, h=420, r=-3, at=.2, cap='BOYETT\'S TV'), dict(img='f_tvcenter', x=1300, y=360, w=620, h=400, r=2.5, at=-.4, cap='LAURINBURG TV CENTER'),
              dict(img='f_tubetester', x=900, y=760, w=520, h=390, r=-1.5, at=-.62, cap='THE TUBE TESTER')], 'TV SHOPS AND A TUBE TESTER · PHOTOS: STEVE SNODGRASS, GERRY DINCHER, WINDELL OSKAY (CC BY / BY-SA 2.0)',
             cam=[[0, 960, 540, 1.0, 0], [10, 960, 560, 1.05, 0]]),
 'c08': AERS('bl65', items=[CT(8000, 'PEOPLE AT ITS PEAK', at=-.45, x=1460, y=880, s=110)]),
 'c09': clipS('k_line2', FILMTAG['k_line2'], items=[ST('1964 · 5,000 WALK OUT', at=.3, x=1360, y=180, s=50), ST('1968 · 2,000+ LAID OFF', at=-.32, x=1360, y=300, s=50, seed=2)]),
 'c10': clipS('k_set61', FILMTAG['k_set61']),
 # ── 18 · Memphis and Springfield ──
 'd02': grid(18, 27, at=.3, names=['Westinghouse', 'DuMont', 'Capehart', 'Conrac', 'Hoffman', 'Mattison', 'Olympic', 'Symphonica', 'TraVler'], namesAt=.8, foot='LEFT THE TV BUSINESS BY 1968'),
 'd03': mp(view=dict(lon0=-99, lon1=-79, lat0=31.5, lat1=44), border=False, places=[dict(id='bloomington', at=.2), dict(id='memphis', at=-.5), dict(id='springfield', at=-.3, al='right')], title='TWO WARNINGS'),
 'd04': mp(view=dict(lon0=-99, lon1=-79, lat0=31.5, lat1=44), border=False, places=[dict(id='bloomington', at=0), dict(id='memphis', at=0), dict(id='springfield', at=0, al='right', c='dim')],
           moves=[dict(**{'from': 'bloomington'}, to='memphis', at=-.55, label='1966 · COLOUR', ly=30)], title='RCA MOVES COLOUR PRODUCTION'),
 'd05': page('c_k070', T['c_k070'], rot=1, items=[ST('JAN 1971', at=.3, x=1550, y=860, s=64), I('txt', text='MEMPHIS STOPS MAKING TVs', x=1550, y=960, s=30, f='Mono', w=600, al='center', at=.6)]),
 'd06': AERS('sp59', items=[ST('123 ACRES · 1967', at=-.5, x=1480, y=900, s=56)]),
 'd07': AERS('sp70', items=[I('outline', poly=poly('sp70_plant'), at=-.4, label='ZENITH PLANT'), ST('SEPT 1970', at=-.45, x=1520, y=900, s=60)]),
 'd08': H('c_k055', z=[1.0, 1.08]),
 'd09': grid(18, 18, at=.2),
 # ── 12 → 6 · the 1970s ──
 'e02': grid(12, 18, at=.3, names=['Emerson', 'Arvin', 'Setchell-Carlson', 'TMA', 'Teledyne Packard Bell'], namesAt=.6, foot='GONE BY THE EARLY 1970s'),
 'e03': mp(view=dict(lon0=-130, lon1=-70, lat0=15, lat1=50), places=[dict(id='chicago', at=0, c='dim'), dict(id='bloomington', at=0, c='dim', label=''), dict(id='springfield', at=0, c='dim', label='')],
           moves=[dict(**{'from': 'chicago'}, to='chicago', off=[150, 520], at=.3, dur=2.0, bend=-.15), ], items=[I('txt', text='← IMPORTS FROM JAPAN', x=200, y=470, s=34, f='Mono', w=600, at=.6)], border=False),
 'e04': typ(['1974', 'ZENITH GOES TO COURT'], s=110, step=.8, redLine=0, img='c_k065', at=.25),
 'e05': grid(9, 12, at=.3, names=['Motorola → Matsushita (Japan)', 'Magnavox → Philips (Netherlands)', 'Philco → GTE Sylvania'], namesAt=1.0, foot='1974'),
 'e06': mp(places=[dict(id='chicago', at=0), dict(id='matamoros', at=-.55, sub='1971'), dict(id='reynosa', at=-.25, al='right', sub='1978')],
           moves=[dict(**{'from': 'chicago'}, to='matamoros', at=-.6, dur=1.4), dict(**{'from': 'chicago'}, to='chicago', off=[120, 600], at=-.45, dur=1.2, bend=.1, offLabel='TAIWAN · 1971'),
                  dict(**{'from': 'chicago'}, to='reynosa', at=-.25, dur=1.4, bend=.28)], title='ZENITH BUILDS ABROAD'),
 'e07': grid(6, 9, at=.2, names=['Admiral (1978)'], namesAt=.5, foot='6 LEFT'),
 'e08': H('c_k075', z=[1.0, 1.06]) if False else H('c_k069', box=FULL, noflash=1, z=[1.0, 1.06]),
 # ── 5 → 1 · Washington ──
 'f02': grid(5, 6, at=.3, names=['GTE Sylvania → Philips (1981)'], namesAt=.6),
 'f03': H('c_k069', box=FULL, noflash=1, z=[1.04, 1.12]),
 'f04': H('c_k076', z=[1.0, 1.06], items=[ST('26 MARCH 1986', at=.2, x=1520, y=180, s=58), ST('5–4', at=-.4, x=1560, y=880, s=110, seed=3)]),
 'f05': H('c_k077', z=[1.0, 1.06], fy=.3, items=[CT(21, 'JAPANESE COMPANIES, OR THEIRS', at=.3, x=1460, y=820, s=120)]),
 'f06': H('c_k065', box=FULL, noflash=1, z=[1.02, 1.1]),
 'f07': typ(['1986 · GE BUYS RCA', '1987 · RCA TVs → THOMSON, FRANCE'], s=80, step=1.6, img='aer_bl_1998', grade='b', at=.2),
 'f08': grid(1, 5, at=.3, names=['Wells-Gardner, Curtis-Mathes (1984)', 'GE and RCA → Thomson (1987)'], namesAt=.4, foot='ZENITH IS THE LAST'),
 # ── 1 · Springfield ──
 'g02': H('c_k079', z=[1.0, 1.08], items=[ST('1988', at=.3, x=1560, y=200, s=70)]),
 'g03': AERS('sp96', items=PS() + [ST('1992', at=.2, x=1560, y=170, s=64), CT(1500, 'JOBS TO MEXICO', at=.5, x=1460, y=880, s=110)]),
 'g04': typ(['ONE ASSEMBLY LINE'], s=110, img='aer_sp_1996', grade='b', at=.3),
 'g05': typ(['SWORN STATEMENTS', 'U.S. COMMERCE DEPARTMENT'], s=80, step=1.2, img='c_k067', grade='m', at=-.55),
 'g06': H('c_k046', z=[1.0, 1.1]),
 'g07': mp(view=dict(lon0=-105, lon1=-85, lat0=23, lat1=40), places=[dict(id='springfield', at=0), dict(id='mcallen', at=-.4, sub='MAY 1993'), dict(id='reynosa', at=-.3, al='right', dy=40)],
           moves=[dict(**{'from': 'springfield'}, to='mcallen', at=-.45, dur=1.6, label='WHAT WAS LEFT OF THE LINE', lx=-40)], title='10 MILES FROM THE BORDER'),
 'g08': tn(AE('sp96'), AE('spnow'), wipe=-.5, lines=[dict(poly=poly('sp_plant'), at=.2, label='ZENITH', keep=1)], items=[ST('1994', at=-.3, x=960, y=900, s=64)]),
 'g09': H('c_k002', z=[1.0, 1.06], items=[ST('1995 · LG', at=.4, x=1500, y=880, s=64)]),
 'g10': grid(0, 1, at=-.3, names=['Zenith → LG, South Korea (1995)'], namesAt=-.25, foot='NO AMERICAN COMPANY'),
 # ── 0 · 1998 ──
 'k02': AERS('bl98', items=PL() + [ST('FEB 1997', at=.3, x=1520, y=170, s=58), ST('→ 1 APRIL 1998', at=-.3, x=1460, y=900, s=58, seed=2)]),
 'k03': mp(places=[dict(id='bloomington', at=0), dict(id='juarez', at=-.5)], moves=[dict(**{'from': 'bloomington'}, to='juarez', at=-.55, dur=1.8, label='$17 AN HOUR', ly=-24)]),
 'k04': clipS('k_line', FILMTAG['k_line'], items=[CT(1100, 'STILL ON THE LINE', at=.2, x=1460, y=880, s=110)]),
 'k05': AERS('bl98', items=PL() + [ST('5 APRIL 1998', at=-.5, x=1500, y=900, s=60)], cam=[[0, 980, 620, 1.25, 0], [10, 980, 620, 1.45, 0]]),
 'k06': H('c_k066', z=[1.0, 1.08], items=[ST('DEC 1998', at=-.4, x=1540, y=200, s=64)]),
 'k07': H('c_k045', z=[1.0, 1.08], items=[CT(3500000, 'PICTURE TUBES A YEAR', at=-.5, x=1400, y=880, s=96)]),
 'k08': clipS('k_snow', FILMTAG['k_snow']),
 # ── today ──
 'm01': typ(['TODAY'], s=150, img='aer_bl_now', grade='m', dim=.6),
 'm02': tn(AE('bl98'), AE('blnow'), wipe=.2, wipeDur=2.8, lines=[dict(poly=poly('bl_plant'), at=.1, label='RCA', keep=1)]),
 'm03': AERS('spnow', items=PS(), cam=[[0, 960, 640, 1.2, 0], [12, 960, 640, 1.35, 0]]),
 'm04': pair(dict(img='c_k028', box=[110, 140, 820, 760], tag=T['c_k028']), dict(img='c_k067', box=[990, 140, 820, 760], at=-.5, tag=T['c_k067'])),
 'm05': dict(type='signal', img='c_k072', tag=T['c_k072'], items=[ST('1994', at=-.42, x=1540, y=190, s=60), ST('DEC 1996', at=-.2, x=1540, y=300, s=60, seed=2)]),
 'm06': clipS('k_antennas', FILMTAG['k_antennas']),
 'm07': dict(type='signal', img='c_k072', tag=T['c_k072'], head='THE SIGNAL ZENITH DESIGNED'),
 'm08': H('f_firstcolor_rca', z=[1.0, 1.06]),
 'm09': typ(['Next time on Mill Town', 'Schenectady'], s=90, step=.9, redLine=1),
}
NUMS = {'c31a': (31, 31, 'Chicago', '1918–1948'), 'c31b': (31, 31, 'Bloomington, Indiana', '1940–1954'), 'c27': (27, 31, 'The living room', '1956–1968'),
        'c18': (18, 27, 'Memphis and Springfield', '1966–1971'), 'c12': (12, 18, 'The 1970s', '1970–1978'), 'c5': (5, 6, 'Washington', '1981–1987'),
        'c1': (1, 5, 'Springfield, Missouri', '1988–1995'), 'c0': (0, 1, 'Bloomington and Melrose Park', '1998')}
CNT = {'hook': None, 'c31a': 31, 'c31b': 31, 'c27': 27, 'c18': 18, 'c12': 12, 'c5': 5, 'c1': 1, 'c0': 0, 'end': 0}
CNT_AFTER = {'e05': 9, 'e07': 6, 'f08': 1, 'g10': 0}   # the corner counter changes after these lines
CARDS = {l['id']: l.get('card') for l in L}

# ── timeline ──
scenes, subs, voice, cues = [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.6; prev_ch = None; title_t = None; cnt = None
for l in L:
    lid, ch = l['id'], l['chapter']
    if ch != prev_ch: cnt = CNT[ch]
    if lid in CARDS and CARDS[lid]:   # a silent quote card (or the opinion page)
        c = CARDS[lid]; sh = copy.deepcopy(S.get(lid, {}))
        if c.get('kind') == 'paper':
            sc = dict(type='paper', paper='op592', hl=['q'], src='U.S. REPORTS · 475 U.S. 574 · MATSUSHITA v. ZENITH · 26 MARCH 1986 · PAGE 592 (PUBLIC DOMAIN)', zAt=.4, hlAt=1.6, hlPer=.8,
                      card=dict(q=c['q'], fs=40, who=c['who'], role=c['role']), cardAt=4.0)
        else:
            bg = {'q01': dict(clip='k_line'), 'q03': dict(img='aer_sp_1996'), 'q04': dict(clip='k_line2'), 'q05': dict(img='aer_bl_1998'), 'q06': dict(clip='k_line'), 'q07': dict(img='c_k066', grade='m')}.get(lid, {})
            sc = dict(type='card', q=c['q'], who=c['who'], role=c['role'], src=c['src'], **bg)
        sc.update(sh); sc['cnt'] = cnt; add(sc, t); cues.append(dict(k='paper', t=round(t, 3))); t += c['hold'] + .9; prev_ch = ch; continue
    d = DUR[lid]
    if ch != prev_ch and ch in NUMS:   # a new chapter: the number card carries the chapter's first line (the number itself)
        t += PRE_CARD; n, frm, place, yrs = NUMS[ch]
        add(dict(type='count', n=n, **{'from': frm}, place=place, years=yrs, cnt=cnt, line=lid, tag='COUNT: IEEE SPECTRUM, "THE DAY THE U.S. TV INDUSTRY DIED"'), t)
        cues.append(dict(k='crt', t=round(t, 3)))
        vt = t + CARD_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); subs.append(dict(t0=round(vt, 3), t1=round(vt + d, 3), text=' · '.join(l['subs'])))
        t = max(vt + d + .8, t + 3.6); prev_ch = ch; continue
    prev_ch = ch; vt = t
    if lid == 'h07':   # "This is Mill Town." — the title clip starts TAG_IN s before the line, so the words land as the logo appears
        t0 = round((vt + .2) * 30) / 30; title_t = t0; vt = t0 + TAG_IN; add(dict(type='title'), t0)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=t0))
        t = t0 + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d; sc['cnt'] = cnt
        add(sc, max(0.0, vt - .25))
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        tot = sum(len(s) for s in l['subs']); a = vt
        for s in l['subs']:
            b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP)
    if lid in CNT_AFTER: cnt = CNT_AFTER[lid]
end = add(dict(type='end', img='f_firstcolor_rca'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
CREDITS = ['What Happened to Zenith and RCA? The Last TVs Made in America',
           'AERIAL PHOTOGRAPHS · USGS (1941–1998, PUBLIC DOMAIN) · USDA NAIP (2024–2025, PUBLIC DOMAIN)',
           'FILMS · "THE STORY OF TELEVISION" (RCA, 1956) · RCA VICTOR FILMS (1959, c.1961) · "MAGIC IN THE AIR" (GM, 1955) · PRELINGER ARCHIVES (PUBLIC DOMAIN)',
           'THE COURT · U.S. REPORTS, 475 U.S. 574 (1986) · ROBERT S. OAKES · THEODOR HORYDCZAK',
           'PHOTOGRAPHS · NATIONAL ARCHIVES · LIBRARY OF CONGRESS · EARLY TELEVISION MUSEUM · OHIO HISTORY CENTER · JOE HAUPT · MARCIN WICHARY',
           'ROBERT ASHWORTH · STEVE SNODGRASS · GERRY DINCHER · WINDELL OSKAY · DAVE MATHEWS · ETHAN LONG · STEVE SHOOK · BRIAN SIMS · ITB495 · AND OTHERS',
           '(CC BY / CC BY-SA / CC0 / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'WORDS · WIRED (1997) · REASON (1993) · WBEZ CHICAGO (2008) · FIGURES · IEEE SPECTRUM · MISSOURI DNR · SPRINGFIELD BUSINESS JOURNAL',
           'MUSIC · ORIGINAL SCORE']
papers = {k: dict(w=v['w'], h=v['h'], boxes=v['boxes']) for k, v in PAPERS.items()}
film = dict(dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS, papers=papers)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'pair', 'wall', 'page') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] == 'tube': cues.append(dict(k='crtlong', t=round(s['t0'] + (-s['on'] * s['vd'] if s.get('on', 0) < 0 else s.get('on', 0)), 3)))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line'), cnt=s.get('cnt')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t} (frame {round(title_t * 30)})')
for s in scenes:
    if s['type'] == 'count': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['n']} · {s['place']}")
