"""Lee el PDF de un documento del BOE y enseña los trozos donde sale una frase, sin tildes ni mayúsculas.
El documento se busca antes a mano en boe.es (su buscador no admite programas); aquí se pasa su identificador.

Uso:  python boe-pdf.py IDENTIFICADOR "frase" [IDENTIFICADOR "frase" ...]
Ej.:  python boe-pdf.py BOE-A-1978-31229 "soberanía nacional"

Necesita PyMuPDF:  pip install pymupdf"""
import re, sys, time, unicodedata, urllib.request
import fitz

AGENTE = {"User-Agent": "arbol-genealogico (uso personal)"}


def sin_tildes(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def baja(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=AGENTE), timeout=60).read()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if len(a) < 2 or len(a) % 2: sys.exit(__doc__)
    for i in range(0, len(a), 2):
        ident, frase = a[i], a[i + 1]
        pagina = baja("https://www.boe.es/buscar/doc.php?id=" + ident).decode("utf-8", "replace")
        m = re.search(r'href="(/boe/dias/[^"]+\.pdf)"', pagina)
        if not m: print(ident, "sin PDF"); continue
        d = fitz.open(stream=baja("https://www.boe.es" + m.group(1)), filetype="pdf")
        t = re.sub(r"\s+", " ", " ".join(p.get_text() for p in d)); s = sin_tildes(t); f = sin_tildes(frase)
        print("==", ident, m.group(1), len(d), "páginas,", len(t), "letras")
        if len(t) < 200 * len(d): print("   ¡Ojo! Casi no tiene texto: es imagen. Un cero aquí no dice nada; hay que leerlo a ojo o pasarle un lector de texto.")
        k = s.find(f); n = 0
        while k >= 0 and n < 3:
            print("   …" + t[max(0, k - 500):k + 600] + "…"); k = s.find(f, k + 1); n += 1
        if n == 0: print("   (la frase no sale en el texto del PDF)")
        time.sleep(1.5)
