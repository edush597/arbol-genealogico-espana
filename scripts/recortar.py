"""Recorta la noticia alrededor de una palabra. Antes: localizar-en-imagen.ps1.
Uso: python recortar.py ocr.json carpeta_paginas carpeta_salida "pagina.jpg::expresion::arriba::abajo" ...
arriba/abajo: píxeles alrededor de la palabra. El ancho se ajusta a unas dos columnas."""
import sys, json, re, pathlib
if len(sys.argv) < 5: sys.exit(__doc__)
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ocr = json.load(open(sys.argv[1], encoding='utf8')); ent, sal = map(pathlib.Path, sys.argv[2:4]); sal.mkdir(parents=True, exist_ok=True)
for enc in sys.argv[4:]:
    pag, rex, arr, aba = enc.split('::'); w = ocr[pag]; hits = [x for x in w if re.search(rex, x[0], re.I)]
    print(pag, len(w), 'palabras;', [(x[0], x[1], x[2]) for x in hits][:8])
    im = Image.open(ent/pag)
    for i, x in enumerate(hits[:3]):
        c = (max(0, x[1]-650), max(0, x[2]-int(arr)), min(im.width, x[1]+750), min(im.height, x[2]+int(aba)))
        im.crop(c).convert('L').save(sal/f"{pathlib.Path(pag).stem}--{i+1}.jpg", quality=85)
