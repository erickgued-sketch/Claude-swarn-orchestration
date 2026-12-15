"""Build transparent 1920x1080 overlays for the Lacasa 175 TV spot."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
GOLD = (217, 191, 132, 255)
CREAM = (244, 232, 214, 255)
ASSETS = "/home/user/Claude-swarn-orchestration/lacasa175/deliverables/LACASA_175_Assets"
SERIF_B = "/root/.fonts/gelasio4.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
OUT = "/tmp/claude-0/s/998741169377/scratchpad/film"


def spaced(draw, xy, text, font, fill, spacing, anchor_center=False):
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x, y = xy
    if anchor_center:
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=font, fill=fill)
        x += w + spacing
    return total


def shadowed(layer_fn):
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer_fn(ImageDraw.Draw(shadow), (0, 0, 0, 200))
    shadow = shadow.filter(ImageFilter.GaussianBlur(6))
    base.alpha_composite(shadow)
    layer_fn(ImageDraw.Draw(base), None)
    return base


def super_card(name, kicker, title):
    fk = ImageFont.truetype(SANS_B, 26)
    ft = ImageFont.truetype(SERIF_B, 78)

    def draw(d, shadow):
        spaced(d, (120, 820), kicker, fk, shadow or GOLD, 7)
        d.text((118, 860), title, font=ft, fill=shadow or CREAM)
        if not shadow:
            d.line([(120, 970), (260, 970)], fill=GOLD, width=3)

    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = Image.new("L", (W, H), 0)
    gp = g.load()
    for y in range(600, H):
        for x in range(0, 1100, 4):
            v = int(190 * min(1.0, (y - 600) / 300) * max(0.0, 1 - x / 1100))
            for k in range(4):
                gp[x + k, y] = v
    shade = Image.new("RGBA", (W, H), (30, 16, 10, 255))
    shade.putalpha(g)
    card.alpha_composite(shade)
    card.alpha_composite(shadowed(draw))
    card.save(f"{OUT}/{name}.png")


def label():
    f = ImageFont.truetype(SANS_B, 19)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    text = "VISUALIZACIÓN CONCEPTUAL · PROPUESTA LACASA 175"
    w = sum(d.textlength(c, font=f) for c in text) + 3 * (len(text) - 1)
    x0, y0 = W - 60 - w - 36, 52
    d.rounded_rectangle([x0, y0, W - 60, y0 + 42], radius=4, fill=(43, 24, 16, 170))
    spaced(d, (x0 + 18, y0 + 11), text, f, CREAM, 3)
    img.save(f"{OUT}/label.png")


def endcard():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # dark cacao gradient from the left so the claim reads over the image
    grad = Image.new("L", (W, 1))
    for x in range(W):
        grad.putpixel((x, 0), int(235 * max(0.0, min(1.0, 1.35 - x / (W * 0.62)))))
    grad = grad.resize((W, H))
    shade = Image.new("RGBA", (W, H), (30, 16, 10, 255))
    shade.putalpha(grad)
    img.alpha_composite(shade)
    logo = Image.open(f"{ASSETS}/logo_lacasa_desde1852_oro.png").convert("RGBA")
    lw = 520
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, (130, 250))
    d = ImageDraw.Draw(img)
    ft = ImageFont.truetype(SERIF_B, 84)
    y = 270 + logo.height + 40
    d.text((126, y), "175 años formando", font=ft, fill=CREAM)
    d.text((126, y + 100), "parte de tu casa.", font=ft, fill=CREAM)
    d.line([(130, y + 225), (300, y + 225)], fill=GOLD, width=3)
    fs = ImageFont.truetype(SANS_B, 28)
    spaced(d, (130, y + 250), "1852 · 2027", fs, GOLD, 8)
    img.save(f"{OUT}/endcard.png")


if __name__ == "__main__":
    super_card("s1", "DESDE", "1852 · Jaca")
    super_card("s2", "EN 2027", "175 años")
    super_card("s3", "ABRIMOS", "nuestra casa")
    super_card("s4", "Y LLEGAMOS", "a la tuya")
    label()
    endcard()
    print("ok")
