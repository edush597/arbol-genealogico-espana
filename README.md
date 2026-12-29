# Árbol genealógico en España con un agente de IA

Un método, la lista de archivos españoles con sus trucos, plantillas y una web para hacer el árbol de tu familia con Claude Code u otro agente, **sin inventar antepasados**.

Sale de hacer el de mi familia en diciembre de 2026, empezando de cero: sin árbol previo, solo con lo que contaban en casa. Aquí está lo que aprendí con PARES, FamilySearch, el BOE, la prensa histórica, los archivos diocesanos, los padrones y las quintas.

**Si tu caso es otro, mira antes estos dos:**

- [Solariego](https://github.com/funkytrain/solariego): si ya tienes un árbol en Gramps y partidas fotografiadas. Llega al siglo XVI, lee letra antigua y trae módulos de Navarra, Orihuela-Alicante y Valencia, Murcia, Ciudad Real, León y Jaén.
- [genealogia-espanola-agent-skill](https://github.com/victorargento/genealogia-espanola-agent-skill): si tu familia es valenciana. Trabaja con el Arxiu Parroquial de València y exporta a GEDCOM.

Esta guía es más fuerte en los siglos XIX y XX (prensa, boletines, quintas, padrones, anuarios del comercio) y en contar la historia en una web.

**¿Primera vez? [Empieza aquí](EMPIEZA-AQUI.md).** No hace falta instalar nada para sacarle partido.

![La web de ejemplo](ejemplo/captura.jpg)

## Qué hay

| Carpeta | Qué es |
|---|---|
| [guia/01-metodo.md](guia/01-metodo.md) | Las reglas, qué reunir el primer día, el orden que funciona y los errores que ya cometí |
| [guia/02-fuentes-espana.md](guia/02-fuentes-espana.md) | Cada archivo: qué tiene, cómo se entra y si admite programas |
| [guia/03-trucos-por-archivo.md](guia/03-trucos-por-archivo.md) | Lo que no viene en ningún manual: ceros falsos, índices mal leídos, dónde está cada anuario |
| [guia/04-comprobar.md](guia/04-comprobar.md) | Qué mirar antes de creerse un «no está» y antes de dar un parentesco por bueno |
| [guia/05-con-un-agente.md](guia/05-con-un-agente.md) | Cómo falla un agente en esto y qué le toca a la persona |
| [guia/06-por-provincia.md](guia/06-por-provincia.md) | Qué provincias cubre y lo concreto de cada una: Cáceres, Salamanca, Granada, Jaén y Madrid |
| [guia/07-leer-letra-antigua.md](guia/07-leer-letra-antigua.md) | Cómo se lee una partida, abreviaturas y cómo medir si el agente lee bien |
| [guia/caso-real.md](guia/caso-real.md) | Cómo fue el mío: cifras, qué salió mal y qué sigue sin respuesta |
| [plantillas/](plantillas/) | Cobertura, registro de búsquedas, hallazgos, fichas de persona, cola de vías y preguntas a la familia |
| [scripts/](scripts/) | Entrar y salir de GEDCOM, fotos aéreas antiguas de cualquier pueblo, buscar nombres en un PDF, leer una página de periódico que es solo imagen |
| [web/](web/) | La página del árbol: abanico, documentos, cronología, lugares e historia |
| [ejemplo/](ejemplo/) | Una familia inventada, para ver cómo queda |
| [CLAUDE.md](CLAUDE.md) | Las reglas que lee el agente al abrir esta carpeta |

## Empezar

1. Clona el repositorio y copia `plantillas/` a una carpeta `mi-familia/`, sin las filas de ejemplo. Esa carpeta no se sube nunca: está en `.gitignore`.
2. Abre Claude Code en la raíz. Lee él solo `CLAUDE.md`.
3. Cuéntale lo que sepas de padres, abuelos y bisabuelos: dos apellidos, pueblos, oficios, motes y cómo los llamaban.
4. Pídele la tabla de cobertura y que empiece por el apellido más raro.
5. Cuando haya historias que contar, monta la web: `python web/construir.py mi-familia`.

Para ver la web de ejemplo, y después la tuya:

```
python -m http.server --directory web
python -m http.server --directory mi-familia/web
```

Y se abre `http://localhost:8000` en el navegador.

## Las reglas

1. Nadie entra en el árbol sin un papel que lo una a su hijo.
2. Cada dato lleva su fuente. Lo que cuenta la familia es una pista.
3. «No encontrado» y «no se pudo mirar» son cosas distintas.
4. De los vivos, solo el nombre. Y nada publicado.
5. Se leen las normas de cada web antes de usarla. Donde no se admiten programas, busca una persona a mano.

## Lo que no hay

- **Los datos de mi familia.** La familia del ejemplo es inventada y sus documentos llevan la marca «EJEMPLO».
- **Scripts contra webs que no admiten programas.** Para esas, la guía dice qué buscar y cómo, a mano.

## Créditos y licencia

El método se apoya en el trabajo de otros, sobre todo en la skill de Steve Ruiz y en autoresearch-genealogy de Matt Prusak. Todo, en [CREDITOS.md](CREDITOS.md).

Licencia MIT. Las fotos aéreas del ejemplo son del Instituto Geográfico Nacional (CC BY 4.0).
