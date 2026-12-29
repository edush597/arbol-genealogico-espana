# 3. Trucos, archivo por archivo

Lo que no viene en ningún manual y costó horas descubrir. Todo se hace a ritmo de persona: una consulta, se lee, y la siguiente.

## FamilySearch

Sus condiciones prohíben la extracción automática. A otro investigador le avisaron de que se había pasado de la licencia por automatizar búsquedas. **Una hoja cada vez, abierta en el visor, sin scripts ni descargas en bloque.**

**Texto completo** es lo que más da: lee documentos que no están en el índice.

- Una frase entre comillas con `+` delante: `+"Apellido1 Apellido2"`. Para las quintas: `+"Apellido1 Apellido2" +"Padre y Madre"`.
- Una palabra suelta con `+`, o una frase que empieza por «del», devuelve «Considera agregar un apellido para evitar este mensaje». **Eso es un rechazo, no un cero.** Probar más tarde o con otras palabras.
- El documento se abre con `?view=fullText&lang=es` al final de la dirección. Sin eso dice que no hay índice. Esperar unos diez segundos.
- Se puede limitar a una colección o a un rollo, con su número. Sirve en rollos sin índice de nombres.

**Índice de registros:**

- Buscar por padres da cero o rechazo. **Buscar por el cónyuge sí funciona.**
- No marcar «Exacto» en padre y madre: da cero aunque la ficha esté.
- Comodines: `?` vale por una letra y `*` por varias («Sol?s», «Garc*»). Siempre con lugar.
- Todas las fichas de un libro con un apellido: se busca por el número de rollo, que sale en el catálogo del pueblo.
- Las fichas de bautismo indexadas traen a los abuelos («Otras personas en este registro»). Cuatro bautizos de nietos prueban un enlace. Aunque la imagen esté restringida, la ficha se ve.
- Abrir «Registros similares» de cada ficha.

**Los ceros falsos:**

- La página pinta «(0)» antes de cargar. Solo vale el cero cuando pone «No se han encontrado resultados». Esperar hasta treinta segundos y repetir. Una consulta dio primero 0 y después 254.
- El índice se salta partidas enteras: que un hijo no salga no dice nada.

**Los índices se equivocan:**

- Los ha hecho una máquina. Deforma apellidos y fechas, y en las tablas mezcla columnas: un «Tal Cual» resultó ser dos personas distintas de dos filas. Mirar siempre la imagen.
- Guardar el texto literal de cada ficha y escribir «probado por el índice, falta la imagen».
- Los árboles públicos los hace cualquiera: sirven de pista. Abrir las fuentes adjuntas a cada persona y el historial de cambios.

**Lo que hay y casi nadie mira:**

- **Expedientes universitarios:** llevan dentro la partida de nacimiento, con los cuatro abuelos.
- **Libros de alistamiento** de las ciudades (quintas): de cada mozo, padres, fecha de nacimiento, calle, talla y lo que alegó.
- **Padrones municipales:** casa por casa, con edad, pueblo de origen y dos apellidos. Algunos no salen en ningún buscador: hay que saber parroquia y calle, y pasar hojas. Las hojas contiguas son la misma casa o la misma plaza. Con dos padrones seguidos se fecha una muerte.
- **Protocolos notariales con texto:** particiones y testamentos dan tres generaciones, edades, casas y dinero.
- **Libros de enterramientos de cementerios:** edad, calle y clase de entierro. Quien comparte sepultura es familia.
- **Imagen restringida:** apuntar colección, rollo y número de imagen. Se ve en un centro de FamilySearch o en una biblioteca afiliada.

La sesión caduca a las pocas horas.

## PARES

- Con un programa da error. Con el navegador, sin problema. Con muchas consultas seguidas deja de contestar: lotes cortos.
- Probar la grafía antigua del pueblo (con b por v, sin h) y filtrar por pueblo.
- Las fichas de la Memoria Histórica van sin tildes.
- Las imágenes no siempre llevan números seguidos: ir por las miniaturas.
- Lo de dominio público se puede enseñar citando archivo, signatura y dirección.

**Catastro de Ensenada.** Se entra por el buscador de localidades de `pares.cultura.gob.es/catastro`. Las preguntas 32 a 36 nombran a tenderos, tratantes, artesanos y pobres. La primera y la última página dan alcaldes, peritos y edades. Hay que buscar los pueblos de uno en uno.

**Vecinos corrientes en papeles de nobles.** En los pueblos de señorío, mirar el fondo de la casa noble: guarda cartas y pleitos de vecinos. Los **juicios de residencia** son una mina: cada testigo declara su edad y qué parientes tiene entre los examinados.

**Hidalguías.** Buscar cada apellido con su pueblo. La Sala de Hijosdalgo de Valladolid (o de Granada, para el sur) resume la genealogía en la propia ficha. Los pleitos entre nobles y pueblo llano nombran a los vecinos de los dos bandos.

**Buscador de texto manuscrito** (`pares.cultura.gob.es/pares-htr/`). Solo cubre seis series: población reclusa 1938-1955, libertad condicional 1940-1965, pasaportes del consulado de Buenos Aires 1922-1939 y tres series reales de los siglos XV al XVII. Sirve para el siglo XX, no para parroquias.

## BOE y Gaceta

- El buscador no admite programas. Las páginas de cada día sí: `boe.es/gazeta/dias/AAAA/MM/DD/`.
- El texto de los años cuarenta está mal leído: buscar por el número de escalafón o por el nombre de pila.
- Leer el número entero de un día encuentra a gente que el buscador no da.
- La paginación de la Gaceta vuelve a empezar cada trimestre; los anexos llevan otra.
- Con el identificador de un documento, [boe-pdf.py](../scripts/boe-pdf.py) enseña el trozo donde sale el nombre.

## Prensa

- **El periódico escribe el nombre de diario,** no el de la partida.
- **Las esquelas dan la familia entera,** con los apellidos de las casadas. También los agradecimientos y las misas de aniversario.
- **Las orlas** de las facultades salen en el periódico, con fotos.
- **Una noticia copiada de otro periódico** dice «ayer» de algo de semanas antes. Fechar por el que la dio primero.
- **Una lista de firmas se lee entera** y se cruza con el padrón de la calle.
- **Hemeroteca de la BNE:** frases exactas de dos apellidos; con palabras sueltas todo es ruido. La prensa con derechos solo enseña el extracto, que a menudo basta.
- **Google Libros:** da el libro y la página; el original se busca después en otra biblioteca.

## Archivos diocesanos

Muchos usan el mismo programa de catálogo (AtoM).

- **Buscar por lugar, no por nombre.** Cada pueblo tiene su página.
- **El buscador no busca frases, aunque se pongan comillas.** Da las fichas donde salen todas las palabras, en cualquier sitio. Sirve para acotar: hay que leer la página. Cuantas más palabras raras juntas, menos ruido.
- Los apellidos raros están mal leídos en las fichas.
- **Las dispensas matrimoniales** se cuentan por cientos en cada pueblo.
- Una dispensa con los mismos nombres y una fecha imposible avisa de que hay dos parejas con el mismo nombre.
- Lo que dice una ficha de catálogo es una pista hasta ver el expediente: una nota de prensa puede desmontarla.

## Anuarios del comercio

| Anuario | Años | Dónde |
|---|---|---|
| Bailly-Baillière | 1879-1911 (faltan 1889-93, 1895 y 1907) | Hemeroteca Digital de la BNE |
| Riera | 1896-1908 | bipadi.ub.edu, página a página |
| Anuario General de España | 1915, tomo I (provincias de la A a Gerona) | ahcbdigital.bcn.cat, en PDF con texto |
| Anuario industrial y artístico de España | 1929, 1931 y 1933-34, por tomos | Hemeroteca Digital de la BNE |

El texto automático del último es tan malo que el buscador no encuentra los pueblos. Se busca «PROVINCIA (Provincia)» para dar con el tomo, se calcula la página por orden alfabético y se mira la imagen. Con el PDF en el ordenador, [buscar-en-pdf.py](../scripts/buscar-en-pdf.py) saca las páginas de un pueblo.

## PDF y lectores de texto

- **Un PDF sin texto da siempre cero aciertos.** Mirar cuántas letras tiene cada libro antes de creerse el cero. Un libro de 584 páginas y ninguna letra, pasado por un lector de texto, dio dos antepasados.
- **Las revistas provinciales antiguas son imagen.** Contarlas y leerlas con un lector de texto antes de buscar. Una pasada por número completo, no por artículo suelto.
- **Leer una página de periódico que es solo imagen:** [localizar-en-imagen.ps1](../scripts/localizar-en-imagen.ps1) da cada palabra con su sitio y [recortar.py](../scripts/recortar.py) saca la noticia.
- **Los descargables grandes se cortan sin avisar.** Comprobar el tamaño.
- **Comprobar que lo bajado es el documento** y no una página de error o de «inicie sesión» guardada como .jpg o .pdf.

## Fotos aéreas y planos

El Instituto Geográfico Nacional sirve gratis, con licencia CC BY 4.0, el vuelo americano de 1956-57, los vuelos de los setenta y ochenta, la foto de hoy y los planos de 1870-1950. [ign-fotos-aereas.py](../scripts/ign-fotos-aereas.py) baja las tres cosas de un pueblo con sus coordenadas. Hay que citar «Instituto Geográfico Nacional».

## Cementerios

En los libros de inhumaciones de las grandes ciudades, la ficha solo da nombre, fecha y cementerio. La sepultura está en la imagen. El número de cuerpo dice cuántos hay enterrados antes en la misma. Los diarios de los años sesenta solo traen nombre y sepultura: no sirven para enlazar un apellido corriente.

## Direcciones que funcionan

Para escribirlas en el navegador. Ahorran formularios que fallan.

| Archivo | Dirección |
|---|---|
| FamilySearch, texto completo | `familysearch.org/es/search/full-text/results?q.text=%2B%22Apellido1%20Apellido2%22` |
| FamilySearch, texto completo en una colección | La misma, con `&f.collectionId=CÓDIGO` |
| FamilySearch, todas las fichas de un libro con un apellido | `familysearch.org/es/search/record/results?q.filmNumber=NÚMERO&q.surname=APELLIDO&count=100` |
| FamilySearch, por el cónyuge | `…/search/record/results?q.givenName=NOMBRE&q.surname=APELLIDO&q.spouseSurname=APELLIDO_DEL_CÓNYUGE` |
| FamilySearch, apellido exacto y lugar | `…&q.surname=APELLIDO&q.surname.exact=on&q.anyPlace=LUGAR` |
| FamilySearch, abrir un documento con su texto | Añadir `?view=fullText&lang=es` |
| PARES, buscar | `pares.cultura.gob.es/ParesBusquedas20/catalogo/find?nm=&texto=PALABRAS` |
| PARES, ficha e imágenes | `…/catalogo/description/ID` y `…/catalogo/show/ID` |
| Gaceta y BOE, un día | `boe.es/gazeta/dias/AAAA/MM/DD/` |
| Hemeroteca de la BNE | La dirección necesita todos los parámetros, también los vacíos: si falta uno da un cero falso. Hacer una búsqueda con el formulario y cambiar sobre esa dirección solo la frase y las fechas |
| Catálogos diocesanos (AtoM), por pueblo | `…/informationobject/browse?places=NÚMERO&topLod=0&sort=alphabetic&page=N` |
| Internet Archive, los números de un diario | Buscar `identifier:NOMBRE_DEL_DIARIO_*` |

Con lugar, FamilySearch exige también un nombre. Lo concreto de cada provincia, en [06-por-provincia.md](06-por-provincia.md).

## Internet Archive

Antes de buscar por frase, contar qué años hay de ese diario. Si son pocos cientos de números, bajar el texto de todos y buscar por programa: el buscador de la web enseña solo los primeros resultados.
