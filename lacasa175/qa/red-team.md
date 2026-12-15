# LACASA 175 — Red Team ejecutivo

**Agente 11 — Executive Red Team (independiente)** · v1 · 14/12/2026
**Material revisado:** `strategy/creative-platform.md`, `finance/budget.md`, `finance/roadmap.md`, `research/historia-lacasa.md`, `research/benchmark.md`, `research/territorio.md`, `design/brand-system.md` y `production/asset-manifest.json` (notas de QA). También se han inspeccionado visualmente img03, img09 e img11.
**Método:** se simula un Consejo con CEO, CFO, CMO, familia propietaria, Directora de RR.HH. y autoridades locales (Ayto. de Zaragoza y Ayto. de Utebo). Para cada pregunta se recoge la mejor respuesta que permiten los documentos, la debilidad detectada y la corrección concreta. El Gate 4 (producción) lo hará QA más adelante.

---

## Parte 1 — Preguntas difíciles del Consejo

### P1. «¿Por qué invertir 4,2 M€ en un aniversario?» — CEO
- **Mejor respuesta disponible:** la tesis es convertir 175 años en «activos de marca, orgullo interno y relación comercial» que rindan después de 2027 (`creative-platform.md` §0). Equivale a un ≈ 1,3 % de una facturación de ~300 M€ (`budget.md` §0). La propia empresa ya ha anunciado en prensa que celebrará el 175 y que quiere «compartirlo con todo el sector» (`historia-lacasa.md` §H). Por tanto no celebrarlo también tiene un coste.
- **Debilidad:** no hay caso de negocio. Ningún documento cuantifica el retorno esperado (ventas incrementales, margen de la edición limitada, valor de marca, retención). Los KPIs no tienen objetivos numéricos (`budget.md` §4.2; `roadmap.md` §7). El «≈ 1,3 %» se calcula sobre una cifra con discrepancias de perímetro (231 M€ frente a ~300 M€, `historia-lacasa.md` §G).
- **Corrección:** añadir una diapositiva «Qué compra el Consejo con 4,2 M€» con 3–5 objetivos numéricos condicionados a la línea base de enero: *sell-out* de la edición limitada, ventas de Lacasitos en la ventana del 13/06 frente a 2026, orgullo de la plantilla antes y después, recuerdo de marca y distribución ponderada de la PLV. Añadir también una estimación (aunque sea un rango) de la contribución bruta de la edición limitada. El porcentaje sobre ventas debe citar siempre el ejercicio y el perímetro.

### P2. «¿Qué tiene de único? "Compartir" lo dice todo el mundo.» — CMO
- **Mejor respuesta disponible:** el acto de compartir es propio de un portafolio de grageas para repartir (Lacasitos, Conguitos): «no es un eslogan pegado, es cómo se consume Lacasa» (`creative-platform.md` §5.2). La diferenciación frente a Bimbo y Ambar está en la plantilla como protagonista y en el chocolate como experiencia sensorial (`benchmark.md` §4).
- **Debilidad:** el benchmark del propio equipo documenta territorios casi idénticos: Heineken 150 («buenos momentos»), Nutella 60 (#GiveANutellaSmile) y Mahou 125 («Juntos 125 años más») (`benchmark.md` §2.3, 2.5, 2.6). La «originalidad» de la Ruta A se autopuntúa con un 7 (`creative-platform.md` §4). No hay test con consumidores, y la nota «Agente 10 revisa» no tiene rastro documental.
- **Corrección:** anclar el claim en una verdad propietaria que nadie más puede decir: Jaca 1852, tienda de ultramarinos, chocolate «de elaboración propia» y el gesto de repartir grageas. Probar dos o tres variantes en un test cualitativo rápido (enero) frente a los claims de los competidores. Encargar una búsqueda de anterioridades de marca del claim antes de D2.

### P3. «¿Cuál es el retorno empresarial y cuándo lo vemos?» — CFO
- **Mejor respuesta disponible:** la edición limitada (6 SKU, 800 PDV) «además genera ingresos» (`budget.md` §5.1). Lacasitos 45 crea un pico comercial en junio. La gala con clientes clave y el kit internacional refuerzan la relación con la distribución (`budget.md` §4.1).
- **Debilidad:** el coste del producto de la edición limitada, las horas internas, los viajes, el IVA y la indexación (+3–4 %) quedan **fuera del perímetro** (`budget.md` §6). El coste real para la empresa es mayor que 4,2 M€ y los ingresos no se estiman. La matriz de «impacto por euro» es una valoración cualitativa del mismo agente que hizo el presupuesto (`budget.md` §5.1: «no es una medición»).
- **Corrección:** presentar un «coste total para la empresa» con todas las partidas excluidas estimadas, y una cuenta de resultados simplificada de I08 + I14: unidades, precio neto, margen y *sell-in* comprometido. Si no se puede, decirlo de forma explícita y fijar el objetivo de *break-even* de la edición limitada.

### P4. «¿Por qué gastar esto con el cacao en máximos de coste y los márgenes bajo presión?» — CFO
- **Mejor respuesta disponible:** ninguna. Los documentos no mencionan el contexto de costes del cacao. Lo más próximo son las palancas de recorte de ≈ 0,6 M€ y el escenario Esencial como «red de seguridad» (`budget.md` §5.3–5.4).
- **Debilidad:** es la pregunta más probable de un consejo de una chocolatera y la propuesta no la anticipa. El riesgo es que se lea como «gasto de fiesta mientras subimos precios al cliente», también de cara a la distribución y a la plantilla.
- **Corrección:** añadir un bloque «Disciplina de gasto»: (a) aprobación por tramos (ver P18); (b) un 50 % o más del gasto con utilidad comercial directa (I08, I14, I12, PLV); (c) el escenario Esencial como suelo automático si el cacao o el margen superan un umbral que fije Finanzas; (d) ningún mensaje público de lujo o derroche: el tono es «oficio y personas», no «gran fiesta».

### P5. «¿Qué perdura después de 2027?» — Familia propietaria / CEO
- **Mejor respuesta disponible:** el archivo digital QR/AR, el libro, la exposición itinerante en 2028, la identidad reutilizable, la ruta y placa de Jaca, la cápsula 2052, el programa social, y la opción de un Espacio Lacasa permanente con estudio de viabilidad en el primer trimestre (`budget.md` §2.4, §5.4; `creative-platform.md` §6.4).
- **Debilidad:** en Emblemático solo el **12 %** del dinero es activo permanente y el 66 % es coste único (`budget.md` §2.3). Esto choca con la tesis («que sigan rindiendo después de 2027») y con el benchmark, que señala el legado físico permanente como patrón dominante (`benchmark.md` §4). Además, la exposición depende de un archivo histórico cuya existencia **no está verificada** (`roadmap.md` §4.2, riesgo 10).
- **Corrección:** decirlo con honestidad en el deck («Emblemático compra impacto en 2027 y una opción sobre el legado») y presentar el Legado diferido como una decisión real fechada (D11, junio de 2027). Convertir en precondición de D5 un inventario del archivo en enero, no en febrero.

### P6. «¿Dónde está el mayor impacto por euro?» — CFO / CEO
- **Mejor respuesta disponible:** nueve activaciones, con ≈ 1,0 M€ medios (≈ 29 % de la base), concentran la mayor parte del impacto: uniformes, edición limitada, flota, fábrica, libro, ruta Jaca, archivo, personas y Lacasitos 45. Las cuatro apuestas caras son I12, I03, I06 e I07 (`budget.md` §5.1). Las cifras se han recalculado y son coherentes (979 k€ / 3.373 k€ = 29 %).
- **Debilidad:** la campaña 360 (I12, 857 k€, 107 k€ por punto) es la activación **menos eficiente** y la mayor partida, pero no tiene plan de medios ni objetivos de cobertura. Las puntuaciones de impacto no las ha validado nadie independiente.
- **Corrección:** someter I12 a un mini *brief* de medios con objetivos de cobertura y frecuencia antes del tramo 2. Recortarla primero si las cotizaciones superan el umbral. Que Marketing y RR.HH. revisen las puntuaciones de forma independiente.

### P7. «¿Por qué estas 15 actividades y no otras?» — CEO / CMO
- **Mejor respuesta disponible:** se derivan de los cinco principios del benchmark (legado, participación, tres tiempos, territorio y propósito medible) y de la arquitectura A/B/C (`benchmark.md` §1.3; `creative-platform.md` §5–6).
- **Debilidad:** (a) la empresa dijo que quiere compartir el 175 «con todo el sector» y no hay ningún programa B2B o sectorial más allá de invitados a la gala. (b) El ≈ 25 % internacional solo recibe un «kit internacional»: las filiales de Lisboa, Dijon y Buenos Aires no tienen activación propia. (c) Ideas del benchmark de bajo coste y alto legado quedan fuera o diluidas: el «Día Lacasa» anual (Nutella), la digitalización del archivo con el Gobierno de Aragón (Mahou) y el envoltorio personalizable (Nutella/Heineken).
- **Corrección:** añadir una diapositiva de «alternativas descartadas y por qué», incluir un programa para clientes y sector (p. ej., una jornada para la distribución dentro de la semana de septiembre) y un paquete para las filiales. Valorar el convenio de archivo con el Gobierno de Aragón como sustituto parcial de la exposición si el archivo propio es pobre.

### P8. «¿Qué implica intervenir una fábrica en funcionamiento?» — CEO / Operaciones
- **Mejor respuesta disponible:** I01 es una lona de 600 m² con iluminación LED temporal y una zona foto. Requiere un levantamiento técnico, un proyecto de anclajes, licencia de Utebo, y aprobación de APPCC y PRL para los flujos de visitantes, que quedan segregados de producción (`budget.md` §3; `roadmap.md` §6.1–6.2, riesgo 8).
- **Debilidad:** la visualización img03 muestra **obra permanente**: un nuevo pórtico de acceso con marquesina, revestimientos de madera y una escultura-medallón dorada, que ni están presupuestados ni encajan con «lona temporal». Además la fábrica es genérica, no la planta real (`asset-manifest.json`, img03; `status.md` B01). Celebrar entre septiembre y octubre coincide con la temporada alta de chocolate (riesgo 12).
- **Corrección:** regenerar o retocar img03 para que solo muestre lona e iluminación, o etiquetar el pórtico como «opción Legado, no presupuestada». Pedir fotos autorizadas de la planta. Obtener el visto bueno de Operaciones al calendario antes de D4.

### P9. «¿Qué autorizaciones necesitamos y cuáles pueden tumbar el plan?» — CEO / Legal / autoridades
- **Mejor respuesta disponible:** hay un mapa de 16 trámites con autoridad, plazo orientativo y fecha límite (`roadmap.md` §6). Los críticos son el pabellón en vía pública (3–6 meses, más Patrimonio si está en el entorno de un BIC), la reserva del Auditorio (mínimo 3 meses), la licencia de fachada de Utebo y las bases legales de la promoción. Hay go/no-go del pabellón el 23/04 y plan B en recinto privado.
- **Debilidad:** casi todos los plazos son «supuestos». Las exclusivas de Ambar y el calendario de la Capital Europea del Deporte 2027 están sin consultar. El riesgo 3 (permiso del pabellón) tiene probabilidad **alta**, y aun así la Plaza del Pilar es la imagen protagonista (img11).
- **Corrección:** en el deck, separar «lo que depende de nosotros» (fábrica, flota, packaging, gala en recinto privado) de «lo que depende de terceros» (pabellón, placa, Ciudadela, sede pública de la exposición). Presentar el pabellón como **opcional** desde el principio y fijar la consulta a Zaragoza Cultural (exclusivas y calendario) como acción de la semana del 18 de enero.

### P10. «¿Cómo protegemos la identidad de Lacasa?» — CMO / Familia
- **Mejor respuesta disponible:** el sello 175 «acompaña» a la marca y no la sustituye. El logotipo oficial entra como recurso autorizado. Las superficies de marca de las imágenes IA quedan limpias. El rojo oficial está pendiente (`brand-system.md`; `creative-platform.md` §0).
- **Debilidad:** (a) **dos paletas distintas** para los mismos colores: plataforma 3B1F14 / 6B3A22 / F3E6D3 / C98A4B frente a sistema 2B1810 / 5A3220 / F4E8D6 / C4854A. (b) No hay manual de marca ni HEX oficiales, y el Brand Kit de Canva está vacío (`status.md`). (c) La nomenclatura es confusa: «Zaragoza Celebra Lacasa» (semana), «Zaragoza Sabe a Lacasa» (I07) y «Aragón sabe a Lacasa» (Ruta B). (d) Ni Lacasitos, ni Conguitos, ni ningún producto real aparecen en las imágenes, así que la marca no se reconoce.
- **Corrección:** declarar `brand-system.md` como única fuente y corregir los HEX de la plataforma. Pedir el manual de marca como condición de D2. Fijar un glosario de nombres (una sola marca paraguas y una sola denominación para la semana). Componer en Canva con el producto y el logotipo reales.

### P11. «¿La historia que contamos es exactamente la nuestra?» — Familia propietaria
- **Mejor respuesta disponible:** fundación por Antonio Lacasa en Jaca en 1852 y traslado a Zaragoza en 1939, ambos CONTRASTADOS. Hay un «comité de veracidad» con la familia previsto en el riesgo 6 (`historia-lacasa.md`; `roadmap.md` §5).
- **Debilidad:** las fuentes discrepan sobre el fundador (Antonio Lacasa o José Lacasa Piens/Ipiens), el año de Utebo (1979 o 1962) y la constitución de la S.A. (1972 o 1927). Toda la investigación se ha hecho con extractos de buscador, sin leer las fuentes completas. La plataforma presenta fechas de **adquisición** como si fueran fechas de marca (ver Gate 1). Tampoco se define el papel de la familia en el relato: el CEO es externo desde 2026, José Carlos Lacasa Echeverría falleció en marzo de 2026, y la quinta generación está en el consejo.
- **Corrección:** convocar el comité de veracidad en enero, antes de D2, y que firme una «ficha de hechos 175». Definir el papel de la familia: homenaje en la gala, prólogo del libro y entrega de la cápsula. Revisar con la familia cualquier mención a personas fallecidas recientemente.

### P12. «¿Cómo participarán realmente los empleados, también los que no están en Zaragoza?» — Directora de RR.HH.
- **Mejor respuesta disponible:** parche conmemorativo para toda la plantilla, uniformes, 60 historias del archivo oral, Experiencia Familiar para 2.500 personas, presencia en la gala, posible grupo en la Ofrenda, participación voluntaria y campaña de consentimientos RGPD (`budget.md` §2.4; `roadmap.md` §2, riesgos 9 y 12).
- **Debilidad:** todo gira en torno a Zaragoza y Utebo. Hay cinco centros (Meres-Siero, Quintanar de la Orden, Tánger y los dos de Utebo) y filiales en tres países, y los viajes quedan **fuera del presupuesto**. La plantilla (≈ 800) es un dato PARCIAL. En Tánger son unas 50 personas con otro idioma y otro contexto. Las horas internas no se cuentan. El calendario de septiembre y octubre choca con el pico de producción.
- **Corrección:** crear un capítulo «175 en cada centro» con un acto local por fábrica y una cuota de historias por centro en I09 (no solo Utebo). Incluir una partida de viajes o una versión descentralizada de la Experiencia Familiar. Confirmar la plantilla real con RR.HH. Pactar el calendario con los comités de empresa y Operaciones.

### P13. «¿Y Conguitos? No quiero revivir 2020.» — CEO / Familia / CMO
- **Mejor respuesta disponible:** el riesgo 7 del roadmap prevé una revisión de sensibilidad del material de archivo, un criterio editorial y respuestas de PR ensayadas (`roadmap.md` §5). Hay constancia de la polémica de 2020 (`historia-lacasa.md` §I).
- **Debilidad:** la exposición, el libro, el archivo digital y la campaña UGC «Comparte tu historia» pueden sacar a la luz envases e iconografía antiguos de Conguitos, y los comentarios del público pueden hacer lo mismo. La plataforma cita Conguitos como prueba del concepto de compartir, pero no hay un protocolo específico. También sigue abierto un pleito de marca con Grupo Íllice (`historia-lacasa.md` §D).
- **Corrección:** elaborar un **protocolo Conguitos** antes de D5: no exponer la iconografía histórica sin contexto editorial validado por expertos externos, aplicar moderación previa en el UGC, preparar un argumentario y un portavoz, y decidir de forma explícita si Conguitos aparece en piezas del 175. Que Legal revise el estado del pleito.

### P14. «¿No nos acusarán de greenwashing con KKO y Costa de Marfil?» — CEO / CMO / Legal
- **Mejor respuesta disponible:** la plataforma advierte del riesgo en la Ruta C («promesas de sostenibilidad que exigen pruebas») y la relega a la coda (`creative-platform.md` §3, §5). La fundación y la participación del 22,3 % en KKO están CONTRASTADAS.
- **Debilidad:** I11 anuncia una dotación social en la gala sin una teoría del cambio ni métricas. Las cifras ambientales (−54 % de emisiones y −65 % de energía) son PARCIALES y sin año base. No hay certificaciones de cacao (Rainforest Alliance, Fairtrade o Cocoa Horizons: NO VERIFICADO). El cacao de Costa de Marfil es un tema sensible por el trabajo infantil y la deforestación. Además, la normativa europea sobre alegaciones ambientales genéricas (Directiva (UE) 2024/825, aplicable desde septiembre de 2026; **Legal debe confirmar** su alcance) endurece el marco.
- **Corrección:** fijar una política de claims del 175: **cero alegaciones ambientales o de sostenibilidad** en piezas de consumo salvo que estén verificadas por Legal y tengan evidencia. El programa social se comunica como hechos concretos (aulas, beneficiarios y fechas), no como valor de marca. Definir los KPIs de I11 antes del anuncio en la gala.

### P15. «¿Qué gana Zaragoza y por qué ponéis el nombre de la ciudad en vuestra campaña?» — Ayuntamiento de Zaragoza
- **Mejor respuesta disponible:** la semana se sitúa fuera del Pilar, el pabellón se plantea como propuesta cultural y familiar sin logotipos sobre patrimonio, hay alternativas (Plaza de España, riberas, Expo o recinto privado) y una consulta temprana a Zaragoza Cultural (`roadmap.md` riesgos 3–4; `territorio.md` §2.3, §4).
- **Debilidad:** «Zaragoza Celebra Lacasa» sugiere que la ciudad respalda a una marca privada sin que haya acuerdo. La imagen img11 coloca un pabellón de marca delante de la Basílica, que es un BIC catalogado 🔴 como soporte comercial (`territorio.md` §1.2). No se ofrece ningún retorno para la ciudad (contenido gratuito, causa o colaboración con la Capital Europea del Deporte). Ambar ocupa el espacio del Pilar desde hace unos 30 años.
- **Corrección:** renombrar provisionalmente la semana como «Semana Lacasa 175» hasta tener un acuerdo municipal. Proponer una contrapartida pública: actividad familiar gratuita, donación o programa escolar. Sustituir img11 como visual principal por una ubicación neutra o etiquetarla como «ubicación sujeta a autorización municipal y de Patrimonio».

### P16. «Las fábricas y la plantilla están en Utebo. ¿Por qué todo pasa en Zaragoza?» — Ayuntamiento de Utebo
- **Mejor respuesta disponible:** en Utebo se hacen la fachada vestida, la zona foto, la Experiencia Familiar (alternativa a la Feria) y el posible espacio permanente (Legado diferido), con licencias municipales (`budget.md` §2.4, §5.4; `roadmap.md` §6).
- **Debilidad:** el capítulo central, la gala, la exposición y el pabellón están en Zaragoza. Utebo solo aparece como tramitador de licencias y no tiene un acto institucional propio.
- **Corrección:** incluir un acto de apertura en Utebo con el Ayuntamiento, una jornada de puertas abiertas para vecinos con recorrido segregado y una colaboración con los centros educativos locales dentro de I11. Pedir la licencia de fachada antes del 22 de enero (ya previsto).

### P17. «¿Llegamos a tiempo? El año empieza en dos semanas y media.» — CEO
- **Mejor respuesta disponible:** cinco decisiones (D1–D5) antes del 29/01 en un Comité extraordinario la semana del 11/01, con la regla «recortar alcance, no mover hitos». Las rutas críticas están identificadas (`roadmap.md` §1, §4).
- **Debilidad:** la cadena del packaging tiene ≈ 1 semana de holgura y la de la exposición ≈ 0. Esta última depende de un archivo que no se sabe si existe. El capítulo «Abrir» empieza ya con retraso.
- **Corrección:** presentar como escenario base la apertura de la exposición en septiembre (no en junio). Priorizar 3 SKU críticos para el 13/06 y dejar los otros 3 para Navidad. Aprobar de inmediato el diseño de la serie con el sello 1852–2027, que no depende del claim.

### P18. «En concreto, ¿qué aprobamos hoy?» — CEO / Consejo
- **Mejor respuesta disponible:** D1 (Emblemático, 4,0 M€ de proyecto + 0,2 M€ de dotación, agencia y responsable interno), D2 (identidad y claim), D3 (SKU y huecos de línea), D4 (semana del 17 al 26 de septiembre y reservas) y D5 (exposición y acceso al archivo) (`roadmap.md` §1.1).
- **Debilidad:** se pide una envolvente cerrada de 4,0 M€ sobre rangos sin cotizar (el alto es ≈ 2,5 veces el bajo, con un máximo de 5,58 M€). El umbral de alerta solo cubre cuatro partidas. Mezclar cinco decisiones de naturaleza distinta en una sola aprobación diluye la responsabilidad.
- **Corrección:** **aprobación por tramos.** Tramo 1 ahora (≈ 1,0–1,2 M€): PMO y agencia, identidad, packaging y Lacasitos 45, archivo oral, inventario del archivo, reservas y señales de recinto, y fachada y flota. Tramo 2 el 26/02 con 3 presupuestos por partida: gala, exposición, campaña y pabellón. El techo de 4,2 M€ se aprueba como **máximo**, no como presupuesto. Cerrar con una diapositiva de una página «Decisiones de hoy» con responsable y fecha.

---

## Parte 2 — Puntuación de los Gates de calidad

### GATE 1 — Rigor factual: **6/10**

Verificación de cada afirmación factual de `creative-platform.md` contra `historia-lacasa.md`:

| # | Afirmación en la plataforma | Estado en la investigación | Veredicto |
|---|---|---|---|
| 1 | Tienda de ultramarinos en **Jaca, 1852** | CONTRASTADO | OK |
| 2 | Fundación por **Antonio Lacasa** | CONTRASTADO, con discrepancia (Wikipedia: José Lacasa Piens) | OK con reserva: validar con la familia |
| 3 | Traslado a **Zaragoza (1939)** | CONTRASTADO | OK |
| 4 | Grupo de **~300 M€** | CONTRASTADO en orden de magnitud; ejercicio y perímetro discrepan (231 M€ El Español) | **Incompleto**: falta indicar ejercicio y perímetro, como exige §G |
| 5 | **Cinco centros productivos** | CONTRASTADO («cinco instalaciones»; Sweetpress: 4 en España + 1 en Marruecos) | OK |
| 6 | Sede y **dos fábricas en Utebo** | CONTRASTADO | OK |
| 7 | **Lacasitos (1982)** | CONTRASTADO (lanzamiento, 13/06/1982) | OK |
| 8 | **Conguitos (1987)** | 1987 = **adquisición de Fedimar**, fabricante de Conguitos | **ERROR de presentación**: en una lista de marcas se lee como año de lanzamiento. Escribir «compra de Conguitos (Fedimar), 1987» |
| 9 | **Uña (1994)** | 1994 = adquisición de Bombonera Vallisoletana | Igual que el 8: indicar que es adquisición |
| 10 | **Dulcinea/Ibercacao (2010–2021)** | 2010 entrada con Macao (CONTRASTADO); 2021 100 % (PARCIAL) | **Ambiguo/engañoso**: el rango sugiere que terminó en 2021. Escribir «2010 (entrada) · 2021 (100 %)» |
| 11 | **Tánger (2025)** | Lucar, 2025 (CONTRASTADO); fábrica Dulcinea en Tánger, 2020 (PARCIAL) | Incompleto: la presencia en Tánger es de 2020 |
| 12 | **Lacasa KKO Foundation (2023)** | CONTRASTADO | OK |
| 13 | **Quinta generación** en la gestión | CONTRASTADO (con una nota antigua discrepante) | OK |
| 14 | **~25 % de ventas fuera de España** | PARCIAL en sentido estricto (un solo medio sectorial) | **Dato PARCIAL usado como hecho** y como argumento decisivo de la Ruta A (§5.1) |
| 15 | «Tradición y Pasión por el Chocolate» como descriptor público | PARCIAL (es el `<title>` de la web, no un claim) | OK: la plataforma ya lo trata como no oficial |
| 16 | Sello «Since 1852» | PARCIAL | OK con reserva |
| 17 | Insight «olor a chocolate en la autovía de Logroño» | La sede en la Autovía de Logroño km 14 está CONTRASTADA; el olor no está verificado | Aceptable como insight; validar en el test cualitativo |
| 18 | «Cacao en origen con KKO» | CONTRASTADO (22,3 % y JV); True Roots PARCIAL | OK; no ampliarlo a claims de sostenibilidad |
| 19 | Manifiesto: «en una tienda de Jaca, alguien decidió hacer su propio chocolate» | Coherente con «chocolate de elaboración propia» | OK (licencia narrativa razonable) |
| 20 | Lacasitos 45 = 13/06/2027 (domingo); gala el jueves 23/09; Pilar del 9 al 17/10 | Fechas de calendario correctas (comprobadas); el Pilar 2027 **no está confirmado oficialmente** | OK; mantener la etiqueta «previsto» |
| 21 | Aritmética de la evaluación ponderada (8,55 / 7,40 / 6,95) | Recalculada | OK |

**Justificación:** los hechos de anclaje son correctos, pero hay dos presentaciones engañosas (Conguitos y Uña como «años de marca»), un rango ambiguo (Dulcinea 2010–2021), una fecha incompleta (Tánger) y un dato PARCIAL (25 %) que sostiene un argumento estratégico. Además, toda la base documental procede de fragmentos de buscador (`historia-lacasa.md`, nota metodológica) y tres discrepancias siguen abiertas (fundador, Utebo y S.A.). Ningún error es grave en sí mismo, pero no se puede llevar a un consejo familiar sin la validación de la familia.

### GATE 2 — Estrategia: **6,5/10**
- **A favor:** tesis clara en una frase; arquitectura A (plataforma) / B (escenario) / C (coda) bien razonada; tres escenarios con análisis incremental sólido y honesto (el espacio permanente no llega a 2027); dependencias, ruta crítica y regla de «recortar alcance, no mover hitos»; los riesgos principales están identificados (Conguitos, Ambar, permisos, archivo).
- **En contra:** no hay caso de negocio ni objetivos numéricos; no se trata el contexto de costes del cacao; las puntuaciones son autoevaluadas sin test de consumidor; la dimensión internacional (25 %) y los centros fuera de Aragón están infradesarrollados; no hay programa sectorial pese a la declaración pública de la empresa; la tesis del legado choca con un 12 % de activo permanente.

### GATE 3 — Creatividad: **6/10**
- **A favor:** el insight humano funciona («nadie recuerda la primera vez que comió chocolate…»); el sistema visual es coherente y sobrio (cacao, crema, oro ≤ 10 %); hay reglas responsables (etiqueta «VISUALIZACIÓN CONCEPTUAL», nada de IA como archivo histórico, sin texto generado). Las 17 imágenes son técnicamente limpias y de calidad publicitaria.
- **En contra:**
  - El claim «una historia que se comparte» es genérico frente a Heineken, Nutella y Mahou.
  - Las imágenes son de catálogo genérico: ningún producto, fábrica ni persona real de Lacasa, de modo que la marca no se reconoce.
  - Hay dos paletas HEX incoherentes y tres nombres para la activación de Zaragoza.
  - Notas de QA de imagen sin resolver o insuficientes:
    - **img03:** se ve la silueta del Pilar desde Utebo (a unos 15 km; geográficamente engañoso), la fábrica es genérica y aparece obra permanente no presupuestada (pórtico y medallón).
    - **img09:** solo una de cuatro personas lleva redecilla junto a la línea, lo que es un problema de imagen de higiene para una alimentaria. Recortar o rotular como pasillo fuera de zona.
    - **img11:** el pabellón está delante de la Basílica del Pilar (BIC); es la opción de más riesgo institucional presentada como imagen protagonista.
    - **img06:** se titula «Museo del Chocolate Lacasa» aunque Emblemático solo financia una exposición temporal, y muestra objetos de archivo que no se sabe si existen.
    - **img10:** el prompt indica 800 invitados frente a los 900 presupuestados (menor).
    - En el resto de imágenes el QA se limita a «OK» genérico, sin revisar coherencia con el escenario ni sensibilidad.

### GATE 5 — Preparación ejecutiva: **5/10**
- **A favor:** decisiones D1–D12 con fechas, RACI con un solo responsable de aprobación por fila, mapa de permisos y riesgos con responsables; transparencia sobre la incertidumbre (rangos y «sin cotizaciones»).
- **En contra:**
  - Se pide aprobar una envolvente cerrada sobre rangos de 2,5 veces.
  - Falta la diapositiva «qué aprobamos hoy» en una página.
  - Faltan las respuestas preparadas para cacao, Conguitos y greenwashing.
  - Hay partidas relevantes fuera del perímetro.
  - Los hechos no están validados por la familia.
  - El calendario es extremadamente ajustado, y el material visual puede generar objeciones institucionales inmediatas (img11) u operativas (img03 e img09).
  - En su estado actual el Consejo pediría «volver en febrero», lo que ya rompe la ruta crítica.

| Gate | Puntuación |
|---|---|
| 1 Factual | 6,0 |
| 2 Estrategia | 6,5 |
| 3 Creatividad | 6,0 |
| 4 Producción | (pendiente de QA) |
| 5 Preparación ejecutiva | 5,0 |

---

## Parte 3 — Las 8 correcciones obligatorias antes del Consejo (por gravedad)

1. **Pasar de envolvente cerrada a aprobación por tramos.** Tramo 1 inmediato de ≈ 1,0–1,2 M€ (PMO, identidad, packaging y Lacasitos 45, archivo oral, inventario del archivo, reservas, fachada y flota). Tramo 2 el 26/02 con tres presupuestos por partida. Los 4,2 M€ se aprueban como techo. Añadir el «coste total para la empresa» (IVA, indexación, producto, horas internas y viajes) y un bloque de disciplina de gasto ante el coste del cacao, con Esencial como suelo automático. Cerrar con la diapositiva «Decisiones de hoy». *(P1, P3, P4, P18; Gate 5)*
2. **Corregir los hechos de la plataforma y validarlos con la familia.** Conguitos 1987 y Uña 1994 son **adquisiciones**; Dulcinea es «2010 entrada / 2021 100 %»; Tánger es «2020 Dulcinea · 2025 Lucar»; los ~300 M€ deben ir con ejercicio y perímetro; el 25 % es «aprox., fuente sectorial». El comité de veracidad (con la familia) firma una ficha de hechos 175 antes de D2. Ningún dato PARCIAL en piezas públicas. *(Gate 1, P11)*
3. **Protocolo Conguitos antes de D5.** Nada de iconografía histórica sin contexto validado por expertos externos, moderación previa del UGC, argumentario y portavoz, y decisión explícita sobre la presencia de Conguitos en el 175. Que Legal revise el pleito de marca. *(P13)*
4. **Política de claims de sostenibilidad.** Cero alegaciones ambientales o de sostenibilidad sin evidencia y sin revisión de Legal (confirmar el alcance de la Directiva (UE) 2024/825). KKO e I11 se comunican como hechos medibles con KPIs definidos antes de la gala. *(P14)*
5. **Desactivar el riesgo institucional.** Renombrar «Zaragoza Celebra Lacasa» como «Semana Lacasa 175» hasta tener acuerdo municipal y unificar la nomenclatura (I07 / Ruta B). Presentar el pabellón como opcional. Ofrecer una contrapartida pública a Zaragoza y un acto propio a Utebo. Consultar a Zaragoza Cultural sobre las exclusivas de Ambar y el calendario de la Capital Europea del Deporte en enero. *(P9, P15, P16)*
6. **Corregir las imágenes antes de montar el deck.** img11: sustituirla como visual principal o etiquetarla «ubicación sujeta a autorización municipal y de Patrimonio». img03: eliminar la silueta del Pilar y la obra permanente no presupuestada. img09: redecillas o rótulo de zona. img06: renombrar como «Exposición 175». img10: 900 invitados. Aplicar «VISUALIZACIÓN CONCEPTUAL» en todas. Unificar la paleta con los HEX de `brand-system.md` e integrar el producto y el logotipo reales en Canva. *(Gate 3, P8, P10)*
7. **Caso de negocio y KPIs con objetivos.** Fijar 3–5 objetivos numéricos condicionados a la línea base de enero, una cuenta de resultados simplificada de I08 + I14 y un *brief* de medios para I12 (la partida menos eficiente). Pedir una revisión independiente de la matriz de impacto por euro y un test cualitativo rápido del claim frente a los de la competencia. *(P1, P2, P6; Gate 2)*
8. **Plantilla multisede y legado honesto.** Crear el capítulo «175 en cada centro» (Asturias, Toledo y Tánger) con partida de viajes o actos locales, confirmar la plantilla real, pactar el calendario con Operaciones y los comités de empresa, y definir el papel de la familia. En el deck, declarar que Emblemático destina un 12 % a activo permanente, presentar el Legado diferido (D11) como decisión real y mostrar la apertura de la exposición en septiembre como escenario base. *(P5, P12, P17)*
