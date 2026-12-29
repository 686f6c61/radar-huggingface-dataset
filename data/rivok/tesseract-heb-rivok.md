# Rivok/tesseract-heb-rivok

## Resumen

`heb_rivok` es un conjunto de modelos de reconocimiento óptico de caracteres (OCR) para Tesseract 5, desarrollado por Rivok Labs, que mejora la lectura de texto hebreo impreso, incluyendo documentos modernos, libros antiguos y texto con puntos vocálicos (niqqud). No es una red neuronal nueva entrenada desde cero: son dos modelos `traineddata` afinados a partir de los modelos hebreos de Google (`script/Hebrew` y `heb` de tessdata_best) y empaquetados como un único fichero que se copia en la carpeta `tessdata` de Tesseract sin dependencias adicionales.

La versión 2.2, publicada el 9 de diciembre de 2026, se reentrenó sin el texto de la Mishná de la versión 2.0/2.1 (cuya licencia Torat Emet, CC BY-NC-SA 2.5, no permite uso comercial) y se distribuye bajo CC BY-SA 4.0, la licencia de la mayor parte de su texto de entrenamiento. Según los datos del autor, sobre 1.087 líneas de cuatro libros hebreos impresos entre 1872 y 1922, `heb_rivok` 2.0 comete un 2,6 % de errores de carácter frente al 7,8 % del modelo `script/Hebrew` de Google y el 11,3 % del `heb` de Ubuntu. El repositorio ocupa 0,1 GB y el fichero de reconocimiento principal pesa 5,7 MB (int8) o 12,4 MB (float).

Es relevante ahora porque resuelve dos problemas concretos de quien digitaliza corpus hebreos con Tesseract: el filtro de ruido de Tesseract descarta líneas densas en niqqud (oraciones, Biblia, poesía), y la licencia inicial impedía el uso comercial. La versión 2.1 desactiva ese filtro dentro del propio fichero del modelo y la 2.2 elimina la dependencia no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de Tesseract 5 (modelo `traineddata` afinado desde LSTM de tessdata_best) |
| Parámetros totales | No disponible (el autor no publica el recuento de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (OCR línea a línea; el autor recomienda `--psm 7` para líneas y `--psm 13` para recortes de una línea) |
| Tipos de cuantización | int8 (ficheros de `tessdata`, 5,7 MB y 3,5 MB) y float (ficheros de `tessdata_best`, 12,4 MB y 6,1 MB) |
| Idiomas soportados | Hebreo (`he`) e inglés (`en`); `heb_rivok` incluye hebreo, inglés y dígitos en un solo modelo; `heb_rivok_lite` cubre hebreo y dígitos y requiere `+eng` para inglés |
| Licencia | CC BY-SA 4.0 (versión 2.2) |
| Formato de pesos | `traineddata` de Tesseract (no hay safetensors ni GGUF) |

Variantes publicadas en la versión 2.2:

| Fichero | Tamaño | Uso | SHA-256 |
|---|---:|---|---|
| `tessdata/heb_rivok.traineddata` | 5,7 MB | reconocimiento (int8) | `48119fd81f779b3644103b5726f7e08bedfd33cc7f34fa33e13d8cc13ec56d3e` |
| `tessdata/heb_rivok_lite.traineddata` | 3,5 MB | reconocimiento (int8), con `+eng` | `d606c41338b838c6c7b43a4659c64b497d6b27125894808735cdd4c2df242840` |
| `tessdata_best/heb_rivok.traineddata` | 12,4 MB | máxima precisión (float); reentrenamiento | `b4d3bcfc235a0ea28d911f7f91d1f822a849e324070352eac9ed1c051fbc03af` |
| `tessdata_best/heb_rivok_lite.traineddata` | 6,1 MB | reentrenamiento (float) | `231e7e2e4785ba69a2e44b12e0ea3ae1da76deecf68821d335be33f81ade48fb` |

## Arquitectura y entrenamiento

Los modelos son ficheros `traineddata` de Tesseract 5 obtenidos por ajuste fino (*fine-tuning*) de los modelos hebreos de Google: `heb_rivok` parte de `script/Hebrew` (tessdata_best) y `heb_rivok_lite` parte de `heb` (tessdata_best). No se describe en la información disponible un cambio de arquitectura respecto a la red base de Tesseract; lo que sí se documenta es que la versión 2.1 incorpora en el propio fichero la desactivación del filtro de ruido de Tesseract, de modo que las líneas densas en marcas vocálicas, que antes se descartaban antes de llegar al modelo, pasan a procesarse con solo usar `-l heb_rivok`. La versión 2.0 y la 2.1 comparten red; la 2.2 usa una red distinta.

El entrenamiento de la versión 2.2 emplea la misma receta que la 2.0 (`training/v2/train_2.2.sh` es `train_v2.sh` con la Mishná excluida) y se apoya en texto hebreo impreso entre 1872 y 1922, además de documentos modernos; la mayor parte de ese texto está bajo CC BY-SA 4.0, licencia con la que se publica el resultado. El autor no detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO, que en un modelo de OCR de este tipo no son de aplicación habitual.

## Capacidades

- Reconocimiento de texto hebreo impreso, tanto en documentos modernos como en libros antiguos (el conjunto de evaluación abarca impresos de 1872 a 1922).
- Lectura de puntos vocálicos (niqqud): en un libro de oraciones de 1885 con vocales, la versión 2.0 lee el 82 % de las marcas vocálicas frente al 56 % del modelo de Google; en el Selichot de 1885 leído línea a línea (`--psm 7`, fichero float, Tesseract 5.5.0), la tasa de error de carácter de la versión 2.1 baja del 66 % al 9 %.
- Multilingüe dentro del mismo fichero: `heb_rivok` integra hebreo, inglés y dígitos, por lo que no necesita `+eng`; `heb_rivok_lite` cubre hebreo y dígitos y se combina con `+eng` para inglés.
- Integración directa con el ecosistema Tesseract: funciona en cualquier entorno donde funcione Tesseract 5, incluidos OCRmyPDF y Paperless-ngx.
- Dos perfiles de rendimiento: `heb_rivok` (más preciso, basado en `script/Hebrew`) y `heb_rivok_lite` (aproximadamente tan rápido como el `heb` de Ubuntu).
- Dos precisiones numéricas: int8 para producción y float (`tessdata_best`) para mayor exactitud en vocales o para reentrenamiento.
- No dispone de tool calling, modo agente, razonamiento multi-paso, visión generativa ni modo de pensamiento: es un motor de OCR, no un modelo de lenguaje.

## Casos de uso

- Digitalización de libros hebreos antiguos: el modelo está afinado sobre impresos de 1872-1922 y reduce la tasa de error de carácter al 2,6 % frente al 7,8 % del modelo de Google, por lo que es adecuado para proyectos de preservación de corpus históricos.
- OCR de libros de oraciones, Biblia y poesía con niqqud: la versión 2.1 y posteriores procesan líneas densas en marcas vocálicas que Tesseract descartaba; en el Selichot de 1885 la tasa de error baja del 66 % al 9 % con `--psm 7`.
- Búsqueda de PDF escaneados con OCRmyPDF: `ocrmypdf -l heb_rivok scanned.pdf searchable.pdf` genera PDF con capa de texto buscable sin instalar nada nuevo más allá de copiar el fichero en `tessdata`.
- Gestión documental con Paperless-ngx: al ser un `traineddata` estándar, se sustituye el modelo hebreo de la carpeta de Tesseract y el sistema de indexación documental mejora la extracción de texto hebreo sin cambios de código.
- Procesamiento de documentos mixtos hebreo-inglés: `heb_rivok` incluye ambos idiomas en un solo fichero, lo que evita la combinación `heb+eng` y sus conflictos de configuración en páginas con vocales.
- Pipelines de extracción de texto en servidores sin GPU: el fichero int8 de 5,7 MB se ejecuta en CPU con Tesseract 5 y es desplegable en contenedores o instalaciones existentes mediante `pip install tesseract-heb-rivok`.
- Reentrenamiento y ajuste fino posterior: los ficheros float de `tessdata_best` (12,4 MB y 6,1 MB) están pensados explícitamente para seguir afinando el modelo con corpus propios.
- Digitalización de colecciones con requisitos de licencia comercial: la versión 2.2, bajo CC BY-SA 4.0 y sin el texto de la Mishná de licencia no comercial, es apta para productos y servicios comerciales siempre que se respete la atribución y la compartición bajo la misma licencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no se han publicado resultados de benchmarks adicionales en la información disponible):

| Prueba | Modelo | Resultado |
|---|---|---|
| 1.087 líneas de cuatro libros hebreos (1872-1922), error de carácter | `heb_rivok` 2.0 (float) | 2,6 % |
| 1.087 líneas de cuatro libros hebreos (1872-1922), error de carácter | `heb_rivok` 2.0 (int8) | 2,7 % |
| 1.087 líneas de cuatro libros hebreos (1872-1922), error de carácter | Google `script/Hebrew` (tessdata_best) | 7,8 % |
| 1.087 líneas de cuatro libros hebreos (1872-1922), error de carácter | `heb` de Ubuntu | 11,3 % |
| Libro de oraciones con vocales de 1885, marcas vocálicas leídas | `heb_rivok` 2.0 | 82 % |
| Libro de oraciones con vocales de 1885, marcas vocálicas leídas | Google `script/Hebrew` | 56 % |
| Libro de oraciones con vocales de 1885, marcas vocálicas leídas | `heb` de Ubuntu | 23 % |
| Selichot de 1885 con vocales, línea a línea (`--psm 7`, float, Tesseract 5.5.0), error de carácter | Versión 2.1 | 9 % (antes 66 %) |

El autor indica además que el fichero float de `heb_rivok` lee las vocales algo mejor que el int8 a aproximadamente 1,3 veces su tiempo por línea. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de modelos de lenguaje, que no aplican a este tipo de modelo.

## Requisitos de hardware

- No requiere GPU: Tesseract 5 ejecuta estos modelos en CPU.
- VRAM estimada para inferencia: 0 GB (ejecución en CPU); no se dispone de datos de consumo de memoria RAM.
- GPU recomendadas: no aplica; no hay soporte GPU documentado para Tesseract en la información disponible.
- Cabe en cualquier equipo consumer, incluidos portátiles y Raspberry Pi, dado el tamaño de 3,5 a 12,4 MB del fichero de modelo.
- Opciones de despliegue: binario `tesseract` (Tesseract 5), `ocrmypdf`, Paperless-ngx y el paquete `pip install tesseract-heb-rivok` con `--tessdata-dir "$(python -m tesseract_heb_rivok)"`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un `traineddata`.
- Latencia y throughput: el autor indica que `heb_rivok_lite` es aproximadamente tan rápido como el `heb` de Ubuntu y que el fichero float de `heb_rivok` tarda unas 1,3 veces más por línea que el int8; no se publican cifras absolutas de líneas por segundo.

## Comparativa con modelos similares

| Modelo | Origen | Idiomas | Niqqud | Error de carácter (1.087 líneas, 1872-1922) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `heb_rivok` 2.2 (int8) | Rivok Labs, afinado desde `script/Hebrew` | he, en, dígitos en un solo fichero | Sí (82 % de marcas en el libro de 1885, dato de 2.0) | 2,7 % (dato de 2.0 int8) | CC BY-SA 4.0 | Hugging Face, GitHub, pip |
| `heb_rivok_lite` 2.2 | Rivok Labs, afinado desde `heb` | he, dígitos; requiere `+eng` | Sí | No disponible | CC BY-SA 4.0 | Hugging Face, GitHub, pip |
| Google `script/Hebrew` (tessdata_best) | Google | he (con `+eng` para inglés) | Sí, 56 % de marcas | 7,8 % | Licencia de tessdata_best (Apache 2.0 según la distribución de Tesseract) | tessdata_best |
| `heb` de Ubuntu | Tesseract/Ubuntu | he | Sí, 23 % de marcas | 11,3 % | Apache 2.0 | Paquete de Ubuntu |
| Versiones 2.0 y 2.1 de `heb_rivok` | Rivok Labs | he, en | Sí | 2,6 % (2.0 float) | No comercial (CC BY-NC-SA 2.5 por el texto de la Mishná) | Releases v2.0 y v2.1 en GitHub |

## Limitaciones y advertencias

- Ámbito restringido a texto impreso: el propio autor etiqueta el modelo como `printed-text`; no hay datos sobre manuscritos ni escritura a mano.
- Riesgo de alucinación de caracteres: como todo OCR, puede producir texto plausible pero incorrecto, especialmente en líneas con vocales o en escaneos de baja calidad; las tasas de error publicadas son del 2,6-2,7 % en el conjunto de evaluación del autor, no en cualquier corpus.
- Filtro de ruido: la desactivación del filtro de líneas densas en niqqud está incorporada en el fichero del modelo y Tesseract solo aplica la configuración integrada del primer idioma, por lo que el modelo debe colocarse primero en la combinación (`-l heb_rivok_lite+eng`, no `eng+heb_rivok_lite`).
- Páginas con vocales y modelo lite: el autor advierte de que `+eng` escribió letras latinas sobre líneas con vocales en su prueba; en ese caso debe usarse `heb_rivok_lite` solo.
- Recortes de línea: para imágenes que contienen una sola línea se recomienda `--psm 13`.
- Licencia: la versión 2.2 es CC BY-SA 4.0, lo que exige atribución («Uses heb_rivok by Rivok Labs») y compartir las obras derivadas bajo la misma licencia; las versiones 2.0 y 2.1 no permiten uso comercial por incluir texto de la Mishná bajo CC BY-NC-SA 2.5.
- Idioma: fuera de hebreo e inglés (y dígitos) no hay cobertura documentada; para otros idiomas hay que combinar con modelos adicionales de Tesseract y respetar el orden de colocación.
- Modelo de nicho con métricas limitadas: las cifras proceden de un conjunto de evaluación del propio autor (1.087 líneas de cuatro libros y un libro de oraciones de 1885); no hay evaluación independiente publicada en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción comunitaria ni de soporte continuado más allá del historial de versiones publicado.

## Enlaces

- Hugging Face: https://huggingface.co/Rivok/tesseract-heb-rivok
- Artículo con ejemplos: https://rivoklabs.com/research/tesseract-hebrew?ref=hf
- Benchmark de OCR hebreo (11 motores gratuitos comparados): https://rivoklabs.com/research/hebrew-ocr-benchmark?ref=hf
- Release v2.2 en GitHub: https://github.com/RivoksLab/tesseract-heb-rivok/releases/tag/v2.2
- Release v2.1 en GitHub: https://github.com/RivoksLab/tesseract-heb-rivok/releases/tag/v2.1
- Release v2.0 en GitHub: https://github.com/RivoksLab/tesseract-heb-rivok/releases/tag/v2.0
- Repositorio GitHub: https://github.com/RivoksLab/tesseract-heb-rivok
- Fichero de citación: https://github.com/RivoksLab/tesseract-heb-rivok/blob/main/CITATION.cff
- Rivok Labs: https://rivoklabs.com/?ref=hf
- Paquete pip: `pip install tesseract-heb-rivok`
