"""Dibuja los documentos de la familia de ejemplo. Son inventados y llevan la marca «EJEMPLO» encima,
para que nadie los tome por papeles de archivo. Uso: python ejemplo/crear_imagenes.py"""
import os, random, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagenes")
os.makedirs(AQUI, exist_ok=True)
random.seed(7)


def letra(nombres, cuerpo):
    for n in nombres:
        for carpeta in ("C:/Windows/Fonts/", "/usr/share/fonts/truetype/dejavu/", "/Library/Fonts/", ""):
            try: return ImageFont.truetype(carpeta + n, cuerpo)
            except OSError: pass
    return ImageFont.load_default()


IMPRENTA = ["georgia.ttf", "times.ttf", "DejaVuSerif.ttf"]
NEGRA = ["georgiab.ttf", "timesbd.ttf", "DejaVuSerif-Bold.ttf"]
MANO = ["segoesc.ttf", "Inkfree.ttf", "georgiai.ttf", "DejaVuSerif-Italic.ttf"]


def papel(w, h, tono=(236, 226, 203)):
    im = Image.new("RGB", (w, h), tono); px = im.load()
    for _ in range(w * h // 9):
        x, y = random.randrange(w), random.randrange(h); d = random.randint(-9, 6)
        px[x, y] = tuple(max(0, min(255, c + d)) for c in px[x, y])
    return im.filter(ImageFilter.GaussianBlur(0.6))


def marca(im):
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    f = letra(NEGRA, im.size[0] // 9); t = "EJEMPLO"
    a, b, c, e = d.textbbox((0, 0), t, font=f)
    d.text(((im.size[0] - (c - a)) / 2, (im.size[1] - (e - b)) / 2), t, font=f, fill=(150, 40, 30, 46))
    return Image.alpha_composite(im.convert("RGBA"), capa.rotate(24, resample=Image.BICUBIC)).convert("RGB")


def parrafo(d, x, y, texto, f, ancho, tinta, salto):
    for linea in textwrap.wrap(texto, ancho):
        d.text((x, y), linea, font=f, fill=tinta); y += salto
    return y


def manuscrito(nombre, margen, lineas):
    im = papel(1300, 1750, (228, 214, 186)); d = ImageDraw.Draw(im); tinta = (58, 42, 30)
    f, fm = letra(MANO, 40), letra(MANO, 34)
    y = 150
    for t in margen: d.text((60, y), t, font=fm, fill=tinta); y += 58
    y = 150
    for t in lineas: y = parrafo(d, 400, y, t, f, 34, tinta, 68) + 26
    d.line((370, 110, 370, 1650), fill=(150, 130, 105), width=2)
    marca(im).save(os.path.join(AQUI, nombre), quality=88)


def impreso(nombre, cabecera, fecha, titular, columnas, tono=(232, 224, 205)):
    im = papel(1400, 1700, tono); d = ImageDraw.Draw(im); tinta = (40, 36, 32)
    d.text((80, 70), cabecera, font=letra(NEGRA, 64), fill=tinta)
    d.line((80, 165, 1320, 165), fill=tinta, width=5); d.line((80, 176, 1320, 176), fill=tinta, width=1)
    d.text((80, 192), fecha, font=letra(IMPRENTA, 28), fill=tinta)
    d.line((80, 240, 1320, 240), fill=tinta, width=1)
    d.text((80, 275), titular, font=letra(NEGRA, 42), fill=tinta)
    f = letra(IMPRENTA, 29)
    for k, col in enumerate(columnas):
        y = 370
        for t in col: y = parrafo(d, 80 + k * 640, y, t, f, 40, tinta, 42) + 20
    d.line((700, 370, 700, 1600), fill=(120, 110, 100), width=1)
    marca(im).save(os.path.join(AQUI, nombre), quality=88)


manuscrito("bautismo-1861.jpg", ["Gregorio", "Cifuentes", "Marín", "", "n.º 41"], [
    "En la ciudad de Sigüenza, a doce días del mes de marzo de mil ochocientos sesenta y uno, yo el infrascrito cura bauticé solemnemente a un niño que nació el día diez.",
    "Púsele por nombre Gregorio. Hijo legítimo de Manuel Cifuentes, labrador, natural de Atienza, y de Josefa Marín, natural de esta ciudad.",
    "Abuelos paternos, Isidro Cifuentes y Ramona Laguna. Maternos, Pedro Marín y Tomasa Bravo.",
    "Fue su madrina Tomasa Bravo, a quien advertí el parentesco espiritual. Y para que conste lo firmo."])

manuscrito("padron-1920.jpg", ["Calle Mayor", "n.º 14", "", "hoja 23"], [
    "Cifuentes Marín, Gregorio. 59 años. Casado. Labrador. Natural de Sigüenza. Sabe leer y escribir.",
    "Lozano Esteban, Petra. 55 años. Casada. Sus labores. Natural de Medinaceli.",
    "Cifuentes Lozano, Eusebio. 27 años. Soltero. Maestro. Ausente en Jadraque.",
    "Cifuentes Lozano, Benigna. 22 años. Soltera. Sus labores."])

impreso("quintas-1882.jpg", "BOLETÍN OFICIAL", "de la provincia · Lunes 6 de febrero de 1882 · Núm. 16", "Alistamiento para el reemplazo", [
    ["Relación de los mozos comprendidos en el alistamiento de este año, con expresión de sus padres.",
     "38. Gregorio Cifuentes Marín, hijo de Manuel y de Josefa, natural de Sigüenza. Talla: 1,640. Alegó ser hijo de padre sexagenario.",
     "39. Lucas Cortés Barrio, hijo de Juan y de Antonia."],
    ["Los interesados podrán reclamar ante el Ayuntamiento en el plazo de diez días.",
     "Lo que se hace público para conocimiento de los mozos y de sus familias.",
     "Sigüenza, 2 de febrero de 1882. El alcalde."]])

impreso("escalafon-1920.jpg", "GACETA", "Escalafón del Magisterio · 1920", "Maestros de la provincia", [
    ["Núm. 2.318. D. Eusebio Cifuentes Lozano. Nació el 4 de mayo de 1893. Ingresó por oposición en 1915. Escuela de niños de Jadraque.",
     "Núm. 2.319. D. Hilario Montes Rey. Nació el 9 de enero de 1891."],
    ["Los escalafones dan la fecha de nacimiento, el año de ingreso y la escuela de cada maestro.",
     "Con el número de escalafón se sigue al mismo maestro de un año a otro, aunque el nombre esté mal leído."]], (228, 222, 208))

impreso("esquela-1961.jpg", "EL DIARIO", "Jueves 16 de noviembre de 1961", "† Don Eusebio Cifuentes Lozano", [
    ["Maestro nacional jubilado. Falleció en Guadalajara el día 14 de noviembre de 1961, a los 68 años de edad.",
     "Su esposa, doña Vicenta Ruiz Ortega; su hijo, Tomás; hija política, Carmen Molina; su hermana, Benigna; nietos y demás familia."],
    ["Ruegan una oración por su alma.",
     "Una esquela nombra a la familia entera: cónyuge, hijos, yernos, nueras y hermanos, con sus apellidos de casados."]], (238, 234, 224))
print(sorted(os.listdir(AQUI)))
