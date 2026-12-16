# yyiimmiiyy/questhold-3d-library

## Resumen

QuestHold 3D Library es un conjunto de datos publicado en Hugging Face por el usuario `yyiimmiiyy` que contiene la biblioteca completa de activos 3D del videojuego QuestHold AI (Goodhope Technologies LLC). No se trata de un modelo de inteligencia artificial en sentido estricto: es un repositorio de 3.363 mallas 3D (criaturas, objetos, props, edificios y personajes), cada una en dos niveles de detalle, acompañadas de sus etiquetas en inglés y español, zonas de color y metadatos de origen y licencia.

El paquete se distribuye en dos ficheros principales: `library_full.json`, que contiene los registros descriptivos y de procedencia de cada activo, y `library_full.qhm`, en el formato de malla propio de la aplicación (QHM1). El repositorio ocupa 0,6 GB y combina activos de fuentes con licencias CC0 1.0, CC BY 4.0 y activos generados internamente por Goodhope Technologies LLC.

Su relevancia es acotada: resulta útil para desarrolladores que quieran reutilizar activos 3D con licencias permisivas o estudiar el formato QHM1 y el pipeline de limpieza, reducción, recoloreado y zonificación aplicado por el autor, pero no ofrece capacidades de inferencia ni de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (conjunto de datos de activos 3D, no es un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Etiquetas en ingles y espanol para cada activo |
| Licencia | cc0-1.0-and-cc-by-4.0-and-own (etiqueta `license: other`) |
| Formato de pesos | JSON (`library_full.json`) y formato de malla propio QHM1 (`library_full.qhm`) |

## Arquitectura y entrenamiento

No es un modelo entrenado. El repositorio agrupa 3.363 activos 3D procedentes de varias fuentes: Grab3D, Quaternius, Gobkit, KayKit (Kay Lousberg), Polygonal Mind 100Avatars, un escaneo de Smithsonian Open Access, modelos de Sketchfab localizados a través de Objaverse y activos generados por Goodhope Technologies LLC con identificadores `gen_*`.

Según la model card, todos los activos fueron limpiados, reducidos, recoloreados y re-zonificados para QuestHold AI mediante las herramientas `select.py`, `batch.py`, `qh_library.py` y `pack.py` del código fuente de la aplicación. Cada activo se ofrece en dos niveles de detalle (LOD) y en formato QHM1, un formato de malla propietario de la app. No se detallan el pipeline de reducción de malla, el algoritmo de recoloreado ni las métricas de calidad aplicadas.

## Capacidades

- Almacenamiento de 3.363 activos 3D clasificados en criaturas, objetos, props, edificios y personajes.
- Dos niveles de detalle (LOD) por activo.
- Etiquetas descriptivas en inglés y en español para cada activo.
- Zonas de color predefinidas por activo, orientadas a recoloreado en la aplicación.
- Metadatos de procedencia por activo: sitio, título, página, autor y licencia.
- Formato de malla propio QHM1, empaquetado junto con el índice JSON.
- No incluye capacidades de generación de texto, visión, código ni tool calling.

## Casos de uso

- Reutilización de activos 3D con licencia permisiva: los activos CC0 y CC BY 4.0 pueden integrarse en proyectos propios respetando la atribución indicada en `CREDITS.md`.
- Estudio del formato QHM1: el par `library_full.qhm` y `library_full.json` permite analizar cómo se empaquetan mallas, LODs y zonas de color en un formato binario propio.
- Construcción de prototipos de videojuego: los 3.363 activos con dos LODs cubren categorías suficientes (criaturas, props, edificios, personajes) para poblar escenas de prueba sin coste de licencia.
- Localización multilingüe de catálogos: las etiquetas en inglés y español sirven como base para interfaces o buscadores de activos bilingües.
- Recoloreado automatizado: las zonas de color por activo permiten aplicar paletas dinámicas en tiempo de ejecución sin retexturizar.
- Auditoría de licencias: el campo `source` de `library_full.json` y el fichero `CREDITS.md` permiten verificar la procedencia y las obligaciones de atribución de cada activo.
- Referencia para pipelines de limpieza de mallas: las herramientas citadas (`select.py`, `batch.py`, `pack.py`) documentan un flujo de reducción y recoloreado reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia: el repositorio es un conjunto de datos de 0,6 GB.
- Almacenamiento: aproximadamente 0,6 GB para el repositorio completo.
- Memoria: depende de la herramienta que cargue las mallas; el índice JSON y el fichero QHM1 pueden procesarse en equipos de consumo.
- GPU: no requerida para el uso del conjunto de datos; sí recomendable para renderizar o visualizar los activos.
- Opciones de despliegue: descarga directa desde Hugging Face o integración en el código fuente de QuestHold AI mediante las herramientas del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Conjunto de datos | Contenido | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| QuestHold 3D Library | 3.363 activos 3D con 2 LODs, etiquetas EN/ES y zonas de color | 0,6 GB | CC0 + CC BY 4.0 + propia | Hugging Face |
| Objaverse | Activos 3D de Sketchfab a gran escala | No disponible en la informacion | Mixta segun activo | Repositorio publico |
| Polygonal Mind 100Avatars | 100 avatares 3D | No disponible en la informacion | CC0 | GitHub |
| KayKit (Kay Lousberg) | Packs de activos 3D estilizados | No disponible en la informacion | CC0 | itch.io |

## Limitaciones y advertencias

- No es un modelo de IA: no permite inferencia, generación ni procesamiento de lenguaje.
- La licencia es mixta (`cc0-1.0-and-cc-by-4.0-and-own`), por lo que el uso comercial exige revisar activo por activo el campo `source` y respetar la atribución de los modelos CC BY 4.0.
- Los activos con identificador `gen_*` son propiedad de Goodhope Technologies LLC y su licencia es propia, no CC0 ni CC BY.
- El formato QHM1 es propietario de la aplicación; no hay documentación pública del formato en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- No se documentan métricas de calidad de malla (número de polígonos, topología, UVs) ni el detalle del pipeline de reducción.
- La model card contiene texto con errores de redacción y una frase incompleta ("downloaded by the app on the player's yes"), lo que dificulta verificar el alcance exacto de la distribución.

## Enlaces

- Hugging Face: https://huggingface.co/yyiimmiiyy/questhold-3d-library
- Creative Commons Zero 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/
- Creative Commons Attribution 4.0 International: https://creativecommons.org/licenses/by/4.0/
- Grab3D: https://grab3d.com
- Quaternius: https://quaternius.com
- Gobkit: https://gobkit.com
- KayKit (Kay Lousberg): https://kaylousberg.itch.io
- Polygonal Mind 100Avatars: https://github.com/PolygonalMind/100Avatars
