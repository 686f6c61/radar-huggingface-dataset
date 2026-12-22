# polaper/tsuyu-e5-small-es-en-zh-ja-int8

## Resumen

`tsuyu-e5-small-es-en-zh-ja-int8` es una versión optimizada para CPU del modelo de embeddings `intfloat/multilingual-e5-small`, publicada por el usuario polaper como base del proyecto Tsuyu (un archivo personal autoalojado con búsqueda semántica híbrida y clasificación sin GPU). El modelo deriva del checkpoint original de Microsoft/Intfloat bajo licencia MIT y se distribuye en formato ONNX Runtime con cuantización INT8, pensado para ejecutarse íntegramente en CPU sin servidor Python ni acelerador gráfico.

La optimización reduce el tamaño en disco de 471 MB a 43,1 MB (10,9 veces menor) mediante dos técnicas combinadas: poda del vocabulario de 250.002 a 52.643 tokens (conservando el 100 % de los tokens CJK y kana de chino y japonés, y los 32.000 subwords más frecuentes en inglés y español) y cuantización INT8 de la tabla de embeddings y de las 12 capas del transformer. El modelo mantiene una paridad numérica alta con el original (coseno medio de 0,9932 en los cuatro idiomas) y está orientado a similitud semántica, búsqueda semántica y clasificación zero-shot en español, inglés, chino y japonés.

Su relevancia actual radica en que demuestra que un modelo multilingüe de embeddings de calidad puede desplegarse en hardware de bajo consumo (un Intel N100 de 6 W) con latencias de 5-7 ms por embedding y un uso de RAM de unos 90-109 MiB en carga activa, lo que lo hace adecuado para aplicaciones de búsqueda personal, RAG ligero y clasificación en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (12 capas), derivado de `intfloat/multilingual-e5-small` |
| Parametros totales | No disponible de forma explícita; el modelo base `multilingual-e5-small` tiene 118M parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT8 (tabla de embeddings por fila simétrica con escalas FP32; transformer con QUInt8 dinámico) |
| Idiomas soportados | Español, inglés, chino y japonés |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) con `tokenizer.json`; runtime `onnxruntime` |
| Dimension de embedding | 384 (vectores unitarios tras normalización L2 integrada) |
| Tamano en disco | 43,1 MB (frente a 471 MB del original FP32) |
| Vocabulario | 52.643 tokens (podado desde 250.002) |
| Pooling | Mean pooling con máscara integrado en el grafo ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 12 capas con dimensión de embedding de 384, heredado directamente de `intfloat/multilingual-e5-small`. No se ha reentrenado: la adaptación consiste en una poda del vocabulario y una cuantización posterior. La poda retiene los 32.000 subwords más frecuentes en inglés y español según `wordfreq`, el 100 % de los tokens Han CJK y puntuación china (17.209 tokens) y el 100 % de los tokens hiragana y katakana japoneses (3.434 tokens), descartando ruido de otros alfabetos latinos.

La cuantización aplica dos esquemas: la tabla `word_embeddings` se almacena en INT8 por fila con escalas FP32 y se descomprime solo para los tokens de la secuencia consultada (unos 20 MB en disco), mientras que las 12 capas del transformer se cuantizan dinámicamente con `QUInt8` (unos 21 MB). El grafo `model.onnx` incluye además el mean pooling con máscara y la normalización L2, de modo que cualquier runtime recibe directamente vectores unitarios de 384 dimensiones listos para producto escalar. El script de optimización (`scripts/optimize-e5-small-4lang.py`) se ejecuta en unos 15 segundos en CPU.

## Capacidades

- Generación de embeddings de texto de 384 dimensiones normalizados para similitud semántica.
- Búsqueda semántica multilingüe (español, inglés, chino y japonés) mediante similitud coseno.
- Clasificación zero-shot a partir de embeddings de etiquetas y textos.
- Recuperación cross-lingüe: consultas en un idioma recuperan pasajes en otro (por ejemplo, consulta en japonés recupera guía en japonés y también itinerario en español).
- Extracción de características (`feature-extraction`) como pipeline principal.
- Prefijos asimétricos E5: las consultas deben prefijarse con `"query: "` y los documentos con `"passage: "`.
- Inferencia en CPU sin GPU, con opción de descarga de memoria tras inactividad (`TSUYU_ENCODER_LOW_RAM`, `TSUYU_ENCODER_IDLE_SECS`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en archivo personal: indexar notas, artículos y documentos con `"passage: "` y consultar con `"query: "` para recuperar resultados por significado y no por palabra clave, con latencias de 5-7 ms por embedding en CPU.
- Recuperación cross-lingüe en aplicaciones multilingües: una consulta en japonés o chino puede recuperar documentos en español o inglés gracias al entrenamiento multilingüe del modelo base y a la retención completa de tokens CJK y kana.
- Clasificación zero-shot de contenidos: generar embeddings de etiquetas candidatas y comparar con el embedding del texto para asignar categorías sin entrenamiento supervisado, útil en triaje de correo, etiquetado de tickets o moderación ligera.
- RAG ligero en el borde: usar el modelo como encoder de recuperación en pipelines de generación aumentada con recuperación sobre hardware sin GPU (por ejemplo, un mini-PC con Intel N100), almacenando los vectores en una base vectorial local.
- Deduplicación y agrupación de documentos: calcular similitud coseno entre pasajes para detectar duplicados, near-duplicates o agrupar noticias y entradas de blog por tema.
- Filtrado de ruido en búsquedas: el benchmark del autor reporta rechazo limpio de resultados no relevantes (`unsorted`) frente a falsos positivos de otros candidatos, adecuado para sistemas que deben descartar consultas sin coincidencia real.
- Motor de recomendación de contenidos: comparar el embedding de un artículo con el de una colección de candidatos para sugerir lecturas relacionadas en un archivo o blog personal.
- Búsqueda híbrida junto a filtros léxicos: combinar la recuperación semántica del modelo con filtros por metadatos o palabras clave en el proyecto Tsuyu para mejorar precisión en consultas concretas.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Metrica | Original `multilingual-e5-small` (FP32) | `tsuyu-e5-small-es-en-zh-ja-int8` |
|---|---|---|
| Tamano en disco | 471 MB | 43,1 MB (10,9x menor) |
| Vocabulario | 250.002 | 52.643 |
| Coseno medio de embeddings (ES/EN/ZH/JA) | 1,0000 | 0,9932 (ES 0,993, EN 0,989, ZH 0,996, JA 0,994) |

Benchmark en Intel N100 (CPU de 6 W, 4 hilos, sin GPU) frente a alternativas:

| Modelo (4 idiomas) | Disco | `/analyze` en caliente | `/embed` | RAM activa | RAM en reposo | Busqueda sin palabra clave (20 consultas) | Rechazo de ruido |
|---|---|---|---|---|---|---|---|
| GLiNER2 FP16 (anterior) | 615 MB | ~5.150 ms | — | 1.460 MiB | — | — | 5/12 |
| granite-107m 6L INT8 | 32,7 MB | ~6 ms | ~3 ms | ~80 MiB | ~15 MiB | 75 % Top-1, MRR 0,867 | Falso positivo |
| tsuyu-e5-small 12L INT8 | 43,1 MB | 19,1 ms | 5-7 ms | ~90-109 MiB | ~15-20 MiB (recarga ~105 ms) | 85 % Top-1, 95 % Top-3, MRR 0,902 | Limpio (`unsorted`) |

Ejemplos de búsqueda semántica cross-lingüe reportados en el N100:

| Consulta | Tiempo | Resultado Top-1 | Similitud |
|---|---|---|---|
| "cena italiana rápida" | 6 ms | Pasta cremosa de pesto y burrata | 0,834 |
| "servidor casero con contenedores" | 7 ms | Guía práctica de Docker Compose y Cloudflare Tunnel | 0,855 |
| "京都 観光" | 5 ms | Kyoto travel guide (JA) / Japan itinerary (ES) | 0,867 / 0,808 |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo no está orientado a generación.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU.
- RAM activa estimada: 90-109 MiB en carga de trabajo; 15-20 MiB en reposo tras descarga (recarga en ~105 ms).
- GPU recomendadas: no requerida; funciona en cualquier CPU x86 con ONNX Runtime.
- Cabe en cualquier equipo consumer: probado en Intel N100 (6 W, 4 hilos), válido también para Raspberry Pi y mini-PC de bajo consumo.
- Opciones de despliegue: `onnxruntime` (Python o C++), integración con el proyecto Tsuyu mediante Docker Compose (`TSUYU_ENCODER_HUB_REPO`), y cualquier runtime compatible con ONNX. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5-7 ms por embedding y 19,1 ms para `/analyze` en caliente sobre Intel N100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tamano en disco | Licencia | Rendimiento en busqueda |
|---|---|---|---|---|---|---|
| `tsuyu-e5-small-es-en-zh-ja-int8` | 118M (base) | No disponible | ES, EN, ZH, JA | 43,1 MB | MIT | 85 % Top-1, MRR 0,902 (N100) |
| `intfloat/multilingual-e5-small` (FP32) | 118M | No disponible | 100+ idiomas | 471 MB | MIT | Paridad 0,993 coseno con la versión INT8 |
| `granite-embedding-107m` (6L INT8) | 107M | No disponible | Inglés principalmente | 32,7 MB | Apache 2.0 | 75 % Top-1, MRR 0,867 (N100), falso positivo en ruido |
| GLiNER2 (`mDeBERTa-v3`) FP16 | No disponible | No disponible | Multilingüe | 615 MB | No disponible | 5/12 rechazo de ruido, ~5.150 ms en `/analyze` |

## Limitaciones y advertencias

- La poda de vocabulario descarta tokens de alfabetos latinos distintos del inglés y el español; el rendimiento en francés, alemán, portugués u otros idiomas puede degradarse notablemente.
- Aunque la similitud coseno media es 0,9932, la cuantización INT8 introduce pequeñas diferencias numéricas que pueden afectar a umbrales de similitud muy ajustados.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; solo genera embeddings.
- Requiere respetar los prefijos E5 (`"query: "` y `"passage: "`); usarlo sin ellos degrada la calidad de recuperación.
- La longitud máxima de contexto no está documentada en la información proporcionada; conviene validar el truncado en textos largos.
- El modelo tiene 26 descargas y 0 likes en Hugging Face: es un proyecto de nicho sin validación comunitaria amplia.
- Licencia MIT con atribución al modelo base; no hay restricciones conocidas para uso comercial, pero conviene conservar la atribución a `intfloat/multilingual-e5-small`.
- Los benchmarks publicados son del propio autor y se limitan a un único hardware (Intel N100) y a un conjunto de 20 consultas; no hay evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polaper/tsuyu-e5-small-es-en-zh-ja-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Proyecto Tsuyu en GitHub: https://github.com/AlPeFe/tsuyu
- Script de optimización: https://github.com/AlPeFe/tsuyu/blob/main/scripts/optimize-e5-small-4lang.py
