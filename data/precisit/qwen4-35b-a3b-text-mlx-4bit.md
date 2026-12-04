# precisit/Qwen4-35B-A3B-Text-MLX-4bit

## Resumen

Qwen4-35B-A3B-Text-MLX-4bit es una cuantización de 4 bits en formato MLX del recorrido de texto del modelo Qwen/Qwen4-35B-A3B, publicada por Precisit para su ejecución en Apple Silicon. El paquete contiene únicamente la partición de lenguaje (sin la torre de visión) y está pensado para cargarse con mlx-vlm, no con mlx-lm, porque el cargador estándar todavía no soporta la arquitectura `qwen4_moe`. Se distribuye bajo licencia Apache 2.0, la misma del modelo base.

El modelo upstream es un transformer de tipo mezcla de expertos (MoE) con unos 3B de parámetros activos por token, según la nomenclatura del autor original. El checkpoint cuantizado contiene 28.518.123.427 parámetros en safetensors y un payload de 31,8 GB repartido en 6 shards, con un tamaño efectivo de 4,509 bits por parámetro sobre los 56,4B parámetros de texto del modelo original (la diferencia principal respecto al nombre comercial "35B" es la tabla de embeddings n-gram).

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización MLX muy detallada (grupo 64, affine, con capas críticas preservadas en BF16); por otro, sirve como referencia práctica de rendimiento en hardware de consumo (Mac mini M5 Pro, 64 GB), con 74 tokens/s de generación y 33 GB de memoria pico. No hay resultados de benchmarks estándar publicados, solo métricas internas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) `qwen4_moe`, transformer con DeltaNet, atención dispersa e hiperconexiones; empaquetado para mlx-vlm |
| Parametros totales | 28.518.123.427 (safetensors del checkpoint cuantizado); 56,4B parámetros de texto en el modelo upstream; nombre comercial "35B" |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura "A3B" del modelo base; no medido en este paquete) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits affine, group size 64, uniforme; 4,509 bits efectivos por parámetro |
| Idiomas soportados | No disponibles (el autor mide perplexity en inglés y sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 31.775.670.296 bytes (29,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con innovaciones estructurales poco habituales: bloques DeltaNet, atención dispersa con proyección de indexado, hiperconexiones (hyper-connection block-inject) y una tabla de embeddings n-gram con buffers hash en I64. La cuantización conserva en BF16 los routers MoE, las compuertas de expertos compartidos, los pesos de inyección de hiperconexión, las proyecciones `in_proj_a`/`in_proj_b` de DeltaNet, la proyección del indexador de atención dispersa, las normas y la conv1d. El resto se cuantiza a 4 bits con grupo 64. El paquete incluye el modelo de lenguaje, el `lm_head` no atado, el embedding n-gram (128 shards) y los pesos de la cabeza MTP (que mlx-vlm descarta al cargar).

El proceso de conversión se realizó con `smt`, la herramienta de conversión en Swift de Precisit, con streaming en memoria acotada (0,3 GiB de huella para un intermedio BF16 de 105 GiB). El autor verificó identidad byte a byte de los 1.133 tensores de la partición de texto respecto al origen, rederivó y comprobó cada tensor cuantizado antes de publicar, y validó la carga de los 664 módulos cuantizados instantados con el commit `bb224121` de mlx-vlm. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, con plantilla de chat que entiende `enable_thinking` y `reasoning_effort`.
- Generación de código: el autor reporta 0,65 de pass@1 en HumanEval+ con n=20.
- Razonamiento matemático: 0,95 en GSM8K con n=20.
- Capacidad multilingüe limitada a lo observado por el autor (inglés y sueco); el resto de idiomas no está documentado.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente, aunque la presencia de la cabeza MTP y del modo thinking sugiere soporte de decodificación especulativa.
- Visión: no incluida en este paquete (torre de visión descartada).
- Audio: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete está optimizado para mlx-vlm y permite ejecutar un MoE de ~3B activos en un Mac mini M5 Pro de 64 GB con 33 GB de memoria pico, útil para prototipado sin GPU dedicada.
- Asistentes conversacionales de escritorio: la plantilla de chat con `reasoning_effort` ajustable permite alternar entre respuestas rápidas y modo thinking según la tarea, integrable en aplicaciones macOS nativas.
- Generación de código en entornos de desarrollo locales: con 0,65 de pass@1 en HumanEval+ y 74 tokens/s, es viable como autocompletado o generación de funciones en editores sobre hardware de consumo.
- Razonamiento matemático asistido: el 0,95 en GSM8K lo hace adecuado para resolución de problemas aritméticos de varios pasos en herramientas educativas o de análisis.
- Procesamiento de texto multilingüe (inglés y sueco): el autor mide perplexity de 8,25 en inglés y 12,05 en sueco, por lo que puede emplearse en tareas de resumen o clasificación en esos idiomas.
- Investigación en cuantización: el paquete sirve como referencia reproducible de una receta de cuantización selectiva (capas críticas en BF16) y de su impacto medido en perplexity y benchmarks.
- Despliegue en pipelines de evaluación: al estar empaquetado para mlx-vlm con un commit fijado, puede integrarse en pruebas de regresión de calidad de cuantizaciones en CI sobre runners macOS.

## Benchmarks y rendimiento

El autor publica métricas internas comparando este paquete con `mlx-community/Qwen4-35B-A3B-4bit-text`, ambas con la misma receta nominal (4 bits, g64) pero distintos conversores y cargadores.

| Metrica | Este paquete | mlx-community (4bit-text) |
|---|---:|---:|
| Perplexity held-out (EN + SV, 169 docs, 217.157 tokens) | 10,690 | 10,567 |
| Perplexity inglés | 8,250 | 8,231 |
| Perplexity sueco | 12,050 | 11,860 |
| HumanEval+ pass@1 (n=20, seed 0) | 0,65 | 0,55 |
| GSM8K (n=20) | 0,95 | 1,00 |

El autor advierte que la tabla es una comprobación de cordura, no un ranking: 20 ítems por tarea implican 5 puntos por ítem, y la diferencia de perplexity (+1,2% agrupada, +0,2% en inglés) es sistemática pero no atribuida (posiblemente al cargador, ya que este paquete conserva más capas en BF16). No se midió referencia en BF16 porque el modelo de texto de 112 GB no cabe en los hosts de prueba. Rendimiento: ~1.460 tokens/s de prompt en caliente, 74 tokens/s de generación, 33,0 GB de memoria pico, con prompt de 1.337 tokens y 178 tokens generados en 3 ejecuciones.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~33 GB de pico en inferencia según la medición del autor; el payload ocupa 29,6 GiB.
- Hardware probado: Mac mini M5 Pro con 64 GB de memoria unificada (límite de wired memory de 56 GB) y macOS 27.
- GPU compatibles: Apple Silicon (M-series) con al menos 64 GB de memoria unificada recomendados; no se documenta soporte en GPUs NVIDIA ni AMD.
- ¿Cabe en GPU de consumo? No en GPUs dedicadas convencionales con 24 GB; sí en configuraciones Apple Silicon de 64 GB o más.
- Opciones de despliegue: mlx-vlm (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` o superior) con mlx 0.32.5. mlx-lm no lo carga todavía (issue ml-explore/mlx-lm#2140 abierta). vLLM, llama.cpp, Ollama y TGI no están soportados por este paquete.
- Latencia y throughput: ~1.460 tokens/s de prompt en caliente y 74 tokens/s de generación en el hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-Text-MLX-4bit) | 28,5B en safetensors; 56,4B de texto upstream | No disponible | PPL 10,690; HumanEval+ 0,65; GSM8K 0,95 | Apache 2.0 | Hugging Face, 0 descargas |
| mlx-community/Qwen4-35B-A3B-4bit-text | Mismo modelo base | No disponible | PPL 10,567; HumanEval+ 0,55; GSM8K 1,00 | Apache 2.0 (presumiblemente) | Hugging Face, cargador mlx-lm |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B de texto | No disponible | No medido (no cabe en 64 GB) | Apache 2.0 | Hugging Face, modelo oficial |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión no está incluida, por lo que no puede procesar imágenes.
- Requiere mlx-vlm en un commit concreto de main; no funciona con mlx-lm ni con versiones estables publicadas.
- Solo Apple Silicon: no hay soporte para CUDA, ROCm ni CPU convencional.
- Los benchmarks publicados usan n=20 por tarea, lo que da una resolución de 5 puntos por ítem; no son concluyentes.
- La perplexity es un 1,2% superior a la del paquete comparable, con diferencia sistemática no atribuida; el autor apunta al cargador como causa probable.
- El nombre "35B" no coincide con el tamaño real del checkpoint (28,5B en safetensors, 56,4B de texto upstream); puede inducir a error al planificar memoria.
- Riesgo de alucinación y sesgos: no documentados por el autor; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas: solo se validan inglés y sueco; el resto no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero los pesos son de Qwen y este repositorio es un derivado cuantizado; conviene revisar el LICENSE original.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni historial de mantenimiento más allá del autor.
- La cabeza MTP incluida se descarta al cargar con mlx-vlm, por lo que la decodificación especulativa no está disponible en este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-Text-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete comparable: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Commit de mlx-vlm usado en la prueba de carga: https://github.com/Blaizzy/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Issue de mlx-lm sobre soporte `qwen4_moe`: https://github.com/ml-explore/mlx-lm/issues/2140
- Commit de mlx-lm citado: `7b35ab57` (repositorio ml-explore/mlx-lm)
