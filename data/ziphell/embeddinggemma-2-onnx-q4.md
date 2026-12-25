# ziphell/embeddinggemma-2-onnx-q4

## Resumen

`ziphell/embeddinggemma-2-onnx-q4` es un espejo (mirror) comunitario del subconjunto cuantizado en q4 de texto y visión de `onnx-community/embeddinggemma-2-ONNX`, que a su vez exporta a ONNX el modelo base `google/embeddinggemma-2` de Google DeepMind. Se trata de un modelo de embeddings multimodal (texto e imagen; el codificador de audio no está incluido en este repositorio) con 740M parámetros totales, pensado para tareas de similitud semántica (`sentence-similarity`) y búsqueda vectorial.

Su relevancia radica en que permite ejecutar el modelo en el navegador o en entornos ligeros mediante ONNX Runtime Web y WebGPU, con un tamaño de repositorio de aproximadamente 316 MB (174,5 MB de texto + 109,1 MB de visión + 32,2 MB de tokenizador + ficheros JSON). Los ficheros son idénticos byte a byte al repositorio upstream, verificado mediante `SHA256SUMS`. La licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings multimodal exportado a ONNX; codificadores de texto y visión separados) |
| Parámetros totales | 740M (270M texto + 170M visión + 300M audio, según la model card; el audio no está incluido en este repo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens compartidos entre modalidades (imagen 280 tokens, vídeo 140 tokens/frame, audio 25 tokens/s) |
| Tipos de cuantización | q4 (block-quantized, operadores `GatherBlockQuantized` / matmul cuantizado por bloques) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (según la model card de Google; la tarjeta enlaza la página de licencia de Gemma 4, conviene confirmar términos) |
| Formato de pesos | ONNX (`model_q4.onnx` + `model_q4.onnx_data`, `vision_encoder_q4.onnx` + `vision_encoder_q4.onnx_data`), más `tokenizer.json` y metadatos de sentence-transformers |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, datos de entrenamiento, número de tokens, uso de RLHF/DPO, etc.). Lo que sí se documenta es la estructura de la exportación ONNX: dos grafos separados, uno para el codificador de texto (`model_q4.onnx`, ~174,5 MB) y otro para el codificador de visión (`vision_encoder_q4.onnx`, ~109,1 MB), ambos cuantizados en q4 con operadores de cuantización por bloques.

Como innovación técnica destacable, el modelo soporta truncamiento Matryoshka: dimensión nativa de 768, con truncamiento a 512, 256 y 128 dimensiones (re-normalizando tras el truncamiento; 256 dimensiones es prácticamente sin pérdida para texto). Además, el grafo q4 requiere el Execution Provider de WebGPU en `onnxruntime-web`, ya que el EP de WASM no implementa los operadores de cuantización por bloques utilizados.

## Capacidades

- Generación de embeddings de texto e imagen (similitud semántica, búsqueda vectorial).
- Soporte multimodal: texto e imagen; el codificador de audio existe en el modelo base pero no está incluido en este repositorio (ver repo complementario `ziphell/embeddinggemma-2-onnx-q4-audio`).
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones.
- Prompts específicos para texto: consulta con `task: search result | query: …` y documento con `title: {title} | text: {content}` (usar `title: none` si no hay título). Imágenes, audio y vídeo no llevan prefijo.
- Ejecución en navegador vía `transformers.js` 4.x y `onnxruntime-web` con WebGPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en navegador: el modelo puede indexar y consultar documentos directamente en el cliente usando WebGPU, con latencias medidas de ~22 ms por consulta de texto y ~1,6 ms por documento en lote (RTX 4090 / Chrome 159 headless), evitando enviar datos a un servidor.
- Búsqueda multimodal texto-imagen: al incluir el codificador de visión, permite consultas en lenguaje natural sobre un catálogo de imágenes (~150 ms por imagen en el hardware medido), útil para galerías, catálogos de producto o archivos fotográficos.
- Deduplicación y clustering de contenido: los embeddings de 768 dimensiones (o truncados a 256 sin pérdida apreciable en texto) permiten agrupar documentos o detectar duplicados semánticos en pipelines de curación de datos.
- RAG ligero en el edge: con 8.192 tokens de contexto compartidos y un peso total de ~316 MB, es viable integrar recuperación semántica en aplicaciones de escritorio o extensiones de navegador sin backend dedicado.
- Clasificación zero-shot por similitud: comparar embeddings de consultas contra descripciones de categorías para enrutar tickets, correos o contenidos sin entrenar un clasificador específico.
- Búsqueda dentro de aplicaciones web progresivas (PWA): el soporte de WebGPU y `transformers.js` permite ofrecer búsqueda semántica offline en aplicaciones instalables, con la advertencia de que el EP de WASM no es compatible con los operadores q4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son mediciones de inferencia en navegador (RTX 4090 / Chrome 159 headless): carga ~3,6 s, consulta de texto ~22 ms, 1,6 ms/documento en lote y ~150 ms/imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa ~316 MB en disco (texto 174,5 MB + visión 109,1 MB + tokenizador 32,2 MB + JSON), por lo que la huella en memoria es del orden de cientos de MB en q4.
- GPU recomendadas: no se especifican; las mediciones publicadas se hicieron en una RTX 4090.
- Compatibilidad con GPU de consumo: no hay datos para otras GPU; el requisito clave es soporte de WebGPU en el navegador (se midió en Chrome 159).
- Opciones de despliegue: `transformers.js` 4.x con `AutoModel.from_pretrained(repo, { dtype: { model: 'q4', vision_encoder: 'q4' }, device: 'webgpu' })`, y `onnxruntime-web` con el EP de WebGPU (`ort.webgpu.min.js` + `ort-wasm-simd-threaded.jsep.wasm`). El EP de WASM no implementa los operadores de cuantización por bloques y no es válido para este grafo.
- Nota de carga: hay que poner `config.audio_config = null` antes de `from_pretrained` si no se dispone de los ficheros del codificador de audio, porque el `config.json` de este repo aún declara `audio_config` y la carga fallaría buscando `onnx/audio_encoder_q4.*`.
- Latencia y throughput: carga ~3,6 s, consulta de texto ~22 ms, 1,6 ms/documento en lote, ~150 ms/imagen (RTX 4090 / Chrome 159 headless).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ziphell/embeddinggemma-2-onnx-q4` (este) | 740M (270M texto + 170M visión; audio no incluido) | 8.192 tokens | Texto e imagen | Apache-2.0 | ONNX q4, espejo comunitario |
| `onnx-community/embeddinggemma-2-ONNX` (upstream) | 740M | 8.192 tokens | Texto, imagen y audio (según codificador incluido) | Apache-2.0 | ONNX, exportación comunitaria |
| `google/embeddinggemma-2` (base) | 740M | 8.192 tokens | Texto, imagen y audio | Apache-2.0 (confirmar términos de la licencia Gemma 4 enlazada) | Pesos originales de Google DeepMind |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio no incluye el codificador de audio; para audio hay que usar `ziphell/embeddinggemma-2-onnx-q4-audio`.
- El `config.json` declara `audio_config`, lo que provoca un error de carga si no se anula manualmente (`config.audio_config = null`) antes de `from_pretrained`.
- Los operadores q4 (`GatherBlockQuantized` / matmul cuantizado por bloques) no están implementados en el EP de WASM de `onnxruntime-web`; es obligatorio usar WebGPU.
- El tokenizador tiene un `model_max_length` muy grande en `tokenizer_config.json`; hay que truncar manualmente al límite real de 8.192 tokens.
- Las consultas de texto requieren los prefijos de prompt documentados (`task: search result | query: …` y `title: {title} | text: {content}`); omitirlos degrada la calidad de los embeddings.
- La licencia se declara como Apache-2.0, pero la model card enlaza la página de licencia de Gemma 4; conviene verificar los términos aplicables antes de uso comercial.
- No se documentan sesgos conocidos, riesgos de alucinación ni idiomas soportados en la información disponible.
- Es un espejo comunitario sin descargas ni likes registrados; la fiabilidad de mantenimiento futuro no está garantizada.
- Al truncar dimensiones Matryoshka (512/256/128) es necesario re-normalizar los embeddings resultantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ziphell/embeddinggemma-2-onnx-q4
- Repositorio upstream ONNX: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Modelo base: `google/embeddinggemma-2` (referenciado en la model card, sin URL explícita en la información disponible)
- Repositorio complementario de audio: `ziphell/embeddinggemma-2-onnx-q4-audio` (referenciado en la model card, sin URL explícita)
- Model card oficial incluida en el repo: `MODEL_CARD_google_embeddinggemma-2.md`
- README upstream incluido en el repo: `README_ONNX_COMMUNITY.md`
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
