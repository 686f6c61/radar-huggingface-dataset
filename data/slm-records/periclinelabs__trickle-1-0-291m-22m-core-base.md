# SLM-Records/periclinelabs__Trickle-1.0-291M-22M-Core-Base

## Resumen

Trickle 1.0 291M (22M core) Base es el primer modelo publicado por Pericline Labs, un laboratorio que lo describe como un proyecto de investigación y banco de pruebas para su arquitectura posterior, Trickle 2.0. Se trata de un modelo base de generación de texto que opera directamente sobre bytes UTF-8 (vocabulario de 256 entradas, sin tokenizador) y combina un nucleo híbrido Mamba-2 con atención, inspirado en el diseño "hourglass" de H-net: una etapa de bytes que agrupa el texto en trozos de hasta 16 bytes y un nucleo que procesa esos trozos.

De los 290,7 millones de parámetros totales, solo 22,3 millones corresponden al nucleo; los 268,4 millones restantes están en tablas de embeddings de n-gramas con hashing (n-gramas de 3 a 6 bytes, 262.144 slots cada uno). El entrenamiento se centró en matemáticas, física, razonamiento, contenido educativo y uso de herramientas, en lugar de conocimiento factual, y el propio autor indica que el modelo está pensado para trabajar junto a herramientas (especialmente de búsqueda) y para dispositivos de borde.

Es relevante ahora porque ejemplifica una línea alternativa a los transformers densos convencionales (sin tokenizador, basada en bytes, con mixers Mamba-2 y atención dispersa cada cuatro capas) y porque publica pesos y resultados de evaluación sin post-entrenamiento, algo poco habitual. El autor advierte explícitamente de que no habrá versiones post-entrenadas de Trickle 1.0 y de que el modelo no está destinado a trabajo de conocimiento serio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención (nucleo), con etapa de bytes encoder/decoder y embeddings de n-gramas con hashing; procesamiento a nivel de bytes UTF-8 sin tokenizador |
| Parámetros totales | 290.709.598 (290,7 M): 268,4 M en tablas de embeddings de n-gramas con hashing y 22,3 M en el resto |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con secuencias de hasta 64 KB; la extensión planificada a 4 MB (~1 M tokens equivalentes) fue descartada |
| Tipos de cuantización | No disponible (pesos publicados en fp32; en CUDA el decoder ejecuta en bf16) |
| Idiomas soportados | Inglés, alemán, francés y español (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, ~1,2 GB), código con `custom_code` |

## Arquitectura y entrenamiento

El modelo se organiza en tres bloques. La etapa de bytes tiene anchura 256, tres capas encoder y tres decoder, con mixers Mamba-2 y capas Canon. El chunking es basado en reglas: los límites se marcan en espacios, saltos de línea, sangrías de cuatro espacios y comienzos de secuencias UTF-8, con trozos de como máximo 16 bytes. El nucleo tiene anchura 320, 12 capas y es híbrido: bloques Mamba-2 con un bloque de atención cada cuarta capa (atención NoPE) y MLP SwiGLU de dimensión 896. La conexión entre ambas partes se hace mediante upsampling de offset chunk-a-byte con 16 slots. Los embeddings de n-gramas de 3, 4, 5 y 6 bytes, con 262.144 slots cada uno, se suman al embedding de byte. Un byte `0x00` marca el inicio de documento: ni la atención ni el estado recurrente cruzan ese límite.

El preentrenamiento usó una mezcla de conjuntos de datos abiertos orientados a matemáticas, física, uso de herramientas, web, multilingüe pequeño, inglés general y razonamiento, incluyendo FineWeb-Edu, Swallow-maths, swallow-code, artículos de dominio público y enciclopedia. Vio aproximadamente 185 GB de datos con secuencias de hasta 64 KB, en una cantidad de cómputo del orden de 1e18 a 1e19 FLOPs, sobre configuraciones de una sola GPU y nodos de varias TPU. Se emplearon optimizadores Muon y AdamW, con cambios de learning rate durante el entrenamiento (incluso antes del decay) por problemas de deriva. La pérdida de validación final fue de aproximadamente 0,92 bits por byte (bpb) sobre un split retenido. Solo hubo preentrenamiento: no hay RLHF, DPO ni ajuste de instrucciones.

## Capacidades

- Generación de texto byte a byte con salida decodificada como UTF-8 (las secuencias inválidas se sustituyen).
- Modelo base: no está ajustado para seguir instrucciones; funciona por continuación de texto.
- Diseñado para razonamiento ligero, matemáticas, física y contenido educativo como foco del corpus de entrenamiento.
- Uso de herramientas previsto por el autor (especialmente búsqueda web), aunque requiere post-entrenamiento para explotarlo.
- Capacidades multilingües a nivel de bytes en inglés, alemán, francés y español.
- Copia exacta de cadenas de texto y manejo robusto de secuencias a nivel de byte gracias a la tokenización implícita.
- Utilidades de la librería `trickle`: `logits()` (logits del siguiente byte para cada posición, forma `[len(bytes), 256]`), `bits_per_byte()` (compresión de un texto en bits por byte) y `ByteDecoder` con estado cacheado y decodificación en streaming (un paso por byte).
- Ejecución en CPU o GPU; opcionalmente Triton.

## Casos de uso

- Subagente o implementador en pipelines de agentes: el autor lo plantea como subagente rápido o "implementor" si se post-entrena; con byte-level y un paso por byte puede ejecutar tareas cortas encadenadas con llamadas a herramientas.
- Generación asistida por búsqueda web: el modelo está pensado para combinarse con herramientas de búsqueda en vez de almacenar conocimiento; se usaría como enrutador o generador de consultas en un bucle de razonamiento con resultados externos.
- Investigación sobre tokenización a nivel de byte: permite comparar directamente modelos byte-level frente a subword en tareas de copia exacta, multilingüismo y manejo de ruido en el texto.
- Evaluación de arquitecturas híbridas Mamba-2 + atención: con 12 capas de nucleo y bloques de atención cada cuatro capas, es un banco de pruebas reproducible para medir el efecto de la frecuencia de atención y de las capas Canon.
- Estimación de compresión: la función `bits_per_byte` sirve para medir la capacidad de modelado estadístico de un corpus sobre 0,92 bpb de referencia del entrenamiento.
- Clasificación o puntuación de texto en dispositivos de borde: con 22,3 M de parámetros en el nucleo y ejecución en CPU, es viable para scoring de bytes/logits y filtrado ligero sin GPU.
- Base para post-entrenamiento propio: con licencia Apache 2.0 y código incluido, es un punto de partida para experimentos de instrucción o de agentes pequeños.
- Procesamiento multilingüe sin tokenizador: útil en dominios con vocabulario abierto (código, símbolos, idiomas con poca representación subword), donde el byte-level evita tokens fuera de vocabulario.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sin herramientas (uso distinto del previsto, por ser un modelo base sin post-entrenamiento):

| Benchmark | Score |
|---|---|
| HellaSwag | 28,5 |
| ARC-Easy | 35,4 |
| ARC-Challenge | 21,5 |
| PIQA | 55,7 |
| Winogrande | 51,3 |
| LAMBADA | 17,4 |
| MMLU | 25,1 |
| GSM8K | 1,1 |

No se han publicado comparativas frente a otros modelos en la información disponible. Además, el autor informa de una pérdida de validación final de aproximadamente 0,92 bits por byte (bpb).

## Requisitos de hardware

- Tamaño del repositorio: 1,2 GB; los pesos se almacenan en fp32 (`model.safetensors`, ~1,2 GB), lo que fija ese tamaño aproximado de memoria de peso en fp32; en GPU (bf16 en decoder) el consumo baja respecto a fp32, pero no se publican cifras concretas de VRAM.
- Ejecuta en CPU y GPU; el autor lo destina a dispositivos de borde.
- GPU recomendadas: no disponible; el código soporta CUDA, con compilación opcional del paso de un byte en Triton (tarda un minuto o dos en el primer uso).
- Dependencias: Python 3.10+, `torch>=2.4`, `safetensors`, `huggingface_hub`; Triton opcional.
- Despliegue: librería propia `trickle` (carga local del repositorio mediante `snapshot_download`), script `generate.py` por línea de comandos y clase `ByteDecoder` en streaming. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: el autor reporta más de 1 KB por segundo de decodificación con batch 1 en un motor de inferencia propio optimizado para su hardware, no publicado; las cifras en hardware convencional no están disponibles.
- Advertencia del autor: para trabajos extensos, evaluaciones largas o post-entrenamiento recomienda desarrollar y optimizar un harness y un motor de inferencia propio.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible. A modo de referencia estructural, las alternativas que el propio autor cita como inspiración son H-net (diseño "hourglass" de agrupación de bytes) y Mamba-2 (mixer recurrente), pero no hay datos de parámetros, contexto ni rendimiento de esos trabajos en la ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Trickle 1.0 291M (22M core) Base | 290,7 M totales (22,3 M nucleo) | Entrenado a 64 KB | Apache 2.0 | Pesos en safetensors + código `trickle` |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: para cualquier uso real se requiere post-entrenamiento.
- El autor afirma explícitamente que no liberará ninguna versión post-entrenada de Trickle 1.0.
- No está orientado a conocimiento factual: el autor declara que "el trabajo de conocimiento está en la pura casualidad" (MMLU 25,1) y que el modelo no pretende almacenar conocimiento.
- Riesgo alto de alucinación en hechos y de generación incoherente en tareas de instrucción, dado el bajo rendimiento en GSM8K (1,1) y LAMBADA (17,4).
- Sin herramientas integradas de facto: el soporte de tool calling es una intención de diseño, no una capacidad entrenada.
- La ventana de contexto planificada de 4 MB (~1 M tokens equivalentes) no se implementó; el límite práctico del entrenamiento es 64 KB, y el estado recurrente no cruza el byte `0x00` de separación de documentos.
- Soporte lingüístico documentado en cuatro idiomas (inglés, alemán, francés, español) según los metadatos; calidad en ese eje no está medida.
- Los pesos en fp32 ocuparían aproximadamente 1,2 GB; no se publican recetas de cuantización.
- El rendimiento de decodificación depende fuertemente del motor de inferencia; el autor no libera el suyo y recomienda construir uno propio antes de usos extensos.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero sin garantías ni soporte del autor.
- Último detalle del repositorio: 0 descargas y 0 likes en el Hub en la fecha de consulta, lo que indica ausencia de validación por terceros.

## Enlaces

- Hugging Face (SLM-Records): https://huggingface.co/SLM-Records/periclinelabs__Trickle-1.0-291M-22M-Core-Base
- Hugging Face (autor, referenciado en la model card): https://huggingface.co/periclinelabs/Trickle-1.0-291M-22M-Core-Base
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
