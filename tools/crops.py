#!/usr/bin/env python3
"""Older aerial frames that could not be aligned building for building (decades of change, different film): north-up crops at the view's
scale (1.354 m/px, 1920×1080), centred on the plant where it is identifiable (located by eye on the gridded frames in research/tie/),
or the whole frame where the line only needs the town. Plant outlines for the aligned DOQ/NAIP views go to research/geo.json.
Frame orientation and plant positions (scan pixels) were read off research/tie/<frame>.jpg (1600-px previews)."""
import os, json, math
import numpy as np, cv2
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
OUT = (1920, 1080); MPV = 2600 / 1920; FT = 9 * .0254
def frame(f): return cv2.imread(f'raw/usgs/{f}.tif', cv2.IMREAD_GRAYSCALE)
def crop(f, den, centre_disp, rot, name, zoom=1.0, poly_disp=None):
    g = frame(f); h, w = g.shape; s1600 = 1600 / max(h, w); mpp = FT * den / max(h, w)
    cx, cy = centre_disp[0] / s1600, centre_disp[1] / s1600; k = mpp / MPV * zoom; th = math.radians(rot)
    a, b = math.cos(th) * k, math.sin(th) * k
    M = np.array([[a, -b, OUT[0] / 2 - (a * cx - b * cy)], [b, a, OUT[1] / 2 - (b * cx + a * cy)]])
    out = cv2.warpAffine(g, M, OUT, flags=cv2.INTER_AREA, borderValue=0)
    cv2.imwrite(f'assets/{name}.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 90])
    if poly_disp: return [[round(float(M[0, 0] * (x / s1600) + M[0, 1] * (y / s1600) + M[0, 2])), round(float(M[1, 0] * (x / s1600) + M[1, 1] * (y / s1600) + M[1, 2]))] for x, y in poly_disp]
GEO = json.load(open('research/geo.json')) if os.path.exists('research/geo.json') else {'polys': {}}
P = GEO['polys']
# Bloomington, 29 Apr 1965 (north up): the RCA plant west of the diagonal rail line, centre ≈ (575, 1075) on the preview
P['bl65_plant'] = crop('AR1VBFR00010099', 24000, (590, 1060), 0, 'aer_bl_1965', zoom=1.0, poly_disp=[[540, 1005], [625, 1005], [625, 1140], [540, 1140]])
# Springfield, 30 Sept 1970 (north up): the Zenith plant between the road and the rail line, centre ≈ (850, 660)
P['sp70_plant'] = crop('AR1VCME00010089', 24000, (850, 655), 0, 'aer_sp_1970', zoom=1.0, poly_disp=[[795, 578], [905, 578], [905, 742], [795, 742]])
# Springfield, 22 March 1959 (frame scanned upside down → rotate 180°): the whole frame, fields and the new highway
crop('AR1VXA000010187', 18000, (800, 793), 180, 'aer_sp_1959', zoom=.78)
# Bloomington, 9 Dec 1941 (north up): the town's south side, whole frame
crop('AR1Z00000010146', 15313, (800, 793), 0, 'aer_bl_1941', zoom=.95)
# outlines on the aligned views (DOQ 1998 / NAIP for Bloomington; DOQ 1996 / NAIP for Springfield), view pixels
P['bl_plant'] = [[685, 520], [860, 515], [880, 505], [1115, 505], [1215, 478], [1290, 478], [1290, 735], [1145, 738], [875, 745], [685, 745]]
P['sp_plant'] = [[860, 440], [1110, 430], [1110, 545], [1145, 600], [1145, 905], [705, 905], [705, 800], [885, 800], [885, 610], [860, 600]]
json.dump(GEO, open('research/geo.json', 'w'), indent=1); print({k: v[:2] for k, v in P.items()})
