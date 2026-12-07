# Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF

## Resumen

Qwen4-35B-A3B TR2.53-G es una cuantización ternaria del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Ternii (Wai Chung) bajo licencia Apache-2.0. Emplea una técnica propia denominada TR Quantisation, que traduce los pesos originales en BF16 a trits (dígitos -1, 0 y +1), con dos o tres trits por peso y una escala de 16 bits por grupo. No requiere reentrenamiento: parte directamente de los pesos BF16 de Qwen, no de ningún checkpoint de NVIDIA.

El modelo base es un transformer con mezcla de expertos (MoE) de 55.518.065.792 parámetros totales, del que se activan aproximadamente 3.000 millones por token (la nomenclatura A3B lo indica). Qwen4 incorpora además una tabla de embeddings n-gram de 20.500 millones de pesos y capas mezcladoras de hiperconexión, que en esta cuantización se almacenan a 8 bits (Q8_0). El resultado se empaqueta en un único archivo GGUF de 30,9 GB, del cual unos 14 GB corresponden a esa tabla n-gram, que se lee por filas directamente del disco y no se carga en la GPU.

La relevancia de esta ficha es doble: por un lado, demuestra que es viable ejecutar un MoE de 55.000 millones de parámetros en hardware de consumo (Mac con Apple Silicon desde 32 GB de memoria unificada, o una DGX Spark) gracias a la compresión ternaria; por otro, requiere un llama.cpp parcheado, ya que los tipos de tensor TQ9_128 y TQ27_128 no existen en la versión upstream. Las compilaciones estándar, LM Studio y Ollama no pueden cargar el archivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con tabla de embeddings n-gram y mezcladores de hiperconexión (Qwen4) |
| Parámetros totales | 55.518.065.792 (55,5B) |
| Parámetros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | Hasta 32k en las pruebas del autor (16 GiB de VRAM a 32k); contexto nativo del modelo base no disponible |
| Tipos de cuantización | Ternaria TR2.53-G: 2,53 trits por peso de media global (2,25 trits en los 34,7B de pesos de expertos, atención, embedding y cabeza de salida); tabla n-gram a 3 trits; mezcladores de hiperconexión a 8 bits (Q8_0); routers, normas y tensores pequeños a 16 o 32 bits |
| Idiomas soportados | Inglés (declarado en la model card; el modelo base podría soportar más, no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos de tensor TQ9_128 y TQ27_128, específicos de llama.cpp parcheado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 55,5B de parámetros totales y unos 3B activos por token. Qwen4 introduce dos componentes propios: una tabla de embeddings n-gram de 20,5B de pesos, que se consulta por filas durante la inferencia, y mezcladores de hiperconexión. La cuantización TR2.53-G no reentrena el modelo: traduce los pesos BF16 a trits mediante códigos calibrados con GPTQ (el sufijo -G), con una escala de 16 bits por grupo de pesos. El presupuesto efectivo de los 34,7B de pesos no pertenecientes a la tabla n-gram es de 2,25 trits por peso, idéntico al de la anterior cuantización Qwen3.6-35B-A3B TR2.25-G del mismo autor; el 2,53 del nombre refleja únicamente el distinto recuento al incluir la tabla n-gram a 3 trits.

El autor declara que los datos de entrenamiento del modelo base incluyen los conjuntos OpenCodeInstruct (NVIDIA), hendrycks_math (EleutherAI), gsm8k (OpenAI), oasst2 (OpenAssistant) y aya_dataset (Cohere Labs), aunque no se detalla el número de tokens ni la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la propia cuantización ternaria con decodificación especulativa n-gram opcional: el runtime adivina los siguientes tokens a partir de texto ya presente en la conversación y el modelo los verifica en un solo lote. El autor probó además un borrador MTP (multi-token prediction) y lo descartó por ser más lento: en un M5 Max rindió 96,9 frente a 104,9 tokens/s con un token de borrador, y en un iPhone 18 Pro Max varió entre un -1 % y un +7 % según el prompt.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento activable o desactivable mediante el flag `--reasoning off` del servidor.
- Razonamiento matemático y resolución de problemas, según los conjuntos de datos de entrenamiento declarados (hendrycks_math, gsm8k).
- Generación y edición de código, con OpenCodeInstruct como parte del corpus declarado.
- Edición de documentos y reescritura de texto, aprovechando la decodificación especulativa n-gram cuando la respuesta repite contenido del prompt.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Capacidades multilingües: la model card solo declara inglés; el modelo base podría tener más idiomas, pero no está confirmado.
- No incluye codificador de visión: es un modelo exclusivamente de texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo de razonamiento está disponible.

## Casos de uso

- Asistente de código local en un Mac: el modelo puede generar y editar código sin enviar datos a ningún servidor, y la decodificación n-gram acelera las respuestas que repiten fragmentos del prompt, típico en tareas de edición de código.
- Chat privado en el escritorio: con el script de inicio rápido, todo el procesamiento ocurre en la máquina del usuario; adecuado para conversaciones con información sensible que no debe salir del dispositivo.
- Razonamiento matemático asistido: el modo de razonamiento permite respuestas más elaboradas en problemas de matemáticas, a costa de respuestas más largas al mismo ritmo de tokens por segundo.
- Despliegue en DGX Spark para experimentación: los binarios Linux arm64 con CUDA del release permiten ejecutar el modelo con `-ngl 99` en un equipo compacto de sobremesa.
- Prototipado de aplicaciones con llama.cpp: al exponer una API compatible con llama-server, se puede integrar en pipelines locales de generación de texto para pruebas de concepto.
- Evaluación de cuantizaciones ternarias: útil para investigadores que quieran medir la pérdida de calidad de TR2.53-G frente al modelo BF16 original en tareas de código y matemáticas.
- Procesamiento por lotes de documentos en un servidor Linux arm64: el archivo GGUF único y el runtime con CPU y CUDA permiten ejecutar inferencias sin GPU de gran formato.

## Benchmarks y rendimiento

El autor publica datos de velocidad, no de calidad. En un MacBook Pro M5 Max de 128 GB con el modelo completamente en memoria, sin borrador especulativo, los resultados son los siguientes (la tabla de la model card quedó truncada en la información disponible, por lo que solo se recogen los datos completos):

| Métrica | Valor |
|---|---|
| Decodificación (llama-bench tg128) | 104,9 tokens/s (sin borrador) |
| Decodificación con borrador MTP de 1 token | 96,9 tokens/s |
| Prompt de 512 tokens | no disponible (tabla truncada) |
| Prompt de 2.048 tokens | no disponible (tabla truncada) |
| Comparación Q4_K_M en llama.cpp upstream b13023 | no disponible (tabla truncada) |

En cuanto a corrección numérica, el autor verificó que los binarios publicados producen logits idénticos bit a bit a su compilación de desarrollo en seis prompts de entre 49 y 4.056 tokens, con 9.997 vectores de logits comparados tanto en CUDA sobre DGX Spark como en Metal sobre M5 Max. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GiB de memoria de GPU a 32k de contexto en Mac; el archivo completo ocupa 30,9 GB en disco, de los cuales unos 14 GB son la tabla n-gram que no se carga en la GPU.
- Mac con Apple Silicon: completamente en memoria desde 32 GB de memoria unificada; en equipos de 16 a 24 GB el modo es experimental, con los expertos en el SSD tras una caché de 8.400 MiB (`LLAMA_MOE_SSD=1`, `LLAMA_MOE_CACHE_MIB=8400`).
- DGX Spark: binarios Linux arm64 con CPU y CUDA, añadiendo `-ngl 99`.
- GPU de consumo tipo RTX 4090: no disponible en la información proporcionada; el autor solo documenta Apple Silicon y DGX Spark.
- Opciones de despliegue: exclusivamente llama.cpp parcheado (serie de parches sobre ggml-org/llama.cpp en el commit ff5a233; binarios listos llama.cpp-tr-b11721-r12). No funciona con llama.cpp upstream, LM Studio ni Ollama.
- Latencia y throughput: 104,9 tokens/s de decodificación en M5 Max de 128 GB sin borrador; el borrador n-gram está activado por defecto en el script de inicio rápido y se desactiva con `TR_NGRAM=0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B TR2.53-G (este) | 55,5B totales, ~3B activos | hasta 32k probado | Ternaria TR2.53-G, GGUF | Apache-2.0 | llama.cpp parcheado, macOS arm64 y Linux arm64 |
| Qwen3.6-35B-A3B TR2.25-G (Ternii) | no disponible | no disponible | Ternaria TR2.25-G | Apache-2.0 (presumible) | llama.cpp parcheado |
| Qwen3.8-Flash-Next (180B) TR2.31-G (Ternii) | 180B | no disponible | Ternaria TR2.31-G | no disponible | llama.cpp parcheado |
| Qwen4-35B-A3B (BF16 original) | 55,5B totales, ~3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face, runtime estándar |

La comparación con modelos de otras familias o de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere un llama.cpp parcheado: los tipos de tensor TQ9_128 y TQ27_128 no existen en upstream, por lo que las compilaciones estándar, LM Studio y Ollama no pueden cargar el archivo.
- Solo texto: no incluye codificador de visión.
- Idioma declarado: únicamente inglés; el rendimiento en castellano no está verificado.
- La decodificación especulativa n-gram altera ligeramente las salidas (los empates cercanos pueden resolverse de otra forma) y la precisión con borrador no fue medida para este modelo.
- El borrador MTP fue descartado por el autor: era más lento que no usar borrador en todas las longitudes probadas en M5 Max.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- En Mac de 16 a 24 GB el modo con expertos en SSD es experimental y depende de una caché de 8.400 MiB.
- El modelo base Qwen4-35B-A3B es de diciembre de 2026 según la fecha de creación del repositorio; verificar la revisión `849378c8` al descargar.
- Licencia Apache-2.0: permite uso comercial, pero el runtime parcheado es un componente separado cuya licencia debe verificarse en el repositorio tritq-vllm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime: https://github.com/ternii-ai/tritq-vllm
- Runtime llama.cpp parcheado: https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios listos (llama.cpp-tr-b11721-r12): https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r12
- Script de inicio rápido para Mac: https://github.com/ternii-ai/tritq-vllm/blob/main/mac/qwen4-35b.sh
- Cuantización anterior Qwen3.6-35B-A3B TR2.25-G: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Cuantización Qwen3.8-Flash-Next (180B) TR2.31-G: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF
