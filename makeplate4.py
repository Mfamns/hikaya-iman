#!/usr/bin/env python3
"""حكاية إيمان — مولّد الصفحات v4: صورة تملأ الصفحة + عناصر مكعبات مجسّمة."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(BASE, 'fonts')
W, H = 1050, 1093
F_TITLE = os.path.join(FONTS, 'Tajawal-ExtraBold.ttf')
F_BOLD = os.path.join(FONTS, 'Tajawal-Bold.ttf')
F_MED = os.path.join(FONTS, 'Tajawal-Medium.ttf')
LOGO = os.path.join(BASE, 'assets', 'logo.png')

CREAM = (255, 248, 236)
INK = (92, 52, 28)
GOLD = (224, 169, 75)
CORAL = (233, 116, 74)
SAGE = (140, 192, 138)
FOOTBAR = (255, 246, 228)


def _f(size, path=F_TITLE):
    return ImageFont.truetype(path, size)


def _tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f, direction='rtl', language='ar')
    return b[2] - b[0], b[3] - b[1]


def fit_font(d, s, path, max_w, start, min_size=28):
    size = start
    while size > min_size:
        f = _f(size, path)
        if _tw(d, s, f)[0] <= max_w:
            return f
        size -= 1
    return _f(min_size, path)


def cover(im, size):
    tw, th = size
    sw, sh = im.size
    k = max(tw / sw, th / sh)
    im2 = im.resize((max(1, int(sw * k + .5)), max(1, int(sh * k + .5))), Image.LANCZOS)
    return im2.crop(((im2.width - tw) // 2, (im2.height - th) // 2,
                     (im2.width - tw) // 2 + tw, (im2.height - th) // 2 + th))


def gradient_scrim(h, top_alpha, bottom_alpha, color=(28, 18, 10)):
    """طبقة تظليل رأسية: قوية فوق وتحت، شفافة في النص."""
    y = (np.arange(h) / (h - 1)).astype(np.float32)
    top = np.clip(1 - y / 0.30, 0, 1) ** 1.4 * top_alpha
    bot = np.clip((y - 0.62) / 0.38, 0, 1) ** 1.5 * bottom_alpha
    a = np.clip(np.maximum(top, bot), 0, 1)[:, None].repeat(W, axis=1).astype(np.float32)
    layer = np.zeros((h, W, 4), np.uint8)
    layer[..., 0], layer[..., 1], layer[..., 2] = color
    layer[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(layer, 'RGBA')



def block(page, box, radius, face, light, dark, depth=14, shadow=18):
    x0, y0, x1, y1 = box
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 3, y0 + depth + 8, x1 + 3, y1 + depth + 12],
                                         radius, fill=(30, 16, 0, 120))
    page.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow)))
    d = ImageDraw.Draw(page)
    d.rounded_rectangle([x0, y0 + depth, x1, y1 + depth], radius, fill=dark)
    d.rounded_rectangle([x0, y0, x1, y1], radius, fill=face)
    d.rounded_rectangle([x0 + 5, y0 + 5, x1 - 5, y1 - 5], max(2, radius - 4), outline=light, width=3)
    return d



def compose(title, art_path, page_no, issue_label, out_path, page_type='story'):
    art = Image.open(art_path).convert('RGB')
    page = cover(art, (W, H)).convert('RGBA')
    page.alpha_composite(gradient_scrim(H, 0.58, 0.80))
    page.alpha_composite(Image.new('RGBA', (W, H), (255, 214, 150, 24)))
    d = ImageDraw.Draw(page)
    d.rectangle([16, 16, W - 16, H - 16], outline=(255, 244, 222, 80), width=3)

    tf = fit_font(d, title, F_TITLE, 720, 62)
    tw, th = _tw(d, title, tf)
    bw = min(880, tw + 120)
    bh = th + 78
    bx0 = (W - bw) / 2
    by0 = 150
    block(page, (bx0, by0, bx0 + bw, by0 + bh), 36,
          face=(255, 248, 232, 250), light=(255, 255, 255, 210), dark=(214, 176, 124, 255), depth=13, shadow=20)
    d = ImageDraw.Draw(page)
    tcol = (150, 52, 30) if page_type == 'question' else INK
    for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
        d.text((W / 2 + dx, by0 + bh / 2 + dy), title, font=tf, fill=(255, 255, 255, 190),
               anchor='mm', direction='rtl', language='ar')
    d.text((W / 2, by0 + bh / 2), title, font=tf, fill=tcol,
           anchor='mm', direction='rtl', language='ar')
    for sx in (bx0 - 46, bx0 + bw + 12):
        block(page, (sx, by0 + 24, sx + 34, by0 + 58), 12,
              face=(255, 205, 122, 240), light=(255, 236, 190, 220), dark=(206, 140, 62, 255), depth=7, shadow=8)
    d = ImageDraw.Draw(page)

    pf = _f(19, F_BOLD)
    ptw, _ = _tw(d, issue_label, pf)
    pw, ph = ptw + 40, 42
    px, py = 42, 36
    block(page, (px, py, px + pw, py + ph), 21,
          face=(255, 248, 232, 250), light=(255, 255, 255, 210), dark=(214, 176, 124, 255), depth=8, shadow=10)
    d = ImageDraw.Draw(page)
    d.text((px + pw / 2, py + ph / 2 - 1), issue_label, font=pf, fill=(176, 74, 46),
           anchor='mm', direction='rtl', language='ar')

    if os.path.exists(LOGO):
        lg = Image.open(LOGO).convert('RGBA')
        lh = 64
        lg = lg.resize((int(lg.width * lh / lg.height), lh), Image.LANCZOS)
        halo = Image.new('RGBA', (lg.width + 60, lg.height + 50), (0, 0, 0, 0))
        ImageDraw.Draw(halo).rounded_rectangle([10, 10, halo.width - 11, halo.height - 11], 30,
                                               fill=(255, 250, 238, 185))
        page.alpha_composite(halo.filter(ImageFilter.GaussianBlur(16)), (W - lg.width - 70, 12))
        page.alpha_composite(lg, (W - lg.width - 42, 24))

    fw = W - 120
    fx, fy = 60, H - 104
    block(page, (fx, fy, fx + fw, fy + 62), 31,
          face=(255, 248, 232, 235), light=(255, 255, 255, 190), dark=(214, 176, 124, 230), depth=9, shadow=14)
    d = ImageDraw.Draw(page)
    ff = _f(15, F_MED)
    d.text((W / 2 + 30, fy + 31), 'حكاية إيمان · ' + issue_label, font=ff, fill=(120, 88, 58),
           anchor='mm', direction='rtl', language='ar')

    bx, by = 104, fy + 31
    d.ellipse([bx - 24, by - 14, bx + 24, by + 34], fill=(185, 84, 47, 255))
    d.ellipse([bx - 24, by - 24, bx + 24, by + 24], fill=(*CORAL, 255))
    d.ellipse([bx - 24, by - 24, bx + 24, by + 24], outline=(255, 250, 240, 240), width=3)
    d.ellipse([bx - 17, by - 20, bx + 17, by - 8], fill=(255, 210, 180, 120))
    nf = _f(20, F_BOLD)
    d.text((bx, by - 1), str(page_no), font=nf, fill=(255, 252, 246), anchor='mm')

    page.convert('RGB').save(out_path, optimize=True)
    return out_path


if __name__ == '__main__':
    print('ok')
