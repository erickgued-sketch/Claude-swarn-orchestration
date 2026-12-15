"""Image preparation for the LACASA 175 executive deck.

Crops every source image to the exact frame it occupies (cover fit, with a
focal point), optionally bakes a cacao gradient for text legibility, and saves
an optimised JPEG into the final asset library.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

SCRATCH = Path("/tmp/claude-0/s/998741169377/scratchpad")
ROOT = Path(__file__).resolve().parents[2]
SRC = {
    "ai": ROOT / "production" / "images",
    "up": SCRATCH / "up",
    "web": SCRATCH / "web" / "img",
}
OUT = ROOT / "deliverables" / "LACASA_175_Assets"
CACAO = (43, 24, 16)


@dataclass(frozen=True)
class Crop:
    src: str           # "ai:img04.png" | "up:negro_92.jpg" | "web:image-12.png"
    w: float           # frame width (inches)
    h: float           # frame height (inches)
    fx: float = 0.5    # focal point x (0..1)
    fy: float = 0.5    # focal point y (0..1)
    grad: str = ""     # "", "left", "bottom", "full", "right"
    strength: float = 0.85
    name: str = ""
    zoom: float = 1.0


def source_path(src: str) -> Path:
    kind, name = src.split(":", 1)
    return SRC[kind] / name


def _gradient(size: tuple[int, int], mode: str, strength: float) -> Image.Image:
    w, h = size
    mask = Image.new("L", (w, h), 0)
    px = mask.load()
    for y in range(h):
        for x in range(w):
            if mode == "left":
                t = max(0.0, 1 - x / (w * 0.72))
            elif mode == "leftwide":
                t = min(1.0, max(0.0, 1.25 - x / (w * 0.62)))
            elif mode == "right":
                t = max(0.0, (x - w * 0.28) / (w * 0.72))
            elif mode == "bottom":
                t = max(0.0, (y - h * 0.35) / (h * 0.65))
            elif mode == "full":
                t = 1.0
            else:
                t = 0.0
            px[x, y] = int(255 * strength * (t ** 1.15))
    return mask


def prepare(c: Crop, dpi: int = 180) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    name = c.name or f"{c.src.split(':')[1].rsplit('.', 1)[0]}_{int(c.w*100)}x{int(c.h*100)}{('_' + c.grad) if c.grad else ''}{('_z' + str(c.zoom)) if c.zoom > 1 else ''}"
    dst = OUT / f"{name}.jpg"
    if dst.exists():
        return dst
    im = Image.open(source_path(c.src)).convert("RGB")
    tw, th = int(c.w * dpi), int(c.h * dpi)
    target = tw / th
    sw, sh = im.size
    if c.zoom > 1:
        zw, zh = int(sw / c.zoom), int(sh / c.zoom)
        zl = int(min(max(c.fx * sw - zw / 2, 0), sw - zw))
        zt = int(min(max(c.fy * sh - zh / 2, 0), sh - zh))
        im = im.crop((zl, zt, zl + zw, zt + zh))
        sw, sh = im.size
    if sw / sh > target:  # too wide: crop width
        nw = int(sh * target)
        left = int(min(max(c.fx * sw - nw / 2, 0), sw - nw))
        box = (left, 0, left + nw, sh)
    else:
        nh = int(sw / target)
        top = int(min(max(c.fy * sh - nh / 2, 0), sh - nh))
        box = (0, top, sw, top + nh)
    im = im.crop(box)
    if im.size[0] < tw:  # upscale small real photos gently
        im = im.resize((tw, th), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    else:
        im = im.resize((tw, th), Image.LANCZOS)
    if c.grad:
        small = (max(1, tw // 8), max(1, th // 8))
        mask = _gradient(small, c.grad, c.strength).resize((tw, th), Image.BILINEAR)
        im = Image.composite(Image.new("RGB", (tw, th), CACAO), im, mask)
    im.save(dst, "JPEG", quality=86, optimize=True, progressive=True)
    return dst


def prepare_logo(src: str, name: str, max_w: int = 1200) -> Path:
    """Keep transparency for logos (PNG)."""
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / f"{name}.png"
    if dst.exists():
        return dst
    im = Image.open(source_path(src)).convert("RGBA")
    bbox = im.getchannel("A").point(lambda a: 255 if a > 12 else 0).getbbox()
    if bbox:
        im = im.crop(bbox)
    if im.size[0] > max_w:
        im.thumbnail((max_w, max_w))
    im.save(dst, "PNG", optimize=True)
    return dst


def logo_on_white_to_alpha(src: str, name: str) -> Path:
    """Turn a logo on a white field into a transparent PNG (for dark slides)."""
    dst = OUT / f"{name}.png"
    if dst.exists():
        return dst
    im = Image.open(source_path(src)).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            lum = (r + g + b) / 3
            if lum > 235:
                px[x, y] = (r, g, b, 0)
            elif lum > 200:
                px[x, y] = (r, g, b, int(255 * (235 - lum) / 35))
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    im.save(dst, "PNG", optimize=True)
    return dst


def logo_mono(src_png: Path, name: str, rgb: tuple[int, int, int]) -> Path:
    """Recolour a transparent logo to a single colour (e.g. cream on cacao)."""
    dst = OUT / f"{name}.png"
    if dst.exists():
        return dst
    im = Image.open(src_png).convert("RGBA")
    alpha = im.getchannel("A")
    solid = Image.new("RGBA", im.size, rgb + (255,))
    solid.putalpha(alpha)
    solid.save(dst, "PNG", optimize=True)
    return dst


def draw_house_mark(name: str, size: int = 900, rgb=(184, 150, 75)) -> Path:
    """Minimal line 'house' glyph used as the platform device (original artwork)."""
    dst = OUT / f"{name}.png"
    if dst.exists():
        return dst
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    lw = max(6, s // 45)
    pts = [(s * .12, s * .48), (s * .5, s * .14), (s * .88, s * .48)]
    d.line(pts, fill=rgb + (255,), width=lw, joint="curve")
    d.line([(s * .2, s * .42), (s * .2, s * .88), (s * .8, s * .88), (s * .8, s * .42)], fill=rgb + (255,), width=lw, joint="curve")
    im.save(dst, "PNG")
    return dst
