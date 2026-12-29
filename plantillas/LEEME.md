# Plantillas

Copia esta carpeta a `mi-familia/` y **borra las filas de ejemplo**: son de la familia inventada del repositorio (Cifuentes).

## Los estados, los mismos en todas

| Estado | Qué quiere decir |
|---|---|
| `pendiente` | Aún no se ha mirado |
| `en marcha` | Se está mirando ahora |
| `a medias` | Hay resultados sin leer. Se apunta cuántos: `a medias 25/140` |
| `hecho` | Se buscó y se leyó todo lo que salió |
| `no encontrado` | Se buscó bien y no está. Solo vale si la búsqueda de control funciona |
| `no se pudo mirar` | Web caída, sin permiso, imagen restringida o no admite programas. No es un «no hay nada» |
| `espera a la persona` | Hace falta su contraseña, su firma, su dinero, comprobar que es humano o preguntar a la familia. Se dice cuál |
| `no aplica` | Esa fuente no puede tener a esa persona: un padrón de 1920 para alguien muerto en 1890 |

## Qué es cada fichero

| Fichero | Para qué |
|---|---|
| [cobertura.csv](cobertura.csv) | Una fila por persona y una columna por fuente, con el estado en cada casilla. Las columnas se cambian por las fuentes de tu provincia |
| [registro-busquedas.md](registro-busquedas.md) | Cada consulta, con lo leído y lo que salió |
| [hallazgos.md](hallazgos.md) | Cada hallazgo, con su fuente y su seguridad |
| [personas.md](personas.md) | Una ficha por persona, con su número |
| [cola-de-vias.md](cola-de-vias.md) | Lo que queda por mirar |
| [preguntas-a-la-familia.md](preguntas-a-la-familia.md) | Qué preguntar y cómo apuntarlo |
