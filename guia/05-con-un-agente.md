# 5. Trabajar con un agente de IA

Yo lo hice con Claude Code. Vale para cualquier agente que lea y escriba ficheros.

**Quién busca dónde.** El agente busca por su cuenta solo donde se admiten programas (PARES con calma, las páginas diarias del BOE, Internet Archive, el IGN). En FamilySearch, la Hemeroteca de la BNE y Prensa Histórica busca la persona: el agente le dice el texto exacto y lee lo que ella le traiga.

## Para empezar

1. Copia `plantillas/` a una carpeta `mi-familia/` y borra las filas de ejemplo (las de la familia Cifuentes). Esa carpeta está en `.gitignore`: no se sube.
2. Abre el agente en la raíz de este repositorio. Claude Code lee por su cuenta [CLAUDE.md](../CLAUDE.md), que le da las reglas. A otro agente, dile que lo lea.
3. Cuéntale lo del [primer día](01-metodo.md#qué-reunir-el-primer-día): padres, abuelos y bisabuelos, con todo lo que sepas.
4. Pídele la tabla de cobertura antes de buscar nada.

## Qué le toca a la persona

Solo lo que pide tu contraseña, tu firma, tu dinero o comprobar que eres humano. Y decidir: qué se publica, qué se paga y qué se le pregunta a la familia.

## Cómo falla un agente en esto

| Fallo | Qué se hace |
|---|---|
| Al leer una página entera de golpe, **inventa personas** | Leer la página y después cada nombre por separado y ampliado |
| Da por bueno un cero de una página a medio cargar | Esperar, repetir y hacer una búsqueda de control |
| Dice «5 de 5» y faltaban varias | Pedirle la lista y contarla. No fiarse del total que declara |
| Escribe los hallazgos «al final» y pierde el trabajo si se corta | Que guarde cada hallazgo según sale |
| Da una web por cerrada porque un script recibió un error | Que lo intente una persona con el navegador antes de decir que no se puede |
| Anuncia como nuevo lo que ya estaba | Que lea el registro al empezar y lo escriba al acabar |
| Confirma lo que quieres oír | Una segunda lectura la hace una sesión nueva que no sepa qué respuesta se espera |
| Cierra la tarea con vías sin mirar | Una cola de vías escrita, cada una con su estado |

## Con varios agentes a la vez

- **Menos de los que apetece.** Manda el papel que llega del archivo. Basta uno, y dos o tres solo para leer prensa o muchas páginas.
- **Un solo agente por web a la vez.** Webs distintas sí pueden ir a la vez.
- **Si una web contesta con un error de límite o pide comprobar que es una persona, paran todos** en esa web, no solo el que lo recibió.
- **Cada búsqueda, en su fichero.** Se cotejan las citas antes de fusionar con los ficheros buenos.
- **Un agente solo para romper** los enlaces que más te gustan, sin saber qué esperas.

## Respetar los archivos

- Leer las condiciones y el `robots.txt` de cada web antes de usarla.
- Donde no se admiten programas, busca una persona a mano. Se apunta como «no mirado por programa», nunca como «no hay nada».
- Pausas entre consultas y nada de bajar colecciones enteras.
- No saltarse protecciones ni comprobaciones de «no soy un robot».
- Citar siempre archivo, signatura y dirección.
- Lo que un archivo deja ver para investigar no siempre se puede difundir. Mirarlo antes de subir una imagen a la web de la familia.

## Antes de enseñar la web a nadie

- Los vivos, solo con el nombre. También dentro de los datos de la página, no solo en lo que se ve.
- La versión «limpia» de un árbol puede seguir llevando resúmenes de personas vivas en los datos. Abrir `datos.js` y buscarlos.
- Con clave y fuera de los buscadores. `index.html` ya lleva `noindex`.
