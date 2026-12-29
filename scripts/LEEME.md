# Scripts

Pocos y pequeños. Solo hay scripts para servicios que admiten programas o para ficheros que ya tienes en el ordenador.

| Script | Qué hace | Necesita |
|---|---|---|
| [gedcom.py](gedcom.py) | Trae un árbol hecho en otra aplicación (Gramps, MyHeritage, Ancestry, FamilySearch) y lo saca otra vez. Lo importado entra como «pista» | Nada |
| [ign-fotos-aereas.py](ign-fotos-aereas.py) | Baja la foto aérea de 1956-57, la de hoy y el plano antiguo de cualquier pueblo, con sus coordenadas. Instituto Geográfico Nacional, CC BY 4.0 | Nada |
| [buscar-en-pdf.py](buscar-en-pdf.py) | Busca nombres o pueblos en un PDF (boletín, anuario, libro local), dice cuántas páginas son solo imagen y guarda el recorte de cada acierto | `pip install pymupdf` |
| [boe-pdf.py](boe-pdf.py) | Con el identificador de un documento del BOE, enseña los trozos donde sale una frase | `pip install pymupdf` |
| [localizar-en-imagen.ps1](localizar-en-imagen.ps1) | Lee una página de periódico con el lector de texto de Windows y guarda cada palabra con su sitio | Windows 10 u 11 |
| [recortar.py](recortar.py) | Con lo que da el anterior, recorta la noticia alrededor de una palabra | `pip install pillow` |

```
python gedcom.py importar mi-arbol.ged ../mi-familia "Nombre Apellido"
python gedcom.py exportar ../mi-familia salida.ged
python ign-fotos-aereas.py fotos Siguenza -2.641 41.069
python buscar-en-pdf.py boletin-1916.pdf "Cifuentes" --recortes recortes
python boe-pdf.py BOE-A-1978-31229 "soberanía nacional"
powershell -File localizar-en-imagen.ps1 palabras.json pagina1.jpg pagina2.jpg
python recortar.py palabras.json carpeta_paginas recortes "pagina1.jpg::Cifuentes::120::260"
```

Si Windows contesta que «la ejecución de scripts está deshabilitada», es la configuración de tu equipo para los `.ps1`. Puedes permitirlo solo para esa orden, sin cambiar nada más: `powershell -ExecutionPolicy Bypass -File localizar-en-imagen.ps1 palabras.json pagina1.jpg`. Es tu equipo y lo decides tú.

`gedcom.py exportar` solo saca las personas y sus vínculos. El original es siempre `familia.json`.

## Por qué no hay más

Varias webs con mucho material (FamilySearch, la Hemeroteca de la BNE, Prensa Histórica, el buscador del BOE) no admiten programas o excluyen a los robots de IA. Ahí busca una persona a mano; qué buscar y cómo, en [la guía](../guia/03-trucos-por-archivo.md).
