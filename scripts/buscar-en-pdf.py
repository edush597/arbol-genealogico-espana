"""Busca nombres o pueblos en un PDF que ya tienes en el ordenador (un boletín provincial, un anuario del comercio,
un libro de historia local) y guarda el recorte de cada acierto. Antes de nada dice cuántas páginas tienen texto:
un PDF que es solo imagen da siempre cero aciertos, y ese cero no vale.

Uso:  python buscar-en-pdf.py FICHERO.pdf "expresión" ["otra expresión" ...] [--recortes CARPETA]
Ej.:  python buscar-en-pdf.py boletin-1916.pdf "Cifuentes" "Sig[uü]enza" --recortes recortes

Las expresiones son expresiones regulares y no distinguen tildes ni mayúsculas.
Necesita PyMuPDF:  pip install pymupdf"""
import os, re, sys, unicodedata
import fitz


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    carpeta = None
    if "--recortes" in a:
        k = a.index("--recortes"); carpeta = a[k + 1]; del a[k:k + 2]; os.makedirs(carpeta, exist_ok=True)
    if len(a) < 2: sys.exit(__doc__)
    fichero, expresiones = a[0], a[1:]
    d = fitz.open(fichero)
    textos = [p.get_text() for p in d]
    con = sum(len(t) > 200 for t in textos)
    print(f"{len(d)} páginas; con texto, {con}; solo imagen, {len(d) - con}")
    if con < len(d): print("¡Ojo! Las páginas que son solo imagen no se han podido buscar. Hay que pasarles antes un lector de texto.")
    base = os.path.splitext(os.path.basename(fichero))[0]
    for ex in expresiones:
        patron = re.compile(sin_tildes(ex)); total = 0
        for n, (p, t) in enumerate(zip(d, textos), 1):
            llano = sin_tildes(t)   # mismo largo que t: las tildes sueltas no cambian las posiciones de forma apreciable
            for m in patron.finditer(llano):
                total += 1
                print(f"--- «{ex}» · página {n} ---")
                print(re.sub(r"\s+", " ", t[max(0, m.start() - 400):m.end() + 400]))
                if carpeta:
                    sitios = p.search_for(t[m.start():m.end()]) or p.search_for(m.group(0))
                    if sitios:
                        r = sitios[0]
                        zona = fitz.Rect(max(0, r.x0 - 260), max(0, r.y0 - 200), min(p.rect.width, r.x0 + 300), min(p.rect.height, r.y0 + 200))
                        salida = os.path.join(carpeta, f"{base}-p{n}-{total}.png")
                        p.get_pixmap(matrix=fitz.Matrix(3, 3), clip=zona).save(salida); print("   recorte:", salida)
        print(f"== «{ex}»: {total} aciertos")
