#!/usr/bin/env python3
"""حكاية إيمان — سبرايتات الشخصيات التلاتة (قص الخلفية الخضراء + ظل أرضي)."""
import os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'assets')

W, H = 1050, 1093
SRC = {'g': BASE + '/assets/chars/char-marina.png',
       'b': BASE + '/assets/chars/char-kirllos.png',
       'd': BASE + '/assets/chars/char-deacon.png'}
POS = {'g': (0.150, 380, 1062), 'b': (0.480, 410, 1062), 'd': (0.840, 425, 1062)}

def key(path):
    im = Image.open(path).convert('RGB')
    a = np.array(im).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = (g > 90) & (g - r > 40) & (g - b > 40)
    alpha = np.where(green, 0, 255).astype(np.uint8)
    am = Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(1.2))
    a2 = np.array(im).astype(np.float32)
    edge = np.array(am) > 20
    spill = edge & (a2[..., 1] > a2[..., 0]) & (a2[..., 1] > a2[..., 2])
    a2[..., 1] = np.where(spill, (a2[..., 0] + a2[..., 2]) / 2, a2[..., 1])
    out = Image.fromarray(np.clip(a2, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    out.putalpha(am)
    bb = out.split()[3].point(lambda v: 255 if v > 30 else 0).getbbox()
    return out.crop(bb)

for who, src in SRC.items():
    ch = key(src)
    cx, hh, ground = POS[who]
    k = hh / ch.height
    ch = ch.resize((max(1, int(ch.width * k)), hh), Image.LANCZOS)
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    x = int(W * cx - ch.width / 2)
    y = int(ground - ch.height)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([x + ch.width * 0.12, ground - 26, x + ch.width * 0.88, ground + 18],
                               fill=(40, 22, 4, 120))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    canvas.alpha_composite(ch, (x, y))
    os.makedirs(OUT + '/sprites', exist_ok=True)
    canvas.save(f'{OUT}/sprites/c_{who}.png')
    print(who, ch.size, x, y)
