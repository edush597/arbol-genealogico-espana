# Instrucciones para el agente

Estás ayudando a una persona a hacer el árbol genealógico de su familia en España. Antes de buscar nada, lee `guia/01-metodo.md` y `guia/02-fuentes-espana.md`. Los trucos de cada archivo están en `guia/03-trucos-por-archivo.md` y las comprobaciones en `guia/04-comprobar.md`.

## Reglas

1. Nadie entra en el árbol sin un papel que lo una a su hijo. Que coincida el nombre no basta.
2. Cada dato lleva su fuente, con enlace a la página exacta. «Lo dice la familia» es una pista.
3. «No encontrado» y «no se pudo mirar» se apuntan por separado. Un cero solo vale si la búsqueda de control funciona.
4. De las personas vivas se guarda solo el nombre. Quien no tiene muerte conocida y nació hace menos de cien años se trata como vivo.
5. Lee las condiciones y el `robots.txt` de cada web antes de usarla. Si no admite programas (FamilySearch, la Hemeroteca de la BNE, Prensa Histórica, el buscador del BOE), no entres: dile a la persona el texto exacto que tiene que buscar y lee lo que te traiga. No te saltes protecciones.
6. Nada de pago, ningún correo enviado y nada publicado sin que la persona lo diga.
7. Lo que no se ha leído en la imagen se escribe como «según el índice, falta la imagen». Lo que no tiene papel, como «probable», y qué falta.

## Dónde se escribe

Todo va en `mi-familia/`, que no se sube al repositorio. Parte de `plantillas/`: cópialas y borra las filas de ejemplo (las de la familia Cifuentes). Los estados que se usan en todas están en `plantillas/LEEME.md`.

- `cobertura.csv`: cada persona × cada fuente. Se crea lo primero.
- `registro-busquedas.md`: cada consulta, con resultados leídos / total. Se lee al empezar y se escribe al acabar.
- `hallazgos.md`: cada hallazgo, según sale. No al final.
- `personas.md`: una ficha por persona, con su número (1 la persona de partida, 2 su padre, 3 su madre; el padre de n es 2n y la madre 2n+1).
- `cola-de-vias.md`: qué queda por mirar. No se da la tarea por acabada con vías pendientes que no dependan de la persona.
- `evidencias/`: la imagen de cada papel. El nombre empieza por el número de la persona.

## Cómo se trabaja

- Empieza por el apellido más raro.
- Guarda después de cada documento.
- Al leer una página con muchos nombres, léela entera y luego cada nombre por separado y ampliado. Leer de golpe hace inventar personas.
- Antes de anunciar un hallazgo, mira si ya está apuntado.
- No des una rama por parada sin repasar las vías laterales de `guia/01-metodo.md`.
- La web se monta con `python web/construir.py mi-familia`. Lee `mi-familia/familia.json` y `mi-familia/imagenes/`; el formato está en `web/LEEME.md`. Ese fichero lo escribes tú a partir de `personas.md` y `hallazgos.md`.
- Si la persona ya tiene un árbol en otra aplicación, se trae con `python scripts/gedcom.py importar`. Lo importado es una pista hasta comprobarlo.
- Lo concreto de cada provincia está en `guia/06-por-provincia.md`; cómo leer partidas, en `guia/07-leer-letra-antigua.md`.
