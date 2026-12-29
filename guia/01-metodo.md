# 1. El método

Cómo hacer el árbol de una familia española con un agente de IA sin inventar antepasados. Está escrito con los tropiezos de hacerlo de verdad, en diciembre de 2026.

## Las reglas

1. **Nadie entra en el árbol sin un papel que lo una a su hijo.** Que coincida el nombre no basta, y menos con un apellido corriente.
2. **Cada dato lleva su fuente.** «Lo dice la familia» es una pista que hay que comprobar.
3. **«No encontrado» y «no se pudo mirar» se apuntan por separado.** Son cosas distintas.
4. **De las personas vivas se guarda lo mínimo y no se publica nada.** Quien no tiene muerte conocida y nació hace menos de cien años, o no tiene fecha, se trata como vivo.
5. **Se leen las normas de cada web antes de usarla,** no después. Si no admite programas, lo hace una persona a mano.
6. **Nada de pago y ningún correo enviado sin que lo decidas tú.**

## Qué reunir el primer día

Todo de una vez, antes de abrir ningún archivo:

1. De padres, abuelos y bisabuelos: nombre completo con los **dos apellidos**, y fecha y pueblo de nacimiento, de boda y de muerte. Aunque falten datos.
2. **Cómo los llamaban.** El diminutivo y el nombre de diario: en la prensa una persona sale como la conocían, no como pone la partida.
3. **El mote de la familia en el pueblo.** A veces es lo único que lleva hasta una generación más.
4. El oficio de cada uno. Los que dejan más papel: maestros, médicos, curas, militares, funcionarios, concejales y comerciantes.
5. Parentescos raros (primos que se casan, hermanos curas, viudos que repiten) y anécdotas, aunque parezcan leyenda.
6. Fotos y papeles que haya en casa. En internet no hay fotos de familias corrientes.

Los parientes van antes que los archivos. Cómo preguntarles, en [04-comprobar.md](04-comprobar.md#familia-y-fotos) y en [la plantilla de preguntas](../plantillas/preguntas-a-la-familia.md).

## El orden que funciona

| Paso | Qué | Por qué en este orden |
|---|---|---|
| 1 | Crear la tabla de cobertura: cada persona × cada fuente ([plantilla](../plantillas/cobertura.csv)) | Sin ella se da por acabado lo que no se ha mirado |
| 2 | Empezar por el apellido **más raro**, no por el más cercano | Un apellido poco común lleva derecho a la familia. Uno corriente da miles de páginas de otros |
| 3 | FamilySearch, texto completo, con los dos apellidos entre comillas. **Lo busca la persona, a mano:** no admite programas | Lee documentos que no están en ningún índice: expedientes de estudiantes, quintas, pensiones |
| 4 | FamilySearch, índice de bautismos del pueblo de los abuelos. También a mano | Con los hermanos se confirman los padres |
| 5 | Prensa: nombre completo, luego nombre + pueblo, luego oficio + pueblo | De ahí salen las historias |
| 6 | Archivo diocesano: catálogo en línea y revistas digitalizadas | Bodas, dispensas y expedientes |
| 7 | BOE y Gaceta, para funcionarios | Escalafones, jubilaciones y pensiones |
| 8 | **Los cuñados y yernos** | El marido de una hermana puede salir cincuenta veces en la prensa, y ella una |
| 9 | El pueblo: libros locales, blogs, fotos antiguas, anuarios del comercio | Da contexto y a veces nombra a la familia |
| 10 | Segunda búsqueda por alguien que no vea los resultados de la primera | Se para cuando una vuelta entera no da nada nuevo |

## Cómo buscar un nombre

- **Probar siempre:** los dos apellidos, un apellido + pueblo, sin tildes, con el error típico de lectura (n/u, z/s, rn/m, b/v, c/s/z, y/i, con h y sin h), el diminutivo, el mote y el nombre del cónyuge.
- **Las mujeres salen poco y con el apellido del marido:** «doña Juana Tal de Cual». Hay que buscarlas así.
- **Los apellidos de los hijos, los dos juntos.** «Apellido del padre + apellido de la madre» saca a los primos.
- **Con la inicial del segundo nombre y sin nombre.** El BOE escribe «María C. Tal», y con «María Tal» no sale.
- **Como lo decía la gente.** El nombre mal dicho en el pueblo da recuerdos que con el nombre correcto no salen.
- **Los nombres se rompen al final de línea** («Gar- cía»). Buscar también por pueblo, oficio y nombre suelto.
- **Leer la página entera alrededor del nombre.** Dos líneas más abajo aparecen la hija, el discurso o el suceso.
- **Las listas de donativos y de vecinos** sirven para saber quién vivía en el pueblo ese año.
- **Por la calle y el número, o por el negocio,** sin el apellido.

### Quién deja más papel

- **Maestros:** notas de la Normal, oposiciones, traslados, escalafón con fecha de nacimiento y jubilación. El BOE de los años cuarenta trae listas con fecha de nacimiento, escuela de origen y de destino.
- **Médicos y otros titulados:** expediente universitario, con la partida de nacimiento dentro (padres y los cuatro abuelos).
- **Comerciantes:** anuarios del comercio, licencias de apertura en el boletín del ayuntamiento.
- **Mozos de reemplazo:** padres, fecha de nacimiento, calle, talla y lo que alegó. «Hijo único de viuda» fecha la muerte del padre.
- **Cualquiera que muriera:** esquela, agradecimiento y misa de aniversario. La esquela nombra a la familia entera.

## Cuando «solo quedan las partidas»

No es verdad casi nunca. Antes de dar una rama por parada, las vías laterales:

- Expedientes que copian la partida: maestros, médicos, universitarios, sacerdotes. También los de hermanos y primos.
- Quintas y mozos prófugos en el boletín de la provincia («hijo de X y de Y»).
- Esquelas, padrinos y testigos.
- Los hermanos de cada antepasado: sus papeles suelen nombrar a los padres que no aparecen.
- Las parroquias de al lado.
- Dos padrones o dos anuarios seguidos, que fechan una muerte: en uno vive y en el siguiente su mujer es «viuda de».
- Dispensas matrimoniales: una dispensa trae el árbol de los dos novios.

## Qué se guarda

| Fichero | Para qué | Plantilla |
|---|---|---|
| Cobertura | Cada persona × cada fuente, con su estado. Los estados, en [plantillas/LEEME.md](../plantillas/LEEME.md) | [cobertura.csv](../plantillas/cobertura.csv) |
| Registro de búsquedas | Cada consulta, con su número de resultados y cuántos se leyeron. También las que no dan nada | [registro-busquedas.md](../plantillas/registro-busquedas.md) |
| Hallazgos | Todo lo encontrado, por fecha y con su fuente | [hallazgos.md](../plantillas/hallazgos.md) |
| Personas | Lo que se sabe de cada una y de dónde sale | [personas.md](../plantillas/personas.md) |
| Cola de vías | Qué queda por mirar y en qué estado está | [cola-de-vias.md](../plantillas/cola-de-vias.md) |
| Evidencias | La imagen de cada papel. El nombre empieza por el número de la persona: `8-escalafon-1920.jpg` | — |

De cada hallazgo: fecha, qué dice, enlace a la página exacta, si se leyó en texto o en imagen, y si es seguro, probable o de otra persona.

**Antes de leer una fuente, mirar el registro.** Y antes de apuntar un hallazgo, mirar si ya está.

## Errores que ya cometí

| Error | Cómo evitarlo |
|---|---|
| Cerrar la búsqueda con resultados sin leer | Apuntar «leídas / total» en cada consulta |
| Dar por bueno un «0 resultados» de una página a medio cargar | Esperar y repetir. En FamilySearch el cero de verdad pone «No se han encontrado resultados» |
| No anotar cada consulta | Registro consulta por consulta, con número de resultados |
| Mezclar personas con el mismo nombre | En un pueblo puede haber cuatro a la vez. Hasta tener los dos apellidos, no es de la familia |
| Fiarse del texto automático | Comprobar en la imagen antes de contarlo. El texto automático descoloca las tablas: una pensión parecía de una provincia y en la imagen era de otra |
| Suponer el parentesco por el apellido | Sin un papel se escribe «probable» y qué falta |
| Mirar las normas de una web después de usarla | Leer condiciones y robots.txt **antes** |
| Contar una pista sin mirar la hoja anterior | Una partida puede ocupar dos hojas. El pueblo y la fecha están en la primera |
| Leer mal un apellido raro | Buscarlo en otra fuente |
| Dar por el suegro a otro hombre con su mismo nombre | Un papel posterior lo mostró vivo. Con nombres repetidos, comparar edad, firma y fecha de muerte |
| Anunciar como nuevo algo que ya estaba leído | Mirar el registro antes de leer |
| Dar una rama por cerrada «en línea» cuando estaba al 10 % | Repasar las vías laterales de arriba |
