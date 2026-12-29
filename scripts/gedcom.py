"""Entra y sale de GEDCOM, el formato que usan Gramps, MyHeritage, Ancestry, FamilySearch y casi todas las aplicaciones de árboles.

  python scripts/gedcom.py importar ARBOL.ged CARPETA ["nombre de la persona del centro"]
      Lee tu árbol y escribe CARPETA/familia.json con los antepasados directos de esa persona y sus hermanos.
      Sin nombre, toma a la primera persona del fichero. Lo que venga de un GEDCOM entra como «pista»:
      es lo que dice un árbol, no un papel. Se sube a «con papel» cuando lo compruebes.

  python scripts/gedcom.py exportar CARPETA SALIDA.ged
      Escribe un GEDCOM 5.5.1 con las personas de CARPETA/familia.json: nombre, años, pueblo de nacimiento, oficio y quién es
      hijo de quién. De los vivos solo va el nombre. NO lleva biografías, bodas, documentos, acontecimientos ni historias:
      eso se queda en familia.json, que es el original.
      Los vínculos probables y las pistas llevan una nota que lo dice, para que no se pierda al pasar a otra aplicación.

Solo lee GEDCOM en UTF-8 (es lo que exportan hoy todas las aplicaciones). Sin dependencias."""
import datetime, json, os, re, sys

HOY = datetime.date.today().year


def anio(s):
    m = re.search(r"(1[0-9]\d\d|20\d\d)", s or "")
    return int(m.group(1)) if m else None


def lee(fichero):
    """Devuelve personas y familias de un GEDCOM, cada una con sus etiquetas."""
    datos = open(fichero, "rb").read()
    if datos[:2] in (b"\xff\xfe", b"\xfe\xff"): sys.exit("Este GEDCOM está en UTF-16. Expórtalo en UTF-8.")
    texto = datos.decode("utf-8-sig", "replace")
    if re.search(r"^1 CHAR (ANSEL|ANSI)", texto, re.M): print("Aviso: el fichero dice que no está en UTF-8. Las tildes pueden salir mal: expórtalo en UTF-8.")
    reg, actual, sub = {}, None, None
    for linea in texto.splitlines():
        m = re.match(r"\s*(\d+)\s+(@[^@]+@)?\s*(\S+)\s?(.*)", linea)
        if not m: continue
        nivel, ref, etiqueta, valor = int(m.group(1)), m.group(2), m.group(3), m.group(4).strip()
        if nivel == 0:
            actual = reg.setdefault(ref, {"tipo": etiqueta, "FAMS": [], "CHIL": []}) if ref else None; sub = None
        elif actual is not None and nivel == 1:
            sub = etiqueta
            if etiqueta in ("FAMS", "CHIL"): actual[etiqueta].append(valor)
            elif etiqueta not in actual: actual[etiqueta] = valor
        elif actual is not None and nivel == 2 and sub in ("BIRT", "DEAT", "CHR", "BURI") and etiqueta in ("DATE", "PLAC"):
            actual.setdefault(f"{sub}.{etiqueta}", valor)
    return reg


def nombre(p):
    return re.sub(r"\s+", " ", (p.get("NAME") or "¿?").replace("/", " ")).strip()


def importar(fichero, carpeta, quien=None):
    reg = lee(fichero)
    gente = {k: v for k, v in reg.items() if v["tipo"] == "INDI"}
    if not gente: sys.exit("No he encontrado personas en el fichero.")
    if quien:
        q = quien.lower(); cand = [k for k, v in gente.items() if q in nombre(v).lower()]
        if len(cand) != 1: sys.exit(f"«{quien}» coincide con {len(cand)} personas: " + "; ".join(nombre(gente[k]) for k in cand[:12]))
        raiz = cand[0]
    else: raiz = next(iter(gente))
    personas, lugares, cola = [], {}, [(1, raiz)]
    while cola:
        n, ref = cola.pop(0); p = gente[ref]
        nac = anio(p.get("BIRT.DATE") or p.get("CHR.DATE")); mue = anio(p.get("DEAT.DATE") or p.get("BURI.DATE"))
        pueblo = (p.get("BIRT.PLAC") or p.get("CHR.PLAC") or "").split(",")[0].strip()
        e = {"id": n, "nombre": nombre(p)}
        if nac: e["nacimiento"] = nac
        if mue: e["muerte"] = mue
        elif "DEAT" in p or "BURI" in p: e["vivo"] = False
        if pueblo: e["nace_en"] = pueblo; lugares.setdefault(pueblo, {"nombre": pueblo, "lat": None, "lon": None})
        if p.get("OCCU"): e["oficio"] = p["OCCU"]
        if n > 1: e["seguridad"] = "h"
        fam = reg.get(p.get("FAMC") or "", {})
        herm = [nombre(gente[h]) for h in fam.get("CHIL", []) if h != ref and h in gente]
        if herm: e["hermanos"] = herm
        personas.append(e)
        for k, papel in ((2 * n, "HUSB"), (2 * n + 1, "WIFE")):
            if fam.get(papel) in gente: cola.append((k, fam[papel]))
    personas.sort(key=lambda x: x["id"])
    os.makedirs(os.path.join(carpeta, "imagenes"), exist_ok=True)
    salida = os.path.join(carpeta, "familia.json")
    if os.path.exists(salida): sys.exit(f"{salida} ya existe y no lo piso. Bórralo o elige otra carpeta.")
    apellidos = personas[0]["nombre"].split()[1:] or [personas[0]["nombre"]]
    F = {"titulo": "Los " + " ".join(apellidos), "entrada": "", "personas": personas, "bodas": [], "lugares": list(lugares.values()),
         "documentos": [], "eventos": [], "capitulos": [], "falta": []}
    json.dump(F, open(salida, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    gens = max(p["id"] for p in personas).bit_length() - 1
    print(f"{len(personas)} antepasados directos de {personas[0]['nombre']}, {gens} generaciones atrás → {salida}")
    print("Todos entran como «pista»: es lo que dice el árbol. Falta comprobar cada vínculo con su papel.")
    if lugares: print(f"A los {len(lugares)} lugares les faltan las coordenadas (lat, lon) para salir en el mapa.")


def exportar(carpeta, salida):
    F = json.load(open(os.path.join(carpeta, "familia.json"), encoding="utf-8"))
    P = {int(p["id"]): p for p in F["personas"]}

    def vivo(p):
        if p.get("vivo") is not None: return bool(p["vivo"])
        if p.get("muerte"): return False
        return not p.get("nacimiento") or p["nacimiento"] > HOY - 100

    L = ["0 HEAD", "1 SOUR arbol-genealogico", "1 GEDC", "2 VERS 5.5.1", "2 FORM LINEAGE-LINKED", "1 CHAR UTF-8", "1 LANG Spanish"]
    for i, p in sorted(P.items()):
        partes = p["nombre"].split(); pila = partes[0] if partes else "¿?"; apell = " ".join(partes[1:])
        L += [f"0 @I{i}@ INDI", f"1 NAME {pila} /{apell}/"]
        if i > 1: L.append("1 SEX " + ("M" if i % 2 == 0 else "F"))
        if not vivo(p):
            if p.get("nacimiento"):
                L += ["1 BIRT", f"2 DATE {p['nacimiento']}"]
                if p.get("nace_en"): L.append(f"2 PLAC {p['nace_en']}")
            L += ["1 DEAT", f"2 DATE {p['muerte']}"] if p.get("muerte") else ["1 DEAT Y"]
            if p.get("oficio"): L.append(f"1 OCCU {p['oficio']}")
            if p.get("seguridad") == "p": L.append("1 NOTE Vínculo probable: falta el papel que lo una a su hijo.")
            if p.get("seguridad") == "h": L.append("1 NOTE Pista sin comprobar: lo dice la familia o un árbol ajeno.")
        if 2 * i in P or 2 * i + 1 in P: L.append(f"1 FAMC @F{i}@")
        if i > 1: L.append(f"1 FAMS @F{i // 2}@")
    for i in sorted(P):
        if 2 * i in P or 2 * i + 1 in P:
            L.append(f"0 @F{i}@ FAM")
            if 2 * i in P: L.append(f"1 HUSB @I{2 * i}@")
            if 2 * i + 1 in P: L.append(f"1 WIFE @I{2 * i + 1}@")
            L.append(f"1 CHIL @I{i}@")
    L.append("0 TRLR")
    open(salida, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    print(f"{len(P)} personas → {salida} (de los vivos, solo el nombre)")
    print("Solo van las personas y sus vínculos. Biografías, bodas, documentos, acontecimientos e historias se quedan en familia.json.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "importar": importar(a[1], a[2], a[3] if len(a) > 3 else None)
    elif len(a) == 3 and a[0] == "exportar": exportar(a[1], a[2])
    else: sys.exit(__doc__)
