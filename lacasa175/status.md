# LACASA 175 — Estado del proyecto

## Inventario de capacidades (auditado 2026-12-14)
| Conector | Estado | Evidencia | Limitación |
|---|---|---|---|
| Canva MCP | CONECTADO | Herramientas create-design, edit-design-v2, export-design, upload-asset-from-url disponibles | Sin Brand Kit de Lacasa (list-brand-kits = vacío). Se usarán colores aproximados documentados, no oficiales. |
| OpenAI GPT Image | DISPONIBLE VÍA HIGGSFIELD (modelo `gpt_image_2_6`) | estimate_image_cost = 1 crédito/imagen 16:9 | No hay conector OpenAI directo ni API key en el entorno. |
| Higgsfield | CONECTADO | Plan Basic, 70 créditos, 2 generaciones gratis "cameo" | Vídeo más económico: seedance_2_0_mini / grok_video_v15_lite ≈ 1 crédito/segundo a 720p. Default (seedance_2_5) = 35 cr/5 s. |
| Krea | CONECTADO (respaldo) | 62,9 unidades de cómputo | No requerido salvo falta de créditos Higgsfield. |
| Adobe Express | CONECTADO (no usado) | — | Canva es el entorno pedido. |
| Producción local | ffmpeg, python3 (openpyxl, reportlab), node, Playwright | — | — |

## Restricción crítica de presupuesto generativo
70 créditos ⇒ ~20 imágenes (20 cr) + ~8 clips de 5 s (40 cr) + reserva 10 cr.
Un film de 75–90 s NO puede generarse íntegramente con IA con este saldo: se completará con
movimiento de cámara sobre fotogramas GPT Image (ffmpeg) y rótulos en postproducción. Documentado.

## Registro de decisiones
- D01: Carpeta de proyecto = `lacasa175/` dentro del repo (visible para el usuario).
- D02 (usuario): Créditos — "imágenes primero, vídeo después". Precios confirmados: GPT Image 2.6 2K high = 2 cr; 4K high = 3,25 cr. Vídeo: seedance_2_0_mini 5 s = 5 cr.
- D03 (usuario): Fábrica — usar fotos de internet como referencia y réplica a 4K.
- BLOQUEO B01: la red de la sesión bloquea grupo.lacasa.es, lacasa.es, grupobimbo.com, zaragoza.es, enjoyzaragoza.es (proxy/DNS). Se intentó crear un entorno con esos hosts: RECHAZADO por el servicio. La investigación se basa en resultados de WebSearch (fragmentos indexados) → hechos marcados PARCIAL salvo corroboración múltiple. Sin acceso a fotos de la planta real: la fábrica se genera desde descripción verificada y se etiqueta VISUALIZACIÓN CONCEPTUAL. Remedio: el usuario sube fotos autorizadas o permite esos hosts en el entorno.
- Agente 08 (referencias de coste): COMPLETADO → finance/cost-references.md (2 de 27 partidas con fuente pública plena).
