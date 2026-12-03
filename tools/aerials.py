#!/usr/bin/env python3
"""Then-and-now aerials, aligned building for building.
  • NOW: a NAIP crop centred on each plant (Planetary Computer, lon/lat plate carrée, 1920×1080, 2600 m wide) → assets/aer_<site>_now.jpg
  • DOQ (USGS orthophoto quads, georeferenced UTM/NAD83): reprojected straight into the same view with their GeoTIFF tags → these ARE the
    1998 Bloomington and 1996 Springfield pictures (assets/aer_bl_1998.jpg, aer_sp_1996.jpg) and the reference for older frames.
  • older frames: a prior from the recorded centre and photo scale, tried at 0/90/180/270°, then SIFT + RANSAC (similarity, small correction)
    against the DOQ view — or the nearest already-aligned older year (black and white to black and white) when that holds more inliers.
  → assets/aer_<site>_<year>.jpg + research/regcheck/<site>_<year>.jpg. Cache research/H.json."""
import os, json, math, glob
import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); cv2.setNumThreads(2)
OUT = (1920, 1080); WM = 2600.0; MPV = WM / OUT[0]
SITES = {'bl': dict(lon=-86.5440, lat=39.1529, doq=['DI00000000976226'], doqyear=1998),
         'sp': dict(lon=-93.2454, lat=37.2380, doq=['DI00000000843040', 'DI00000000731021'], doqyear=1996)}
FT = 9 * .0254
FR = {'AR1Z00000010146': ('bl', 1941, 15300, 39.148491, -86.523581), 'AR1VJA000010086': ('bl', 1955, 19000, 39.160552, -86.544242),
      'AR1VALE00020030': ('bl', 1962, 24000, 39.149059, -86.559304), 'AR1VBFR00010099': ('bl', 1965, 24000, 39.16779, -86.536023),
      'AR1VBNX00020099': ('bl', 1967, 24000, 39.172402, -86.522082), 'NC1NHAP830257112': ('bl', 1986, 58000, 39.1666, -86.5625),
      'AR1VXA000010187': ('sp', 1959, 18000, 37.24102, -93.24813), 'AR1VCME00010089': ('sp', 1970, 24000, 37.233881, -93.248738),
      'AR1VDTW00020038': ('sp', 1975, 42000, 37.237962, -93.222049), 'NC1NHAP820405165': ('sp', 1985, 58000, 37.25, -93.3125)}
WORK = 2.0
os.makedirs('research/regcheck', exist_ok=True)
HC = json.load(open('research/H.json')) if os.path.exists('research/H.json') else {}
HC = {k: v for k, v in HC.items() if v.get('v') == 4}

def ll2utm(lat, lon, zone):   # GRS80 transverse Mercator (NAD83 ≈ WGS84 here)
    a, f = 6378137.0, 1 / 298.257222101; e2 = f * (2 - f); ep2 = e2 / (1 - e2); k0 = .9996
    lat = np.radians(lat); lon = np.radians(lon); lon0 = np.radians(zone * 6 - 183)
    N = a / np.sqrt(1 - e2 * np.sin(lat) ** 2); T = np.tan(lat) ** 2; Cc = ep2 * np.cos(lat) ** 2; A = np.cos(lat) * (lon - lon0)
    M = a * ((1 - e2 / 4 - 3 * e2 ** 2 / 64 - 5 * e2 ** 3 / 256) * lat - (3 * e2 / 8 + 3 * e2 ** 2 / 32 + 45 * e2 ** 3 / 1024) * np.sin(2 * lat)
             + (15 * e2 ** 2 / 256 + 45 * e2 ** 3 / 1024) * np.sin(4 * lat) - (35 * e2 ** 3 / 3072) * np.sin(6 * lat))
    E = k0 * N * (A + (1 - T + Cc) * A ** 3 / 6 + (5 - 18 * T + T ** 2 + 72 * Cc - 58 * ep2) * A ** 5 / 120) + 500000
    Nn = k0 * (M + N * np.tan(lat) * (A ** 2 / 2 + (5 - T + 9 * Cc + 4 * Cc ** 2) * A ** 4 / 24 + (61 - 58 * T + T ** 2 + 600 * Cc - 330 * ep2) * A ** 6 / 720))
    return E, Nn

def view_lonlat(S):
    mlon = 111320 * math.cos(math.radians(S['lat'])); hw, hh = WM / 2 / mlon, WM * 9 / 16 / 2 / 111320
    xs = np.linspace(S['lon'] - hw, S['lon'] + hw, OUT[0], endpoint=False) + hw / OUT[0]; ys = np.linspace(S['lat'] + hh, S['lat'] - hh, OUT[1], endpoint=False) - hh / OUT[1]
    return np.meshgrid(xs, ys)

def doq_view(site):
    S = SITES[site]; LON, LAT = view_lonlat(S); acc = np.zeros(OUT[::-1], np.float32); wt = np.zeros(OUT[::-1], np.float32)
    for q in S['doq']:
        f = (glob.glob(f'raw/usgs/doq/{q}*.tif') + glob.glob(f'raw/usgs/doq/{q}/*.tif') + glob.glob(f'raw/usgs/doq/{q}.dl'))[0]
        im = Image.open(f); tags = im.tag_v2; tp = tags[33922]; ps = tags[33550]; gk = tags.get(34735, ())
        epsg = next((gk[i + 3] for i in range(4, len(gk), 4) if gk[i] == 3072), None); zone = int(str(epsg)[-2:]) if epsg else (16 if site == 'bl' else 15)
        X0, Y0, sx, sy = tp[3] - tp[0] * ps[0], tp[4] + tp[1] * ps[1], ps[0], ps[1]
        g = np.array(im.convert('L'))
        E, N = ll2utm(LAT, LON, zone); mx = ((E - X0) / sx).astype(np.float32); my = ((Y0 - N) / sy).astype(np.float32)
        v = cv2.remap(g, mx, my, cv2.INTER_AREA if sx < MPV else cv2.INTER_LINEAR, borderValue=0).astype(np.float32)
        m = ((mx >= 0) & (my >= 0) & (mx < g.shape[1] - 1) & (my < g.shape[0] - 1) & (v > 2)).astype(np.float32)
        acc += v * m; wt += m; print(site, q, 'epsg', epsg, 'zone', zone, 'px', sx, 'coverage', round(float(m.mean()), 2))
    out = (acc / np.maximum(wt, 1)).astype(np.uint8); return out

def clahe(g): return cv2.createCLAHE(2.5, (8, 8)).apply(g)
sift = cv2.SIFT_create(nfeatures=15000)
def correction(A, B, ratio=.8):
    ka, da = sift.detectAndCompute(A, None); kb, db = sift.detectAndCompute(B, None)
    if da is None or db is None: return None, 0
    m = cv2.FlannBasedMatcher(dict(algorithm=1, trees=5), dict(checks=64)).knnMatch(da, db, k=2)
    g = [a for a, b in (p for p in m if len(p) == 2) if a.distance < ratio * b.distance]
    if len(g) < 8: return None, len(g)
    pa = np.float32([ka[a.queryIdx].pt for a in g]); pb = np.float32([kb[a.trainIdx].pt for a in g])
    Af, inl = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=6.0, maxIters=10000)
    if Af is None: return None, 0
    sc = math.hypot(Af[0, 0], Af[1, 0]); rot = math.degrees(math.atan2(Af[1, 0], Af[0, 0]))
    if abs(sc - 1) > .2 or abs(rot) > 12: return None, 0
    return np.vstack([Af, [0, 0, 1]]), int(inl.sum())

ONLY = os.environ.get('ONLY')
for site, S in SITES.items():
    ref = cv2.imread(f'raw/naip/{site}_view.jpg'); cv2.imwrite(f'assets/aer_{site}_now.jpg', ref, [cv2.IMWRITE_JPEG_QUALITY, 90])
    dq = doq_view(site); cv2.imwrite(f"assets/aer_{site}_{S['doqyear']}.jpg", dq, [cv2.IMWRITE_JPEG_QUALITY, 90])
    cv2.imwrite(f"research/regcheck/{site}_{S['doqyear']}.jpg", cv2.resize(cv2.addWeighted(cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), .5, dq, .5, 0), (960, 540)))
    CW, CH = int(2 * WM / WORK), int(2 * WM * 9 / 16 / WORK)
    V2C = np.array([[MPV / WORK, 0, WM / 2 / WORK], [0, MPV / WORK, WM * 9 / 32 / WORK], [0, 0, 1]])
    refs = {S['doqyear']: clahe(cv2.warpAffine(dq, V2C[:2], (CW, CH)))}
    mlon = 111320 * math.cos(math.radians(S['lat']))
    for f, (st, yr, den, la, lo) in sorted(FR.items(), key=lambda kv: -kv[1][1]):
        if st != site or (ONLY and str(yr) != ONLY): continue
        g = cv2.imread(f'raw/usgs/{f}.tif', cv2.IMREAD_GRAYSCALE); hgt, wid = g.shape; mpp = FT * den / max(wid, hgt)
        cx = OUT[0] / 2 + (lo - S['lon']) * mlon / MPV; cy = OUT[1] / 2 - (la - S['lat']) * 111320 / MPV
        if f in HC: M = np.array(HC[f]['M']); n = HC[f]['n']; via = HC[f]['via']
        else:
            best = None
            for r in (0, 90, 180, 270):
                th = math.radians(r); k = mpp / MPV; c_, s_ = math.cos(th) * k, math.sin(th) * k
                P = np.array([[c_, -s_, cx - (c_ * wid / 2 - s_ * hgt / 2)], [s_, c_, cy - (s_ * wid / 2 + c_ * hgt / 2)], [0, 0, 1]])
                A = cv2.warpPerspective(g, V2C @ P, (CW, CH), flags=cv2.INTER_AREA)
                if (A > 3).mean() < .25: continue
                A = clahe(A)
                for ry in sorted(refs, key=lambda y: abs(y - yr))[:2]:
                    Cc, n = correction(A, refs[ry])
                    if Cc is not None and (best is None or n > best[0]): best = (n, np.linalg.inv(V2C) @ Cc @ V2C @ P, f'vs {ry}, rot {r}')
            if best is None or best[0] < 15: print(site, yr, 'NO MATCH', best[0] if best else 0, flush=True); continue
            n, M, via = best
        HC[f] = dict(M=M.tolist(), n=n, via=via, v=4); json.dump(HC, open('research/H.json', 'w'))
        warped = cv2.warpPerspective(g, M, OUT, flags=cv2.INTER_AREA)
        cv2.imwrite(f'assets/aer_{site}_{yr}.jpg', warped, [cv2.IMWRITE_JPEG_QUALITY, 90])
        refs[yr] = clahe(cv2.warpPerspective(g, V2C @ M, (CW, CH), flags=cv2.INTER_AREA))
        cv2.imwrite(f'research/regcheck/{site}_{yr}.jpg', cv2.resize(cv2.addWeighted(dq, .5, warped, .5, 0), (960, 540)))
        print(site, yr, 'inliers', n, via, 'cover', round(float((warped > 3).mean()), 2), flush=True)
