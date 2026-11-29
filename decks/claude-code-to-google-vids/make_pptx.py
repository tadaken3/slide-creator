"""png/ の画像と notes.json から、Google スライドで開ける slides.pptx を作る。

各スライドは全面の画像1枚で、スピーカーノートにナレーション原稿を入れる。
使い方: python3 make_pptx.py（先に node export.js を実行しておく）
"""
import json
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches

here = Path(__file__).parent
notes = json.loads((here / "notes.json").read_text(encoding="utf-8"))
images = sorted((here / "png").glob("slide-*.png"))

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]
for image, note in zip(images, notes):
    slide = prs.slides.add_slide(blank)
    slide.shapes.add_picture(str(image), 0, 0, width=prs.slide_width, height=prs.slide_height)
    slide.notes_slide.notes_text_frame.text = note
prs.save(here / "slides.pptx")
print(f"{len(images)} slides -> slides.pptx")
