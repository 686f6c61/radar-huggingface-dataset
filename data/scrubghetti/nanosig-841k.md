# scrubghetti/NanoSig-841K

## Resumen

NanoSig-841K es un codificador de estilo de escritura (style encoder) de 256 dimensiones y 841.024 parámetros, desarrollado por el usuario scrubghetti. No es un modelo generativo: su función es transformar documentos de texto en vectores que capturan características estilométricas, pensados para comparaciones exploratorias de estilo, clustering y recuperación (retrieval). Es la versión v3 de un modelo antes llamado NanoSig-Sub1MB-v3 y se distribuye bajo licencia Apache 2.0.

Técnicamente combina tres componentes: un saco firmado (signed bag) de n-gramas léxicos y de caracteres, una CNN multi-escala sobre bytes con atención de cuatro cabezas, y 64 características estilométricas clásicas. Se destiló (knowledge distillation) a partir de NanoSig-Ettin-150M y otros cuatro codificadores de estilo. Su tamaño reducido permite ejecutarlo en navegador vía WebAssembly (975.928 bytes) y en Rust, además de en Python con PyTorch.

Su relevancia radica en que ofrece un encoder de estilo de menos de 1 MB, con artefactos listos para despliegue en cliente (wasm, checkpoint empaquetado) y un pipeline reproducible con hashes SHA-256 verificables. Está orientado exclusivamente al inglés y su uso previsto es la comparación exploratoria, no la atribución forense de autoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: saco firmado de n-gramas léxicos y de caracteres + CNN multi-escala sobre bytes con atención de 4 cabezas + 64 características estilométricas |
| Parámetros totales | 841.024 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16 ventanas de 160 bytes UTF-8 por documento; n-gramas de caracteres hasta 2.048 bytes |
| Tipos de cuantización | Q8 con escalas float32 (benchmark Python); FP16 para escalas en la versión de despliegue |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `reference.safetensors` (tensores dequantizados), `model.bin` (checkpoint empaquetado de 863.954 bytes para Rust), `nanosig.wasm` (975.928 bytes, pesos incluidos) |
| Dimensión de salida | 256 |
| Librería | PyTorch |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder de estilo, no un transformer generativo. La arquitectura combina tres vías de extracción de características: (1) un saco firmado de n-gramas de palabras a nivel de documento completo y n-gramas de caracteres extraídos de hasta 2.048 bytes; (2) una CNN multi-escala que opera sobre bytes UTF-8 con atención de cuatro cabezas, procesando hasta 16 ventanas de 160 bytes por documento; y (3) 64 características estilométricas calculadas explícitamente. El vector resultante se normaliza por documento, se promedia por colección y se vuelve a normalizar.

El entrenamiento empleó destilación de conocimiento desde NanoSig-Ettin-150M y otros cuatro codificadores de estilo. El conjunto de datos consta de 81.000 textos de entrenamiento y 5.069 de validación, en inglés, procedentes de Reddit (CISR), Hacker News (comentarios de enero a junio de 2023), Goodreads (reseñas), GitHub (comentarios de issues de 17 repositorios), Bluesky (posts), Cosmopedia (`stories` y `stanford`, sintéticos), FineWeb-Edu (`sample-10BT`) y Gutenberg English (libros y extractos). Para las cinco primeras fuentes se eliminaron URL, se limpió HTML de Hacker News, se filtraron textos cortos y se seleccionaron cuatro textos distintos por cuenta favoreciendo temas diferentes; la división se hizo por cuenta (14.000 cuentas de entrenamiento, 877 de validación). Las etiquetas de cuenta son proxies de autoría, no identidades verificadas.

## Capacidades

- Generación de embeddings de estilo de escritura de 256 dimensiones para documentos individuales o colecciones.
- Comparación de similitud estilística mediante coseno entre vectores del mismo modelo y pipeline.
- Clustering y recuperación (retrieval) sobre vectores de estilo.
- Extracción de 64 características estilométricas explícitas integradas en el vector.
- Procesamiento de documentos de hasta 16 ventanas de 160 bytes UTF-8 más n-gramas de caracteres de hasta 2.048 bytes.
- Ejecución en navegador mediante WebAssembly (`nanosig.wasm`, 975.928 bytes) con API `createEncoder` y función `cosine` en `tiny.js`.
- Ejecución en Rust con el checkpoint `model.bin`.
- Ejecución en Python con PyTorch (`Encoder().embed_multiple`).
- Procesamiento por lotes de 1 a 100 cadenas no vacías sin caracteres nulos por llamada en la versión wasm.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Comparación exploratoria de estilo entre documentos: usar `embed_multiple` para obtener vectores de 256 dimensiones de dos conjuntos de textos y calcular el coseno para detectar similitud estilística, por ejemplo en análisis de corpus o investigación literaria.
- Clustering de textos por estilo: agrupar comentarios de foros, reseñas o posts de redes sociales según su vector de estilo para segmentar comunidades o géneros discursivos.
- Recuperación de documentos por estilo: indexar un corpus con vectores NanoSig y recuperar textos estilísticamente similares a una consulta, útil en motores de búsqueda especializados en tono o registro.
- Detección de cambios de registro en una colección: comparar el vector promedio de una colección antes y después de un evento para observar desplazamientos de estilo agregados.
- Análisis de estilo en cliente sin servidor: desplegar `nanosig.wasm` junto con `tiny.js` y `errors.js` en una página web para calcular similitud de estilo localmente sin enviar texto a un backend.
- Integración en pipelines Rust: usar `model.bin` con NanoSig Rust para procesar grandes volúmenes de documentos en servicios de backend con bajo consumo de memoria.
- Filtrado de datos para entrenamiento: usar los vectores de estilo para deduplicar o diversificar corpus según registro estilístico antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una comprobación de humo (smoke test) en CPU que verifica la forma de salida `(2, 256)` y un valor de coseno aproximado de 0,9075755 para el par de ejemplo `["Cold again!", "Snow today."]` frente a `["More snow tomorrow?"]`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP16 para los pesos (841.024 parámetros); el checkpoint `model.bin` ocupa 863.954 bytes y `nanosig.wasm` 975.928 bytes.
- GPU recomendadas: no requiere GPU; el smoke test de referencia se ejecuta en CPU con PyTorch 2.7.1, NumPy 2.5.5 y safetensors 0.8.0.
- Cabe en cualquier GPU consumer y en CPU; también en navegador vía WebAssembly.
- Opciones de despliegue: PyTorch (Python 3.12), WebAssembly en navegador, NanoSig Rust con `model.bin`.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo procesa hasta 16 ventanas de 160 bytes por documento, lo que acota el coste por documento.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoSig-841K | 841.024 | 256 | 16 ventanas × 160 bytes + n-gramas hasta 2.048 bytes | Apache 2.0 | Hugging Face, wasm, Rust |
| NanoSig-Ettin-150M | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo profesor) |
| Otros codificadores de estilo destilados | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo identifica a NanoSig-Ettin-150M como modelo profesor del que se destiló NanoSig-841K; no se detallan sus especificaciones ni las de los otros cuatro codificadores de estilo usados en la destilación.

## Limitaciones y advertencias

- Un coseno alto no es una probabilidad calibrada de autoría común; el tema, las citas, las plantillas, la longitud del documento y los cambios de estilo del autor afectan el resultado.
- No debe usarse por sí solo para identificar a una persona ni para decidir si alguien ha usado IA.
- Los vectores solo son comparables dentro del mismo modelo y pipeline de preprocesamiento.
- El mezcla de entrenamiento está orientada al inglés (discusiones en línea, reseñas y prosa larga); el rendimiento puede diferir en otros idiomas, dialectos o comunidades.
- Las etiquetas de cuenta son proxies de autoría, no identidades verificadas; los IDs de cuenta están acotados a su fuente y no se descarta que una misma persona use varias cuentas.
- La versión de despliegue usa escalas FP16 y preprocesamiento nativo, por lo que sus salidas pueden diferir de las del benchmark Python (Q8 con escalas float32).
- El uso en Python descarga código local (`encoder.py`); conviene revisarlo antes de ejecutarlo.
- Pequeñas diferencias entre hardware y versiones de librerías son normales.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de uso previsto (comparación exploratoria) deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/scrubghetti/NanoSig-841K
- Modelo profesor NanoSig-Ettin-150M: https://huggingface.co/scrubghetti/NanoSig-Ettin-150M
- Repositorio NanoSig Rust: https://github.com/BNasraoui/nanosig
- Dataset Reddit (CISR): https://huggingface.co/datasets/jed-lee/mirm_style_datasets
- Dataset Hacker News: https://huggingface.co/datasets/open-index/hacker-news
- Dataset Goodreads: https://huggingface.co/datasets/vngclinh/goodreads-reviews
- Dataset GitHub issues: https://huggingface.co/datasets/open-index/open-github-issues
- Dataset Bluesky: https://huggingface.co/datasets/withalim/bluesky-posts
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Gutenberg English: https://huggingface.co/datasets/sedthh/gutenberg_english
- arXiv (referencia en tags): arxiv:2606.31741
