"""Monta la web del árbol a partir de un fichero familia.json y una carpeta de imágenes.
Escribe datos.js y las miniaturas en img/. La página (index.html, estilo.css, app.js) no se toca.
La familia de ejemplo se monta en web/; la tuya, en mi-familia/web/, que no se sube al repositorio.

Uso:  python web/construir.py ejemplo            (carpeta con familia.json e imagenes/)
      python web/construir.py mi-familia

Solo necesita Pillow:  pip install pillow
El formato de familia.json está explicado en web/LEEME.md."""
import datetime, html, json, math, os, re, shutil, sys, unicodedata
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
W = os.path.dirname(os.path.abspath(__file__))
ORIGEN = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(W, "..", "ejemplo"))
if not os.path.exists(os.path.join(ORIGEN, "familia.json")):
    sys.exit(f"No encuentro {os.path.join(ORIGEN, 'familia.json')}. La carpeta tiene que llevar familia.json e imagenes/: mira web/LEEME.md.")
F = json.load(open(os.path.join(ORIGEN, "familia.json"), encoding="utf-8"))
HOY = datetime.date.today().year
# La familia de ejemplo se monta aquí mismo. Cualquier otra, dentro de su propia carpeta (mi-familia/web),
# que no se sube al repositorio: así tus datos no acaban publicados por descuido.
SALIDA = W if os.path.basename(ORIGEN) == "ejemplo" else os.path.join(ORIGEN, "web")
os.makedirs(os.path.join(SALIDA, "img"), exist_ok=True)
if SALIDA != W:
    for f in ("index.html", "estilo.css", "app.js"): shutil.copyfile(os.path.join(W, f), os.path.join(SALIDA, f))
    shutil.copytree(os.path.join(W, "fuentes"), os.path.join(SALIDA, "fuentes"), dirs_exist_ok=True)


def slug(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def texto_a_html(s):
    """Texto llano a HTML: escapa, *cursiva*, **negrita** y enlaces sueltos."""
    s = html.escape(s or "")
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return re.sub(r"(https?://[^\s<]+)", r'<a target="_blank" rel="noopener" href="\1">\1</a>', s)


# ---------- Personas ----------
# El número de cada persona es su sitio en el árbol: 1 es quien está en el centro,
# 2 su padre y 3 su madre; el padre de la persona n es 2n y la madre 2n+1.
ENTRADA = {int(p["id"]): p for p in F["personas"]}
assert 1 in ENTRADA, "Falta la persona 1, la que va en el centro del árbol"


def como_vivo(p):
    """Sin muerte conocida y nacido hace menos de cien años (o sin fecha): se trata como vivo."""
    if p.get("vivo") is not None: return bool(p["vivo"])
    if p.get("muerte"): return False
    return not p.get("nacimiento") or p["nacimiento"] > HOY - 100


def rama_de(i):
    """Un color por cada abuelo de la persona 1: sus antepasados heredan el color."""
    if ENTRADA[i].get("rama"): return ENTRADA[i]["rama"]
    if i == 1: return ""
    j = i
    while j > 7: j //= 2
    return {2: "r1", 3: "r3", 4: "r1", 5: "r2", 6: "r3", 7: "r4"}[j]


def corto_de(i, p):
    """De la quinta generación para atrás las celdas son estrechas: nombre y primer apellido."""
    if p.get("corto") or i < 32: return p.get("corto", "")
    m = re.match(r"(\S+) ((?:del?|de la|de los) )?(\S+)", p["nombre"])
    return m.group(0) if m and m.group(0) != p["nombre"] else ""


RAMAS = F.get("ramas") or {f"r{k - 3}": ENTRADA[k]["nombre"].split()[-2 if len(ENTRADA[k]["nombre"].split()) > 2 else -1]
                           for k in (4, 5, 6, 7) if k in ENTRADA}
VIVOS = {i for i, p in ENTRADA.items() if como_vivo(p)}
PERS = []
for i, p in sorted(ENTRADA.items()):
    vivo = i in VIVOS
    dato = p.get("dato") or "–".join(str(x) for x in (p.get("nacimiento"), p.get("muerte")) if x)
    PERS.append(dict(
        id=str(i), n=p["nombre"], c=corto_de(i, p), dato="" if vivo else dato, seg=p.get("seguridad", "s"),
        padre=str(2 * i) if 2 * i in ENTRADA else None, madre=str(2 * i + 1) if 2 * i + 1 in ENTRADA else None,
        of="" if vivo else p.get("oficio", ""),
        bio="De los vivos, aquí solo va el nombre." if vivo else p.get("bio", ""),
        mas="" if vivo else p.get("mas", ""), rama=rama_de(i), arbol=True, h=[],
        herm=[h.split(",")[0] if vivo else h for h in p.get("hermanos", [])]))
POR_ID = {p["id"]: p for p in PERS}


def ids(lista):
    return [str(x) for x in lista or [] if str(x) in POR_ID]


AVISOS = []


def hay_vivos(lista):
    """¿Alguna de estas personas se trata como viva?"""
    return any(str(x).isdigit() and int(x) in VIVOS for x in lista or [])


# ---------- Documentos ----------
DOCS, DOC = [], {}
for d in F.get("documentos", []):
    if hay_vivos(d.get("personas")): AVISOS.append(f"El documento «{d['titulo']}» nombra a una persona viva: no la enlazo, pero revisa su título, su pie y la imagen.")
    ruta = os.path.join(ORIGEN, "imagenes", d["archivo"])
    im = Image.open(ruta)
    base = slug(os.path.splitext(d["archivo"])[0])[:80]
    grande, mini = f"img/{base}.webp", f"img/{base}-m.webp"
    g = im.convert("RGB"); g.thumbnail((2200, 2800)); g.save(os.path.join(SALIDA, grande), "WEBP", quality=84)
    m = im.convert("RGB"); m.thumbnail((760, 1000)); m.save(os.path.join(SALIDA, mini), "WEBP", quality=80)
    e = dict(id=d["id"], t=d["titulo"], pie=d.get("pie", ""), anio=d.get("anio"), lugar=d.get("lugar", ""),
             personas=[x for x in ids(d.get("personas")) if int(x) not in VIVOS], historia=None,
             credito=d.get("credito", ""), grupo="", tipo=d.get("tipo", "impreso"), f=grande, m=mini, w=im.size[0], h=im.size[1])
    DOCS.append(e); DOC[e["id"]] = e

# ---------- Historias ----------
CAPS, HIST = [], []
for n, c in enumerate(F.get("capitulos", []), 1):
    cap = dict(n=n, t=c["titulo"], corto=c.get("corto", c["titulo"]), pano="", cuando=c.get("cuando", ""), donde=c.get("donde", ""), historias=[], html="")
    for h in c.get("historias", []):
        sl = slug(h["titulo"])
        parrafos = [x.strip() for x in re.split(r"\n\s*\n", h.get("texto", "")) if x.strip()]
        cuerpo = "".join(f"<p>{texto_a_html(x)}</p>" for x in parrafos)
        for k in h.get("documentos", []):
            d = DOC[k]; d["historia"] = d["historia"] or sl
            pie = f"<figcaption>{texto_a_html(d['pie'])}</figcaption>" if d["pie"] else ""
            cuerpo += f'<figure class="lam" data-doc="{k}"><img loading="lazy" src="{d["m"]}" width="{d["w"]}" height="{d["h"]}" alt="{html.escape(d["t"])}">{pie}</figure>'
        if hay_vivos(h.get("personas")): AVISOS.append(f"La historia «{h['titulo']}» nombra a una persona viva: no la enlazo, pero revisa el texto.")
        quienes = [q for q in ids(h.get("personas")) if int(q) not in VIVOS]
        anio = re.search(r"(1[5-9]\d\d|20\d\d)", h.get("cuando", ""))
        HIST.append(dict(id=sl, t=h["titulo"], cap=n, a=h.get("cuando", ""), l=h.get("lugar", ""), p=quienes,
                         y=int(anio.group(1)) if anio else 0, d=h.get("resumen") or (parrafos[0][:180] if parrafos else ""),
                         html=cuerpo, docs=list(h.get("documentos", [])), texto=" ".join(parrafos)[:6000]))
        cap["historias"].append(sl)
        for q in quienes: POR_ID[q]["h"].append(sl)
    CAPS.append(cap)
sueltos = [d["id"] for d in DOCS if not d["historia"]]
GRUPOS = [dict(id="otros", t="Más documentos", intro="", docs=sueltos)]

# ---------- Acontecimientos ----------
EV = []
for k, x in enumerate(F.get("eventos", []), 1):
    if hay_vivos(x.get("personas")):
        AVISOS.append(f"Acontecimiento de {x.get('fecha') or x.get('anio')}: es de una persona viva y no se publica."); continue
    EV.append(dict(id=f"e{k:03d}", f=x.get("fecha", ""), y=x.get("anio") or 0, tx=texto_a_html(x["texto"]),
                   p=[q for q in ids(x.get("personas")) if int(q) not in VIVOS], l=x.get("lugares", []),
                   u=x.get("enlaces", []), fu=texto_a_html(x.get("fuente", "")), dud=bool(x.get("dudoso"))))
EV.sort(key=lambda e: e["y"])

# ---------- Mapa ----------
L = [l for l in F.get("lugares", []) if l.get("lat") is not None]
lats, lons = [l["lat"] for l in L] or [40.4], [l["lon"] for l in L] or [-3.7]
margen = max(0.45, (max(lats) - min(lats)) * 0.35, (max(lons) - min(lons)) * 0.35)
LAT0, LAT1, LON0, LON1 = min(lats) - margen, max(lats) + margen, min(lons) - margen, max(lons) + margen
K = math.cos(math.radians((LAT0 + LAT1) / 2)); S = 1000


def xy(lat, lon):
    return round((lon - LON0) * K * S, 1), round((LAT1 - lat) * S, 1)


BORDES, ROTULOS = [], []
for f in json.load(open(os.path.join(W, "provincias.geojson"), encoding="utf-8"))["features"]:
    g = f["geometry"]; polis = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    mayor = max((p[0] for p in polis), key=len)
    for poli in polis:
        an = poli[0]
        if len(an) < 12 or max(q[1] for q in an) < 35.5: continue   # islotes y Canarias, fuera
        BORDES.append("M" + " L".join("%d %d" % xy(q[1], q[0]) for q in an) + "Z")
    cx, cy = sum(q[0] for q in mayor) / len(mayor), sum(q[1] for q in mayor) / len(mayor)
    if LON0 - 0.3 < cx < LON1 + 0.3 and LAT0 - 0.3 < cy < LAT1 + 0.3:
        x, y = xy(cy, cx); ROTULOS.append(dict(t=f["properties"]["name_es"].upper(), x=x, y=y))
LUG = []
for l in F.get("lugares", []):
    n = l["nombre"]
    e = dict(id=slug(n), n=n, t=l.get("texto", ""), cuando=l.get("cuando", ""), pano="",
             nac=[str(i) for i, p in sorted(ENTRADA.items()) if p.get("nace_en") == n and i not in VIVOS],
             bodas=[dict(a=str(b.get("anio", "")), p=ids(b["personas"])) for b in F.get("bodas", []) if b.get("lugar") == n and not hay_vivos(b["personas"])])
    if l.get("lat") is not None: e["x"], e["y"] = xy(l["lat"], l["lon"])
    if l.get("foto"): e["foto"] = l["foto"]
    LUG.append(e)
MAPA = dict(w=round((LON1 - LON0) * K * S), h=round((LAT1 - LAT0) * S), rios=[], bordes=" ".join(BORDES), frontera="", rotulos=ROTULOS)

falta = F.get("falta", [])
FALTA = "<ol>" + "".join(f"<li>{texto_a_html(x)}</li>" for x in falta) + "</ol>" if falta else ""
D = dict(titulo=F["titulo"], raiz="1", entrada=F.get("entrada", ""), portadilla=F.get("portadilla"), personas=PERS, ramas=RAMAS,
         capitulos=CAPS, historias=HIST, eventos=EV, docs=DOCS, grupos=GRUPOS, lugares=LUG, mapa=MAPA, falta=FALTA,
         album=F.get("album"), museos=F.get("museos", []), once=F.get("once"))
salida = os.path.join(SALIDA, "datos.js")
open(salida, "w", encoding="utf-8", newline="\n").write("window.D=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\n")
sin_sitio = [l["nombre"] for l in F.get("lugares", []) if l.get("lat") is None]
if sin_sitio: AVISOS.append("Sin coordenadas, no salen en el mapa: " + ", ".join(sin_sitio) + ". Añade lat y lon en familia.json (se copian de cualquier mapa, con clic derecho sobre el pueblo).")
for a in AVISOS: print("AVISO:", a)
print(f"{len(PERS)} personas ({len(VIVOS)} tratadas como vivas) · {len(HIST)} historias · {len(EV)} acontecimientos · {len(DOCS)} documentos · {len(LUG)} lugares")
print("datos.js:", os.path.getsize(salida) // 1024, "KB ·", "ábrela con:  python -m http.server --directory", SALIDA)
