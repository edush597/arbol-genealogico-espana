# 2. Fuentes de España

Qué tiene cada archivo, cómo se entra y si admite programas. Revisado en diciembre de 2026.

**Sobre la última columna:** es lo que decían sus condiciones o su `robots.txt` cuando lo miré, y cambia. Míralo tú antes de usar cada web. «A mano» quiere decir que busca una persona con su navegador, sin scripts ni agentes sueltos.

## Personas

| Fuente | Qué da | Cómo se entra | ¿Admite programas? |
|---|---|---|---|
| **Registro Civil** (desde 1871) | Nacimiento, matrimonio y defunción | [Ministerio de Justicia](https://www.mjusticia.gob.es/es/ciudadania/tramites/certificado-literal-nacimiento), con o sin Cl@ve, por correo o en persona. Pedir siempre certificado **literal** | No. Lo pide la persona |
| **Archivos diocesanos** | Bautismos, matrimonios, difuntos, expedientes y dispensas | Cada diócesis tiene el suyo. Algunos tienen catálogo en línea y parte digitalizada; otros, solo con cita | Depende. Leer sus condiciones: es frecuente «investigar sí, difundir no» |
| **[FamilySearch](https://www.familysearch.org/es/)** | Índices de bautismos, padrones, quintas, protocolos, cementerios, expedientes y árboles de otros | Cuenta gratuita | **No.** Sus condiciones prohíben la extracción automática. A mano, una hoja cada vez, sin descargas en bloque |
| **[PARES](https://pares.cultura.gob.es/)** | Catastro de Ensenada, pleitos de hidalguía, papeles de casas nobles, represión y presos | Buscador libre, con imágenes | A los programas les contesta con error. A mano, en lotes cortos |
| **Archivo General Militar de Guadalajara** | Expediente del servicio militar, reemplazos posteriores a 1900 | Por correo, con copia del DNI y parentesco. Libre 25 años después de la muerte | Correo |
| **Archivos históricos provinciales** | Protocolos notariales, libro de vecinos del Catastro, quintas | En persona o por correo. Parte está en FamilySearch | — |
| **Archivos municipales** | Padrones y quintas del pueblo | En persona. Los de algunas ciudades están en FamilySearch | — |

### Sobre el Registro Civil

- La Ley 20/2011 (art. 80.4) prevé autorizar el acceso con fines de investigación familiar, «con carácter excepcional».
- Hay quien cuenta en foros que le rechazaron una petición por ser solo interés genealógico. Conviene pedirlo como descendiente directo.
- La ley lo define como gratuito. Hay webs comerciales que cobran por tramitarlo: pedirlo solo en la del Ministerio.

## Prensa y boletines

| Fuente | Qué buscar | ¿Admite programas? |
|---|---|---|
| [Biblioteca Virtual de Prensa Histórica](https://prensahistorica.mcu.es/) | Prensa de provincias con texto. Busca palabras dentro de las páginas | Permite usar el material citándola, pero su `robots.txt` excluye a los robots de IA. A mano |
| [Hemeroteca Digital de la BNE](https://hemerotecadigital.bne.es/) | Prensa nacional, prensa militar, gacetas, anuarios del comercio | No. A mano |
| [BOE y Gaceta histórica](https://www.boe.es/) | Nombramientos, oposiciones, escalafones, pensiones, multas y libertades condicionales | El buscador, no. Las páginas de cada día y los PDF, sí |
| Boletines oficiales de las provincias | Quintas, censos electorales con domicilio, citaciones judiciales, ayudas | En las hemerotecas de las diputaciones y en las bibliotecas digitales de cada comunidad. Mirar cada una |
| [Biblioteca Digital de Andalucía](https://www.bibliotecadigitaldeandalucia.es/) | Prensa andaluza con texto. Las listas diarias del Registro Civil y de la casa de socorro nombran a gente corriente | Sin comprobar |
| [Biblioteca Digital de Madrid](https://bibliotecavirtualmadrid.comunidad.madrid/) | Boletín de la provincia de Madrid, 1833-1983, con texto | No tiene `robots.txt`. Sin comprobar sus condiciones |
| [Memoria de Madrid](https://www.memoriademadrid.es/) | Boletín del Ayuntamiento (licencias de apertura: quién abrió qué negocio y dónde) y mucha prensa, también de provincias | A los programas les contesta con error. A mano |
| [Biblioteca Digital de Castilla y León](https://bibliotecadigital.jcyl.es/) | Libros, postales y fotos de pueblos | No. A mano |
| Hemerotecas de las diputaciones | Boletín de la provincia y prensa local con necrológicas | Mirar cada una |
| ABC (abc.es/archivo) | Esquelas y sucesos. La imagen es de pago, pero cada página enseña su texto automático | A mano |
| [Internet Archive](https://archive.org/) | Años sueltos de diarios de provincias, con texto. El Diccionario de Madoz | Sí, tiene API pública |

## El pueblo

| Fuente | Qué da |
|---|---|
| **Catastro de Ensenada** (1751-1753), en PARES | Respuestas generales de cada pueblo de la Corona de Castilla: tenderos, tratantes, artesanos y pobres, con lo que ganaba cada uno. No hay para Navarra, País Vasco ni la Corona de Aragón |
| **Diccionario de Madoz** (1845-1850), en Internet Archive | Cada pueblo, con vecinos, escuela, iglesia e industria |
| **Anuarios del comercio** | Cada pueblo con sus comerciantes, veterinario, juez y alcalde. Dónde está cada año, en [03-trucos-por-archivo.md](03-trucos-por-archivo.md#anuarios-del-comercio) |
| **Eugenio Larruga, *Memorias políticas y económicas*** (1787-1800), 45 tomos | Nombra a los fabricantes de cada pueblo. Mirarlo si hubo tejedores, curtidores, papeleros o mineros |
| **Libros de costumbres de las diputaciones** | Bodas, dichos, canciones y fotos del pueblo, con nombres de vecinos. Muchos son imagen y necesitan un lector de texto |
| **Álbumes de fotos cedidas por vecinos** | Las diputaciones los digitalizan pueblo a pueblo. Dicen quién cedió la foto y no quién sale: enseñárselas pronto a la familia |
| **Tesis de historia económica y revistas de historia local** | Transcriben inventarios notariales, motines y pleitos, con nombres. Buscar «oficio + pueblo» |
| **Instituto Geográfico Nacional** | Fotos aéreas de 1956-57 y de los años setenta y ochenta, y planos de 1870-1950 de cualquier pueblo. Gratis, CC BY 4.0. Se bajan con [ign-fotos-aereas.py](../scripts/ign-fotos-aereas.py) |
| **Museos de fotografía** | García Rodero, Sanz Lobato, Masats o Muller recorrieron pueblos pequeños entre 1950 y 1990. Buscar «pueblo + fotógrafo» |
| **Webs de vecinos que ya no existen** | Están en [Wayback Machine](https://web.archive.org/). Bajarlas enteras, no solo la portada |
| **Ayuntamientos, asociaciones y grupos de Facebook del pueblo** | Fotos de escuela, quintos y fiestas. Gente que recuerde a la familia. Esto lo hace una persona |

## Sin mirar todavía

- Portal de Archivos de Andalucía.
- Hispanic Society: las fotos de Ruth Matilda Anderson, más de 14.000 de la España rural desde 1923.
- Transkribus, para leer letra antigua. Tiene modelos de español; no lo he comparado con un modelo de IA en libros parroquiales.
- El archivo del NO-DO solo se busca por fecha y por número: no vale para un pueblo.
