# LACASA 175 — Presupuesto por escenarios y análisis de impacto frente a inversión

**Agente 08 — Finanzas y Operaciones** · v1 · 14/12/2026
**Plataforma:** Ruta A, «175 años. Una historia que se comparte». Año en 4 capítulos: Abrir, Compartir, Celebrar y Legar (ver `strategy/creative-platform.md`).
**Modelo de cálculo:** `deliverables/07_LACASA_175_Presupuesto.xlsx` (hojas Resumen, Detalle, Supuestos y KPIs). Los totales usan fórmulas de Excel y se han comprobado recalculando con LibreOffice y comparando con un cálculo independiente en Python: 0 diferencias.

> **Estimación orientativa (rango), sin cotizaciones.** Todas las cifras son en euros **sin IVA** y **sin indexar a 2027** (se recomienda sumar un 3–4 %). Ninguna cifra es una oferta de proveedor. Los precios unitarios salen de `finance/cost-references.md`: solo unas pocas partidas tienen fuente pública (licitaciones o tarifas) y el resto son **supuestos razonados**. Antes de comprometer gasto hay que pedir **3 presupuestos por partida**.

---

## 0. Resumen ejecutivo

| | **ESENCIAL** | **EMBLEMÁTICO** ✅ recomendado | **LEGADO 175** |
|---|---|---|---|
| Activaciones | 13 de 15 (sin I03 ni I07) | 15 de 15 | 15 de 15, ampliadas |
| Subtotal base | 705.100 – 1.741.950 € | 1.863.050 – 4.883.500 € | 3.920.550 – 9.671.400 € |
| Contingencia (10 % / 15 %) | 104.275 – 258.030 € | 263.378 – 692.250 € | 532.202 – 1.318.935 € |
| **Total proyecto con contingencia** | **0,81 – 2,00 M€** | **2,13 – 5,58 M€** | **4,45 – 10,99 M€** |
| Punto medio | 1,40 M€ | **3,85 M€** | 7,72 M€ |
| Dotación social I11 (decisión) | 50 – 100 k€ | 150 – 300 k€ | 400 – 750 k€ |
| **Total con dotación social** | **0,86 – 2,10 M€** | **2,28 – 5,88 M€** | **4,85 – 11,74 M€** |
| Orden de magnitud sobre ~300 M€ de facturación¹ | ≈ 0,5 % | ≈ 1,3 % | ≈ 2,6 % |

¹ Calculado sobre el punto medio con contingencia. La facturación de ~300 M€ es de un ejercicio cerrado en marzo y de perímetro grupo, con discrepancias entre fuentes (ver `research/historia-lacasa.md`, §G). Es solo una referencia de proporción, no un benchmark.

**Recomendación: EMBLEMÁTICO**, con una **envolvente aprobada de 4,0 M€ de proyecto (contingencia incluida) más 0,2 M€ de dotación social**, y una lista de palancas de recorte de unos 0,6 M€ (con contingencia) por si los presupuestos reales llegan por encima del punto medio (ver §5).

---

## 1. Metodología

1. **Partidas = cantidad × coste unitario bajo/alto.** Cada línea del Excel (hoja Detalle) indica código de activación, unidad, cantidad por escenario, tipo de coste, fuente y referencia a `cost-references.md`.
2. **Contingencia explícita por partida:**
   - **10 %** en partidas con fuente pública, sola o combinada con supuesto: video-mapping (ref. 3), catering (4a), iluminación LED temporal (2c), exposición temporal y permanente (5a, 5b) y polos (7a).
   - **15 %** en supuestos razonados, que son la mayoría.
   - **0 %** en la dotación social I11, porque es una cifra que decide la empresa, no un coste que haya que estimar.
   - La contingencia efectiva resulta del 14,8 % en Esencial, 14,1 % en Emblemático y 13,6 % en Legado.
3. **Siete categorías de coste:** diseño y producción, eventos, logística y permisos, audiovisual, packaging y fabricación, comunicación y mantenimiento 2028+. La dotación social se presenta aparte.
4. **Tipo de coste:**
   - **Coste único:** se consume en 2027.
   - **Recurrente:** fees mensuales y partidas anuales. En mantenimiento 2028+ solo se incluye el **primer año**.
   - **Activo permanente:** sigue rindiendo después de 2027 (identidad, archivo, libro…). Nota: en el Excel el libro I04 está clasificado como coste único (tirada de 2027), aunque funciona como activo editorial.
5. **Medio = (bajo + alto) / 2.** La amplitud de los rangos (alto ≈ 2,5 × bajo) refleja que la mayoría de partidas no tiene todavía referencia contrastada. Se estrechará cuando lleguen los presupuestos.
6. **Partidas transversales** (en todos los escenarios):
   - **T01** Identidad visual 175.
   - **T02** Dirección de proyecto / agencia líder (PMO).
   - **T03** Derechos de imagen, música y asesoría legal.

---

## 2. Los tres escenarios

### 2.1 Coste base por activación (k€, sin contingencia; incluye su mantenimiento 2028)

| Código | Activación | ESENCIAL | EMBLEMÁTICO | LEGADO 175 |
|---|---|---|---|---|
| T01–T03 | Identidad 175, PMO/agencia, derechos | 126 – 252 | 147 – 294 | 168 – 336 |
| I01 | Fábrica 175 (Utebo) | 28 – 75 | 52 – 162 | 107 – 279 |
| I02 | Flota conmemorativa | 23 – 53 | 47 – 109 | 95 – 218 |
| I03 | Museo / Espacio Lacasa | — (solo archivo digital, ver I15) | 322 – 818 | 1.415 – 3.365 |
| I04 | Libro 175 | 30 – 60 | 60 – 150 | 75 – 185 |
| I05 | Uniformes 175 | 3 – 8 | 11 – 31 | 11 – 31 |
| I06 | Gran Gala 175 | 79 – 184 (acto reducido, 400 pax) | 188 – 516 (900 pax) | 214 – 572 (1.200 pax) |
| I07 | Zaragoza Sabe a Lacasa | — | 92 – 336 | 137 – 466 (+ mapping) |
| I08 | Edición limitada 175 | 21 – 69 (3 SKU) | 47 – 150 (6 SKU) | 82 – 260 (10 SKU) |
| I09 | Las Personas que hacen Lacasa | 41 – 114 (20 historias) | 107 – 287 (60) | 205 – 545 (120) |
| I10 | Experiencia Familiar 175 | 80 – 180 (2.000 pax) | 100 – 225 (2.500) | 120 – 270 (3.000) |
| I11 | Legado social (operativa) | 10 – 30 | 10 – 30 | 10 – 30 |
| I12 | Campaña 360 | 169 – 445 | 484 – 1.229 | 987 – 2.293 |
| I13 | Ruta «De Jaca a Utebo» | 23 – 70 | 43 – 130 | 61 – 175 |
| I14 | Lacasitos 45 × Lacasa 175 | 42 – 104 | 102 – 254 | 162 – 404 |
| I15 | Archivo digital QR/AR | 31 – 98 | 50 – 163 | 72 – 243 |
| | **Subtotal base** | **705 – 1.742** | **1.863 – 4.884** | **3.921 – 9.671** |
| | Contingencia | 104 – 258 | 263 – 692 | 532 – 1.319 |
| | **Total con contingencia** | **809 – 2.000** | **2.126 – 5.576** | **4.453 – 10.990** |
| I11 | Dotación social (decisión) | 50 – 100 | 150 – 300 | 400 – 750 |

### 2.2 Coste por categoría (base, sin contingencia; €)

| Categoría | ESENCIAL bajo – alto | EMBLEMÁTICO bajo – alto | LEGADO 175 bajo – alto |
|---|---|---|---|
| Diseño y producción | 243.600 – 567.000 | 619.200 – 1.548.500 | 1.760.800 – 4.225.000 |
| Eventos | 168.000 – 395.000 | 358.000 – 1.005.000 | 399.000 – 1.095.000 |
| Logística y permisos | 15.500 – 38.000 | 60.000 – 190.500 | 67.500 – 195.000 |
| Audiovisual | 56.000 – 133.500 | 158.000 – 467.000 | 372.000 – 1.075.000 |
| Packaging y fabricación | 24.000 – 77.450 | 62.450 – 191.100 | 102.450 – 311.600 |
| Comunicación | 189.000 – 505.000 | 544.000 – 1.329.000 | 1.047.000 – 2.363.000 |
| Mantenimiento 2028+ (1.er año) | 9.000 – 26.000 | 61.400 – 152.400 | 171.800 – 406.800 |
| **Subtotal base** | **705.100 – 1.741.950** | **1.863.050 – 4.883.500** | **3.920.550 – 9.671.400** |

### 2.3 Coste único, recurrente y activo permanente (base, €)

| Tipo | ESENCIAL | EMBLEMÁTICO | LEGADO 175 |
|---|---|---|---|
| Coste único (2027) | 370.100 – 911.450 (52 %) | 1.186.650 – 3.240.100 (66 %) | 1.401.750 – 3.761.600 (38 %) |
| Recurrente (fees, medios, 2028) | 221.000 – 512.000 (30 %) | 457.400 – 1.026.400 (22 %) | 811.800 – 1.654.800 (18 %) |
| Activo permanente | 114.000 – 318.500 (18 %) | 219.000 – 617.000 (12 %) | 1.707.000 – 4.255.000 (44 %) |

Los porcentajes están calculados sobre el punto medio.

**Lectura.** En Legado, el 44 % del dinero se convierte en activo permanente, sobre todo el espacio de 600 m² en Utebo. Es el escenario con más legado físico, pero también el que concentra más riesgo de plazo y de seguridad industrial (ver §5.3). En Emblemático pesan más los costes únicos: es un año de celebración con alcance alto, y su legado son activos ligeros y reutilizables (archivo, libro, exposición itinerante, identidad, hitos).

### 2.4 Qué incluye cada escenario

**ESENCIAL: «celebrar en casa y dejar memoria»** (0,81–2,00 M€)
- **I01:** fachada de Utebo vestida (300 m²), sin iluminación, más zona foto.
- **I02:** 10 furgonetas o rígidos rotulados.
- **I03:** no hay exposición; la memoria se queda en el archivo digital (I15).
- **I04:** libro en edición esencial (digital + 1.000 ejemplares).
- **I05:** parche conmemorativo para toda la plantilla y polo para el personal comercial.
- **I06:** acto 175 reducido en Utebo para 400 invitados (carpa).
- **I07:** sin activación urbana.
- **I08:** 3 SKU de edición limitada.
- **I09:** 20 historias del archivo oral, retratos y cápsula 2052.
- **I10:** Experiencia Familiar para 2.000 personas.
- **I12:** pieza manifiesto con archivo, mupis en Zaragoza 2 semanas, 6 meses de medios digitales y PR 8 meses.
- **I13:** placa y acto de origen en Jaca.
- **I14:** núcleo de Lacasitos 45 (sin amplificación).
- **I15:** web y archivo QR.

**EMBLEMÁTICO: «la plataforma completa, Zaragoza como escenario»** (2,13–5,58 M€)
- **I01:** fachada de 600 m² con iluminación LED temporal en el capítulo Celebrar.
- **I02:** 3 tráileres y 15 rígidos o furgonetas.
- **I03:** exposición temporal de 400 m² con comisariado; itinerante en 2028 (2 sedes).
- **I04:** libro coffee-table, 3.000 ejemplares.
- **I05:** parche × 3 mudas, y polo y chaqueta para el personal comercial.
- **I06:** gala para 900 invitados en el Palacio de Congresos o el Auditorio, con espectáculo.
- **I07:** pabellón «Zaragoza Sabe a Lacasa», sujeto a permisos, con degustación.
- **I08:** 6 SKU con PLV en 800 puntos de venta.
- **I09:** 60 historias.
- **I10:** Experiencia Familiar para 2.500 personas.
- **I12:** film de 60–90 s, 2 oleadas de OOH regional, 10 meses de medios digitales, PR 12 meses y kit internacional.
- **I13:** ruta «De Jaca a Utebo».
- **I14:** Lacasitos 45 con amplificación en retail.
- **I15:** archivo digital ampliado (+1.000 ítems) y 2 experiencias de realidad aumentada (AR).

**LEGADO 175: «un espacio Lacasa para siempre»** (4,45–10,99 M€). Todo lo de Emblemático, más:
- **I03:** espacio permanente de 600 m² en Utebo (museografía, obra y licencias) y una versión itinerante de 150 m².
- **I01:** iluminación permanente de fachada.
- **I02:** flota doble.
- **I06:** gala para 1.200 invitados.
- **I07:** video-mapping cultural coproducido.
- **I08:** 10 SKU.
- **I09:** 120 historias.
- **I12:** documental de 20–30 min, OOH nacional selectivo y 12 meses de medios digitales de mayor intensidad.
- **I04:** edición bilingüe del libro.
- **I13:** 3 hitos más en la ruta.
- **I15:** 4 experiencias AR.
- **I11:** dotación social plurianual.

---

## 3. Dependencias por activación

| Código | Depende de | Bloquea |
|---|---|---|
| T01 Identidad 175 | Validación de la plataforma A con la Dirección de Marca; *clearance* legal del sello y del claim | I01, I02, I05, I08, I12, I14, I15 (todo lo visible) |
| I01 Fábrica 175 | T01; levantamiento técnico de la fachada; licencia del Ayto. de Utebo; Seguridad y Calidad Alimentaria (flujos de visitantes fuera de las zonas de producción) | Capítulo Abrir (mar 2027) |
| I02 Flota | T01; inventario real de la flota y consentimiento de renting y operadores logísticos | Visibilidad nacional desde marzo |
| I03 Exposición / Espacio | Acceso al archivo histórico (¿existe? Ver laguna 9 en `research/historia-lacasa.md`); sede; comisariado. En Legado, además, estudio de seguridad industrial y APPCC | Apertura en Compartir (jun) o Celebrar (sept); itinerancia 2028 |
| I04 Libro | Investigación histórica que resuelva las discrepancias (fundador, año de Utebo, constitución de la S.A.); I09 (testimonios) | Capítulo Legar (nov) |
| I05 Uniformes | T01; aprobación de Seguridad y Calidad Alimentaria del tipo de parche (sin elementos que se desprendan) | Capítulo Abrir |
| I06 Gala | Reserva del recinto (mín. 3 meses en el Auditorio); lista de invitados; producción audiovisual de I09 e I12 | Capítulo Celebrar |
| I07 Pabellón urbano | Ayuntamiento de Zaragoza (vía pública, Junta Municipal, ordenanza de incendios); fechas fuera de las Fiestas del Pilar; posible Patrimonio si está en el entorno de un BIC | Capítulo Celebrar; plan B en recinto privado |
| I08 Edición limitada | T01; huecos en las líneas de Operaciones; planchas y clichés; acuerdos con la distribución (*sell-in*) | I14 (junio), Celebrar, Navidad 2027 |
| I09 Personas | Consentimientos de imagen y datos (RGPD) de la plantilla; RR.HH. | I04, I06, I12, I15 |
| I10 Experiencia Familiar | Recinto (Feria de Zaragoza o Utebo); plan de autoprotección; calendario laboral | Capítulo Celebrar |
| I11 Legado social | Decisión de la dotación; patronato de Lacasa KKO Foundation; convenio con el Dpto. de Educación del Gobierno de Aragón o con los centros | Anuncio en la gala; informe de impacto |
| I12 Campaña 360 | T01; I09 (historias reales); plan de medios | Alcance de todos los capítulos |
| I13 Ruta Jaca | Ayto. de Jaca (placa en vía pública); Consorcio de la Ciudadela si el acto se celebra allí | Apertura del año |
| I14 Lacasitos 45 | I08 (packaging Lacasitos); bases legales; fecha ancla del 13/06/2027 | Pico comercial de junio |
| I15 Archivo digital | Digitalización del archivo; T01; hosting 2028+ | QR del packaging (I08), exposición (I03), ruta (I13) |

---

## 4. Impactos esperados y KPIs

### 4.1 Impactos esperados (cualitativos; los valores objetivo se fijan cuando se mida la línea base)

| Público | ESENCIAL | EMBLEMÁTICO | LEGADO 175 |
|---|---|---|---|
| Plantilla (orgullo y pertenencia) | Alto: parche, fiesta, historias y acto en casa | Muy alto: todo lo anterior más la gala y la exposición | Muy alto, y además un espacio propio permanente |
| Consumidor España | Bajo-medio (digital, 6 meses) | Medio-alto: film, 2 oleadas de OOH regional, 10 meses de medios digitales, Lacasitos 45 amplificado | Alto: también OOH nacional y documental |
| Cliente y distribución | Medio (3 SKU) | Alto: 6 SKU, PLV, gala con clientes clave | Alto (10 SKU) |
| Aragón e instituciones | Medio: Jaca y Utebo | Alto: semana «Zaragoza Celebra Lacasa», pabellón y exposición | Muy alto, con espacio permanente y mapping |
| Mercados internacionales (≈25 % de las ventas) | Bajo | Medio (kit internacional, exposición itinerante) | Medio-alto (edición bilingüe, 2 oleadas) |
| Legado 2028+ | Archivo digital, libro, placa, cápsula | El anterior más la exposición itinerante, la ruta, la identidad reutilizable y el programa social | Lo anterior más el espacio de 600 m² y su coste de operación (80–180 k€/año) |

### 4.2 KPIs (detalle en la hoja KPIs del Excel)

No se inventan líneas base: todas se miden antes del arranque (enero 2027) o se declaran «nuevo».

| Nivel | KPI principal | Método |
|---|---|---|
| Actividad | % de hitos críticos cumplidos en fecha y presupuesto; historias grabadas; ítems digitalizados | Cuadro de mando de la PMO; CMS |
| Alcance | Impresiones de la campaña; cobertura en medios y *share of voice*; asistentes a los eventos; visitas web y escaneos QR | Agencia de medios; clipping; control de accesos; analítica |
| Respuesta | Historias enviadas por el público; engagement y sentimiento; orgullo de la plantilla (pre/post); recuerdo del mensaje «175» (tracking pre/post) | Plataforma UGC; *social listening*; encuesta interna con la misma escala; panel |
| Comercial | *Sell-out* de la edición limitada; distribución y PLV; ventas de Lacasitos en la ventana del 45 aniversario frente al mismo periodo de 2026; acuerdos con clientes clave | Datos de retail y panel; auditoría del punto de venta; registro comercial |
| Largo plazo | Activos entregados; uso del archivo y la exposición en 2028+; beneficiarios del programa social; atracción de talento | Inventario de activos; analítica; informe de la fundación; ATS |

---

## 5. Análisis de impacto frente a inversión y recomendación

### 5.1 Eficiencia por activación (coste medio en Emblemático)

Valoración cualitativa del Agente 08: de 0 a 3 puntos por público (plantilla, consumidor, cliente/retail, legado institucional), con un máximo de 12. **Es un criterio de priorización, no una medición.**

| Código | Activación | Coste medio (k€) | Impacto (/12) | k€ por punto | Cuadrante |
|---|---|---|---|---|---|
| I05 | Uniformes | 21 | 4 | 5 | Imprescindible (barato y visible a diario) |
| I08 | Edición limitada | 99 | 8 | 12 | Imprescindible (además genera ingresos) |
| I02 | Flota | 78 | 6 | 13 | Imprescindible |
| I01 | Fábrica 175 | 107 | 7 | 15 | Imprescindible |
| I04 | Libro | 105 | 7 | 15 | Imprescindible |
| I13 | Ruta Jaca | 87 | 5 | 17 | Imprescindible (relato de origen) |
| I15 | Archivo digital | 107 | 6 | 18 | Imprescindible (columna vertebral del legado) |
| I09 | Personas | 197 | 8 | 25 | Imprescindible (fuente de contenido para todo) |
| I14 | Lacasitos 45 | 178 | 7 | 25 | Imprescindible (pico comercial) |
| I11 | Legado social (operativa + dotación media) | 245 | 7 | 35 | Decisión estratégica |
| I07 | Pabellón urbano | 214 | 6 | 36 | **Condicional**: go/no-go en abril según permisos |
| I10 | Experiencia Familiar | 163 | 4 | 41 | Necesaria para la plantilla; dimensionar con cuidado |
| I06 | Gala | 352 | 7 | 50 | Apuesta: dimensionar el espectáculo |
| I03 | Exposición 400 m² | 570 | 8 | 71 | Apuesta: diseñarla modular e itinerante |
| I12 | Campaña 360 | 857 | 8 | 107 | Amplificador: su eficiencia depende del contenido de I09 e I14 |

**Conclusión del análisis.** Nueve activaciones, que suman unos 1,0 M€ medios (≈ 29 % del coste base de Emblemático), concentran la mayor parte del impacto valorado y están en los tres escenarios. Lo que distingue a los escenarios es el tamaño de cuatro apuestas: **campaña (I12), exposición (I03), gala (I06) y pabellón (I07)**.

### 5.2 Análisis incremental

| Salto | Inversión adicional (medio con contingencia) | Qué se compra | Valoración |
|---|---|---|---|
| Esencial → Emblemático | +2,45 M€ | Exposición e itinerancia, pabellón urbano, gala completa con clientes e instituciones, 2 oleadas de OOH regional y film, 10 meses de medios digitales, 6 SKU, 60 historias, Lacasitos 45 amplificado, kit internacional | **Alto retorno.** Hace posible el capítulo central «Zaragoza Celebra Lacasa» y la dimensión comercial (cliente y consumidor), que en Esencial apenas existen. Sin este salto, el 175 se queda en un acto interno. |
| Emblemático → Legado | +3,87 M€ | Espacio permanente de 600 m² (≈ 1,9 M€ medios de base con obra y licencias; ≈ 2,2 M€ con contingencia), OOH nacional, documental, mapping, más medios digitales y más SKU | **Retorno decreciente en 2027.** Más de la mitad del incremento va al espacio permanente, que **no puede abrir en 2027** si se decide en enero: requiere estudio de seguridad industrial, licencias, obra y museografía (12–18 meses). Paga 2027 y rinde a partir de 2028. |

### 5.3 Por qué no los otros dos

- **Esencial** cumple con la plantilla y deja memoria (archivo, libro, placa). Pero no activa la relación comercial ni el escenario Zaragoza, que son dos de las tres promesas de la tesis estratégica («activos de marca, orgullo interno y relación comercial»). Es la red de seguridad si el Comité no aprueba presupuesto en enero.
- **Legado** es el escenario con más activo permanente, pero tiene tres problemas:
  1. **Plazo:** el espacio permanente no llega a 2027.
  2. **Riesgo:** un espacio con visitantes dentro de un recinto alimentario implica seguridad industrial, APPCC y accesos segregados, y no hay visita técnica.
  3. **Coste estructural:** 80–180 k€ al año de operación a partir de 2028.

  Además, su tope (11,7 M€) es más del doble que el de Emblemático, con rangos sin contrastar.

### 5.4 Recomendación: EMBLEMÁTICO, con opción de Legado diferido

1. **Aprobar Emblemático** con una **envolvente de 4,0 M€ de proyecto** (contingencia incluida; algo por encima del punto medio de 3,85 M€) **más una dotación social de 0,2 M€** (dentro del rango de 150–300 k€). Total: **4,2 M€**.
2. **Umbral de alerta:** si los presupuestos de las cuatro apuestas (I03, I06, I07, I12) superan en más de un 15 % el punto medio, se activan las palancas de recorte, sin pedir más presupuesto.
3. **Palancas de recorte** (≈ 0,53 M€ medios de base; ≈ 0,6 M€ con contingencia):
   - Medios digitales de 10 a 8 meses: −60 k€.
   - Exposición de 400 a 300 m²: −105 k€.
   - Pabellón I07 en formato bajo o trasladado a un recinto privado: −100 a −150 k€.
   - Una sola oleada de OOH regional: −105 k€.
   - Gala en formato cóctel-cena sin espectáculo externo: −80 k€.
   - Experiencia Familiar dentro de la fábrica de Utebo en vez de la Feria: −40 k€.
   - Flota sin tráileres: −20 k€.
   - Sumar la contingencia liberada en cada partida cuya cotización quede por debajo del punto medio.
4. **Opción de Legado diferido (decisión en el Comité de junio de 2027):** encargar en el primer trimestre un **estudio de viabilidad del espacio permanente** (15–30 k€, a cargo de la contingencia) y **diseñar la exposición temporal de forma modular**, para que se convierta en el núcleo de un Espacio Lacasa permanente en 2028–2029. Así se conserva la opción sin pagar ahora su riesgo.
5. **Primeras partidas que deben cotizarse** (por peso en el total): medios digitales y OOH (I12), exposición (I03), producción de gala y recinto (I06), pabellón (I07) y agencia PMO (T02).

---

## 6. Advertencias para el Comité

- **Estimación orientativa (rango), sin cotizaciones.** Los rangos se estrecharán con 3 presupuestos por partida (objetivo: final de febrero de 2027).
- **Tarifas pendientes de verificar:**
  - Auditorio de Zaragoza (Texto regulador 2026) y Palacio de Congresos (Ordenanza fiscal 27/2025).
  - Exclusivas de OOH en Zaragoza.
  - Flota real de Lacasa.
- **Plantilla:** ≈ 800 personas (dato PARCIAL). El número de personal comercial (≈ 150) es un supuesto.
- **Fuera del perímetro de este presupuesto:**
  - Coste del producto de la edición limitada (se repercute en el P&L comercial).
  - Horas internas de la plantilla.
  - Viajes de directivos.
  - Regalos institucionales.
  - IVA.
  - Indexación 2027.
- La **dotación social** es una decisión de política de la empresa. Su posible tratamiento fiscal (mecenazgo, Ley 49/2002) lo debe valorar Legal o Fiscal.
