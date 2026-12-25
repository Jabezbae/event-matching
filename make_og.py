#!/usr/bin/env python3
"""Compose the 1200x630 Open Graph cover for the event matching mini-app.

Background : downloads/event-staff-matching-bg.png (stage photo)
Layout     : same stage cover as downloads/event-staff-matching-thumb-1200x630.png
             with the subtitle line changed to
             "자유 양식 3초 등록 · 섭외마감까지 한곳에"
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FONT_DIR = ROOT / "work/traffic-fault-analyzer-og-assets/fonts"
BG_PATH = ROOT / "downloads/event-staff-matching-bg.png"
OUT = HERE / "og-cover.png"

W, H = 1200, 630
S = 2  # supersampling
SW, SH = W * S, H * S

# ── palette (sampled from the previous cover) ────────────────────────────────
NAVY = (8, 17, 35)
GOLD = (245, 158, 11)
TITLE_GOLD = (255, 200, 74)
INK = (13, 20, 34)
SUBTITLE = (219, 232, 252)
CHIP_FILL = (14, 26, 48)
CHIP_STROKE = (122, 150, 196)
CHIP_ON_FILL = (34, 91, 215)
CHIP_ON_STROKE = (125, 190, 255)
CTA_FILL = (248, 248, 249)
CTA_INK = (11, 24, 54)
WATERMARK = (170, 178, 188)
WHITE = (255, 255, 255)


def F(weight: str, size: float) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / f"Pretendard-{weight}.otf"), int(round(size * S)))


def sc(v: float) -> int:
    return int(round(v * S))


def text_w(draw: ImageDraw.ImageDraw, text: str, font, tracking: float = 0.0) -> float:
    """Ink width of a line drawn with optional extra tracking (px, 1x)."""
    if tracking == 0:
        bb = draw.textbbox((0, 0), text, font=font)
        return bb[2] - bb[0]
    w = 0.0
    for i, ch in enumerate(text):
        w += draw.textlength(ch, font=font)
        if i < len(text) - 1:
            w += tracking * S
    return w


def draw_tracked(draw, xy, text, font, fill, tracking: float = 0.0, anchor_left=True):
    x, y = xy
    if tracking == 0:
        draw.text((x, y), text, font=font, fill=fill)
        return
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking * S


# ── 1. background: cover-crop the stage photo, add soft dark scrim behind text
bg = Image.open(BG_PATH).convert("RGB").resize((SW, int(round(675 * S))), Image.LANCZOS)
bg = bg.crop((0, sc(22), SW, sc(22) + SH))
base = np.asarray(bg).astype(np.float32)

yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
x1 = xx / S  # 1x coordinates for the horizontal scrim profile fitted from the old cover
ramp = np.clip((x1 - 245.0) / 95.0, 0.0, 1.0)
decay = np.exp(-np.clip((x1 - 455.0) / 172.0, 0.0, None) ** 1.55)
alpha = 0.84 * ramp * decay
scrim = np.array(NAVY, dtype=np.float32)
out = base * (1 - alpha[..., None]) + scrim * alpha[..., None]
canvas = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(canvas)

# ── 2. top gold bar ───────────────────────────────────────────────────────────
d.rectangle([0, 0, SW, sc(6) - 1], fill=GOLD)

# ── 3. gold badge pill ────────────────────────────────────────────────────────
badge_text = "급구 · 구인 · 구직 · 턴키 한곳에"
b_font = F("Bold", 24.7)
bx0, by0, bx1, by1 = 64, 64, 396, 105
d.rounded_rectangle([sc(bx0), sc(by0), sc(bx1), sc(by1)], radius=sc(21), fill=GOLD)
bb = d.textbbox((0, 0), badge_text, font=b_font)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
tx = sc((bx0 + bx1) / 2) - tw / 2 - bb[0]
ty = sc((by0 + by1) / 2 + 1) - th / 2 - bb[1]
d.text((tx, ty), badge_text, font=b_font, fill=INK)

# ── 4. title (two lines) ──────────────────────────────────────────────────────
t_font = F("Black", 78)
t1 = "전국 행사 · 시스템"
t2 = "인력 · 턴키 매칭"
bb = d.textbbox((0, 0), t1, font=t_font)
d.text((sc(64) - bb[0], sc(145) - bb[1]), t1, font=t_font, fill=WHITE)
bb = d.textbbox((0, 0), t2, font=t_font)
d.text((sc(64) - bb[0], sc(235) - bb[1]), t2, font=t_font, fill=TITLE_GOLD)

# ── 5. subtitle ───────────────────────────────────────────────────────────────
sub_text = "자유 양식 3초 등록 · 섭외마감까지 한곳에"
s_font = F("SemiBold", 27)
bb = d.textbbox((0, 0), sub_text, font=s_font)
d.text((sc(66) - bb[0], sc(330) - bb[1]), sub_text, font=s_font, fill=SUBTITLE)

# ── 6. category chips ─────────────────────────────────────────────────────────
c_font = F("Bold", 20)
rows = [
    (386, [(64, 180, True), (192, 276, False), (288, 354, False), (366, 432, False)]),
    (440, [(64, 195, False), (207, 324, False), (336, 402, False), (414, 516, False)]),
]
labels = [
    ["턴키(일괄)", "총감독", "음향", "조명"],
    ["무대 · 트러스", "LED(영상)", "중계", "특수효과"],
]
chip_h = 40
for ri, (ry0, chips) in enumerate(rows):
    for ci, (x0, x1, active) in enumerate(chips):
        fill = CHIP_ON_FILL if active else CHIP_FILL
        stroke = CHIP_ON_STROKE if active else CHIP_STROKE
        d.rounded_rectangle(
            [sc(x0), sc(ry0), sc(x1), sc(ry0 + chip_h)],
            radius=sc(11),
            fill=fill,
            outline=stroke,
            width=sc(2),
        )
        label = labels[ri][ci]
        bb = d.textbbox((0, 0), label, font=c_font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        tx = sc((x0 + x1) / 2) - tw / 2 - bb[0]
        ty = sc(ry0 + chip_h / 2 - 0.5) - th / 2 - bb[1]
        d.text((tx, ty), label, font=c_font, fill=WHITE if active else (233, 240, 250))

# ── 7. bottom CTA pill ────────────────────────────────────────────────────────
cta_text = "오퍼 · 크루 · 알바 · 턴키 무료 등록 →"
cta_font = F("Bold", 28.4)
cx0, cy0, cx1, cy1 = 64, 518, 517, 568
d.rounded_rectangle([sc(cx0), sc(cy0), sc(cx1), sc(cy1)], radius=sc(25), fill=CTA_FILL)
bb = d.textbbox((0, 0), cta_text, font=cta_font)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
tx = sc((cx0 + cx1) / 2) - tw / 2 - bb[0]
ty = sc((cy0 + cy1) / 2 + 1.5) - th / 2 - bb[1]
d.text((tx, ty), cta_text, font=cta_font, fill=CTA_INK)

# ── 8. bottom-right watermark ─────────────────────────────────────────────────
wm_text = "피클 미니앱 · 무료 매칭"
wm_font = F("Medium", 21)
tracking = 4.85
wm_w = text_w(d, wm_text, wm_font, tracking)
bb = d.textbbox((0, 0), wm_text, font=wm_font)
wm_x = sc(1148) - wm_w - bb[0]
wm_y = sc(594) - bb[1]
draw_tracked(d, (wm_x, wm_y), wm_text, wm_font, WATERMARK, tracking)

# ── 9. downscale to 1200x630 ──────────────────────────────────────────────────
final = canvas.convert("RGB").resize((W, H), Image.LANCZOS)
final.save(OUT, "PNG", optimize=True)
print("saved", OUT, final.size)
