"""Export slide titles + speaker notes to LACASA_175_SPEAKER_NOTES.md."""
from pathlib import Path

from pptx import Presentation

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "deliverables" / "LACASA_175_EXECUTIVE_PROPOSAL.pptx"
DST = ROOT / "deliverables" / "LACASA_175_SPEAKER_NOTES.md"

prs = Presentation(SRC)
out = ["# LACASA 175 — Notas del presentador", "",
       "Propuesta estratégica y creativa · Diciembre 2026 · Duración objetivo: 15 minutos.", "",
       "Regla de oro: una idea por lámina; leer el titular, mostrar la imagen y contar la historia, no las viñetas.", ""]
for i, s in enumerate(prs.slides, 1):
    texts = [sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
    head = next((t for t in texts if len(t) > 25 and not t.startswith("LACASA 175") and not t.startswith("Grupo Lacasa") and not t.isupper()), texts[0] if texts else "")
    out += [f"## {i:02d} · {' '.join(head.split())}", "", s.notes_slide.notes_text_frame.text.strip(), ""]
DST.write_text("\n".join(out), encoding="utf-8")
print("written", DST)
