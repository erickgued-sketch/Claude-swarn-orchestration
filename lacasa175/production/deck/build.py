"""Build LACASA_175_EXECUTIVE_PROPOSAL.pptx (editable) from existing assets.

Run:  python3 production/deck/build.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE

sys.path.insert(0, str(Path(__file__).parent))
from assets import (OUT, Crop, draw_house_mark, logo_mono,  # noqa: E402
                    logo_on_white_to_alpha, prepare, prepare_logo)
from kit import (CACAO, CARAMEL, CHOCO, CREMA, GOLD, GOLD_LT, INK, LINE,  # noqa: E402
                 MUTED, PAPER, SERIF, SANS, WHITE, bg, chrome, hline, notes,
                 picture, rect, tag, text, vline)

ROOT = Path(__file__).resolve().parents[2]
DST = ROOT / "deliverables" / "LACASA_175_EXECUTIVE_PROPOSAL.pptx"
W, H = 13.333, 7.5
CONCEPT = "VISUALIZACIÓN CONCEPTUAL"
REAL = "FOTOGRAFÍA REAL · GRUPO LACASA"

prs = Presentation()
prs.slide_width = int(W * 914400)
prs.slide_height = int(H * 914400)
BLANK = prs.slide_layouts[6]

# ---------- brand assets ----------
LOGO_GOLD = prepare_logo("web:image-12.png", "logo_lacasa_desde1852_oro")
LOGO_CREAM = logo_mono(LOGO_GOLD, "logo_lacasa_desde1852_crema", (244, 232, 214))
LOGO_GRUPO = logo_on_white_to_alpha("web:696x696.jpg", "logo_grupo_lacasa")
LOGO_GRUPO_CREAM = logo_mono(LOGO_GRUPO, "logo_grupo_lacasa_crema", (244, 232, 214))
L_LACASITOS = prepare_logo("web:marcas_logo_04.webp", "logo_lacasitos")
L_CONGUITOS = prepare_logo("web:marcas_logo_03.webp", "logo_conguitos")
L_MENTOLIN = prepare_logo("web:marcas_logo_05.webp", "logo_mentolin")
HOUSE = draw_house_mark("signo_casa_oro")
HOUSE_CREAM = draw_house_mark("signo_casa_crema", rgb=(244, 232, 214))


def casita(s, x, y):
    """Native, editable concept sketch of the house-shaped display."""
    rect(s, x, y, 3.9, 2.55, CREMA)
    cx = x + 1.95
    rect(s, cx - 1.05, y + 0.2, 2.1, 0.62, GOLD, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
    rect(s, cx - 0.9, y + 0.82, 1.8, 1.55, CACAO)
    text(s, "175", cx - 0.4, y + 0.42, 0.8, 0.35, size=13, font=SERIF, color=CACAO, bold=True, align="c")
    for k in range(3):
        hline(s, cx - 0.82, y + 1.27 + k * 0.42, 1.64, GOLD, 1.25)
    picture(s, LOGO_GOLD, cx - 0.55, y + 0.9, w=1.1)
    picture(s, L_LACASITOS, cx - 0.78, y + 1.36, w=0.72)
    picture(s, L_CONGUITOS, cx + 0.18, y + 1.32, w=0.5)
    picture(s, L_MENTOLIN, cx - 0.3, y + 1.78, w=0.6)


def veil(s):
    """Soft cacao bands so header and footer stay legible over photography."""
    rect(s, 0, 0, W, 0.8, CACAO, alpha=0.55)
    rect(s, 0, 6.95, W, 0.55, CACAO, alpha=0.6)


def new(color=PAPER):
    s = prs.slides.add_slide(BLANK)
    bg(s, color)
    return s


def full_bleed(s, crop: Crop):
    picture(s, prepare(crop), 0, 0, W, H)


def title(s, t, *, y=0.78, w=11.6, size=29, color=INK, h=1.25):
    return text(s, t, 0.6, y, w, h, size=size, font=SERIF, color=color, ls=1.05)


# =====================================================================
# ACTO 1 — UNA HISTORIA EXCEPCIONAL
# =====================================================================

# 01 · PORTADA
s = new(CACAO)
full_bleed(s, Crop("web:nuestras_marcas_cabecera.webp", W, H, fx=0.62, grad="left", strength=0.92))
picture(s, LOGO_GOLD, 0.75, 0.75, w=2.55)
text(s, "175", 0.72, 2.05, 6, 1.6, size=110, font=SERIF, color=GOLD_LT, ls=0.9)
text(s, "Una historia extraordinaria.\nUna celebración para todos.", 0.75, 3.75, 6.6, 1.4,
     size=32, font=SERIF, color=CREMA, ls=1.08)
hline(s, 0.78, 5.32, 1.2, GOLD, 1.25)
text(s, "Propuesta estratégica y creativa para la Propiedad\ny la Dirección General de Grupo Lacasa · 1852–2027",
     0.78, 5.5, 6.4, 0.7, size=13, color=CREMA, ls=1.25)
text(s, "Diciembre 2026 · Documento de trabajo confidencial", 0.78, 6.85, 6, 0.25, size=8.5, color=GOLD_LT, spc=1)
notes(s, """APERTURA (30 s)
Gracias por recibirnos. Lo que vamos a compartir no es el programa de una fiesta: es una propuesta para que 2027 sea el año en que la historia de Lacasa se convierta en una razón para que nuevas generaciones la elijan.
En los próximos 15 minutos veremos: por qué este aniversario es una oportunidad irrepetible, la gran idea que proponemos, cómo se vive en la ciudad, en la fábrica, en las tiendas y en los hogares, y qué proponemos para ponerla en marcha.
Transición: «Empecemos por lo que hace única a esta compañía.»""")

# 02 · EL LEGADO
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 1 · Una historia excepcional")
title(s, "En 175 años, Lacasa ha pasado de una tienda en Jaca\na formar parte de la vida de varias generaciones")
milestones = [
    ("1852", "Jaca", "Nace en una tienda de ultramarinos de Jaca (Huesca)."),
    ("1939", "Zaragoza", "La familia traslada la empresa a Zaragoza."),
    ("1982", "Lacasitos", "Nace Lacasitos, el 13 de junio."),
    ("1987", "Conguitos", "Conguitos se incorpora al grupo."),
    ("Hoy", "Utebo", "Sede y fábricas en Utebo; quinta generación familiar en la gestión."),
    ("2027", "175 años", "Un aniversario que pocas marcas pueden celebrar."),
]
x0, x1, yl = 1.55, 11.78, 3.55
hline(s, x0, yl, x1 - x0, GOLD, 1.5)
step = (x1 - x0) / (len(milestones) - 1)
for i, (yr, place, desc) in enumerate(milestones):
    cx = x0 + i * step
    last = i == len(milestones) - 1
    d = 0.2 if not last else 0.3
    rect(s, cx - d / 2, yl - d / 2, d, d, CACAO if last else GOLD, shape=MSO_SHAPE.OVAL)
    bx = cx - 0.95
    text(s, yr, bx, 2.3, 1.9, 0.8, size=40 if last else 34, font=SERIF, color=CACAO if last else CHOCO,
         align="c", anchor="b")
    text(s, place.upper(), bx, 3.85, 1.9, 0.3, size=9, bold=True, color=GOLD, align="c", spc=1.5)
    text(s, desc, bx + 0.05, 4.2, 1.8, 1.2, size=11.5, color=INK, align="c", ls=1.2)
rect(s, 0.6, 5.75, 12.13, 0.95, CACAO)
text(s, "Un legado auténtico, familiar y aragonés que ningún competidor puede comprar ni copiar.",
     0.95, 5.75, 11.4, 0.95, size=19, font=SERIF, color=CREMA, anchor="m")
text(s, "Fuentes: grupo.lacasa.es, lacasa.es, Sweetpress (2026). Fechas contrastadas; detalle en el anexo de fuentes.",
     0.6, 6.82, 9, 0.2, size=7.5, color=MUTED)
notes(s, """MENSAJE: el activo es la historia, y es exclusivamente de Lacasa.
- 1852 en Jaca, no en Zaragoza: el origen es pirenaico; Zaragoza llega en 1939 y Utebo es la casa actual.
- Lacasitos (13/06/1982) y Conguitos (en el grupo desde 1987) conectan la historia familiar con la vida cotidiana de millones de consumidores.
- La quinta generación sigue implicada: la continuidad es parte del relato.
Transición: «Y 2027 no es solo el 175 aniversario…»
Nota de rigor: el nombre del fundador y el año de apertura de Utebo tienen discrepancias entre fuentes; no se citan hasta que la familia los confirme.""")

# 03 · LA OPORTUNIDAD
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 2 · Una oportunidad irrepetible")
title(s, "2027 reúne tres aniversarios: una ocasión única para convertir\nla historia en relevancia para nuevas generaciones", w=12)
tiles = [
    Crop("web:marcas_bg_04.webp", 2.0, 2.55, fy=0.5),
    Crop("web:marcas_bg_03.webp", 2.0, 2.55, fy=0.5),
    Crop("up:origen_70.jpg", 2.0, 2.55, fx=0.38),
]
logos = [L_LACASITOS, L_CONGUITOS, None]
for i, c in enumerate(tiles):
    x = 0.6 + i * 2.12
    picture(s, prepare(c), x, 2.35, 2.0, 2.55)
nums = [("175", "años de Lacasa", "1852 – 2027"), ("45", "años de Lacasitos", "13·06·1982 – 13·06·2027"),
        ("40", "años de Conguitos en Lacasa", "1987 – 2027")]
for i, (n, l1, l2) in enumerate(nums):
    y = 2.3 + i * 0.95
    text(s, n, 7.35, y, 1.55, 0.85, size=44, font=SERIF, color=GOLD, anchor="m")
    text(s, l1, 8.95, y + 0.14, 3.8, 0.35, size=15, bold=True, color=INK)
    text(s, l2, 8.95, y + 0.47, 3.8, 0.3, size=11, color=MUTED)
    if i < 2:
        hline(s, 7.35, y + 0.92, 5.38, LINE)
text(s, "Tres marcas. Tres generaciones de consumidores.", 0.6, 5.12, 6.2, 0.35, size=11, color=MUTED, italic=True)
rect(s, 0.6, 5.7, 12.13, 1.0, CREMA)
text(s, [[("La historia es el activo. ", {"bold": True}), ("Las marcas son el vehículo. ", {"bold": True, "color": CHOCO}),
          ("2027 es el momento.", {"bold": True, "color": GOLD})]],
     0.95, 5.7, 11.5, 1.0, size=20, font=SERIF, anchor="m")
text(s, "Fotografías: Grupo Lacasa. Lacasitos: lanzamiento el 13/06/1982. Conguitos: incorporación al grupo en 1987 (compra de Fedimar).",
     0.6, 6.82, 11, 0.2, size=7.5, color=MUTED)
notes(s, """MENSAJE: la coincidencia 175 / 45 / 40 es una ventaja que solo Lacasa tiene en 2027.
- Lacasa habla a los adultos y a la memoria; Lacasitos y Conguitos hablan a niños, jóvenes y familias.
- Unidas bajo una misma idea, cubren a tres generaciones de consumidores a la vez.
Pregunta probable (CEO): «¿No se diluye la marca Lacasa entre tantas marcas?» Respuesta: al contrario; el aniversario es el paraguas que hace visible que todas son Lacasa.
Transición: «¿Cómo convierte una gran compañía un aniversario en algo más que una fiesta? Hay un precedente muy reciente.»""")

# 04 · BIMBO 80
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 2 · El aprendizaje Bimbo 80")
title(s, "Bimbo 80 convirtió su aniversario en una plataforma\nde marca, producto y experiencia")
cols = [
    ("LEGADO", "Museo interactivo MiBIMBO en el centro histórico de Ciudad de México (inaugurado el 2 de diciembre de 2025).",
     "Casa Lacasa: experiencia inmersiva e itinerante del cacao, la familia y Aragón."),
    ("PRODUCTO", "En España, una rebanada más grande con campaña 360º de Ogilvy para celebrar los 80 años (julio de 2025).",
     "Colección 175 y triple aniversario: el lineal como escenario de la celebración."),
    ("EXPERIENCIA", "Tostadora de 6 metros con olor a pan tostado en la plaza de Callao, Madrid (18–20 de julio de 2025).",
     "Una gran intervención sensorial de chocolate en el corazón de Zaragoza."),
    ("PERSONAS", "Discurso del presidente que compartió el aniversario con más de 153.000 colaboradores y libro conmemorativo dedicado a ellos.",
     "La plantilla como protagonista del aniversario, no como invitada."),
]
cw, gap, x = 2.9, 0.177, 0.6
for i, (h, did, opp) in enumerate(cols):
    cx = x + i * (cw + gap)
    text(s, h, cx, 2.25, cw, 0.3, size=10, bold=True, color=GOLD, spc=2)
    hline(s, cx, 2.6, cw, CACAO, 1.25)
    text(s, "LO QUE HIZO BIMBO", cx, 2.75, cw, 0.25, size=7.5, bold=True, color=MUTED, spc=1)
    text(s, did, cx, 3.02, cw, 1.4, size=12, color=INK, ls=1.2)
    rect(s, cx, 4.5, cw, 1.55, CACAO)
    text(s, "OPORTUNIDAD PARA LACASA", cx + 0.2, 4.62, cw - 0.4, 0.25, size=7.5, bold=True, color=GOLD_LT, spc=1)
    text(s, opp, cx + 0.2, 4.92, cw - 0.4, 1.05, size=13.5, font=SERIF, color=CREMA, ls=1.12)
text(s, [[("El aprendizaje: ", {"bold": True}),
          ("la ambición no estuvo en una acción aislada, sino en integrar marca, innovación de producto, comunicación y experiencia bajo un mismo aniversario.", {})]],
     0.6, 6.22, 12.1, 0.5, size=12.5, color=INK, ls=1.2)
text(s, "Fuentes: Grupo Bimbo (nota de prensa MiBIMBO, dic. 2025); Ogilvy España; prensa sobre la activación de Callao (jul. 2025). Ejecuciones documentadas públicamente; no hay datos publicados de impacto comercial.",
     0.6, 6.82, 12, 0.2, size=7, color=MUTED)
notes(s, """MENSAJE: no proponemos copiar a Bimbo, sino igualar su nivel de integración.
- Lo relevante de Bimbo 80 es que el aniversario tocó a la vez el legado (MiBIMBO), el producto (rebanada más grande, campaña 360º de Ogilvy), una experiencia monumental y sensorial (tostadora de 6 m en Callao) y a las personas (discurso que compartió el aniversario con más de 153.000 colaboradores y libro dedicado a ellos).
- Lacasa tiene ventajas propias: un origen de 175 años, una ciudad con la que se identifica y marcas infantiles queridas por varias generaciones.
Rigor: no existen datos públicos de ventas atribuibles a la campaña; lo presentamos como aprendizaje estratégico, no como promesa de resultados.
Transición: «Con esa ambición, ¿qué queremos que pase en 2027?»""")

# 05 · LA AMBICIÓN
s = new(CACAO)
chrome(s, len(prs.slides), "Acto 3 · La gran ambición", dark=True)
text(s, "No queremos que el aniversario se recuerde.\nQueremos que se viva.", 0.6, 0.8, 12, 1.5, size=36, font=SERIF, color=CREMA, ls=1.05)
places = [
    ("EN LA CIUDAD", Crop("ai:img17.png", 1.95, 3.45, fx=0.42)),
    ("EN LA FÁBRICA", Crop("ai:img04.png", 1.95, 3.45, fx=0.45)),
    ("EN LAS CALLES", Crop("up:tranvia_lacasitos.jpg", 1.95, 3.45, fy=0.55)),
    ("EN LAS TIENDAS", Crop("up:mimomento_estante.jpg", 1.95, 3.45)),
    ("EN LOS HOGARES", Crop("web:marcas_bg_15.jpg", 1.95, 3.45, fy=0.55)),
    ("EN LA MEMORIA", Crop("ai:img07.png", 1.95, 3.45, fx=0.5)),
]
for i, (lab, c) in enumerate(places):
    x = 0.6 + i * 2.036
    picture(s, prepare(c), x, 2.55, 1.95, 3.45)
    text(s, lab, x, 6.12, 1.95, 0.3, size=9.5, bold=True, color=GOLD_LT, spc=1.6, align="c")
text(s, "Ciudad, fábrica y memoria: visualizaciones conceptuales. Calles, tiendas y hogares: fotografías de Grupo Lacasa.",
     0.6, 6.55, 12, 0.2, size=7.5, color=GOLD_LT)
notes(s, """MENSAJE: la ambición se mide en lugares, no en actos.
Seis escenarios: la ciudad, la fábrica, las calles, las tiendas, los hogares y la memoria de las personas. Si el aniversario está en los seis, deja de ser un acto corporativo y se convierte en un acontecimiento compartido.
Pausa aquí. Transición: «Para que eso ocurra hace falta una sola idea capaz de mover todo. Evaluamos tres.»""")

# =====================================================================
# ACTO 4 — LA GRAN IDEA
# =====================================================================

# 06 · TRES CAMINOS
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 4 · La gran idea")
title(s, "Exploramos tres caminos creativos; uno convierte el nombre\nde la marca en una promesa para cada hogar")
routes = [
    ("A", "175 años formando\nparte de tu casa.", "El nombre como promesa: Lacasa está, desde hace 175 años, en la casa de todos.", [5, 5, 4, 5, 4], True),
    ("B", "175 años. Millones de\nhistorias compartidas.", "Compartir como ritual: cada chocolate tiene una historia y alguien con quien repartirlo.", [3, 4, 5, 3, 4], False),
    ("C", "175 años. Y las mejores\nhistorias están por venir.", "El futuro como protagonista: innovación y nuevas generaciones.", [3, 3, 3, 3, 4], False),
]
crit = ["Originalidad", "Relevancia de marca", "Emoción", "Capacidad comercial", "Impacto visual"]
cw = 3.9
for i, (k, claim, terr, sc, win) in enumerate(routes):
    cx = 0.6 + i * (cw + 0.215)
    fill = CACAO if win else WHITE
    fg = CREMA if win else INK
    rect(s, cx, 2.2, cw, 4.45, fill, line=None if win else LINE)
    if win:
        tag(s, "RECOMENDADA", cx + cw - 1.45, 2.38, dark=False, w=1.25)
    text(s, f"CAMINO {k}", cx + 0.3, 2.42, 2, 0.25, size=8.5, bold=True, color=GOLD_LT if win else GOLD, spc=1.5)
    text(s, claim, cx + 0.3, 2.75, cw - 0.6, 1.0, size=19, font=SERIF, color=fg, ls=1.05)
    text(s, terr, cx + 0.3, 3.85, cw - 0.6, 0.75, size=11, color=CREMA if win else MUTED, ls=1.2)
    for j, (cname, v) in enumerate(zip(crit, sc)):
        y = 4.75 + j * 0.34
        text(s, cname, cx + 0.3, y, 2.0, 0.28, size=9.5, color=fg, anchor="m")
        for d in range(5):
            on = d < v
            col = (GOLD_LT if win else GOLD) if on else (CHOCO if win else LINE)
            rect(s, cx + 2.35 + d * 0.27, y + 0.07, 0.15, 0.15, col, shape=MSO_SHAPE.OVAL)
text(s, "Evaluación cualitativa del equipo creativo (1–5). Los claims son hipótesis: requieren test con consumidores y validación legal y de Marca.",
     0.6, 6.82, 12, 0.2, size=7.5, color=MUTED)
notes(s, """MENSAJE: el camino A gana porque es el único que nace del propio nombre de la marca.
- A: «Lacasa» y «la casa» son la misma palabra. Ningún competidor puede decirlo. Une emoción (el hogar) con negocio (estar en más hogares).
- B es emocional, pero el territorio de «compartir» lo usan muchas marcas de alimentación.
- C mira al futuro, pero renuncia a la mayor ventaja de un aniversario: la historia.
Pregunta probable (Marketing): «¿Choca con el posicionamiento actual?» No: lo amplifica; es un sello temporal que convive con el claim vigente y requiere validación de Marca.
Transición: «Esta es la idea.»""")

# 07 · LA GRAN IDEA (REVEAL)
s = new(CACAO)
full_bleed(s, Crop("ai:img15.png", W, H, fx=0.42, fy=0.4, zoom=1.3, grad="left", strength=0.95))
picture(s, LOGO_GOLD, 0.75, 0.75, w=2.2)
text(s, "LA GRAN IDEA", 0.78, 2.0, 4, 0.3, size=9.5, bold=True, color=GOLD_LT, spc=3)
text(s, "175 años\nformando parte\nde tu casa.", 0.75, 2.4, 6.6, 2.7, size=50, font=SERIF, color=CREMA, ls=0.98)
hline(s, 0.78, 5.25, 1.2, GOLD, 1.25)
text(s, "Lacasa no es solo un nombre. Es un lugar al que todos hemos vuelto alguna vez: la merienda, la sobremesa, el recreo, la Navidad. En 2027 abrimos nuestra casa y llegamos a la tuya.",
     0.78, 5.42, 5.6, 1.1, size=13.5, color=CREMA, ls=1.3)
tag(s, CONCEPT, None, 6.6, right=12.73)
notes(s, """REVELACIÓN (dejar 3 segundos de silencio antes de hablar).
«175 años formando parte de tu casa.»
- Es verdad: Lacasa lleva 175 años en las casas de España.
- Es exclusiva: solo Lacasa puede jugar con su nombre así.
- Es comercial: la ambición del aniversario es estar en más casas, más a menudo.
La frase de cierre es la mecánica de todo el plan: «abrimos nuestra casa y llegamos a la tuya».
Imagen: visualización conceptual generada para la propuesta; la producción real se hará con fotografía original.""")

# 08 · EL ECOSISTEMA 175
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 4 · El ecosistema 175")
title(s, "La idea se activa en dos movimientos y un legado:\nabrimos nuestra casa, llegamos a la tuya y construimos futuro")
pw, gp = 2.27, 0.195
xs = [0.6 + k * (pw + gp) for k in range(5)]
bands = [(xs[0], 3 * pw + 2 * gp, CACAO, GOLD_LT, CREMA, "ABRIMOS NUESTRA CASA", "La ciudad, la fábrica, la historia y las personas se abren a todos."),
         (xs[3], pw, GOLD, CACAO, CACAO, "LLEGAMOS A TU CASA", "Producto, tienda y flota en cada hogar."),
         (xs[4], pw, CHOCO, GOLD_LT, CREMA, "HACIA EL FUTURO", "Lo que perdura después de 2027.")]
for bx, bw, fill, hc, tc, h_, d_ in bands:
    rect(s, bx, 2.2, bw, 1.15, fill)
    text(s, h_, bx + 0.22, 2.32, bw - 0.4, 0.3, size=8.5, bold=True, color=hc, spc=1.6)
    text(s, d_, bx + 0.22, 2.62, bw - 0.4, 0.7, size=13 if bw > 3 else 11.5, font=SERIF, color=tc, ls=1.1)
plats = [
    ("I", "ZARAGOZA,\nLA CASA DE LACASA", "La ciudad y la fábrica de Utebo como gran escenario.", "Notoriedad"),
    ("III", "CASA\nLACASA", "La historia convertida en experiencia, de Zaragoza a Jaca.", "Conexión emocional"),
    ("IV", "GENTE DE\nLA CASA", "Las personas, protagonistas del aniversario.", "Orgullo y reputación"),
    ("II", "EN CADA\nCASA", "Producto, lineal, flota y nuevas ocasiones en el hogar.", "Prueba y compra"),
    ("V", "LOS PRÓXIMOS\n175", "Legado para nuevas generaciones.", "Legado"),
]
for i, (r, n, d, role) in enumerate(plats):
    cx = xs[i]
    commercial = r == "II"
    rect(s, cx, 3.6, pw, 2.95, WHITE, line=GOLD if commercial else LINE, line_w=1.5 if commercial else 0.75)
    text(s, r, cx + 0.22, 3.72, 1, 0.55, size=26, font=SERIF, color=GOLD)
    text(s, n, cx + 0.22, 4.35, pw - 0.4, 0.75, size=12.5, bold=True, color=INK, ls=1.05)
    text(s, d, cx + 0.22, 5.12, pw - 0.4, 0.8, size=10.5, color=MUTED, ls=1.2)
    hline(s, cx + 0.22, 5.95, pw - 0.44, LINE)
    text(s, role.upper(), cx + 0.22, 6.05, pw - 0.4, 0.3, size=7.5, bold=True, color=CHOCO, spc=1)
notes(s, """MENSAJE: una idea, dos movimientos, cinco plataformas. No son ocho estrategias: es un único movimiento de marca.
- Abrimos nuestra casa: Zaragoza (I), Casa Lacasa (III) y Gente de la casa (IV) generan notoriedad, emoción y orgullo.
- Llegamos a tu casa: En cada casa (II) es el motor comercial: producto, lineal y hogares.
- Los próximos 175 (V) asegura que lo que construimos perdure.
Cada plataforma tiene un papel en el recorrido del consumidor, que vemos en la siguiente página.""")

# 09 · DEL LEGADO AL HOGAR
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 4 · Del legado al hogar")
title(s, "Cada plataforma empuja una etapa del consumo:\nde descubrir la historia a repetir la compra en casa")
stages = [
    ("DESCUBRIR", "Zaragoza, fábrica, flota y campaña nacional ponen el 175 a la vista.", "Recuerdo de campaña y notoriedad"),
    ("SENTIR", "Casa Lacasa, historias reales y la gran noche crean vínculo.", "Asociación emocional con la marca"),
    ("PROBAR", "Colección 175 y activaciones en tienda invitan a probar.", "Hogares que prueban"),
    ("ELEGIR", "La Casita 175 y los packs ganan visibilidad en el lineal.", "Presencia y visibilidad en tienda"),
    ("REPETIR", "Nuevas ocasiones y «Tu historia en casa» hacen volver.", "Hogares que repiten"),
]
sw_ = 2.3
for i, (st, act, kpi) in enumerate(stages):
    cx = 0.6 + i * (sw_ + 0.157)
    sh = rect(s, cx, 2.3, sw_, 0.85, CACAO if i == 4 else (CHOCO if i == 3 else GOLD if i == 2 else CARAMEL if i == 1 else GOLD_LT),
              shape=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
    text(s, f"0{i+1}  {st}", cx + (0.5 if i else 0.25), 2.3, sw_ - 0.5, 0.85, size=12.5, bold=True,
         color=CACAO if i < 2 else CREMA, anchor="m", spc=1.2)
    text(s, act, cx + 0.05, 3.45, sw_ - 0.15, 1.3, size=12, color=INK, ls=1.22)
    hline(s, cx + 0.05, 4.85, sw_ - 0.2, LINE)
    text(s, "CÓMO LO SABREMOS", cx + 0.05, 4.98, sw_ - 0.15, 0.22, size=7, bold=True, color=MUTED, spc=1)
    text(s, kpi, cx + 0.05, 5.22, sw_ - 0.15, 0.6, size=11.5, bold=True, color=CHOCO, ls=1.15)
rect(s, 0.6, 6.0, 12.13, 0.65, CREMA)
text(s, "La emoción no vende sola: cada experiencia lleva una invitación concreta a probar, comprar o volver. Los objetivos se fijarán con la línea base de Lacasa.",
     0.85, 6.0, 11.7, 0.65, size=12, color=INK, anchor="m", ls=1.15)
notes(s, """MENSAJE (para la Dirección Comercial): esta es la lógica de negocio del aniversario, sin promesas de cifras.
- Ninguna experiencia termina en sí misma: la exposición lleva a una mecánica en tienda; el pack lleva a «Tu historia en casa»; la historia contada hace volver.
- Mediremos cada etapa con indicadores de panel, tracking de marca y datos de cliente. Los objetivos numéricos se acuerdan con Lacasa sobre su línea base, no los inventamos aquí.
Pregunta probable (Director Comercial): «¿Cómo sabremos que vende más chocolate?» Respuesta: separando hogares que prueban y que repiten, y comparando zonas o clientes con y sin activación.""")

# =====================================================================
# ACTO 5 — HACERLO REALIDAD
# =====================================================================

# 10 · PLATAFORMA I — ZARAGOZA
s = new(CACAO)
full_bleed(s, Crop("ai:img11.png", W, H, fx=0.6, grad="leftwide", strength=0.88))
veil(s)
chrome(s, len(prs.slides), "Acto 5 · Plataforma I", dark=True)
text(s, "PLATAFORMA I", 0.78, 1.6, 4, 0.3, size=9.5, bold=True, color=GOLD_LT, spc=3)
text(s, "Zaragoza,\nla casa de Lacasa", 0.75, 1.95, 6.2, 1.8, size=42, font=SERIF, color=CREMA, ls=1.0)
text(s, "Una gran casa de chocolate abierta a todos en el corazón de la ciudad: una experiencia sensorial y familiar, con la ciudad vestida de 175 en el tranvía, el exterior y el comercio local.",
     0.78, 3.95, 5.4, 1.4, size=13.5, color=CREMA, ls=1.3)
rect(s, 0.68, 5.15, 4.75, 1.8, CACAO)
picture(s, prepare(Crop("up:tranvia_lacasitos.jpg", 1.25, 1.6, fy=0.55)), 0.78, 5.25, 1.25, 1.6)
text(s, "Ya hay precedente: Lacasitos recorrió Zaragoza en el tranvía.", 2.2, 5.55, 3.25, 0.9, size=10.5, color=GOLD_LT, ls=1.2)
tag(s, CONCEPT + " · SUJETO A PERMISOS MUNICIPALES Y PATRIMONIALES", None, 6.6, right=12.73)
notes(s, """MENSAJE: la ciudad se convierte en protagonista, como Callao lo fue para Bimbo, pero con el chocolate y con raíces.
- La gran intervención es una «casa de chocolate» efímera y sensorial (aroma, degustación, talleres familiares) en un espacio emblemático, sujeta a autorización del Ayuntamiento y, si procede, de Patrimonio.
- Fuera de las Fiestas del Pilar para no competir con su programación, salvo acuerdo con el Ayuntamiento.
- La foto del tranvía es real: Zaragoza ya ha vivido a Lacasitos en la calle.
Pregunta probable (Propiedad): «¿Y si no nos dan el permiso?» Hay alternativas en recintos propios o feriales; la idea no depende de un único emplazamiento.""")

# 11 · LA FÁBRICA
s = new(CACAO)
full_bleed(s, Crop("ai:img04.png", W, H, fy=0.55, grad="bottom", strength=0.92))
veil(s)
chrome(s, len(prs.slides), "Acto 5 · Plataforma I · La fábrica de Utebo", dark=True)
text(s, "La fábrica de Utebo se viste de historia", 0.75, 4.55, 9, 0.9, size=33, font=SERIF, color=CREMA)
text(s, "Fachada, iluminación nocturna y una entrada de visitantes convierten el centro de producción en el gran símbolo visible del aniversario, a pie de autovía.",
     0.78, 5.45, 7.4, 0.9, size=13.5, color=CREMA, ls=1.3)
picture(s, prepare(Crop("ai:img03.png", 2.6, 1.46)), 9.98, 4.65, 2.6, 1.46)
text(s, "Versión diurna", 9.98, 6.17, 2.6, 0.25, size=8.5, color=GOLD_LT, align="r")
tag(s, CONCEPT + " · NO REPRESENTA EL EDIFICIO REAL", 0.78, 6.6, w=4.0)
notes(s, """MENSAJE: la fábrica es el monumento del aniversario.
- Es visible desde la autovía de Logroño, a la entrada de Zaragoza.
- Intervención gráfica sobre fachada y accesos, iluminación nocturna y zona de bienvenida para visitantes.
- Siempre sin interferir en la producción: los flujos de visitantes quedan fuera de las zonas de fabricación, con Seguridad y Calidad Alimentaria.
Las imágenes son visualizaciones: el proyecto real se dibujará sobre el levantamiento de la fachada.""")

# 12 · FLOTA
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 5 · Plataforma II · La flota")
title(s, "La flota ya es un medio que recorre España:\nen 2027, cada ruta lleva el aniversario a la puerta de los clientes")
picture(s, prepare(Crop("up:flota_aerea.jpg", 7.3, 4.1)), 0.6, 2.3, 7.3, 4.1)
picture(s, prepare(Crop("up:camion_conguitos.jpg", 4.6, 1.95, fy=0.45)), 8.13, 2.3, 4.6, 1.95)
picture(s, prepare(Crop("ai:img05.png", 4.6, 1.95, fx=0.4)), 8.13, 4.45, 4.6, 1.95)
tag(s, REAL, 0.72, 6.0, w=2.6)
tag(s, REAL, 8.25, 3.86, w=2.6)
tag(s, CONCEPT, 8.25, 6.0, w=2.03)
text(s, "Los vehículos de Lacasitos y Conguitos ya demuestran el poder de la flota como soporte de marca. Proponemos una identidad 175 común para camiones y vehículos comerciales, con rutas que prioricen a los principales clientes.",
     0.6, 6.5, 12.1, 0.5, size=11.5, color=INK, ls=1.2)
notes(s, """MENSAJE: visibilidad continua durante todo el año, con un activo que Lacasa ya tiene.
- Las fotos de la izquierda y arriba a la derecha son reales: la flota de Lacasitos y Conguitos ya es un medio.
- Propuesta: rotulación 175 de camiones y vehículos comerciales, con prioridad en rutas hacia los principales clientes y en Aragón.
Pregunta probable (Operaciones): «¿Y la flota subcontratada?» Se coordina con los operadores logísticos; empezamos por la flota propia.""")

# 13 · PLATAFORMA II — LINEAL
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 5 · Plataforma II · En cada casa")
title(s, "El aniversario llega al lineal y convierte la historia\nen una razón para elegir Lacasa frente a la estantería")
cards = [
    ("COLECCIÓN 175", "Ediciones de colección sobre las referencias que ya funcionan y una edición limitada inspirada en el archivo de la casa.",
     Crop("ai:img12.png", 3.9, 2.55, fy=0.45), CONCEPT),
    ("LA CASITA 175", "Un expositor con forma de casa que reúne las marcas del grupo en cabecera y zona de caja.",
     None, "ESQUEMA CONCEPTUAL"),
    ("TRIPLE ANIVERSARIO", "Lacasa 175, Lacasitos 45 y Conguitos 40: packs para compartir y una gran cita en junio.",
     Crop("web:marcas_bg_04.webp", 3.9, 2.55), REAL),
]
for i, (h, d, c, lab) in enumerate(cards):
    cx = 0.6 + i * 4.115
    if c is None:
        casita(s, cx, 2.25)
    else:
        picture(s, prepare(c), cx, 2.25, 3.9, 2.55)
    tag(s, lab, cx + 0.12, 2.37 if c is None else 4.42)
    text(s, h, cx, 5.0, 3.9, 0.3, size=10, bold=True, color=GOLD, spc=2)
    text(s, d, cx, 5.35, 3.8, 0.95, size=12.5, color=INK, ls=1.22)
picture(s, L_LACASITOS, 8.83, 6.28, w=1.25)
picture(s, L_CONGUITOS, 10.4, 6.2, w=0.85)
picture(s, LOGO_GOLD, 11.55, 6.18, w=1.18)
text(s, "Sujeto a validación industrial, de I+D, de etiquetado y a acuerdos con la distribución.", 0.6, 6.82, 8, 0.2, size=7.5, color=MUTED)
notes(s, """MENSAJE: el lineal es donde la emoción se convierte en compra.
- Colección 175: faja, estuche o envase conmemorativo sobre referencias existentes, más una edición limitada inspirada en el archivo de la casa (sujeta a I+D). Es el aprendizaje de Bimbo: el aniversario también se come.
- La Casita 175: expositor propio con forma de casa, la traducción física de la idea; reúne Lacasa, Lacasitos, Conguitos y Mentolín y gana espacio en cabecera y caja.
- Triple aniversario: el 13 de junio (45 años de Lacasitos) es una fecha ancla natural para un pico comercial a mitad de año.
Pregunta probable (Director Comercial): «¿Qué esperamos de los retailers?» Espacio adicional y acciones conjuntas a cambio de una propuesta exclusiva por cliente.""")

# 14 · HOGARES
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 5 · Plataforma II · En cada casa")
title(s, "El aniversario entra en casa: nuevas ocasiones para compartir\ny una invitación a contar la historia de cada familia")
occ = [
    ("LA MERIENDA", Crop("web:marcas_bg_15.jpg", 2.85, 2.45, fy=0.55)),
    ("LA SOBREMESA", Crop("up:negro_92.jpg", 2.85, 2.45, fx=0.6)),
    ("LAS CELEBRACIONES", Crop("web:marcas_bg_03.webp", 2.85, 2.45)),
    ("LA NAVIDAD", Crop("up:navidad.jpg", 2.85, 2.45, fy=0.55)),
]
for i, (lab, c) in enumerate(occ):
    cx = 0.6 + i * 3.093
    picture(s, prepare(c), cx, 2.2, 2.85, 2.45)
    text(s, lab, cx, 4.75, 2.85, 0.28, size=9.5, bold=True, color=CHOCO, spc=1.6)
rect(s, 0.6, 5.25, 12.13, 1.45, CACAO)
picture(s, HOUSE, 0.95, 5.45, h=1.05)
text(s, "TU HISTORIA EN CASA", 2.25, 5.42, 5, 0.3, size=9, bold=True, color=GOLD_LT, spc=2)
text(s, "Un código en cada pack 175 invita a compartir el recuerdo familiar con Lacasa. Las mejores historias protagonizan la campaña, la exposición y el libro del aniversario.",
     2.25, 5.75, 10.2, 0.85, size=14, font=SERIF, color=CREMA, ls=1.18)
text(s, "Fotografías: Grupo Lacasa. Mecánica sujeta a bases legales y RGPD.", 0.6, 6.82, 8, 0.2, size=7.5, color=MUTED)
notes(s, """MENSAJE: más ocasiones de consumo y un motivo para volver a comprar.
- Cuatro ocasiones con producto real del portafolio: la merienda (chocolate a la taza), la sobremesa (tabletas), las celebraciones (Conguitos) y la Navidad (turrones y regalos).
- «Tu historia en casa» conecta el producto con el legado: el consumidor no solo compra un aniversario, participa en él. Cada código es un contacto propio de Lacasa, con consentimiento.
Esto es lo que convierte la campaña en relación directa con el consumidor.""")

# 15 · PLATAFORMA III — CASA LACASA
s = new(CACAO)
full_bleed(s, Crop("ai:img06.png", W, H, fx=0.55, grad="leftwide", strength=0.9))
veil(s)
chrome(s, len(prs.slides), "Acto 5 · Plataforma III", dark=True)
text(s, "PLATAFORMA III · CASA LACASA", 0.78, 1.6, 6, 0.3, size=9.5, bold=True, color=GOLD_LT, spc=3)
text(s, "La historia se convierte\nen una experiencia que se\ntoca, se huele y se comparte", 0.75, 1.95, 6.4, 2.1, size=34, font=SERIF, color=CREMA, ls=1.02)
text(s, "Del cacao al chocolate y de Jaca a Utebo: archivo vivo, envases históricos y talleres para familias y escuelas. Se estrena en Zaragoza y viaja a Jaca, donde todo empezó en 1852.",
     0.78, 4.25, 5.4, 1.2, size=13.5, color=CREMA, ls=1.3)
rect(s, 0.68, 5.35, 5.6, 1.7, CACAO)
picture(s, prepare(Crop("up:visita_escolar_2.jpg", 2.0, 1.5)), 0.78, 5.45, 2.0, 1.5)
text(s, "Las visitas escolares a la fábrica ya demuestran el poder de la experiencia.", 2.95, 5.75, 3.15, 0.8, size=10.5, color=GOLD_LT, ls=1.2)
tag(s, CONCEPT, None, 6.6, right=12.73)
notes(s, """MENSAJE: nuestro equivalente a MiBIMBO, pero a la medida de Lacasa: experiencial, sensorial y móvil.
- Recomendamos empezar con un formato modular e itinerante, más ágil y con menos riesgo que un museo permanente; la decisión sobre un espacio estable puede tomarse con los resultados de 2027.
- La foto inferior es real: la visita escolar demuestra que la experiencia de marca ya funciona con familias (requiere consentimiento de imagen para uso externo).""")

# 17 · PLATAFORMA IV — PERSONAS
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 5 · Plataforma IV · Gente de la casa")
title(s, "Las personas son el legado: la plantilla y sus familias,\nprotagonistas de su propio aniversario")
picture(s, prepare(Crop("ai:img09.png", 6.5, 4.35, fy=0.4)), 0.6, 2.25, 6.5, 4.35)
picture(s, prepare(Crop("ai:img13.png", 5.4, 2.1, fy=0.5)), 7.33, 2.25, 5.4, 2.1)
tag(s, CONCEPT, 0.72, 6.22, w=2.03)
tag(s, CONCEPT, 7.45, 3.97, w=2.03)
ppl = [
    ("Vestuario 175", "Uniformes y prendas conmemorativas compatibles con higiene y prevención."),
    ("Historias de la casa", "Retratos y testimonios de varias generaciones de trabajadores."),
    ("El día de las familias", "Una jornada de celebración y reconocimiento en casa."),
]
for i, (h, d) in enumerate(ppl):
    y = 4.55 + i * 0.7
    text(s, h, 7.33, y, 2.2, 0.6, size=13, bold=True, font=SERIF, color=CHOCO)
    text(s, d, 9.55, y + 0.02, 3.18, 0.6, size=11, color=INK, ls=1.18)
notes(s, """MENSAJE: «gente de la casa» es literal: la plantilla es la primera embajadora del aniversario.
- Bimbo compartió su aniversario con sus colaboradores; nosotros proponemos que la plantilla protagonice la campaña, el libro y la gran noche.
- En planta, cualquier prenda o parche cumple las normas de higiene y prevención (gorro y protección obligatorios).
Pregunta probable (Director Industrial): «¿Interfiere con la producción?» No: las acciones se planifican con RR. HH. y Operaciones fuera de los turnos críticos.""")

# 18 · LA GRAN NOCHE
s = new(CACAO)
full_bleed(s, Crop("ai:img10.png", W, H, fy=0.45, grad="bottom", strength=0.95))
veil(s)
chrome(s, len(prs.slides), "Acto 5 · La gran celebración", dark=True)
text(s, "La gran noche de la casa: el momento en que\nLacasa presenta sus próximos 175 años", 0.75, 4.45, 10.5, 1.3, size=34, font=SERIF, color=CREMA, ls=1.04)
text(s, "Propiedad, plantilla, clientes, instituciones y comunidad en un evento que rinde homenaje a las generaciones que construyeron la compañía y comparte la visión de futuro.",
     0.78, 5.8, 8.2, 0.8, size=13.5, color=CREMA, ls=1.3)
tag(s, CONCEPT, None, 6.6, right=12.73)
notes(s, """MENSAJE: el gran evento es un hito de reputación y de relación con clientes, no solo una fiesta.
- Tres objetivos: reconocer a las personas, reforzar la relación con clientes estratégicos e instituciones, y presentar públicamente la visión de futuro.
- Sede y fecha se definirán con la Dirección; proponemos septiembre, fuera de las Fiestas del Pilar.""")

# 19 · CAMPAÑA 360 + CALENDARIO
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 5 · Una campaña que lo conecta todo")
title(s, "Una sola idea conecta publicidad, digital, prensa, tienda\ny experiencias durante todo 2027")
qx, qw = 2.95, 2.445
quarters = [("T1", "ABRIMOS LA CASA", "Lanzamiento, fábrica y flota"),
            ("T2", "EN CADA CASA", "Colección 175 · 13 de junio"),
            ("T3", "ZARAGOZA CELEBRA", "Gran intervención · Gran noche"),
            ("T4", "LOS PRÓXIMOS 175", "Navidad 175 · Libro · Cápsula")]
for i, (q, n, d) in enumerate(quarters):
    x = qx + i * qw
    rect(s, x + 0.03, 2.2, qw - 0.06, 1.05, CACAO if i % 2 == 0 else CHOCO)
    text(s, q, x + 0.18, 2.28, 0.6, 0.3, size=9, bold=True, color=GOLD_LT, spc=1)
    text(s, n, x + 0.18, 2.53, qw - 0.3, 0.3, size=11, bold=True, color=CREMA, spc=0.8)
    text(s, d, x + 0.18, 2.83, qw - 0.3, 0.35, size=9.5, color=CREMA)
rows = [
    ("Publicidad", [(0, 0.5, "Teaser"), (1.0, 2.2, "Película de marca"), (3.2, 4.0, "Navidad 175")]),
    ("Digital y social", [(0, 4.0, "Tu historia en casa · contenidos de familias y plantilla")]),
    ("Prensa e instituciones", [(0.1, 0.9, "Presentación"), (2.4, 3.2, "Gran noche"), (3.4, 4.0, "Balance")]),
    ("Punto de venta", [(1.0, 1.9, "Colección 175 · Casita"), (3.0, 4.0, "Navidad 175")]),
    ("Experiencias", [(0.3, 1.0, "Fábrica y flota"), (1.6, 2.4, "Casa Lacasa"), (2.4, 3.2, "Zaragoza")]),
]
for j, (lab, bars) in enumerate(rows):
    y = 3.5 + j * 0.62
    hline(s, 0.6, y + 0.55, 12.13, LINE)
    text(s, lab, 0.6, y, 2.3, 0.5, size=11.5, bold=True, color=INK, anchor="m")
    for a, b, t in bars:
        bx = qx + a * qw + 0.05
        bw = (b - a) * qw - 0.1
        rect(s, bx, y + 0.1, bw, 0.32, GOLD if lab == "Punto de venta" else CREMA, line=None)
        text(s, t, bx + 0.1, y + 0.1, bw - 0.15, 0.32, size=9, color=CACAO, anchor="m", bold=lab == "Punto de venta")
text(s, "Calendario orientativo: las fechas definitivas dependen de los plazos industriales, de los permisos y del calendario comercial con la distribución.",
     0.6, 6.82, 12, 0.2, size=7.5, color=MUTED)
notes(s, """MENSAJE: un año entero de aniversario, con cuatro capítulos y una misma idea.
- T1 Abrimos la casa: identidad 175, teaser, fábrica y flota.
- T2 En cada casa: Colección 175 en lineal y el pico del 13 de junio (Lacasitos 45). Para llegar a tiempo, el packaging debe aprobarse en el primer trimestre.
- T3 Zaragoza celebra: la gran intervención urbana y la gran noche (septiembre).
- T4 Los próximos 175: Navidad 175, el libro y la cápsula del tiempo.
Pregunta probable (CEO): «¿Cuándo empezamos a ver valor?» En el segundo trimestre, con el producto en el lineal; por eso la decisión es urgente.""")

# =====================================================================
# ACTO 6 — EL LEGADO
# =====================================================================

# 16 · LIBRO Y ARCHIVO
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 6 · Plataforma V · El libro y el archivo")
picture(s, prepare(Crop("ai:img08.png", 5.75, 5.95, fx=0.45)), 0.6, 0.85, 5.75, 5.95)
tag(s, CONCEPT, 0.72, 6.42)
text(s, "175 años para recordar: el libro y el archivo que harán la historia accesible para siempre",
     6.75, 1.0, 5.95, 2.1, size=27, font=SERIF, color=INK, ls=1.06)
items = [
    ("LIBRO 1852–2027", "Una edición de colección para familias, plantilla, clientes e instituciones."),
    ("ARCHIVO DIGITAL ABIERTO", "Documentos, envases y anuncios históricos, accesibles desde el QR de cada pack."),
    ("HISTORIAS QUE LO COMPLETAN", "Los recuerdos de la plantilla y de las familias consumidoras, contados en primera persona."),
]
for i, (h, d) in enumerate(items):
    y = 3.35 + i * 1.1
    hline(s, 6.78, y, 5.95, GOLD if i == 0 else LINE, 1.0)
    text(s, h, 6.78, y + 0.15, 5.9, 0.28, size=9.5, bold=True, color=GOLD, spc=1.6)
    text(s, d, 6.78, y + 0.45, 5.9, 0.6, size=13, color=INK, ls=1.2)
text(s, "Solo con documentos auténticos y verificados: nunca se presentarán imágenes generadas como archivo histórico.",
     6.78, 6.62, 5.95, 0.4, size=8.5, color=MUTED, italic=True)
notes(s, """MENSAJE: el libro y el archivo convierten la historia en un activo duradero, no en un recuerdo de un año.
- El archivo digital conecta con el packaging (QR) y con Casa Lacasa: un mismo contenido, tres puntos de contacto.
- Rigor: comité de veracidad histórica; las discrepancias de fechas se resuelven con la familia antes de publicar.""")

# 20 · UNA CELEBRACIÓN CON FUTURO
s = new(PAPER)
chrome(s, len(prs.slides), "Acto 6 · Plataforma V · Los próximos 175")
picture(s, prepare(Crop("ai:img02.png", 4.0, 5.95, fx=0.5)), 8.73, 0.85, 4.0, 5.95)
tag(s, CONCEPT, None, 6.42, right=12.61)
text(s, "Lo que el aniversario deja a la marca,\na las personas y a Aragón",
     0.6, 0.8, 7.7, 1.2, size=27, font=SERIF, color=INK, ls=1.06)
legacy = [
    ("Casa Lacasa", "Experiencia itinerante que sigue viajando después de 2027 y vuelve a Jaca, donde todo empezó."),
    ("Archivo vivo de historias", "Los recuerdos de «Tu historia en casa», conservados para la marca."),
    ("Identidad 175", "Un sistema visual reutilizable en producto, tienda y comunicación."),
    ("Documental Lacasa 175", "La historia contada por quienes la vivieron."),
    ("Cápsula del tiempo 2052", "Mensajes de la plantilla y de las familias para los próximos 25 años."),
    ("Nuevas generaciones", "Programa educativo a definir con la fundación del grupo."),
]
for i, (h, d) in enumerate(legacy):
    col, row = i % 2, i // 2
    x = 0.6 + col * 3.95
    y = 2.7 + row * 1.38
    picture(s, HOUSE, x, y + 0.05, h=0.42)
    text(s, h, x + 0.6, y, 3.25, 0.4, size=13.5, bold=True, font=SERIF, color=CHOCO)
    text(s, d, x + 0.6, y + 0.42, 3.2, 0.85, size=11, color=INK, ls=1.2)
notes(s, """MENSAJE: el aniversario no se consume en 2027; deja activos.
Seis legados: Casa Lacasa, que sigue viajando y vuelve a Jaca; el archivo vivo de historias de los consumidores; una identidad reutilizable; un documental; una cápsula del tiempo para 2052, y un compromiso educativo con nuevas generaciones.
Rigor: el programa educativo se definirá con la fundación del grupo (Lacasa KKO Foundation) o con otras entidades; no presentamos compromisos ni beneficiarios no aprobados.""")

# =====================================================================
# ACTO 7 — EL GRAN CIERRE
# =====================================================================

# 21 · LA VISIÓN COMPLETA (mosaico)
s = new(CACAO)
grid = [
    (Crop("ai:img11.png", 5.2, 3.68, fx=0.55), 0, 0, 5.2, 3.68),
    (Crop("ai:img04.png", 4.06, 3.68, fx=0.5), 5.24, 0, 4.06, 3.68),
    (Crop("up:flota_aerea.jpg", 3.99, 3.68), 9.34, 0, 3.993, 3.68),
    (Crop("ai:img06.png", 3.3, 3.78), 0, 3.72, 3.3, 3.78),
    (Crop("ai:img12.png", 3.3, 3.78, fy=0.45), 3.34, 3.72, 3.3, 3.78),
    (Crop("ai:img13.png", 3.3, 3.78, fx=0.5), 6.68, 3.72, 3.3, 3.78),
    (Crop("ai:img10.png", 3.31, 3.78, fx=0.5), 10.02, 3.72, 3.313, 3.78),
]
for c, x, y, w_, h_ in grid:
    picture(s, prepare(c), x, y, w_, h_)
rect(s, 3.17, 2.45, 7.0, 2.6, CACAO)
text(s, "LA VISIÓN COMPLETA", 3.17, 2.8, 7.0, 0.3, size=9.5, bold=True, color=GOLD_LT, spc=3, align="c")
text(s, "Un único movimiento de marca:\nde la ciudad a cada casa", 3.17, 3.15, 7.0, 1.2, size=30, font=SERIF, color=CREMA, align="c", ls=1.04)
text(s, "Ciudad · Fábrica · Flota · Experiencia · Producto · Familias · Gran noche", 3.17, 4.4, 7.0, 0.3, size=10, color=GOLD_LT, align="c")
text(s, "Visualizaciones conceptuales, salvo la flota (fotografía de Grupo Lacasa).", 3.17, 4.72, 7.0, 0.2, size=7.5, color=CREMA, align="c")
notes(s, """MENSAJE: todo lo que hemos visto es una sola campaña, no una lista de iniciativas.
Recorrer el mosaico en el sentido de lectura: la ciudad, la fábrica, la flota, la experiencia, el producto, las personas y la gran noche. Todas responden a la misma idea: 175 años formando parte de tu casa.
Transición al cierre: «Esto es lo que proponemos poner en marcha.»""")

# 22 · EL CIERRE
s = new(CACAO)
full_bleed(s, Crop("ai:img01.png", W, H, fx=0.72, grad="left", strength=0.97))
picture(s, LOGO_GOLD, 0.75, 0.7, w=2.0)
text(s, "175 años formando\nparte de tu casa.", 0.75, 1.5, 6.6, 1.5, size=38, font=SERIF, color=CREMA, ls=1.0)
text(s, "175 años de historia merecen una celebración extraordinaria. Hagamos que sea el comienzo de algo todavía mayor.",
     0.78, 3.1, 5.8, 0.9, size=15, font=SERIF, italic=True, color=GOLD_LT, ls=1.2)
text(s, "PROPONEMOS EMPEZAR EN ENERO", 0.78, 4.25, 6, 0.3, size=9.5, bold=True, color=GOLD_LT, spc=2.5)
steps = [("01", "Validar la gran idea con la Propiedad y la Dirección."),
         ("02", "Taller de cocreación con los equipos de Lacasa."),
         ("03", "Presentar el plan de lanzamiento y su calendario.")]
for i, (n, t_) in enumerate(steps):
    y = 4.6 + i * 0.52
    text(s, n, 0.78, y, 0.6, 0.45, size=17, font=SERIF, color=GOLD)
    text(s, t_, 1.4, y + 0.06, 5.0, 0.45, size=12, color=CREMA)
hline(s, 0.78, 6.3, 1.2, GOLD, 1.25)
text(s, "Empecemos en enero para llegar al 13 de junio.", 0.78, 6.42, 5.0, 0.35, size=12.5, bold=True, color=CREMA)
tag(s, CONCEPT, None, 6.6, right=12.73)
notes(s, """CIERRE (60 s)
«175 años no se celebran todos los días. Hagamos que toda una generación los recuerde.»
Petición concreta, sin presión artificial: la urgencia es real porque la Colección 175 debe estar en el lineal antes del 13 de junio, y el packaging necesita aprobación en el primer trimestre.
Siguiente paso: una sesión de validación de la gran idea en enero y, a continuación, un taller de cocreación con los equipos. En pocas semanas presentaríamos el plan de lanzamiento.
En pantalla: «175 años formando parte de tu casa.» y «Empecemos en enero para llegar al 13 de junio.»
Frase final, de viva voz: «175 años no se celebran todos los días. Hagamos que toda una generación los recuerde.»
Terminar preguntando: «¿Con quién de su equipo organizamos la sesión de validación?»

PREGUNTAS DIFÍCILES PREPARADAS (Red Team)
- Propiedad: «¿Cuánto cuesta?» — Proponemos dimensionar la inversión por fases una vez validada la idea; esta sesión decide la ambición, no el presupuesto.
- CEO: «Si solo hacemos tres cosas, ¿cuáles?» — Colección 175 con La Casita en el lineal, la gran intervención en Zaragoza y «Tu historia en casa». Son las que conectan emoción y compra.
- CEO: «¿Y los mercados internacionales?» — La Colección 175 y la identidad 175 son exportables; Casa Lacasa puede viajar a ferias y clientes clave.
- Director Comercial: «¿Qué ganamos en el lineal?» — Espacio adicional en cabecera y caja, propuestas exclusivas por cliente y una fecha ancla (13 de junio) para negociar.
- Propiedad: «¿Riesgo reputacional con Conguitos?» — Su aniversario en el grupo se trata con el tono actual de la marca y con revisión de Comunicación; si se prefiere, el triple aniversario puede quedarse en Lacasa 175 y Lacasitos 45.
- Director Industrial: «¿Afecta a la producción?» — Colección 175 trabaja sobre referencias existentes; las visitas quedan fuera de zonas de fabricación.""")

# A1 · ANEXO DE FUENTES
s = new(PAPER)
chrome(s, len(prs.slides), "Anexo · Fuentes y notas de rigor")
title(s, "Fuentes, criterios de rigor y aspectos pendientes de validación", size=24, h=0.7)
def annex(heads):
    paras = []
    for h, lines in heads:
        paras.append([(h, {"bold": True, "color": CHOCO, "size": 11.5})])
        paras += [[("·  " + l, {})] for l in lines]
        paras.append([(" ", {})])
    return paras


left = annex([
    ("Historia y compañía", ["grupo.lacasa.es (historia, marcas, fábricas) y lacasa.es (años 40–80)",
                             "Sweetpress (2026): «Grupo Lacasa intensifica su apuesta internacional ante su 175 aniversario» y entrevista «Del origen al lineal»",
                             "Enjoy Zaragoza (Lacasitos, 13/06/1982) · Alimarket (incorporaciones y evolución del grupo)"]),
    ("Benchmark Bimbo 80", ["Grupo Bimbo: inauguración de MiBIMBO (2/12/2025), Ciudad de México",
                            "Ogilvy España: campaña de la rebanada más grande por los 80 años (julio de 2025)",
                            "Prensa: tostadora de 6 m en la plaza de Callao, Madrid (18–20/07/2025)",
                            "No hay datos públicos de impacto comercial de estas acciones",
                            "Fuentes contrastadas a partir de extractos públicos (algunas páginas no fueron accesibles en su totalidad)"]),
])
right = annex([
    ("Criterios de rigor", ["Origen en Jaca (1852); Zaragoza desde 1939; Utebo, sede actual.",
                            "Nombre del fundador y año de apertura de Utebo: discrepancias entre fuentes, pendientes de confirmar con la familia.",
                            "Las imágenes generadas se identifican como «Visualización conceptual», nunca como archivo histórico.",
                            "Los claims son hipótesis: requieren test con consumidores y validación legal y de Marca.",
                            "Espacios públicos, iluminación y eventos: propuestas sujetas a permisos.",
                            "Fotografías de Grupo Lacasa: uso externo sujeto a autorización de Marca y, con menores, a consentimiento de imagen."]),
])
text(s, left, 0.6, 1.75, 5.9, 4.9, size=10.5, color=INK, ls=1.3)
text(s, right, 6.85, 1.75, 5.9, 4.9, size=10.5, color=INK, ls=1.3)
notes(s, "Anexo de apoyo: usar solo si se pregunta por las fuentes o por la veracidad de algún dato.")

prs.save(DST)
print("saved", DST, len(prs.slides), "slides")
