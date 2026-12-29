"""Dibuja los documentos de la familia de ejemplo. Son inventados y llevan un sello que lo dice,
para que nadie los tome por papeles de archivo. Uso: python ejemplo/crear_imagenes.py
Usa tipografías de Windows; en otro sistema cae en las que encuentre."""
import os, random, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagenes")
os.makedirs(AQUI, exist_ok=True)


def letra(nombres, cuerpo):
    for n in nombres:
        for carpeta in ("C:/Windows/Fonts/", "/usr/share/fonts/truetype/dejavu/", "/Library/Fonts/", ""):
            try: return ImageFont.truetype(carpeta + n, cuerpo)
            except OSError: pass
    return ImageFont.load_default()


IMPRENTA = ["BOD_R.TTF", "georgia.ttf", "times.ttf", "DejaVuSerif.ttf"]
NEGRA = ["BOD_B.TTF", "georgiab.ttf", "timesbd.ttf", "DejaVuSerif-Bold.ttf"]
CURSIVA = ["georgiai.ttf", "timesi.ttf", "DejaVuSerif-Italic.ttf"]
CABECERA = ["OLDENGL.TTF", "BOD_B.TTF", "georgiab.ttf", "DejaVuSerif-Bold.ttf"]
PLUMA = ["segoesc.ttf", "LHANDW.TTF", "georgiai.ttf", "DejaVuSerif-Italic.ttf"]        # letra del siglo XIX y XX
PLUMILLA = ["Inkfree.ttf", "segoesc.ttf", "georgiai.ttf", "DejaVuSerif-Italic.ttf"]    # letra rápida de oficina
ANTIGUA = ["VIVALDII.TTF", "MTCORSVA.TTF", "segoesc.ttf", "DejaVuSerif-Italic.ttf"]    # letra del siglo XVIII


def papel(w, h, tono=(233, 222, 196), semilla=1):
    """Papel viejo: grano, manchas, bordes oscurecidos y un doblez."""
    r = random.Random(semilla)
    im = Image.new("RGB", (w, h), tono)
    grano = Image.effect_noise((w, h), 14).convert("RGB")
    im = ImageChops.multiply(im, Image.blend(Image.new("RGB", (w, h), (255, 255, 255)), grano, 0.16))
    manchas = Image.new("L", (w, h), 0); d = ImageDraw.Draw(manchas)
    for _ in range(9):
        x, y, a = r.randrange(w), r.randrange(h), r.randrange(w // 10, w // 3)
        d.ellipse((x - a, y - a // 2, x + a, y + a // 2), fill=r.randrange(14, 38))
    manchas = manchas.filter(ImageFilter.GaussianBlur(w // 14))
    im = Image.composite(Image.new("RGB", (w, h), tuple(int(c * 0.82) for c in tono)), im, manchas)
    borde = Image.new("L", (w, h), 0); d = ImageDraw.Draw(borde)
    d.rectangle((0, 0, w, h), outline=150, width=w // 22)
    borde = borde.filter(ImageFilter.GaussianBlur(w // 18))
    im = Image.composite(Image.new("RGB", (w, h), (120, 96, 62)), im, borde.point(lambda v: int(v * 0.55)))
    d = ImageDraw.Draw(im, "RGBA")
    y = int(h * 0.52); d.line((0, y, w, y), fill=(90, 70, 40, 38), width=3); d.line((0, y + 3, w, y + 3), fill=(255, 250, 235, 60), width=2)
    return im


def sello(im, texto="EJEMPLO · DOCUMENTO INVENTADO"):
    """Sello de tinta roja, girado, en una esquina: se ve siempre y no tapa el texto."""
    f = letra(NEGRA, max(20, im.size[0] // 46))
    a, b, c, e = ImageDraw.Draw(im).textbbox((0, 0), texto, font=f); w, h = c - a + 44, e - b + 36
    capa = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rounded_rectangle((3, 3, w - 3, h - 3), radius=10, outline=(168, 38, 30, 190), width=4)
    d.text((22, 14 - b), texto, font=f, fill=(168, 38, 30, 200))
    capa = capa.rotate(-7, expand=True, resample=Image.BICUBIC)
    im = im.convert("RGBA"); im.alpha_composite(capa, (im.size[0] - capa.size[0] - im.size[0] // 22, im.size[1] - capa.size[1] - im.size[1] // 26))
    return im.convert("RGB")


def acaba(im, nombre):
    im = sello(im).filter(ImageFilter.GaussianBlur(0.5))
    im.save(os.path.join(AQUI, nombre), quality=90)


def a_mano(d, x, y, texto, f, tinta, r, tiembla=3):
    """Escribe palabra a palabra, con la tinta y la línea un poco irregulares."""
    for palabra in texto.split(" "):
        v = r.randrange(-12, 24); t = tuple(max(0, min(255, c + v)) for c in tinta)
        d.text((x, y + r.randrange(-tiembla, tiembla + 1)), palabra, font=f, fill=t)
        x += d.textlength(palabra + " ", font=f)
    return x


def parrafo_a_mano(d, x, y, texto, f, ancho_px, tinta, salto, r, sangria=0):
    linea, primero = [], True
    for palabra in texto.split(" "):
        if d.textlength(" ".join(linea + [palabra]), font=f) > ancho_px - (sangria if primero else 0) and linea:
            a_mano(d, x + (sangria if primero else 0), y, " ".join(linea), f, tinta, r); y += salto; linea, primero = [], False
        linea.append(palabra)
    if linea: a_mano(d, x + (sangria if primero else 0), y, " ".join(linea), f, tinta, r); y += salto
    return y


def parrafo(d, x, y, texto, f, ancho_px, tinta, salto, centro=False):
    linea = []
    def pinta(l, y):
        s = " ".join(l); d.text((x + (ancho_px - d.textlength(s, font=f)) / 2 if centro else x, y), s, font=f, fill=tinta)
    for palabra in texto.split(" "):
        if d.textlength(" ".join(linea + [palabra]), font=f) > ancho_px and linea: pinta(linea, y); y += salto; linea = []
        linea.append(palabra)
    if linea: pinta(linea, y); y += salto
    return y


# ---------- Padrón de 1920: impreso con casillas, rellenado a mano ----------
def padron():
    W, H = 2000, 1500; im = papel(W, H, (232, 222, 198), 3); d = ImageDraw.Draw(im); r = random.Random(11)
    negro, tinta = (52, 46, 40), (40, 44, 92)
    d.text((W / 2, 96), "PADRÓN MUNICIPAL DE HABITANTES", font=letra(NEGRA, 62), fill=negro, anchor="mm")
    d.text((W / 2, 164), "formado en cumplimiento de la Ley, con referencia al 31 de diciembre de 1920", font=letra(CURSIVA, 30), fill=negro, anchor="mm")
    f, fm = letra(IMPRENTA, 30), letra(PLUMILLA, 46)
    d.text((110, 236), "Calle de", font=f, fill=negro); a_mano(d, 240, 216, "Mayor", fm, tinta, r)
    d.line((232, 270, 760, 270), fill=negro, width=2)
    d.text((800, 236), "núm.", font=f, fill=negro); a_mano(d, 890, 216, "14", fm, tinta, r); d.line((876, 270, 1010, 270), fill=negro, width=2)
    d.text((1060, 236), "Distrito", font=f, fill=negro); a_mano(d, 1190, 216, "2.º", fm, tinta, r); d.line((1176, 270, 1330, 270), fill=negro, width=2)
    d.text((1560, 236), "Hoja", font=f, fill=negro); a_mano(d, 1650, 216, "23", fm, tinta, r); d.line((1636, 270, 1860, 270), fill=negro, width=2)
    cols = [("N.º", 110), ("NOMBRES Y APELLIDOS", 190), ("Edad", 820), ("Estado", 930), ("Profesión", 1110), ("Naturaleza", 1330), ("Lee y escribe", 1590), ("Observaciones", 1700)]
    fin = 1890; y0, alto = 330, 118
    filas = [("1", "Gregorio Cifuentes Marín", "59", "Casado", "Labrador", "Sigüenza", "Sí", "Cabeza"),
             ("2", "Petra Lozano Esteban", "55", "Casada", "Sus labores", "Medinaceli", "No", "Esposa"),
             ("3", "Eusebio Cifuentes Lozano", "27", "Soltero", "Maestro", "Sigüenza", "Sí", "Ausente"),
             ("4", "Benigna Cifuentes Lozano", "22", "Soltera", "Sus labores", "Sigüenza", "Sí", "Hija"),
             ("5", "Mariano Cifuentes Lozano", "19", "Soltero", "Jornalero", "Sigüenza", "Sí", "Hijo")]
    fc = letra(NEGRA, 23)
    d.rectangle((cols[0][1] - 12, y0, fin, y0 + 74), outline=negro, width=3)
    for i, (t, x) in enumerate(cols):
        ancho = (cols[i + 1][1] if i + 1 < len(cols) else fin + 12) - x - 22
        parrafo(d, x, y0 + (12 if d.textlength(t, font=fc) > ancho else 24), t, fc, ancho, negro, 26)
    for k in range(len(filas) + 3):
        y = y0 + 74 + k * alto; d.line((cols[0][1] - 12, y + alto, fin, y + alto), fill=negro, width=2)
        if k < len(filas):
            for (t, x), v in zip(cols, filas[k]):
                a_mano(d, x, y + 26 + (r.randrange(-4, 5)), v, letra(PLUMILLA, 36 if len(v) > 9 else 46), tinta, r)
    yfin = y0 + 74 + (len(filas) + 3) * alto
    for t, x in cols: d.line((x - 12, y0, x - 12, yfin), fill=negro, width=2)
    d.line((fin, y0, fin, yfin), fill=negro, width=2)
    a_mano(d, 1700, y0 + 74 + 2 * alto + 70, "en Jadraque", letra(PLUMILLA, 32), tinta, r)
    d.text((110, yfin + 46), "El cabeza de familia,", font=letra(CURSIVA, 30), fill=negro)
    a_mano(d, 420, yfin + 30, "Gregorio Cifuentes", letra(PLUMA, 50), tinta, r)
    acaba(im.rotate(-0.6, resample=Image.BICUBIC, fillcolor=(120, 100, 70)), "padron-1920.jpg")


# ---------- Manuscritos ----------
def manuscrito(nombre, fuente, cuerpo, tinta, margen, lineas, semilla, tono=(228, 214, 186), salto=1.72, w=1500, h=2000):
    im = papel(w, h, tono, semilla); d = ImageDraw.Draw(im); r = random.Random(semilla)
    f, fm = letra(fuente, cuerpo), letra(fuente, int(cuerpo * 0.86))
    x0 = 430 if margen else 150
    if margen:
        y = 190
        for t in margen: a_mano(d, 70, y, t, fm, tinta, r); y += int(cuerpo * 1.5)
        d.line((x0 - 44, 130, x0 - 44, h - 170), fill=(150, 128, 100), width=2)
    y = 180
    for t in lineas: y = parrafo_a_mano(d, x0, y, t, f, w - x0 - 130, tinta, int(cuerpo * salto), r, sangria=70) + int(cuerpo * 0.5)
    acaba(im.rotate(0.5, resample=Image.BICUBIC, fillcolor=(120, 100, 70)), nombre)


# ---------- Impresos ----------
def periodico(nombre, cabecera, fecha, titular, columnas, semilla, tono=(232, 226, 208), gotica=True):
    W, H = 1500, 1900; im = papel(W, H, tono, semilla); d = ImageDraw.Draw(im); t = (38, 34, 30)
    d.text((W / 2, 130), cabecera, font=letra(CABECERA if gotica else NEGRA, 92 if gotica else 76), fill=t, anchor="mm")
    d.line((90, 208, W - 90, 208), fill=t, width=6); d.line((90, 220, W - 90, 220), fill=t, width=2)
    d.text((W / 2, 250), fecha, font=letra(CURSIVA, 30), fill=t, anchor="mm")
    d.line((90, 284, W - 90, 284), fill=t, width=2)
    d.text((W / 2, 350), titular, font=letra(NEGRA, 48), fill=t, anchor="mm")
    f = letra(IMPRENTA, 33); ancho = (W - 180 - 60) // 2
    for k, col in enumerate(columnas):
        y = 430
        for p in col: y = parrafo(d, 90 + k * (ancho + 60), y, p, f, ancho, t, 46) + 22
    d.line((W / 2, 430, W / 2, H - 200), fill=(110, 100, 90), width=2)
    acaba(im, nombre)


def esquela():
    W, H = 1500, 1500; im = papel(W, H, (236, 232, 220), 8); d = ImageDraw.Draw(im); t = (30, 28, 26)
    d.rectangle((110, 110, W - 110, H - 110), outline=t, width=26); d.rectangle((160, 160, W - 160, H - 160), outline=t, width=4)
    d.line((W / 2, 220, W / 2, 380), fill=t, width=22); d.line((W / 2 - 56, 270, W / 2 + 56, 270), fill=t, width=22)
    d.text((W / 2, 470), "EL SEÑOR", font=letra(IMPRENTA, 40), fill=t, anchor="mm")
    d.text((W / 2, 570), "Don Eusebio Cifuentes Lozano", font=letra(NEGRA, 78), fill=t, anchor="mm")
    d.text((W / 2, 660), "MAESTRO NACIONAL JUBILADO", font=letra(IMPRENTA, 38), fill=t, anchor="mm")
    y = parrafo(d, 250, 740, "Falleció en Guadalajara el día 14 de noviembre de 1961, a los 68 años de edad, después de recibir los Santos Sacramentos.", letra(IMPRENTA, 38), W - 500, t, 54, centro=True)
    d.text((W / 2, y + 40), "D. E. P.", font=letra(NEGRA, 50), fill=t, anchor="mm")
    y = parrafo(d, 250, y + 110, "Su esposa, doña Vicenta Ruiz Ortega; su hijo, Tomás; hija política, Carmen Molina; hermanos, Benigna y Mariano (ausente); nieto, Andrés, y demás familia,", letra(IMPRENTA, 36), W - 500, t, 52, centro=True)
    parrafo(d, 250, y + 26, "RUEGAN una oración por su alma.", letra(NEGRA, 38), W - 500, t, 52, centro=True)
    acaba(im, "esquela-1961.jpg")


def escalafon():
    W, H = 1700, 1500; im = papel(W, H, (230, 224, 208), 5); d = ImageDraw.Draw(im); t = (40, 36, 32)
    d.text((W / 2, 110), "ESCALAFÓN GENERAL DEL MAGISTERIO", font=letra(NEGRA, 60), fill=t, anchor="mm")
    d.text((W / 2, 180), "Maestros de las Escuelas nacionales · Situación en 1.º de enero de 1920 · Provincia de Guadalajara", font=letra(CURSIVA, 29), fill=t, anchor="mm")
    cols = [("Núm.", 100), ("NOMBRE Y APELLIDOS", 240), ("Nacimiento", 800), ("Ingreso", 1010), ("Escuela que sirve", 1170), ("Sueldo", 1500)]
    d.line((90, 240, W - 90, 240), fill=t, width=4); d.line((90, 300, W - 90, 300), fill=t, width=2)
    for c, x in cols: d.text((x, 254), c, font=letra(NEGRA, 26), fill=t)
    filas = [("2.316", "D. Hilario Montes Rey", "9 enero 1891", "1913", "Cogolludo, niños", "2.000"),
             ("2.317", "D. Cándido Barrio Sanz", "30 marzo 1892", "1914", "Brihuega, niños", "2.000"),
             ("2.318", "D. Eusebio Cifuentes Lozano", "4 mayo 1893", "1915", "Jadraque, niños", "2.000"),
             ("2.319", "D. Fermín Lope Ayuso", "12 julio 1893", "1915", "Atienza, niños", "2.000"),
             ("2.320", "D.ª Leoncia Abad Mínguez", "2 agosto 1893", "1916", "Sigüenza, niñas", "2.000"),
             ("2.321", "D. Segundo Garrido Olmo", "19 octubre 1893", "1916", "Molina, niños", "2.000"),
             ("2.322", "D.ª Aurea Pastor Gil", "7 enero 1894", "1916", "Pastrana, niñas", "2.000"),
             ("2.323", "D. Julián Recio Moreno", "25 febrero 1894", "1917", "Sacedón, niños", "1.500")]
    f, fb = letra(IMPRENTA, 34), letra(NEGRA, 34); y = 340
    for k, fila in enumerate(filas):
        if k == 2: d.rectangle((84, y - 12, W - 84, y + 62), fill=(214, 200, 150))
        for (c, x), v in zip(cols, fila): d.text((x, y), v, font=fb if k == 2 else f, fill=t)
        y += 96; d.line((90, y - 24, W - 90, y - 24), fill=(150, 140, 125), width=1)
    parrafo(d, 100, y + 30, "Las vacantes se proveerán por el orden riguroso de este Escalafón.", letra(CURSIVA, 30), W - 200, t, 42)
    acaba(im, "escalafon-1920.jpg")


padron(); esquela(); escalafon()

manuscrito("bautismo-1861.jpg", PLUMA, 50, (58, 40, 28), ["Gregorio", "Cifuentes", "Marín", "", "n.º 41"], [
    "En la ciudad de Sigüenza, a doce días del mes de marzo de mil ochocientos sesenta y uno, yo el infrascrito cura bauticé solemnemente a un niño que nació el día diez.",
    "Púsele por nombre Gregorio. Hijo legítimo de Manuel Cifuentes, labrador, natural de Atienza, y de Josefa Marín, natural de esta ciudad.",
    "Abuelos paternos, Isidro Cifuentes y Ramona Laguna, vecinos de Atienza. Maternos, Pedro Marín y Tomasa Bravo.",
    "Fue su madrina Tomasa Bravo, a quien advertí el parentesco espiritual. Y para que conste lo firmo."], 21)

manuscrito("catastro-1752.jpg", ANTIGUA, 66, (66, 44, 26), None, [
    "A la trigésima segunda pregunta dijeron que en esta villa hay catorce arrieros que trafican con sus recuas a los puertos y a la Corte.",
    "Francisco Cifuentes, de edad de treinta y dos años, con seis machos de arriería. Regúlanle de utilidad al año mil y quinientos reales de vellón.",
    "Tiene en su casa a su mujer, María Yagüe, y un hijo menor."], 31, (222, 204, 168), salto=1.5, h=1320)

periodico("quintas-1882.jpg", "Boletín Oficial", "de la provincia de Guadalajara · Lunes 6 de febrero de 1882 · Núm. 16", "Alistamiento para el reemplazo", [
    ["Relación de los mozos comprendidos en el alistamiento de este año, con expresión de sus padres.",
     "38. Gregorio Cifuentes Marín, hijo de Manuel y de Josefa, natural de Sigüenza. Talla: 1,640. Alegó ser hijo de padre sexagenario.",
     "39. Lucas Cortés Barrio, hijo de Juan y de Antonia. Talla: 1,592.",
     "40. Benito Garcés Olmo, hijo de Pío y de Celestina. Talla: 1,655."],
    ["Los interesados podrán reclamar ante el Ayuntamiento en el plazo de diez días.",
     "Lo que se hace público para conocimiento de los mozos y de sus familias.",
     "Sigüenza, 2 de febrero de 1882.", "El alcalde."]], 13)

periodico("ultramar-1898.jpg", "DIARIO OFICIAL", "del Ministerio de la Guerra · 23 de diciembre de 1898", "Fallecidos en el Ejército de Cuba", [
    ["Relación de los individuos de tropa fallecidos en los hospitales de la isla, con el pueblo de su naturaleza.",
     "Soldado Bonifacio Sanz Lucas, natural de Atienza (Guadalajara), hijo de Cipriano y de Dionisia. Falleció en el hospital de Santiago de Cuba el 4 de septiembre de 1898, de fiebres.",
     "Soldado Eugenio Pastor Rey, natural de Cifuentes (Guadalajara)."],
    ["Los alcaldes darán conocimiento a las familias.",
     "Las relaciones de fallecidos en Ultramar dan el pueblo y los padres de cada soldado: sirven para encontrar a quien la familia solo recuerda como «el que no volvió»."]], 17, gotica=False)
print(sorted(os.listdir(AQUI)))
