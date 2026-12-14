"""Small layout kit on top of python-pptx: editable text, shapes, images, chrome."""
from __future__ import annotations

from pathlib import Path

from lxml import etree
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

SERIF = "Georgia"
SANS = "Arial"

CACAO = RGBColor(0x2B, 0x18, 0x10)
CHOCO = RGBColor(0x5A, 0x32, 0x20)
CREMA = RGBColor(0xF4, 0xE8, 0xD6)
PAPER = RGBColor(0xFB, 0xF7, 0xF0)
CARAMEL = RGBColor(0xC4, 0x85, 0x4A)
GOLD = RGBColor(0xB8, 0x96, 0x4B)
GOLD_LT = RGBColor(0xD9, 0xBF, 0x84)
INK = RGBColor(0x2B, 0x18, 0x10)
MUTED = RGBColor(0x7A, 0x66, 0x58)
LINE = RGBColor(0xD9, 0xCB, 0xB8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = RGBColor(0xC8, 0x10, 0x2E)

ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
ANCHOR = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}


def I(v: float) -> Emu:
    return Inches(v)


def bg(slide, color: RGBColor) -> None:
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def text(slide, content, x, y, w, h, *, size=16, font=SANS, color=INK, bold=False,
         italic=False, align="l", anchor="t", ls=1.12, spc=0, after=0, name=None):
    """content: str (\\n = new paragraph) or list of paragraphs; a paragraph may be
    a list of (text, overrides) runs for mixed styling."""
    tb = slide.shapes.add_textbox(I(x), I(y), I(w), I(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = ANCHOR[anchor]
    bodyPr = tf._txBody.find(qn("a:bodyPr"))
    for child in list(bodyPr):
        bodyPr.remove(child)
    etree.SubElement(bodyPr, qn("a:noAutofit"))
    paras = content.split("\n") if isinstance(content, str) else content
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = ALIGN[align]
        p.line_spacing = ls
        if after:
            p.space_after = Pt(after)
        runs = para if isinstance(para, list) else [(para, {})]
        for txt, ov in runs:
            r = p.add_run()
            r.text = txt
            f = r.font
            f.name = ov.get("font", font)
            f.size = Pt(ov.get("size", size))
            f.bold = ov.get("bold", bold)
            f.italic = ov.get("italic", italic)
            f.color.rgb = ov.get("color", color)
            s = ov.get("spc", spc)
            if s:
                r._r.get_or_add_rPr().set("spc", str(int(s * 100)))
    return tb


def rect(slide, x, y, w, h, color, *, line=None, line_w=0.75, shape=MSO_SHAPE.RECTANGLE, name=None, alpha=None):
    sh = slide.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    if name:
        sh.name = name
    if color is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = color
        if alpha is not None:
            clr = sh.fill._xPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
            etree.SubElement(clr, qn("a:alpha")).set("val", str(int(alpha * 100000)))
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(line_w)
    sh.shadow.inherit = False
    if sh.has_text_frame:
        sh.text_frame.text = ""
    return sh


def hline(slide, x, y, w, color=LINE, weight=0.75):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x), I(y), I(x + w), I(y))
    c.line.color.rgb = color
    c.line.width = Pt(weight)
    return c


def vline(slide, x, y, h, color=LINE, weight=0.75):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x), I(y), I(x), I(y + h))
    c.line.color.rgb = color
    c.line.width = Pt(weight)
    return c


def picture(slide, path: Path, x, y, w=None, h=None, name=None):
    kw = {}
    if w is not None:
        kw["width"] = I(w)
    if h is not None:
        kw["height"] = I(h)
    pic = slide.shapes.add_picture(str(path), I(x), I(y), **kw)
    if name:
        pic.name = name
    return pic


def tag(slide, label, x, y, *, dark=True, w=None, right=None):
    """Small honesty label, e.g. VISUALIZACIÓN CONCEPTUAL."""
    w = 0.083 * len(label) + 0.42
    if right is not None:
        x = right - w
    fill = CACAO if dark else PAPER
    fg = GOLD_LT if dark else MUTED
    box = rect(slide, x, y, w, 0.26, fill)
    tf = box.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = I(0.08)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = SANS
    r.font.size = Pt(7.5)
    r.font.bold = True
    r.font.color.rgb = fg
    r._r.get_or_add_rPr().set("spc", "120")
    return box


def chrome(slide, n: int, section: str, *, dark=False, footer=True):
    fg = GOLD_LT if dark else GOLD
    mute = RGBColor(0xC9, 0xB8, 0xA3) if dark else MUTED
    text(slide, [[("LACASA 175", {"bold": True, "color": fg}), ("   ·   " + section.upper(), {"color": mute})]],
         0.6, 0.38, 9.0, 0.25, size=8.5, spc=2.2)
    if footer:
        text(slide, "Grupo Lacasa · Propuesta estratégica y creativa · Diciembre 2026 · Documento de trabajo",
             0.6, 7.08, 9.0, 0.2, size=7.5, color=mute)
        text(slide, f"{n:02d}", 12.13, 7.08, 0.6, 0.2, size=7.5, color=mute, align="r", bold=True)


def notes(slide, body: str) -> None:
    slide.notes_slide.notes_text_frame.text = body
