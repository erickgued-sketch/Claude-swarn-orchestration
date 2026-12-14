"""Construye 07_LACASA_175_Presupuesto.xlsx (Agente 08) y verifica totales.

Estimación orientativa (rango), sin cotizaciones. Euros sin IVA.
"""
from __future__ import annotations

import json
import sys
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = "/home/user/Claude-swarn-orchestration/lacasa175/deliverables/07_LACASA_175_Presupuesto.xlsx"

CATS = [
    ("DP", "Diseño y producción"),
    ("EV", "Eventos"),
    ("LP", "Logística y permisos"),
    ("AV", "Audiovisual"),
    ("PK", "Packaging y fabricación"),
    ("CO", "Comunicación"),
    ("MT", "Mantenimiento 2028+"),
]
DOT = ("DS", "Dotación social (decisión, no estimación)")
CAT_NAME = dict(CATS + [DOT])

PUB = "Fuente pública"
PUBS = "Fuente pública + Supuesto"
SUP = "Supuesto razonado"
DEC = "Decisión de dirección"
CONT = {PUB: 0.10, PUBS: 0.10, SUP: 0.15, DEC: 0.0}

U, R, A = "Coste único", "Recurrente", "Activo permanente"

# (código, partida, cat, unidad, bajo, alto, tipo, fuente, referencia, qE, qM, qL)
ITEMS = [
    # Transversal
    ("T01", "Identidad visual 175 (sello 1852–2027, sistema y manual de aplicaciones)", "DP", "proyecto", 25000, 60000, A, SUP, "Honorarios de estudio de identidad; reutilizable en 2028+", 1, 1, 1),
    ("T02", "Dirección de proyecto / agencia líder (PMO, producción, coordinación)", "DP", "mes", 8000, 15000, R, SUP, "Fee mensual de agencia; dic 2026–feb 2028 según escenario", 12, 14, 16),
    ("T03", "Gestión de derechos (imagen de empleados, archivo, música) y asesoría legal externa", "LP", "lote", 5000, 12000, U, SUP, "Cesiones de imagen ~800 personas, música licenciada, bases legales", 1, 2, 3),
    # I01 Fábrica 175
    ("I01", "Fachada Utebo: lona microperforada/frontlit impresa", "DP", "m²", 12, 30, U, SUP, "Ref. 2a cost-references", 300, 600, 900),
    ("I01", "Fachada Utebo: estructura, bastidor y colocación en altura", "DP", "m²", 20, 60, U, SUP, "Ref. 2b cost-references", 300, 600, 900),
    ("I01", "Iluminación LED arquitectónica temporal (alquiler, montaje, operación, desmontaje)", "DP", "campaña", 15000, 60000, U, PUBS, "Ref. 2c (licitación Burela) + supuesto", 0, 1, 0),
    ("I01", "Iluminación LED arquitectónica permanente de fachada (suministro e instalación)", "DP", "proyecto", 60000, 150000, A, SUP, "Supuesto: proyectores RGBW fijos 100–200 m lineales + control", 0, 0, 1),
    ("I01", "Entrada de visitantes, señalética y zona foto 175", "DP", "proyecto", 15000, 40000, A, SUP, "Recepción, photocall permanente, señalética exterior", 1, 1, 1),
    ("I01", "Proyecto técnico y licencia municipal (Ayto. Utebo) para lona e iluminación", "LP", "trámite", 3000, 8000, U, SUP, "Ref. 2b (proyecto técnico/licencia)", 1, 1, 1),
    # I02 Flota
    ("I02", "Vinilado integral de semirremolque/tráiler", "DP", "ud", 4000, 9000, U, SUP, "Ref. 1a; flota real por confirmar", 0, 3, 6),
    ("I02", "Rotulación de camión rígido / furgoneta comercial", "DP", "ud", 2000, 4500, U, SUP, "Ref. 1b; flota real por confirmar (50 híbridos, PARCIAL)", 10, 15, 30),
    ("I02", "Desrotulado y reposición de imagen estándar (2028)", "MT", "ud", 300, 800, R, SUP, "Supuesto: retirada vinilo + limpieza por vehículo", 10, 18, 36),
    # I03 Museo / Espacio Lacasa
    ("I03", "Comisariado, investigación de archivo y préstamos de piezas", "DP", "proyecto", 20000, 50000, U, SUP, "Supuesto: comisario + documentalista 4–6 meses", 0, 1, 1),
    ("I03", "Exposición temporal 400 m² (diseño, producción, montaje, interactivos)", "DP", "m²", 600, 1500, U, PUBS, "Ref. 5a (Born CCM, Metro Madrid) + supuesto", 0, 400, 0),
    ("I03", "Sede expositiva temporal (cesión o alquiler, 4 meses)", "LP", "mes", 3000, 12000, U, SUP, "Supuesto; sede por negociar (IAACC, Etopia, CaixaForum, Pabellón Puente)", 0, 4, 0),
    ("I03", "Espacio Lacasa permanente 600 m² en Utebo (museografía llave en mano)", "DP", "m²", 1500, 3500, A, PUBS, "Ref. 5b (licitaciones museos) + supuesto", 0, 0, 600),
    ("I03", "Adecuación de nave: obra, accesos independientes, PCI, evacuación y segregación de zona productiva", "DP", "m²", 400, 1000, A, SUP, "Supuesto sin visita técnica; sujeto a seguridad industrial", 0, 0, 600),
    ("I03", "Proyecto técnico, licencia de actividad y plan de autoprotección del espacio permanente", "LP", "trámite", 10000, 30000, U, SUP, "Supuesto (Ayto. Utebo)", 0, 0, 1),
    ("I03", "Exposición itinerante compacta 150 m² (versión del permanente)", "DP", "m²", 600, 1500, A, PUBS, "Ref. 5a + supuesto", 0, 0, 150),
    ("I03", "Itinerancia 2028 (transporte, seguro, montaje y adaptación por sede)", "MT", "sede", 25000, 60000, R, SUP, "Supuesto por sede (Madrid, Lisboa, Asturias…)", 0, 2, 3),
    ("I03", "Operación del espacio permanente 2028 (guías, limpieza, seguridad, actualización)", "MT", "año", 80000, 180000, R, SUP, "Supuesto anual; recurrente cada año", 0, 0, 1),
    # I04 Libro
    ("I04", "Libro 175 edición esencial (digital + 1.000 ej. rústica)", "DP", "proyecto", 30000, 60000, U, SUP, "Ref. 6 escalada a tirada corta", 1, 0, 0),
    ("I04", "Libro 175 coffee-table (investigación, redacción, diseño, 3.000 ej. tapa dura)", "DP", "proyecto", 60000, 150000, U, SUP, "Ref. 6", 0, 1, 1),
    ("I04", "Edición bilingüe ES/EN + 1.000 ej. adicionales (mercados internacionales)", "DP", "proyecto", 15000, 35000, U, SUP, "Supuesto: traducción + reimpresión", 0, 0, 1),
    # I05 Uniformes
    ("I05", "Parche conmemorativo 175 (termoadhesivo/bordado, apto industria alimentaria)", "PK", "ud", 1.5, 4, U, SUP, "Supuesto; 800 personas × 1 (E) o × 3 mudas (M/L)", 800, 2400, 2400),
    ("I05", "Polo bordado 175 personal comercial (≈150 personas, supuesto)", "PK", "ud", 12, 35, U, PUB, "Ref. 7a (Portwest, Blaklader)", 150, 300, 300),
    ("I05", "Chaqueta softshell 175 personal comercial", "PK", "ud", 25, 70, U, SUP, "Ref. 7b", 0, 150, 150),
    # I06 Gala
    ("I06", "Acto 175 reducido en Utebo: carpa, mobiliario y equipamiento", "EV", "evento", 20000, 50000, U, SUP, "Supuesto (formato Esencial)", 1, 0, 0),
    ("I06", "Acto 175 reducido: producción técnica (escenario, sonido, pantalla)", "EV", "evento", 25000, 60000, U, SUP, "Ref. 4b escalada a 400 pax", 1, 0, 0),
    ("I06", "Catering (cóctel + cena o almuerzo, bebida, servicio)", "EV", "persona", 70, 150, U, PUBS, "Ref. 4a", 400, 900, 1200),
    ("I06", "Alquiler de recinto (Palacio de Congresos / Auditorio), montaje + evento", "LP", "jornada", 6000, 25000, U, SUP, "Ref. 4c (tarifa oficial por verificar)", 0, 2, 2),
    ("I06", "Producción técnica de gala (escenario, LED, PA, realización, regiduría)", "EV", "evento", 60000, 180000, U, SUP, "Ref. 4b", 0, 1, 1),
    ("I06", "Dirección artística y espectáculo (artistas, orquesta/coro, guion)", "EV", "evento", 40000, 120000, U, SUP, "Supuesto", 0, 1, 1),
    ("I06", "Seguridad, azafatas, transporte de invitados, seguros y acreditaciones", "LP", "persona", 15, 35, U, SUP, "Supuesto", 400, 900, 1200),
    # I07 Zaragoza Sabe a Lacasa
    ("I07", "Pabellón efímero 'Zaragoza Sabe a Lacasa' (diseño, fabricación, montaje, vigilancia)", "EV", "proyecto", 80000, 300000, U, SUP, "Ref. 15", 0, 1, 1),
    ("I07", "Ocupación vía pública, proyecto técnico, plan de autoprotección y RC", "LP", "trámite", 8000, 25000, U, SUP, "Ref. 15 (tasas municipales por verificar)", 0, 1, 1),
    ("I07", "Producto para degustación y reparto (a coste industrial)", "PK", "ud", 0.15, 0.35, U, SUP, "Supuesto: unidad monodosis a coste", 0, 30000, 60000),
    ("I07", "Video-mapping cultural coproducido (Palacio de Congresos o fachada propia; sin logo sobre BIC)", "AV", "espectáculo", 40000, 120000, U, PUB, "Ref. 3 (Zaragoza TUR 53-2021, CUL 01-2024)", 0, 0, 1),
    # I08 Edición limitada
    ("I08", "Packaging edición limitada 175 (diseño de serie + planchas/clichés)", "PK", "SKU", 3000, 12000, U, SUP, "Ref. 13", 3, 6, 10),
    ("I08", "Pruebas de línea, cambios de formato y mermas", "PK", "SKU", 1500, 5000, U, SUP, "Supuesto (Operaciones)", 3, 6, 10),
    ("I08", "PLV y material punto de venta edición 175", "PK", "expositor", 25, 60, U, SUP, "Supuesto", 300, 800, 1500),
    # I09 Personas
    ("I09", "Archivo oral / mini-documental de empleado", "AV", "pieza", 1500, 4000, A, SUP, "Ref. 11", 20, 60, 120),
    ("I09", "Retratos fotográficos de plantilla (jornada de estudio móvil)", "AV", "jornada", 2000, 4500, A, SUP, "Supuesto", 3, 6, 10),
    ("I09", "Cápsula del tiempo 2052 (objeto, contenido, instalación y acta)", "DP", "ud", 5000, 20000, A, SUP, "Supuesto", 1, 1, 1),
    # I10 Experiencia Familiar
    ("I10", "Experiencia Familiar 175 (recinto, comida, animación, seguridad, transporte)", "EV", "persona", 40, 90, U, SUP, "Ref. 10", 2000, 2500, 3000),
    # I11 Legado social
    ("I11", "Diseño del programa, convenio con Lacasa KKO Foundation/centros educativos y evaluación de impacto", "DP", "proyecto", 10000, 30000, U, SUP, "Supuesto", 1, 1, 1),
    ("I11", "Dotación del programa social y educativo (rango de decisión, no estimación)", "DS", "dotación", 50000, 100000, R, DEC, "Decisión del Comité; no lleva contingencia", 1, 0, 0),
    ("I11", "Dotación del programa social y educativo (rango de decisión, no estimación)", "DS", "dotación", 150000, 300000, R, DEC, "Decisión del Comité; no lleva contingencia", 0, 1, 0),
    ("I11", "Dotación del programa social y educativo (rango de decisión, no estimación)", "DS", "dotación", 400000, 750000, R, DEC, "Decisión del Comité; puede ser plurianual 2027–2029", 0, 0, 1),
    # I12 Campaña 360
    ("I12", "Pieza manifiesto (archivo + 1 día de rodaje)", "AV", "pieza", 20000, 40000, U, SUP, "Ref. 8a escalada", 1, 0, 0),
    ("I12", "Film de marca 60–90 s + cortes 30/15/6 s", "AV", "pieza", 40000, 150000, U, SUP, "Ref. 8a", 0, 1, 1),
    ("I12", "Documental corporativo 20–30 min", "AV", "pieza", 60000, 180000, A, SUP, "Ref. 8b", 0, 0, 1),
    ("I12", "OOH Zaragoza reducido (mupis, 100 caras × 2 semanas)", "CO", "cara/semana", 40, 120, U, SUP, "Ref. 9a", 200, 0, 0),
    ("I12", "Campaña OOH regional 4 semanas (Zaragoza y Aragón)", "CO", "oleada", 60000, 150000, U, SUP, "Ref. 9c; oleadas junio y octubre", 0, 2, 2),
    ("I12", "OOH nacional selectivo (Madrid, Barcelona, Valencia; 2 semanas)", "CO", "oleada", 200000, 500000, U, SUP, "Ref. 9c (×5–10 regional, media duración)", 0, 0, 1),
    ("I12", "Medios digitales (inversión neta + gestión)", "CO", "mes", 8000, 15000, R, SUP, "Supuesto (Esencial)", 6, 0, 0),
    ("I12", "Medios digitales (inversión neta + gestión)", "CO", "mes", 20000, 40000, R, SUP, "Supuesto (Emblemático)", 0, 10, 0),
    ("I12", "Medios digitales (inversión neta + gestión)", "CO", "mes", 35000, 60000, R, SUP, "Supuesto (Legado)", 0, 0, 12),
    ("I12", "Agencia de PR y gestión de medios (nacional + regional)", "CO", "mes", 4000, 12000, R, SUP, "Ref. 14", 8, 12, 14),
    ("I12", "Gestión de redes sociales y contenidos", "CO", "mes", 3000, 10000, R, SUP, "Supuesto", 12, 12, 12),
    ("I12", "Comunicación interna (kit, intranet, señalética interna, encuentros) por centro", "CO", "centro", 5000, 15000, U, SUP, "Supuesto; 4 centros productivos + sede (Utebo, Meres-Siero, Quintanar, Tánger)", 5, 5, 5),
    ("I12", "Kit internacional (adaptación PT/FR/EN/AR y activación filiales)", "CO", "oleada", 15000, 40000, U, SUP, "Supuesto (Lisboa, Dijon, Buenos Aires, Tánger)", 0, 1, 2),
    # I13 Ruta De Jaca a Utebo
    ("I13", "Placa/hito conmemorativo en Jaca (diseño, fabricación, instalación)", "DP", "ud", 8000, 25000, A, SUP, "Supuesto; sujeto a Ayto. de Jaca", 1, 1, 1),
    ("I13", "Acto de origen en Jaca (apertura del año)", "EV", "evento", 15000, 45000, U, SUP, "Supuesto", 1, 1, 1),
    ("I13", "Ruta 'De Jaca a Utebo': contenidos digitales y señalética", "DP", "proyecto", 20000, 60000, A, SUP, "Supuesto", 0, 1, 1),
    ("I13", "Hitos adicionales de la ruta (Zaragoza 1939, 1955, Utebo)", "DP", "ud", 6000, 15000, A, SUP, "Supuesto; sujeto a Ayto. de Zaragoza", 0, 0, 3),
    # I14 Lacasitos 45
    ("I14", "Lacasitos 45 × Lacasa 175: núcleo (contenidos, UGC, creadores, mecánica promocional)", "CO", "campaña", 40000, 100000, U, SUP, "Supuesto", 1, 1, 1),
    ("I14", "Lacasitos 45: amplificación retail/experiencia + medios", "CO", "oleada", 60000, 150000, U, SUP, "Supuesto", 0, 1, 2),
    ("I14", "Bases legales, depósito notarial y gestión de premios", "LP", "promoción", 1500, 4000, U, SUP, "Supuesto", 1, 1, 1),
    # I15 Archivo digital QR/AR
    ("I15", "Web/landing 175 + archivo digital con QR (CMS, catalogación 500–2.000 ítems)", "DP", "proyecto", 25000, 80000, A, SUP, "Ref. 12", 1, 1, 1),
    ("I15", "Ampliación de digitalización de archivo", "DP", "ítem", 3, 15, A, SUP, "Ref. 12 (3–15 €/ítem)", 0, 1000, 3000),
    ("I15", "Experiencias de realidad aumentada (packaging, exposición, ruta)", "AV", "experiencia", 8000, 25000, A, SUP, "Supuesto", 0, 2, 4),
    ("I15", "Hosting, mantenimiento, moderación del archivo y hitos 2028", "MT", "año", 6000, 18000, R, SUP, "Supuesto anual", 1, 1, 1),
]

SCEN = [("ESENCIAL", 9), ("EMBLEMÁTICO", 10), ("LEGADO 175", 11)]  # index in tuple of qty


def compute():
    """Totales en Python, independientes de Excel."""
    res = {}
    for sname, qi in SCEN:
        d = {"cats": {}, "tipo": {}, "cont_lo": 0.0, "cont_hi": 0.0, "dot_lo": 0.0, "dot_hi": 0.0, "acts": set()}
        for it in ITEMS:
            q = it[qi]
            if not q:
                continue
            lo, hi = it[4] * q, it[5] * q
            if it[2] == "DS":
                d["dot_lo"] += lo
                d["dot_hi"] += hi
            else:
                c = d["cats"].setdefault(it[2], [0.0, 0.0])
                c[0] += lo
                c[1] += hi
                t = d["tipo"].setdefault(it[6], [0.0, 0.0])
                t[0] += lo
                t[1] += hi
                d["cont_lo"] += lo * CONT[it[7]]
                d["cont_hi"] += hi * CONT[it[7]]
            if it[0].startswith("I"):
                d["acts"].add(it[0])
        d["base_lo"] = sum(v[0] for v in d["cats"].values())
        d["base_hi"] = sum(v[1] for v in d["cats"].values())
        d["tot_lo"] = d["base_lo"] + d["cont_lo"]
        d["tot_hi"] = d["base_hi"] + d["cont_hi"]
        d["all_lo"] = d["tot_lo"] + d["dot_lo"]
        d["all_hi"] = d["tot_hi"] + d["dot_hi"]
        # Coste por activación (base, sin contingencia)
        per = {}
        for it in ITEMS:
            q = it[qi]
            if q and it[2] != "DS":
                p = per.setdefault(it[0], [0.0, 0.0])
                p[0] += it[4] * q
                p[1] += it[5] * q
        d["per_act"] = per
        d["acts"] = sorted(d["acts"])
        res[sname] = d
    return res


HDR_FILL = PatternFill("solid", fgColor="2B1810")
HDR_FONT = Font(bold=True, color="F3E6D3", name="Calibri", size=11)
SUB_FILL = PatternFill("solid", fgColor="F3E6D3")
TOT_FILL = PatternFill("solid", fgColor="C98A4B")
EUR = '#,##0 €'
THIN = Side(style="thin", color="B8964B")
BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
NOTE = "Estimación orientativa (rango), sin cotizaciones. Euros sin IVA. Ninguna cifra es una oferta de proveedor."


def style_header(ws, row, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = HDR_FILL
        cell.font = HDR_FONT
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        cell.border = BOX


def build():
    wb = Workbook()
    # ---------------- Detalle ----------------
    wd = wb.active
    wd.title = "Detalle"
    heads = ["Código", "Partida", "Categoría", "Unidad", "Coste unit. bajo", "Coste unit. alto",
             "Tipo de coste", "Fuente / supuesto", "Referencia y razonamiento", "Contingencia %",
             "Cant. Esencial", "Cant. Emblemático", "Cant. Legado", "Escenarios donde aplica",
             "Esencial bajo", "Esencial alto", "Emblemático bajo", "Emblemático alto",
             "Legado bajo", "Legado alto"]
    wd.append(heads)
    style_header(wd, 1, len(heads))
    for i, it in enumerate(ITEMS, start=2):
        (cod, part, cat, uni, lo, hi, tipo, fuente, ref, qE, qM, qL) = it
        ap = ", ".join(n for n, q in (("Esencial", qE), ("Emblemático", qM), ("Legado", qL)) if q)
        row = [cod, part, CAT_NAME[cat], uni, lo, hi, tipo, fuente, ref, CONT[fuente], qE, qM, qL, ap,
               f"=E{i}*K{i}", f"=F{i}*K{i}", f"=E{i}*L{i}", f"=F{i}*L{i}", f"=E{i}*M{i}", f"=F{i}*M{i}"]
        wd.append(row)
        for c in range(1, len(heads) + 1):
            cell = wd.cell(row=i, column=c)
            cell.border = BOX
            cell.alignment = WRAP
        for c in (5, 6, 15, 16, 17, 18, 19, 20):
            wd.cell(row=i, column=c).number_format = EUR
        wd.cell(row=i, column=10).number_format = "0%"
        for c in (11, 12, 13):
            wd.cell(row=i, column=c).number_format = "#,##0"
    last = len(ITEMS) + 1
    tr = last + 1
    wd.cell(row=tr, column=2, value="TOTAL BASE (sin contingencia, incluye dotación social)")
    for c in range(15, 21):
        L = get_column_letter(c)
        wd.cell(row=tr, column=c, value=f"=SUM({L}2:{L}{last})").number_format = EUR
    for c in range(1, 21):
        wd.cell(row=tr, column=c).fill = TOT_FILL
        wd.cell(row=tr, column=c).font = Font(bold=True)
    wd.cell(row=tr + 2, column=2, value=NOTE).font = Font(italic=True)
    widths = [8, 58, 24, 12, 13, 13, 17, 22, 46, 12, 11, 12, 11, 30, 14, 14, 15, 15, 14, 14]
    for i, w in enumerate(widths, start=1):
        wd.column_dimensions[get_column_letter(i)].width = w
    wd.freeze_panes = "C2"
    wd.auto_filter.ref = f"A1:T{last}"

    # ---------------- Resumen ----------------
    wr = wb.create_sheet("Resumen", 0)
    wr["A1"] = "LACASA 175 — Presupuesto por escenarios (1852–2027)"
    wr["A1"].font = Font(bold=True, size=14, color="2B1810")
    wr["A2"] = NOTE
    wr["A2"].font = Font(italic=True, color="6B3A22")
    wr.append([])
    # Fila 4: cabecera escenarios, fila 5: bajo/medio/alto
    wr.cell(row=4, column=1, value="Concepto")
    cols = {}  # scen -> (lo_col, mid_col, hi_col) en Resumen ; detalle cols
    det_cols = {"ESENCIAL": ("O", "P"), "EMBLEMÁTICO": ("Q", "R"), "LEGADO 175": ("S", "T")}
    for k, (sname, _) in enumerate(SCEN):
        c0 = 2 + k * 3
        wr.cell(row=4, column=c0, value=sname)
        wr.merge_cells(start_row=4, start_column=c0, end_row=4, end_column=c0 + 2)
        for j, lab in enumerate(("Bajo", "Medio", "Alto")):
            wr.cell(row=5, column=c0 + j, value=lab)
        cols[sname] = (c0, c0 + 1, c0 + 2)
    wr.cell(row=5, column=1, value="Categoría")
    style_header(wr, 4, 10)
    style_header(wr, 5, 10)
    rng = f"Detalle!$C$2:$C${last}"
    r = 6
    first_cat = r
    for code, name in CATS:
        wr.cell(row=r, column=1, value=name)
        for sname, _ in SCEN:
            lo_c, mid_c, hi_c = cols[sname]
            dlo, dhi = det_cols[sname]
            wr.cell(row=r, column=lo_c, value=f"=SUMIFS(Detalle!${dlo}$2:${dlo}${last},{rng},$A{r})")
            wr.cell(row=r, column=hi_c, value=f"=SUMIFS(Detalle!${dhi}$2:${dhi}${last},{rng},$A{r})")
            wr.cell(row=r, column=mid_c, value=f"=AVERAGE({get_column_letter(lo_c)}{r},{get_column_letter(hi_c)}{r})")
        r += 1
    last_cat = r - 1
    rows = {}

    def line(label, fn, fill=None, bold=False):
        nonlocal r
        wr.cell(row=r, column=1, value=label)
        for sname, _ in SCEN:
            for idx, c in enumerate(cols[sname]):
                wr.cell(row=r, column=c, value=fn(sname, idx, c))
        if fill:
            for c in range(1, 11):
                wr.cell(row=r, column=c).fill = fill
        if bold:
            for c in range(1, 11):
                wr.cell(row=r, column=c).font = Font(bold=True)
        rows[label] = r
        r += 1

    def colL(c):
        return get_column_letter(c)

    line("Subtotal base (sin contingencia)", lambda s, i, c: f"=SUM({colL(c)}{first_cat}:{colL(c)}{last_cat})", SUB_FILL, True)
    jr = f"Detalle!$J$2:$J${last}"

    def cont_fn(s, i, c):
        dlo, dhi = det_cols[s]
        if i == 0:
            return f"=SUMPRODUCT({jr},Detalle!${dlo}$2:${dlo}${last})"
        if i == 2:
            return f"=SUMPRODUCT({jr},Detalle!${dhi}$2:${dhi}${last})"
        lo_c, _, hi_c = cols[s]
        return f"=AVERAGE({colL(lo_c)}{r},{colL(hi_c)}{r})"

    line("Contingencia (10 % fuente pública · 15 % supuestos)", cont_fn)
    sb, ct = rows["Subtotal base (sin contingencia)"], rows["Contingencia (10 % fuente pública · 15 % supuestos)"]
    line("TOTAL PROYECTO con contingencia", lambda s, i, c: f"={colL(c)}{sb}+{colL(c)}{ct}", TOT_FILL, True)
    tp = rows["TOTAL PROYECTO con contingencia"]
    line("% contingencia efectiva", lambda s, i, c: f"={colL(c)}{ct}/{colL(c)}{sb}")
    pc = rows["% contingencia efectiva"]

    def dot_fn(s, i, c):
        dlo, dhi = det_cols[s]
        if i == 0:
            return f'=SUMIFS(Detalle!${dlo}$2:${dlo}${last},{rng},"{DOT[1]}")'
        if i == 2:
            return f'=SUMIFS(Detalle!${dhi}$2:${dhi}${last},{rng},"{DOT[1]}")'
        lo_c, _, hi_c = cols[s]
        return f"=AVERAGE({colL(lo_c)}{r},{colL(hi_c)}{r})"

    line("Dotación social I11 (decisión del Comité, sin contingencia)", dot_fn)
    dr = rows["Dotación social I11 (decisión del Comité, sin contingencia)"]
    line("TOTAL con dotación social", lambda s, i, c: f"={colL(c)}{tp}+{colL(c)}{dr}", HDR_FILL, True)
    ta = rows["TOTAL con dotación social"]
    for c in range(1, 11):
        wr.cell(row=ta, column=c).font = HDR_FONT
    r += 1
    wr.cell(row=r, column=1, value="Por tipo de coste (base, sin contingencia)").font = Font(bold=True)
    r += 1
    gr = f"Detalle!$G$2:$G${last}"
    for tipo in (U, R, A):
        def tf(s, i, c, tipo=tipo):
            dlo, dhi = det_cols[s]
            if i == 1:
                lo_c, _, hi_c = cols[s]
                return f"=AVERAGE({colL(lo_c)}{r},{colL(hi_c)}{r})"
            dc = dlo if i == 0 else dhi
            return f'=SUMIFS(Detalle!${dc}$2:${dc}${last},{gr},"{tipo}",{rng},"<>{DOT[1]}")'
        line(tipo, tf)
    r += 1
    wr.cell(row=r, column=1, value="Activaciones incluidas")
    for k, (sname, qi) in enumerate(SCEN):
        acts = sorted({it[0] for it in ITEMS if it[0].startswith("I") and it[qi]})
        wr.cell(row=r, column=cols[sname][0], value=f"{len(acts)} de 15: " + ", ".join(acts))
        wr.merge_cells(start_row=r, start_column=cols[sname][0], end_row=r, end_column=cols[sname][2])
        wr.cell(row=r, column=cols[sname][0]).alignment = WRAP
    wr.row_dimensions[r].height = 48
    r += 2
    notes = [
        "Recomendación del Agente 08: EMBLEMÁTICO (ver finance/budget.md §5).",
        "Contingencia por partida en Detalle!J: 10 % si la referencia tiene fuente pública (sola o combinada con supuesto), 15 % si es supuesto razonado, 0 % en la dotación social.",
        "Medio = media aritmética de bajo y alto. Las cifras no indexan IPC 2027 (+3–4 % recomendado).",
        "Mantenimiento 2028+ recoge solo el primer año posterior; las partidas anuales se repiten cada año.",
    ]
    for n in notes:
        wr.cell(row=r, column=1, value=n).font = Font(italic=True, color="6B3A22")
        r += 1
    for rr in range(6, ta + 6):
        for c in range(2, 11):
            cell = wr.cell(row=rr, column=c)
            if rr == pc:
                cell.number_format = "0.0%"
            elif not isinstance(cell.value, str) or cell.value.startswith("="):
                cell.number_format = EUR
            cell.border = BOX
        wr.cell(row=rr, column=1).border = BOX
    wr.column_dimensions["A"].width = 58
    for c in range(2, 11):
        wr.column_dimensions[get_column_letter(c)].width = 15
    wr.freeze_panes = "B6"

    # ---------------- Supuestos ----------------
    ws = wb.create_sheet("Supuestos")
    ws.append(["#", "Supuesto", "Impacto en presupuesto", "Cómo validarlo", "Responsable"])
    style_header(ws, 1, 5)
    sup = [
        ("Plantilla ≈800 personas (PARCIAL; EINF 2020-21: 720).", "Uniformes I05, Experiencia Familiar I10, archivo oral I09.", "Dato oficial de RR.HH. a 31/12/2026.", "RR.HH."),
        ("Personal comercial ≈150 personas (sin dato público).", "Polos y chaquetas I05.", "Plantilla comercial por país (España, Portugal, filiales).", "Dirección Comercial / RR.HH."),
        ("Flota: 3 tráileres + 15 rígidos/furgonetas (Emblemático); 50 híbridos comerciales (PARCIAL, 2018).", "Flota I02 (±40 %).", "Inventario real de flota propia y de operadores logísticos; acuerdo con transportistas subcontratados.", "Operaciones / Logística"),
        ("Fachada rotulable de Utebo: 300/600/900 m² según escenario, panel sándwich.", "I01.", "Visita técnica y levantamiento de fachada; proyecto técnico.", "Operaciones/Industrial + agencia"),
        ("Gala: 900 (Emblemático) / 1.200 (Legado) invitados; formato cóctel + cena.", "I06 (catering ≈ 40 % del coste de gala).", "Lista de invitados por colectivo (plantilla, clientes, instituciones, proveedores).", "Comité de Dirección"),
        ("Tarifas del Auditorio y del Palacio de Congresos no verificadas (Texto regulador 2026 / Ordenanza fiscal 27/2025).", "I06 recinto (6–25 k€/jornada).", "Descargar PDF oficial y pedir reserva provisional.", "Agencia"),
        ("Fiestas del Pilar 2027 previstas 9–17 oct (no oficial). Ambar es patrocinador histórico: semana Celebrar fijada fuera de esas fechas (propuesta: 17–26 sept 2027; alternativa 24 sept–3 oct).", "Sin impacto directo; evita sobrecostes de recinto y hoteles.", "Calendario oficial del Ayuntamiento de Zaragoza.", "Comunicación/RR.II."),
        ("Exposición temporal 400 m² con 600–1.500 €/m² (licitaciones públicas como referencia).", "I03 Emblemático (240–600 k€).", "3 presupuestos de estudios de museografía; sede confirmada.", "Dirección de Marketing"),
        ("Espacio permanente 600 m² en Utebo sin visita técnica; obra estimada 400–1.000 €/m².", "I03 Legado (≥1,1 M€).", "Estudio de viabilidad (seguridad industrial, APPCC, accesos, PCI).", "Operaciones/Industrial + Seguridad y Calidad Alimentaria"),
        ("Medios digitales: 6/10/12 meses a 8–15 / 20–40 / 35–60 k€/mes.", "I12 (palanca principal de alcance nacional).", "Plan de medios con agencia de medios; benchmark de inversión 2025–26 de Lacasa.", "Dirección de Marketing"),
        ("OOH nacional solo en Legado; regional 2 oleadas en Emblemático y Legado.", "I12.", "Tarifas netas de exclusivistas (mupis Zaragoza, Global/tranvía).", "Agencia de medios"),
        ("Dotación social I11 = decisión: 50–100 k€ / 150–300 k€ / 400–750 k€.", "Fuera de contingencia; se presenta aparte.", "Acuerdo del Comité y patronato de Lacasa KKO Foundation; encaje fiscal (Ley 49/2002).", "Comité de Dirección + Legal"),
        ("Producto para degustación valorado a coste industrial (0,15–0,35 €/ud).", "I07.", "Escandallo de Operaciones.", "Operaciones / Control de gestión"),
        ("Sin IVA; sin indexación IPC 2027 (+3–4 % recomendado).", "Todas las partidas.", "Revisión en el cierre de presupuesto (enero 2027).", "Finanzas"),
        ("Contingencia: 10 % en partidas con fuente pública; 15 % en supuestos; 0 % en dotación.", "Resumen fila Contingencia.", "Reducir a 5–10 % tras recibir 3 presupuestos por partida.", "Finanzas"),
        ("Mantenimiento 2028+ = solo primer año (desrotulado, itinerancia, hosting, operación del espacio permanente).", "Categoría Mantenimiento 2028+.", "Plan de explotación 2028–2030.", "Finanzas + Marketing"),
    ]
    for i, s in enumerate(sup, start=1):
        ws.append([i, *s])
        for c in range(1, 6):
            ws.cell(row=i + 1, column=c).alignment = WRAP
            ws.cell(row=i + 1, column=c).border = BOX
    ws.cell(row=len(sup) + 3, column=2, value=NOTE).font = Font(italic=True)
    for i, w in enumerate([5, 60, 40, 50, 30], start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"

    # ---------------- KPIs ----------------
    wk = wb.create_sheet("KPIs")
    wk.append(["Nivel", "KPI", "Activación", "Método de medición", "Línea base", "Objetivo", "Frecuencia", "Responsable"])
    style_header(wk, 1, 8)
    BL = "Pendiente: medir antes de enero 2027 (no se inventa)"
    OBJ = "A fijar por el Comité tras medir la línea base"
    kpis = [
        ("Actividad", "Activaciones ejecutadas en plazo y presupuesto", "Todas", "Cuadro de mando PMO (hitos vs. roadmap)", "No aplica (nuevo)", "100 % de hitos críticos en fecha", "Mensual", "Agencia / PMO"),
        ("Actividad", "Historias de empleados grabadas (archivo oral)", "I09", "Recuento de piezas entregadas y catalogadas", "0 (nuevo)", "20 / 60 / 120 según escenario", "Mensual", "RR.HH. + agencia"),
        ("Actividad", "Ítems digitalizados y publicados en el archivo", "I15", "Registros en el CMS", BL, OBJ, "Trimestral", "Marketing"),
        ("Alcance", "Impresiones/alcance de la campaña 360 (paid + OOH)", "I12, I14", "Informes de la agencia de medios; audiencias de exclusivistas OOH", BL, OBJ, "Por oleada", "Agencia de medios"),
        ("Alcance", "Cobertura en medios (n.º de piezas, tono, share of voice)", "I12", "Clipping y análisis de agencia de PR", BL + " (clipping 2026)", OBJ, "Mensual", "Comunicación/RR.II."),
        ("Alcance", "Asistentes a gala, Experiencia Familiar, pabellón y exposición", "I03, I06, I07, I10", "Acreditación, control de acceso y contador de aforo", "No aplica (nuevo)", "Aforos planificados (900–1.200 / 2.500 / según permiso)", "Por evento", "Agencia"),
        ("Alcance", "Visitas únicas a web/archivo y escaneos QR", "I15", "Analítica web y de QR dinámicos", BL, OBJ, "Mensual", "Marketing digital"),
        ("Respuesta", "Historias aportadas por el público ('Comparte tu historia')", "I09, I12, I14", "Envíos válidos en plataforma UGC", "0 (nuevo)", OBJ, "Mensual", "Marketing"),
        ("Respuesta", "Engagement y sentimiento en redes", "I12, I14", "Herramienta de social listening", BL, OBJ, "Mensual", "Marketing digital"),
        ("Respuesta", "Orgullo de pertenencia de la plantilla", "I05, I09, I10, I12", "Encuesta interna pre (ene 2027) y post (dic 2027), misma escala", BL, "Mejora estadísticamente significativa vs. pre", "Pre/post", "RR.HH."),
        ("Respuesta", "Recuerdo y asociación del mensaje '175 años' en consumidores", "I12", "Tracking de marca pre/post (panel)", BL, OBJ, "Pre/post", "Dirección de Marketing"),
        ("Comercial", "Sell-out de la edición limitada 175 (unidades y €)", "I08, I14", "Datos de retail/panel (sell-out) y sell-in propio", "No aplica (SKU nuevos)", OBJ, "Mensual", "Dirección Comercial"),
        ("Comercial", "Distribución ponderada y presencia de PLV 175", "I08", "Auditoría de punto de venta / panel", BL, OBJ, "Trimestral", "Trade marketing"),
        ("Comercial", "Ventas Lacasitos durante la ventana Lacasitos 45 vs. periodo comparable", "I14", "Sell-out vs. mismo periodo 2026 (ajustado por promoción)", BL + " (ventas jun 2026)", OBJ, "Mensual", "Dirección Comercial"),
        ("Comercial", "Acuerdos con clientes clave activados (gala, packs, exhibiciones)", "I06, I08", "Registro comercial", "No aplica (nuevo)", OBJ, "Trimestral", "Dirección Comercial"),
        ("Largo plazo", "Activos de marca permanentes entregados (archivo, libro, hitos, espacio)", "I03, I04, I13, I15", "Inventario de activos y uso 2028", "No aplica", "100 % de activos del escenario", "Anual", "Marketing"),
        ("Largo plazo", "Uso del archivo y de la exposición en 2028+ (visitas, itinerancias)", "I03, I15", "Analítica y registro de visitantes", "No aplica (nuevo)", OBJ, "Anual", "Marketing"),
        ("Largo plazo", "Beneficiarios del programa social/educativo", "I11", "Informe de impacto de la fundación (indicadores del convenio)", "No aplica (nuevo)", OBJ, "Anual", "Lacasa KKO Foundation"),
        ("Largo plazo", "Atracción de talento (candidaturas, valoración como empleador)", "I09, I12", "ATS / encuesta de candidatos", BL, OBJ, "Anual", "RR.HH."),
    ]
    for i, k in enumerate(kpis, start=2):
        wk.append(list(k))
        for c in range(1, 9):
            wk.cell(row=i, column=c).alignment = WRAP
            wk.cell(row=i, column=c).border = BOX
    wk.cell(row=len(kpis) + 3, column=2, value="No se inventan líneas base: todas deben medirse antes del arranque (enero 2027) o declararse 'nuevo'.").font = Font(italic=True)
    for i, w in enumerate([12, 46, 18, 46, 34, 34, 12, 24], start=1):
        wk.column_dimensions[get_column_letter(i)].width = w
    wk.freeze_panes = "A2"

    wb.save(OUT)
    return rows, cols, last


def verify(rows, cols, res):
    import subprocess, tempfile, os, shutil
    wb = load_workbook(OUT)
    assert wb.sheetnames == ["Resumen", "Detalle", "Supuestos", "KPIs"], wb.sheetnames
    assert wb["Detalle"].freeze_panes == "C2"
    assert wb["Resumen"]["A6"].value == CATS[0][1]
    tmp = tempfile.mkdtemp(dir="/tmp/claude-0/s/998741169377/scratchpad")
    subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir", tmp, OUT],
                   check=True, capture_output=True, timeout=180)
    rc = load_workbook(os.path.join(tmp, os.path.basename(OUT)), data_only=True)["Resumen"]
    errs = 0
    for s, _ in SCEN:
        lo_c, _, hi_c = cols[s]
        d = res[s]
        checks = [
            ("Subtotal base (sin contingencia)", d["base_lo"], d["base_hi"]),
            ("Contingencia (10 % fuente pública · 15 % supuestos)", d["cont_lo"], d["cont_hi"]),
            ("TOTAL PROYECTO con contingencia", d["tot_lo"], d["tot_hi"]),
            ("Dotación social I11 (decisión del Comité, sin contingencia)", d["dot_lo"], d["dot_hi"]),
            ("TOTAL con dotación social", d["all_lo"], d["all_hi"]),
        ]
        for lab, plo, phi in checks:
            xlo = rc.cell(row=rows[lab], column=lo_c).value
            xhi = rc.cell(row=rows[lab], column=hi_c).value
            ok = abs(xlo - plo) < 0.01 and abs(xhi - phi) < 0.01
            errs += not ok
            print(f"{'OK ' if ok else 'ERR'} {s:12s} {lab[:30]:30s} py={plo:>12,.0f}/{phi:>12,.0f} xl={xlo:>12,.0f}/{xhi:>12,.0f}")
    shutil.rmtree(tmp)
    return errs


if __name__ == "__main__":
    res = compute()
    rows, cols, last = build()
    errs = verify(rows, cols, res)
    out = {s: {k: (v if not isinstance(v, set) else sorted(v)) for k, v in d.items()} for s, d in res.items()}
    with open("/tmp/claude-0/s/998741169377/scratchpad/totals.json", "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("errores:", errs)
    sys.exit(1 if errs else 0)
