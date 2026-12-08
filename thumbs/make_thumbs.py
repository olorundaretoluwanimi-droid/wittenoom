"""Thumbnails A/B/C for Works Town Ep. 2 (Wittenoom) in the locked style (wt_style.py from the brand kit; fonts from klaude/workstown-title/fonts)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); os.chdir(H)
F = os.path.join(H, '..', '..', 'workstown-title', 'fonts')
import wt_style as S, tag as TG
S.ANTON = os.path.join(F, 'Anton-Regular.ttf'); S.STAMP = os.path.join(F, 'texgyreadventor-bold.otf'); S.UP = os.path.join(H, '..', 'raw') + os.sep
TG.STAMP = S.STAMP
from PIL import Image, ImageFilter
import numpy as np
os.makedirs('out', exist_ok=True)
CAP = 'WITTENOOM, WA · 1943–1966'
def fit(name, fx=.5, fy=.5):
    im = Image.open(f'../assets/{name}.jpg').convert('RGB'); r = S.W / S.H
    w, h = (im.width, round(im.width / r)) if im.width / im.height < r else (round(im.height * r), im.height)
    x0, y0 = round((im.width - w) * fx), round((im.height - h) * fy); return im.crop((x0, y0, x0 + w, y0 + h)).resize((S.W, S.H), Image.LANCZOS)
# A — THEY SOLD IT. : the "Winter at Wittenoom" ad (CC BY-SA 4.0) fading into the 2011 warning sign (CC BY-SA 3.0)
ad, wn = fit('c_ad', .0, .2), S.pop(fit('c_warn', .55, .35))
m = np.clip((np.arange(S.W) - S.W * .42) / (S.W * .2), 0, 1)[None, :, None]
a = Image.fromarray((np.asarray(ad) * (1 - m) + np.asarray(wn) * m).astype(np.uint8)); a = S.grad(a, bottom=330, bmax=235)
a, _ = S.words(a, [[('THEY ', S.WHITE), ('SOLD ', S.BRASS), ('IT.', S.WHITE)]], 60, 395, 760, start=190); S.finish(a, CAP, 'out/thumb_A.jpg')
# B — STILL HERE. : the warning sign, 2011 (Five Years, CC BY-SA 3.0)
b = S.pop(fit('c_warn', .5, .4)); b = S.grad(b, bottom=330, bmax=235)
b, _ = S.words(b, [[('STILL ', S.WHITE), ('HERE.', S.BRASS)]], 60, 395, 760, start=190); S.finish(b, CAP, 'out/thumb_B.jpg')
# C — a brass tag stamped 1966 hung over the blue asbestos mine, 1966 (lindsaybridge, CC BY 2.0)
c = S.pop(fit('c_mine66', .5, .5), color=.95); c = S.grad(c, left=760, lmax=200, bottom=200, bmax=150)
t = TG.tag(400, '1966', seed=3, size=.34, font=S.STAMP).convert('RGBA'); c = c.convert('RGBA')
sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); mk = t.split()[3].filter(ImageFilter.GaussianBlur(14)); sh.paste((0, 0, 0, 170), (128, 168), mk); c.alpha_composite(sh); c.alpha_composite(t, (110, 140))
S.finish(c.convert('RGB'), CAP, 'out/thumb_C.jpg')
print('thumbs A B C')
