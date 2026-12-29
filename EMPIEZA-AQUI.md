# Empieza aquí

Hay tres formas de usar esto, de menos a más. Elige por lo que tengas hoy.

| Camino | Qué necesitas | Para qué vale |
|---|---|---|
| **A. Solo leer** | Nada | Buscar tú, a mano, sabiendo dónde y cómo |
| **B. Un chat normal** | Claude, ChatGPT o el que uses | Que te diga qué buscar y te ayude a leer lo que encuentres |
| **C. Un agente con ficheros** | Claude Code u otro agente, y esta carpeta en tu ordenador | Que lleve el registro, busque donde se permite y monte la web |

Antes de nada, mira [qué provincias cubre](guia/06-por-provincia.md). Y si ya tienes un árbol hecho, ve al [final](#si-ya-tienes-un-árbol).

## Lo primero, en los tres caminos: una tarde con la familia

Lo que más adelanta no está en ningún archivo. Apunta de padres, abuelos y bisabuelos:

- nombre con los **dos apellidos**, y pueblo y año de nacimiento, boda y muerte, aunque sea aproximado;
- cómo los llamaban y qué mote tenía la familia;
- a qué se dedicaban;
- qué papeles y fotos hay en casa.

Las preguntas, listas para reenviar, están en [plantillas/preguntas-a-la-familia.md](plantillas/preguntas-a-la-familia.md).

## A. Solo leer

1. [El método](guia/01-metodo.md): el orden que funciona. Empieza por el apellido más raro.
2. [Las fuentes](guia/02-fuentes-espana.md): dónde está cada cosa.
3. Hazte una cuenta gratuita en [FamilySearch](https://www.familysearch.org/es/) y busca en «Texto completo» los dos apellidos de un bisabuelo entre comillas. Es la búsqueda que más da.

## B. Un chat normal

Copia esto en un chat nuevo y rellena lo que va entre corchetes:

```
Quiero hacer el árbol genealógico de mi familia, que es de España. Ayúdame con estas reglas:

1. Nadie entra en el árbol sin un papel que lo una a su hijo. Que coincida el nombre no basta.
2. Cada dato lleva su fuente. Lo que cuenta mi familia es una pista hasta que un papel lo confirme.
3. No me des por seguro nada que no esté en un documento que yo te haya pegado o enseñado. Si es una suposición, dilo.
4. No busques tú en webs que no admiten programas (FamilySearch, la Hemeroteca de la BNE, Prensa Histórica):
   dime qué escribir exactamente en el buscador y lo hago yo.
5. Cuando te enseñe una partida o una página, léela primero entera y después nombre por nombre, y dime qué no se lee bien.
6. Lleva la cuenta de qué hemos buscado, dónde y qué salió, también cuando no sale nada.

Lo que sé:
[padres, abuelos y bisabuelos: dos apellidos, pueblos, años, oficios, motes]

Empieza por decirme cuál es el apellido más raro de la lista y qué tres búsquedas haría primero, con el texto exacto.
```

Ten abierta [la guía de trucos](guia/03-trucos-por-archivo.md): ahí están los ceros falsos y las búsquedas que funcionan en cada archivo.

Un chat se olvida de una conversación a otra. Guarda tú el registro: copia [las plantillas](plantillas/) a un documento.

## C. Un agente con ficheros

1. **Baja esta carpeta.** En GitHub, botón verde «Code» → «Download ZIP», y descomprímela. O `git clone`, si usas git.
2. **Instala [Claude Code](https://claude.com/claude-code)** y ábrelo en la carpeta. Lee él solo `CLAUDE.md`, que le da las reglas. A otro agente, dile que lo lea.
3. **Dile esto:**

```
Voy a hacer el árbol de mi familia. Copia plantillas/ a mi-familia/, borra las filas de ejemplo y lee la guía.
Lo que sé: [padres, abuelos y bisabuelos: dos apellidos, pueblos, años, oficios, motes]
Antes de buscar nada, hazme la tabla de cobertura y dime por qué apellido empezarías.
```

4. **Para la web**, pídeselo: «monta la web con lo que tenemos». Él escribe `familia.json` y ejecuta las órdenes. Hace falta tener [Python](https://www.python.org/downloads/) instalado; si falta, te lo dirá.
   Si prefieres hacerlo tú, las órdenes se escriben en la terminal (en Windows, PowerShell) desde esta carpeta: `pip install pillow` una vez y después `python web/construir.py mi-familia`. El detalle, en [web/LEEME.md](web/LEEME.md).

Todo lo tuyo queda en `mi-familia/`, que no se sube a ningún sitio.

## Si ya tienes un árbol

Si está en Gramps, MyHeritage, Ancestry o FamilySearch, expórtalo como GEDCOM y:

```
python scripts/gedcom.py importar mi-arbol.ged mi-familia "Nombre de quien va en el centro"
python web/construir.py mi-familia
```

Los pueblos entran sin coordenadas: hasta que se las pongas en `familia.json` no salen en el mapa. Y entra todo como «pista»: es lo que dice el árbol, no un papel. El trabajo es comprobar cada vínculo, empezando por los más cercanos. Para auditar a fondo un árbol de Gramps, [Solariego](https://github.com/funkytrain/solariego) está hecho para eso.

## Qué esperar

- Hasta los bisabuelos, lo normal es llegar con lo que cuenta la familia y el Registro Civil.
- De 1870 para atrás manda la parroquia. Depende de que sus libros se conserven y de que estén en línea.
- Un apellido corriente en un pueblo donde todos se llaman igual se para pronto. Uno raro llega lejos.
- Habrá ramas que se queden sin papel. Se dejan como «probable» o «pista», y se dice qué falta.

[Cómo fue el mío, con cifras](guia/caso-real.md).
