# scrubghetti/NanoSig-841K

## Resumen
NanoSig-841K es un codificador de estilo de escritura (style encoder) de 256 dimensiones desarrollado por el usuario scrubghetti. Con 841.024 parámetros, combina un saco firmado (signed bag) de n-gramas léxicos y de caracteres, una CNN multiescala sobre bytes con atención de cuatro cabezas y 64 características estilométricas. Se destila a partir de NanoSig-Ettin-150M y otros cuatro codificadores de estilo.

El modelo resuelve el problema de comparar documentos y colecciones por estilo de escritura, no por temática: genera vectores de 256 dimensiones orientados a estilometría que permiten clustering y recuperación dentro de un mismo pipeline de preprocesado. Es relevante por su tamaño mínimo (menos de 1 MB en el checkpoint empaquetado y builds WebAssembly de entre 910 y 975 KB), que habilita la indexación local en el navegador mediante la extensión de Chrome y Brave de NanoSig v0.10.0, sin enviar el contenido a un servidor.

El modelo es de extracción de características (feature-extraction) y solo admite inglés. La ventana de referencia procesa hasta 16 fragmentos (windows) de 160 bytes UTF-8 por documento, con n-gramas de caracteres extraídos de hasta 2.048 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: saco firmado de n-gramas léxicos y de caracteres + CNN multiescala sobre bytes con atención de cuatro cabezas + 64 características estilométricas |
| Parametros totales | 841.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la codificación de referencia procesa hasta 16 fragmentos de 160 bytes UTF-8 por documento y n-gramas de caracteres de hasta 2.048 bytes |
| Tipos de cuantizacion | Q8 con escalas float32 en el benchmark Python (tensores descomprimidos en `reference.safetensors`); checkpoint empaquetado `model.bin`; despliegue WebAssembly con pesos FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `reference.safetensors`, `model.bin` (checkpoint empaquetado de NanoSig Rust), `nanosig.wasm` y `nanosig-blood.wasm` |
| Dimension de embedding | 256 |
| Tamano del checkpoint | `model.bin`: 863.954 bytes; `nanosig.wasm`: 975.482 bytes; `nanosig-blood.wasm`: 910.280 bytes |
| Libreria | PyTorch |

## Arquitectura y entrenamiento
NanoSig-841K integra tres ramas de características: un saco firmado de n-gramas de palabras a nivel de documento completo y de n-gramas de caracteres extraídos de hasta 2.048 bytes; una CNN multiescala sobre bytes con atención de cuatro cabezas. El modelo normaliza el vector de cada documento, promedia los vectores de una colección y vuelve a normalizar el resultado, de modo que la etapa de pooling de colección introduce una segunda normalización.

Se entrenó mediante destilación de conocimiento (knowledge distillation) a partir de NanoSig-Ettin-150M y otros cuatro codificadores de estilo. Los datos de entrenamiento son textos en inglés de discusiones online, reseñas y prosa larga. La tabla de la model card desglosa, en número de textos, Reddit/CISR (14.000 train, 876 validación), Hacker News (12.000 train, 752 validación) y Goodreads (shards 00001–00004); el resto de fuentes listadas son `open-index/open-github-issues`, `withalim/bluesky-posts`, `HuggingFaceTB/cosmopedia`, `HuggingFaceFW/fineweb-edu` y `sedthh/gutenberg_english`. Las etiquetas de cuenta son sustitutos (proxies) del autor, no identidades verificadas.

## Capacidades
- Generación de embeddings de estilo de escritura de 256 dimensiones por documento y por colección.
- Codificación de un lote de 1 a 100 cadenas no vacías por llamada en los encoders WebAssembly.
- Extracción de características estilométricas (64 características integradas) y de n-gramas léxicos y de caracteres.
- Soporte de pooling de colecciones: `encode.post(text)` devuelve un vector por documento antes del pooling; `encode([text])` devuelve la colección completa con doble normalización.
- Comparación por similitud coseno entre vectores, con la API `cosine` de `tiny.js`.
- Ejecución local en navegador mediante WebAssembly (`nanosig.wasm` y la build experimental `nanosig-blood.wasm`).
- Indexación local de colecciones guardadas mediante la extensión de Chrome y Brave de NanoSig v0.10.0.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni soporte de agentes: es un modelo exclusivamente de extracción de características.

## Casos de uso
- Agrupamiento (clustering) de textos por estilo: se codifican documentos con el mismo codificador y preprocesado y se agrupan por similitud coseno en el espacio de 256 dimensiones, útil para separar autores o registros en corpus mixtos.
- Recuperación (retrieval) estilística: identificar párrafos o hilos escritos con un registro similar dentro de una colección, comparando únicamente vectores generados por el mismo modelo y pipeline.
- Indexación local en el navegador: la extensión de Chrome y Brave de NanoSig v0.10.0 usa `nanosig.wasm` (975.482 bytes) para indexar colecciones guardadas localmente, sin transmisión de datos a servidores.
- Exploración de datos de discusiones online (Hacker News, Reddit): comparar estilos entre comunidades o periodos mediante la agregación de vectores por colección.
- Análisis de reseñas (Goodreads): medir si una colección de reseñas tiene un registro homogéneo o detectar subgrupos de estilo, siempre como comparación exploratoria y no como juicio de autoría.
- Integración en pipelines de Rust y Python: los checkpoints `model.bin` (NanoSig Rust) y `reference.safetensors` (Python con `Encoder().embed_multiple(...)`) permiten generar vectores de estilo en procesos batch con coste computacional mínimo.
- Pruebas de regresión en sistemas de búsqueda o recomendación: los checksums SHA-256 publicados para `reference.safetensors`, `model.bin` y los builds WASM permiten verificar que un índice se ha construido con la misma versión del codificador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye unicamente una comprobacion de funcionamiento: con los textos `["Cold again!", "Snow today."]` y `["More snow tomorrow?"]`, la similitud coseno entre los vectores resultantes es aproximadamente 0,9075755. La model card advierte que pequeñas diferencias de hardware y versiones de librerías producen variaciones en la salida y que el despliegue WebAssembly (escalas FP16 y preprocesado nativo) puede diferir del benchmark Python (Q8 con escalas float32).

## Requisitos de hardware
- El modelo tiene 841.024 parámetros y menos de 1 MB de tamaño: la inferencia en CPU es viable en cualquier equipo moderno.
- El benchmark Python se ejecutó en CPU con `torch==2.7.1`, `numpy==2.5.5`, `safetensors==0.8.0` y `huggingface_hub==0.36.2` en Python 3.12.
- Cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) puede alojarlo con holgura; la VRAM necesaria es en la práctica despreciable frente a estos tamaños.
- Opciones de despliegue: PyTorch con `encoder.py`, Rust (NanoSig, mediante `model.bin`) y navegador mediante WebAssembly (`nanosig.wasm`, `nanosig-blood.wasm` junto a `tiny.js` y `errors.js`).
- Soporte de frameworks de servidor (vLLM, llama.cpp, Ollama, TGI): no disponible, ya que no es un modelo generativo sino un codificador de características.
- Latencia y throughput: no disponibles. La model card nopublica mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Idioma | Licencia | Despliegue en navegador |
|---|---|---|---|---|---|
| NanoSig-841K | 841.024 | 256 | Inglés | Apache 2.0 | Sí (WebAssembly, menos de 1 MB) |
| NanoSig-Ettin-150M | 150 millones (según el nombre) | No disponible | No disponible | No disponible | No disponible |
| Otros cuatro codificadores de estilo usados en la destilación | No disponible | No disponible | No disponible | No disponible | No disponible |

NanoSig-841K se destila de NanoSig-Ettin-150M y otros cuatro codificadores de estilo; no se dispone en la información proporcionada de sus especificaciones individuales ni de modelos comparables de terceros con datos verificables.

## Limitaciones y advertencias
- Uso previsto restringido: la model card indica que debe emplearse para comparaciones exploratorias de estilo, clustering o retrieval, comparando vectores solo dentro del mismo modelo y el mismo pipeline de preprocesado.
- La similitud coseno alta no es una probabilidad calibrada de autoría común; el tema, las citas, las plantillas, la longitud del documento y los cambios en el estilo del autor afectan al resultado.
- No debe usarse por sí solo para identificar a una persona ni para decidir si alguien ha usado IA.
- Sesgos de dominio: la mezcla de entrenamiento está orientada al inglés, con discusiones online, reseñas y prosa larga; el rendimiento puede diferir en otros idiomas, dialectos o comunidades.
- Las etiquetas de cuenta son proxies de autor, no identidades verificadas, lo que introduce ruido en el objetivo de estilometría.
- Si se cambia el codificador o el preprocesado, hay que reconstruir el índice; los vectores generados por versiones distintas no son comparables entre sí.
- Diferencias numéricas entre plataformas y versiones de librerías, y entre el benchmark Python (Q8 con escalas float32) y el despliegue WebAssembly (FP16), son normales.
- La build `nanosig-blood.wasm` es experimental y tiene avisos de runtime propios (`BLOOD-NOTICES.txt`); el redondeo en coma flotante puede diferir ligeramente.
- El código de ejemplo de la revisión histórica descarga y ejecuta código Python local (`encoder.py`); conviene revisarlo antes de ejecutarlo y usar Python 3.12 en un entorno limpio.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datasets de origen si se redistribuyen derivados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/scrubghetti/NanoSig-841K
- Modelo base de la destilación: https://huggingface.co/scrubghetti/NanoSig-Ettin-150M
- NanoSig Rust (repositorio): https://github.com/BNasraoui/nanosig
- Release NanoSig v0.10.0: https://github.com/BNasraoui/nanosig/releases/tag/v0.10.0
- Extensión de Chrome y Brave (instrucciones): https://github.com/BNasraoui/nanosig/blob/v0.10.0/extension/README.md#install-in-chrome-or-brave
- Código de indexación de la extensión: https://github.com/BNasraoui/nanosig/blob/v0.10.0/extension/scoring/post-index.ts
- Datasets citados:
  - https://huggingface.co/datasets/jed-lee/mirm_style_datasets
  - https://huggingface.co/datasets/open-index/hacker-news
  - https://huggingface.co/datasets/vngclinh/goodreads-reviews
  - https://huggingface.co/datasets/open-index/open-github-issues
  - https://huggingface.co/datasets/withalim/bluesky-posts
  - https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/sedthh/gutenberg_english
- Paper (identificador arXiv en los tags del repo): 2606.31741 (URL no proporcionada en la información disponible)
