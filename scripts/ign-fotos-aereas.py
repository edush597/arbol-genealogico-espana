"""Baja la foto aérea de 1956-57 (vuelo americano), la de hoy y el plano antiguo de cualquier pueblo de España.
Son del Instituto Geográfico Nacional, gratis y con licencia CC BY 4.0: hay que citar «Instituto Geográfico Nacional».

Uso:  python ign-fotos-aereas.py CARPETA NOMBRE LONGITUD LATITUD [ANCHO_EN_METROS]
Ej.:  python ign-fotos-aereas.py fotos Siguenza -2.641 41.069 1200

Las coordenadas se copian de cualquier mapa (clic derecho sobre el pueblo). Sin dependencias."""
import math, os, sys, urllib.parse, urllib.request

CAPAS = {
    "1956": ("AMS_1956-1957", "wms/pnoa-historico"),
    "hoy": ("OI.OrthoimageCoverage", "wms-inspire/pnoa-ma"),
    "plano-antiguo": ("Minutas", "wms/minutas-cartograficas"),
}


def mercator(lon, lat):
    return lon * 20037508.34 / 180, math.log(math.tan((90 + lat) * math.pi / 360)) * 20037508.34 / math.pi


def pide(fichero, lon, lat, ancho_m, capa, servicio, w=1600, h=1200):
    k = 1 / math.cos(math.radians(lat)); x, y = mercator(lon, lat); dx = ancho_m * k / 2; dy = dx * h / w
    p = dict(SERVICE="WMS", VERSION="1.3.0", REQUEST="GetMap", LAYERS=capa, STYLES="", CRS="EPSG:3857",
             BBOX=f"{x - dx},{y - dy},{x + dx},{y + dy}", WIDTH=w, HEIGHT=h, FORMAT="image/jpeg")
    req = urllib.request.Request(f"https://www.ign.es/{servicio}?" + urllib.parse.urlencode(p), headers={"User-Agent": "arbol-genealogico (uso personal)"})
    datos = urllib.request.urlopen(req, timeout=120).read()
    if not datos.startswith(b"\xff\xd8"):   # el servicio contesta con un XML de error en lugar de una imagen
        print(fichero, "NO es una imagen:", datos[:200]); return
    open(fichero, "wb").write(datos); print(fichero, len(datos) // 1024, "KB")


if __name__ == "__main__":
    if len(sys.argv) < 5: sys.exit(__doc__)
    carpeta, nombre, lon, lat = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    ancho = float(sys.argv[5]) if len(sys.argv) > 5 else 1200
    os.makedirs(carpeta, exist_ok=True)
    for etiqueta, (capa, servicio) in CAPAS.items():
        # El plano antiguo abarca más y falla si se pide a más de 1.600 píxeles de ancho
        pide(os.path.join(carpeta, f"{nombre}-{etiqueta}-IGN.jpg"), lon, lat, 3000 if etiqueta == "plano-antiguo" else ancho, capa, servicio)
