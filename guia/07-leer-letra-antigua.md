# 7. Leer letra antigua

Una partida de 1750 no se lee como un periódico. Aquí va cómo leerla con un agente sin que se invente nada, qué fórmulas se repiten y cómo saber si lee bien.

**Hasta dónde llega esto.** En mi árbol leí con IA cartas, padrones y pleitos de los siglos XVII y XVIII, y padrones, quintas y expedientes del XIX y el XX. Partidas parroquiales en imagen, pocas: casi todo lo parroquial salió de índices. No medí el acierto. Quien sí lo ha medido es [Solariego](https://github.com/funkytrain/solariego), que trae una guía de paleografía más honda. Lo de «cómo se lee» es de mi experiencia; las abreviaturas son las corrientes en cualquier libro parroquial español.

## Cómo se lee con un agente

1. **La página entera primero, sin pedirle nada.** Qué tipo de libro es, cuántos asientos hay y dónde empieza y acaba cada uno.
2. **Después, un asiento cada vez, recortado y ampliado.** Si lee la página de golpe, mezcla asientos e inventa personas.
3. **Cada nombre, por separado.** Nombre de pila, primer apellido, segundo apellido, pueblo. Lo que no se lee se escribe `[ilegible]`, no se adivina.
4. **El margen.** Lleva el nombre del bautizado y, a veces, la boda o la muerte, añadidas años después.
5. **Contra el resto del asiento.** La edad, el día de la semana, el orden en la hoja y los testigos tienen que cuadrar.
6. **Un apellido raro se busca en otra fuente** antes de darlo por bueno. Y un nombre leído a ojo se relee ampliado, fijándose también en el pueblo.
7. **Una segunda lectura a ciegas.** Otra sesión lee el mismo recorte sin saber qué se espera. Donde no coinciden, se mira a ojo.

Se apunta siempre cómo se leyó: «en la imagen», «según el índice» o «según un árbol ajeno». No valen lo mismo.

## La forma de cada partida

Saber qué viene después ayuda a leer lo que no se ve bien.

**Bautismo.** «En [pueblo], a [día] de [mes] de [año], yo [cura] bauticé solemnemente a un niño que nació el día [tantos], hijo legítimo de [padre], natural de [pueblo], y de [madre], natural de [pueblo]. Abuelos paternos, [dos nombres]; maternos, [dos nombres]. Fueron padrinos [nombres], a quienes advertí el parentesco espiritual.»

**Matrimonio.** Fecha, las tres amonestaciones, los nombres de los novios con sus padres y pueblos, si alguno era viudo y de quién, la dispensa si eran parientes, y los testigos.

**Defunción.** Fecha, nombre, edad, estado y de quién era cónyuge o hijo, si testó y ante quién, y dónde se enterró. En los niños: «párvulo, hijo de…».

Cuanto más antiguas, más cortas: las del siglo XVII no suelen nombrar a los abuelos.

## Abreviaturas

| Se escribe | Quiere decir |
|---|---|
| Juº, Franco, Franca, Antº, Pº, Mrn, Migl, Jph, Josef, Mª, Cathª, Ysabel | Juan, Francisco, Francisca, Antonio, Pedro, Martín, Miguel, José, José, María, Catalina, Isabel |
| Xptoval, Xpiano | Cristóbal, Cristiano. «Xp» es «Cris» |
| Frz o Fernz, Rz o Rodz, Mrz o Martz, Glz o Gonz, Grª, Xmz, Pz, Lpz | Fernández, Rodríguez, Martínez, González, García, Jiménez, Pérez, López |
| dho, dha | dicho, dicha |
| vº, vezº | vecino |
| natl, nral | natural |
| legmo, lexmo | legítimo |
| difto | difunto |
| vdo, vda | viudo, viuda |
| tº, testº | testigo |
| padrº, madrª | padrino, madrina |
| igla, parrl | iglesia, parroquial |
| thte, Bendo, Lizdo, Br | teniente de cura, beneficiado, licenciado, bachiller |
| Sn, Sto, Sta, SSmo | san, santo, santa, Santísimo |
| q̃, qe | que |
| ut supra | la misma fecha que el asiento de arriba |
| 7bre, 8bre, 9bre, Xbre o 10bre | septiembre, octubre, noviembre, diciembre |

Dos abreviaturas engañan: **Dº** puede ser Diego o Domingo, y **Gº**, Gonzalo o Gregorio. Se resuelven con otra partida de la misma persona.

## Letras que cambian

- **u y v** se escriben igual, y también **i, j** e **y**: «Ysabel», «Juº», «yglesia».
- **b y v**, y **c, ç, z** y **s**, se cruzan: «Balverde», «Çamora», «Fernandes».
- **x por j:** «Ximénez», «Xavier», «dixo».
- **ph y th:** «Phelipe», «Joseph», «Thomás», «Cathalina».
- **rr al principio:** «Rroque», «Rrodríguez».
- **La h va y viene:** «Henríquez», «Hortiz».
- **q por c:** «quatro», «quando».
- Los pueblos se escriben como sonaban. Probar el nombre antiguo también en los buscadores.

## Palabras que se confunden

- **«Vecino de»** es donde vivía. **«Natural de»** es donde nació.
- **«Hijo natural»** es hijo de padres no casados. **«Hijo legítimo»**, de matrimonio. **«De padres no conocidos»** o **«expósito»**, abandonado.
- **«Párvulo»** es un niño pequeño. Su entierro no da edad exacta.
- **«In facie ecclesiae»**, casados por la Iglesia.
- **«Velados»** recibieron la bendición nupcial, que podía ser semanas después de la boda.
- **Grados de parentesco** en una dispensa: segundo grado igual son primos hermanos; tercero, primos segundos; «segundo con tercero», una generación de diferencia.

## Medir si el agente lee bien

Antes de fiarse en un libro nuevo:

1. Coge diez asientos de ese libro que ya sepas leer, o que tengan índice fiable.
2. Que el agente los lea sin ver la respuesta.
3. Cuenta nombres, apellidos, fechas y pueblos acertados.
4. Mi listón: si falla en más de uno de cada diez, ese libro se lee a ojo y el agente solo ayuda.

Lo mismo con el texto automático de un buscador: lee diez nombres en las imágenes y mira cuántos encuentra. Si encuentra pocos, un «cero resultados» no dice nada.

## Lo impreso que es solo imagen

Periódicos y boletines sin texto se leen con un lector de texto, no a ojo: [localizar-en-imagen.ps1](../scripts/localizar-en-imagen.ps1) da cada palabra con su sitio en la página y [recortar.py](../scripts/recortar.py) saca la noticia. Sirve para letra de imprenta, no para manuscritos.

## Sin probar

Transkribus tiene modelos de español antiguo. No lo he comparado con un modelo de IA en libros parroquiales. Cuando haya una página difícil, se prueban los dos con esa misma página.
