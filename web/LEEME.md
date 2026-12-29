# La web del árbol

Cinco vistas: el árbol en abanico, los documentos, la cronología, los lugares en un mapa y la historia para leer. Es una página suelta, sin servidor ni base de datos.

```
python web/construir.py ejemplo        → monta la familia inventada en web/
python web/construir.py mi-familia     → monta la tuya en mi-familia/web/
python -m http.server --directory web              → para ver la de ejemplo en http://localhost:8000
python -m http.server --directory mi-familia/web   → para ver la tuya
```

Solo necesita Pillow: `pip install pillow`.

**Tu familia se monta dentro de `mi-familia/web/`, que no se sube al repositorio.** Así los datos no acaban publicados por descuido. Si la subes a algún sitio, ponle clave.

## Qué necesita

Una carpeta con `familia.json` y, dentro, `imagenes/`. Lo más fácil es copiar el de [ejemplo](../ejemplo/familia.json) y cambiarlo; trae casi todos los campos. Los años son números (`1893`); `cuando` y `fecha` son texto libre (`"1915–1958"`, `"12-03-1861"`).

### Personas

El `id` es el sitio en el árbol: **1** es la persona del centro, **2** su padre y **3** su madre. El padre de la persona *n* es *2n* y la madre *2n+1*. A quien no se conoce, no se le pone: sale un hueco gris con «?».

| Campo | Qué es |
|---|---|
| `nombre` | Nombre con los dos apellidos |
| `corto` | Cómo sale en el árbol, si el nombre es largo. De la quinta generación para atrás, si no se pone, sale el nombre y el primer apellido |
| `nacimiento`, `muerte` | Años |
| `vivo` | `true` o `false`, para forzarlo |
| `seguridad` | `s` con papel (por defecto) · `p` probable: sale rayado · `h` pista: sale solo con el contorno |
| `oficio`, `bio`, `mas` | Texto de la ficha. `mas` sale en la pestaña «Familia» |
| `dato` | Lo que sale bajo el nombre en el árbol. Si no se pone, los años |
| `nace_en` | Nombre de un lugar de la lista |
| `hermanos` | Lista de nombres. Salen como teselas ocres junto a la persona |
| `rama` | `r1` a `r5`, para elegir el color a mano. Si no se pone, cada abuelo de la persona 1 da color a sus antepasados |

**Los vivos.** Quien no tiene muerte y nació hace menos de cien años (o no tiene fecha) se trata como vivo: en la web sale solo el nombre, y su oficio, sus fechas y su ficha no llegan a `datos.js`. Un acontecimiento o una boda donde figure un vivo no se publica. En documentos e historias no se le enlaza, y `construir.py` avisa para que revises el texto: lo que escribas a mano en un pie de foto o en una historia no lo puede limpiar él.

### Lo demás

| Bloque | Campos |
|---|---|
| `documentos` | `id`, `archivo` (dentro de `imagenes/`), `titulo`, `pie`, `anio`, `lugar`, `personas`, `tipo` (`foto`, `impreso` o `manuscrito`), `credito` |
| `eventos` | `fecha`, `anio`, `texto`, `personas`, `lugares`, `fuente`, `enlaces` (lista de direcciones), `dudoso` (`true` si está sin confirmar) |
| `lugares` | `nombre`, `lat`, `lon`, `cuando`, `texto`, `foto` (el `id` de un documento). Sin `lat` y `lon` no sale en el mapa: se copian de cualquier mapa, con clic derecho sobre el pueblo |
| `bodas` | `anio`, `lugar`, `personas` |
| `capitulos` | `titulo`, `cuando`, `donde` e `historias`: cada una con `titulo`, `cuando`, `lugar`, `personas`, `resumen`, `texto` y `documentos` |
| `falta` | Lista de lo que queda por saber. Sale al final de la historia |
| `titulo`, `entrada` | El nombre de la familia y la frase de entrada |
| `portadilla` | La imagen que abre la historia: `{ "doc": "d6", "pie": "Texto del pie" }` |
| `ramas` | El nombre de cada color: `{ "r1": "Apellido", "r2": "Apellido" }` |

En los textos, `*cursiva*` y `**negrita**`. Los párrafos se separan con una línea en blanco.

## Lo que la web enseña sola

- **Rayado:** probable, falta el papel. **Solo contorno:** una pista. **Gris con «?»:** padres que no se conocen.
- Cada acontecimiento lleva su fuente y su enlace.
- El mapa se encuadra solo en los lugares de la familia.
