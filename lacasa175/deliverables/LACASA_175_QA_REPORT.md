# LACASA 175: informe de calidad de la propuesta ejecutiva

**Archivos revisados:** `LACASA_175_EXECUTIVE_PROPOSAL.pptx`, `LACASA_175_EXECUTIVE_PROPOSAL.pdf`, `LACASA_175_SPEAKER_NOTES.md` y `LACASA_175_Assets/`.
**Fecha:** 14 de diciembre de 2026.
**Producción:** Canva no se ha usado. Todo se ha generado en local con python-pptx (texto, formas y diagramas editables), Pillow para preparar las imágenes y LibreOffice para exportar a PDF.

## 1. Comprobaciones técnicas

| Comprobación | Resultado |
|---|---|
| Número de diapositivas | 23 en el PPTX y 23 páginas en el PDF (20 de narrativa, cierre y anexo de fuentes) |
| Formato | 16:9 (13,333 × 7,5 in; 960 × 540 pt en el PDF) |
| Editabilidad | Titulares, textos, cronología, rutas, ecosistema, embudo, calendario y esquema de La Casita son objetos nativos. Solo las fotografías son imágenes |
| Fuentes del PDF | Gelasio (métrica de Georgia) y Liberation Sans (métrica de Arial), todas incrustadas |
| Contenido financiero prohibido | Búsqueda en el texto del PDF de «€», «presupuesto», «ROI», «inversión», «ventas incrementales», «M€» y «millones de euros»: **0 resultados** |
| Notas del presentador | Las 23 diapositivas tienen notas. Exportadas a `LACASA_175_SPEAKER_NOTES.md` |
| Etiquetado de imágenes | Toda imagen generada con IA lleva «VISUALIZACIÓN CONCEPTUAL». La de la fábrica añade «NO REPRESENTA EL EDIFICIO REAL» y la de Zaragoza «SUJETO A PERMISOS MUNICIPALES Y PATRIMONIALES». Las fotos reales llevan «FOTOGRAFÍA REAL · GRUPO LACASA» |
| Origen de la empresa | Jaca (1852) en las diapositivas 2, 8, 15 y 20. En ningún sitio se presenta Zaragoza como lugar de fundación |

## 2. Revisión visual

Después de cada ronda se renderizaron todas las diapositivas a imagen y se revisaron en hojas de contacto y a 90 ppp.

| Ronda | Defectos detectados | Corrección |
|---|---|---|
| 1 (render inicial) | Cronología solapada; titulares de tres líneas (diap. 4, 8 y 19); etiquetas partidas; logotipos diminutos; cierre saturado; anexo sin jerarquía | Cronología redibujada; titulares acortados; etiquetas sin salto de línea; logotipos recortados a su caja real; cierre redimensionado; anexo con cabeceras en negrita |
| 2 | Etiquetas que se salían por la derecha; logotipos solapados en la diap. 13 | Anclaje a la derecha y colocación según el ancho de cada logotipo |
| 3 (tras la primera revisión del panel) | Ver sección 3 | Aplicadas todas las correcciones obligatorias y las recomendadas que no requerían generar imágenes |
| 4 (tras la segunda revisión del panel) | Antetítulos poco legibles sobre fotos claras (diap. 10, 11, 15 y 17); etiqueta de La Casita mal colocada; cierre sin la idea como titular | Velo superior e inferior en las fotos a sangre; etiqueta reubicada; cierre rediseñado con «175 años formando parte de tu casa.» como titular. Render final revisado: sin texto cortado, solapado ni fuera de márgenes |

## 3. Revisión independiente

Un panel de agentes de revisión, distinto del que produjo el deck, revisó la propuesta dos veces. Sus roles fueron socio de estrategia, CMO, director creativo, diseñador de presentaciones, analista de Bimbo 80, Red Team y control de calidad. El informe completo está en `qa/panel-review.md`.

| Dimensión | Revisión 1 | Revisión 2 | Objetivo |
|---|---|---|---|
| Estrategia | 7 | 8 | 9,5 |
| Creatividad | 7 | 7 | 9,5 |
| Storytelling | 6 | 7 | 9,5 |
| Calidad visual | 7 | 8 | 9,5 |
| Impacto emocional | 7 | 7 | 9,5 |
| Relevancia comercial | 6 | 7 | 9,5 |
| Persuasión ejecutiva | 6 | 7 | 9,5 |

**La propuesta no alcanza el objetivo de 9,5.** Tras la segunda revisión se corrigieron los 3 puntos obligatorios y 6 de los 7 recomendados: notas de la diap. 4, notas del cierre, etiqueta de La Casita, cierre, «Vestuario 175», legados de la diap. 20, antetítulo de la diap. 19, titular de la diap. 8 y velos. Esos cambios están revisados visualmente, pero el panel no los ha vuelto a puntuar, así que no se declara ninguna nota nueva.

Test ejecutivo de siete preguntas, según la segunda revisión:

| Pregunta | Resultado |
|---|---|
| 1. Distinto de una celebración convencional | En parte |
| 2. Gran idea memorable | Sí |
| 3. Un único movimiento de marca | En parte |
| 4. Más presencia en el consumo diario | Sí, en lo esencial |
| 5. Visuales sorprendentes | En parte |
| 6. Narración que mantiene la atención | Sí |
| 7. Cierre que impulsa a actuar | En parte (el cierre se rediseñó después) |

## 4. Qué falta para subir la nota

**Imagen.** Hacen falta créditos de generación y tu aprobación:
- Diap. 12: camión con la identidad 175. Hoy se combinan la flota real y un camión conceptual genérico.
- Diap. 11 y 17: el motivo de la casa en la fachada y en la gala, para que la idea se vea en todas las activaciones.
- Diap. 7: chocolate o producto visible en la imagen de la gran idea.

**Validación por Lacasa antes de compartir fuera:**
- Nombre del fundador y año de la planta de Utebo. No se mencionan en el deck por no estar verificados.
- Uso de logotipos y fotografías de grupo.lacasa.es y de las fotos aportadas.
- Consentimiento de imagen de los menores en la foto de la visita escolar (diap. 15).
- Confirmación de que la campaña de Lacasitos en el tranvía de Zaragoza fue real (diap. 10).
- Fechas y aniversarios de marca: Lacasitos 1982 y Conguitos 1987, este como adquisición.
- Test del claim «175 años formando parte de tu casa» con consumidores.
- Permisos municipales y patrimoniales de cualquier intervención en Zaragoza.

**Benchmark Bimbo 80:** las páginas oficiales no se pudieron abrir directamente. Los hechos se verificaron con extractos de búsqueda y así se indica en el anexo (diap. 23). No hay datos públicos de impacto comercial, así que no se atribuye ningún resultado.

## 5. Pendiente fuera de este deck

El vídeo conceptual en Higgsfield no está producido. Requiere aprobar 30 de los 33,5 créditos restantes.
