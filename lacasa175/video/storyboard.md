# LACASA 175 — Concept Film · Guion y storyboard
Agente 07 (Higgsfield Film Director) · v1 · 2026-12-14
Pieza: CONCEPT FILM (no es un spot emitible). Todas las escenas de activaciones son **visualizaciones conceptuales**.

## Restricciones reales de producción (documentadas)
- Saldo Higgsfield tras imágenes: 33,5 créditos. Modelo de vídeo elegido: `seedance_2_0_mini`, image-to-video desde fotogramas GPT Image aprobados, 5 s/clip, 720p, 5 cr/clip.
- 6 clips IA (30 s de movimiento generativo) + 10 planos de fotograma con movimiento de cámara controlado (ffmpeg) + rótulos en postproducción.
- Entrega final a 1920×1080 (clips 720p reescalados; se documenta en QA).
- **Locución:** no se ha sintetizado ninguna voz (evitar imitaciones y voces no autorizadas). La narración se presenta como **rótulos en pantalla**; el guion de locución queda listo para grabar con un locutor contratado. Esto convierte la versión principal en apta también para pantallas de eventos (versión C).
- **Música:** no hay pista con licencia disponible. Se usa el ambiente sonoro generado por el propio modelo en los clips IA; la música definitiva queda como dependencia (librería con licencia o composición original).

## Película principal (≈84 s) — "Una historia que se comparte"
| # | Tiempo | Plano | Fuente | Movimiento | Rótulo en pantalla (= locución) |
|---|---|---|---|---|---|
| 1 | 0–6 | Chocolate fundido, macro | CLIP IA C1 (img16) | Pliegue lento, luz cálida | "Hay historias que empiezan con una idea…" |
| 2 | 6–10 | Tableta con medallón | img02 | Push-in lento | **JACA · 1852** |
| 3 | 10–15 | Manos de dos generaciones | CLIP IA C6 (img01) | La onza pasa de mano | "…y acaban formando parte de la vida de generaciones." |
| 4 | 15–20 | Exposición inmersiva | CLIP IA C4 (img07) | Proyección fluye | "De Jaca a Zaragoza, 1939." |
| 5 | 20–26 | Ebro, Puente de Piedra, Pilar | CLIP IA C2 (img17) | Dolly lateral muy lento | "Una historia que creció y echó raíces en Aragón." |
| 6 | 26–32 | Fábrica Utebo, noche | CLIP IA C3 (img04) | Estelas de tráfico | "Una historia construida con trabajo, pasión y personas." |
| 7 | 32–37 | Fábrica Utebo, día | img03 | Pan lateral | (sin rótulo) |
| 8 | 37–42 | Camión 175 | img05 | Push-in | "Que recorre cada día miles de kilómetros." |
| 9 | 42–47 | Personas / uniformes | img09 | Zoom suave | "Hecha por quienes la hacen posible." |
| 10 | 47–52 | Museo | img06 | Pan | "Una historia que merece ser recordada…" |
| 11 | 52–56 | Libro 175 | img08 | Push-in | "…compartida…" |
| 12 | 56–62 | Gala 175 | CLIP IA C5 (img10) | Haces de luz, grúa | "…y vivida." |
| 13 | 62–67 | Plaza del Pilar | img11 | Pan | "Porque 175 años no se cumplen todos los días." |
| 14 | 67–72 | Familias | img13 | Zoom | "Se celebran juntos." |
| 15 | 72–78 | Abuela y nieta, cápsula | img15 | Push-in | "Y las mejores historias son las que todavía están por venir." |
| 16 | 78–84 | Fondo cacao | gráfico | Fundido | **175 · 1852–2027** / "Una historia que se comparte." / *Visualización conceptual · Propuesta para Grupo Lacasa* |

Logotipo oficial Lacasa: NO incluido (no se dispone de archivo autorizado). Se reserva el plano 16 para insertarlo en postproducción.

## Teaser 15 s
C1 (3 s) → img02 "JACA · 1852" (2 s) → C3 fábrica noche (3 s) → C5 gala (3 s) → cierre 175 (4 s) "Una historia que se comparte · 2027".

## Prompts de movimiento (image-to-video, start_image)
- C1 img16: "Molten chocolate slowly folds and swirls, glossy highlights drift, very slow motion, locked camera, no text."
- C2 img17: "Very slow lateral dolly along the Ebro river, gentle water ripples and reflections, warm sunset light, buildings remain perfectly still and undistorted, no text."
- C3 img04: "Locked tripod night shot, car light trails stream along the motorway in front of the illuminated factory, facade lights glow softly, building geometry unchanged, no text."
- C4 img07: "The projected liquid chocolate flows across walls and floor, cocoa pods drift, the family watches in wonder with subtle natural movement, slow push-in."
- C5 img10: "Slow crane move over the gala hall, stage light beams sweep through light haze, guests move naturally, LED screen wave ripples, no text."
- C6 img01: "The elderly hand gently passes the square of chocolate into the child's hand, tiny natural movements, warm window light flickers, shallow depth of field, slow motion."
