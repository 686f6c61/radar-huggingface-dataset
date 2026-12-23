# tirex2001/Qwen4-35B-A3B-Swift-DACAN

## Resumen

Qwen4-35B-A3B-Swift-DACAN es una cuantización de texto del modelo oficial Qwen/Qwen4-35B-A3B (revisión `849378c8db0d4537b7c6731738147378729d8920`), publicada por el usuario tirex2001 y pensada para ejecutarse en el motor DACAN, desarrollado por el mismo autor. Se trata de un modelo MoE con 40 capas y 256 expertos enrutados por capa (top-8), cuantizado en NVFP4 para las matrices de expertos y Q8_0 para el resto, con el objetivo de ejecutar un modelo de decenas de miles de millones de parámetros en GPUs de consumo como la RTX 2080 Ti de 22 GB.

La cuantización se generó a partir de los pesos BF16 originales, no de un GGUF intermedio, y se distribuye en dos shards GGUF que forman un único modelo. El repositorio incluye además un proyector de visión (`mmproj/`) y una cabeza MTP (multi-token prediction) para decodificación especulativa, ambos en carpetas separadas. Su relevancia actual radica en que demuestra que un MoE de esta escala puede servirse a más de 120 tok/s en dos RTX 2080 Ti y sostener contextos de hasta 1M de tokens apoyándose en RAM del sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp en DACAN), 40 capas × 256 expertos enrutados, top-8 |
| Parámetros totales | 55.518.096.512 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (contexto nativo declarado en metadatos; no medido) |
| Tipos de cuantización | NVFP4 (expertos gate/up/down, con una escala FP32 por cada una de 30.720 matrices), Q8_0 (PLE, proyecciones densas, embeddings, salida), BF16/F16/F32 para tensores sensibles |
| Idiomas soportados | Inglés y ruso (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards), más `mmproj` GGUF y cabeza MTP en carpetas separadas |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados por capa y top-8 activos, más una tabla PLE (probablemente "parallel lookup embedding" o similar) de 160.003.584 filas × 128 valores almacenada en Q8_0 (21.760.487.424 bytes) que puede residir en RAM del sistema. Las matrices de los expertos se cuantizan en NVFP4 con una escala FP32 por matriz, mientras que las proyecciones densas, embeddings y la cabeza de salida usan Q8_0, con tensores sensibles en BF16/F16/F32 según el mapa de tipos del repositorio.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card se centra en el proceso de cuantización y no en el entrenamiento del modelo base. Como innovaciones técnicas destacables, el repositorio incluye una cabeza MTP (multi-token prediction) para decodificación especulativa que propone hasta dos tokens por adelantado y el modelo principal los verifica en una pasada; se ofrecen dos versiones (`mtp-q8-small/` y `mtp-q2/`) con tasas de aceptación del 71-77 % y 81-100 % respectivamente. También se documenta la necesidad de un motor con arquitectura `qwen4exp` y tokenizer `qwen4` (BPE con ignore_merges).

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento y modo de pensamiento (la model card menciona "reasoning" y recomienda `reasoning_budget_tokens: 4096` cuando se adjuntan herramientas).
- Soporte de tool calling / function calling, aunque el formato nativo del modelo está roto (`<tool_call>read_file>`, `17=browser_vision({"…"})`, `terminal<command>…`) y requiere el parser de DACAN con `tool_call_recovery` para recuperar cinco de esas formas.
- Capacidades de visión mediante el proyector `mmproj/mmproj-Qwen4-35B-A3B-Q8_0.gguf` (614.194.208 bytes) y el encoder `dacan-vision` incluido en el archivo del motor; el modelo no ve imágenes por sí solo.
- Decodificación especulativa mediante la cabeza MTP, que acelera el decode sin alterar el texto final.
- Contexto nativo declarado de 1.048.576 tokens, aunque el autor advierte que es un dato de metadatos y no una longitud medida ni un volumen que quepa por sí solo en VRAM.
- Capacidad multilingüe limitada a inglés y ruso; la model card advierte de fugas de escritura CJK en texto ruso que se mitigan con un veto de logits sobre tokens CJK (−100 al id) o con LoRAs de la comunidad.

## Casos de uso

- Atención al cliente automatizada en ruso e inglés: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de 1M de tokens, aunque en la práctica el autor recomienda 131.072 tokens con dos slots para un punto de trabajo estable.
- Asistente de código con tool calling: integrado en el motor DACAN con `tool_call_recovery`, puede invocar herramientas de lectura de archivos o terminal, si bien el formato nativo de llamadas está roto y requiere el parser de recuperación.
- Generación de texto en producción sobre GPUs de consumo: con dos RTX 2080 Ti de 22 GB se obtienen 127,6-128,8 tok/s en decode y 3.610-3.871 tok/s en prefill para un usuario, lo que lo hace viable en estaciones de trabajo modestas.
- Procesamiento de documentos largos con contexto extendido: en una sola tarjeta de 22 GB con `--kv-resident 131072` y el resto en RAM, el modelo sostiene contextos de 128k a 1M con velocidades de 77,9-83,3 tok/s y un consumo de RSS de 38,7-50,9 GB.
- Análisis de imágenes con el proyector `mmproj`: añadiendo el encoder `dacan-vision` y el bloque `vision` en la configuración del servidor, el modelo puede procesar imágenes, aunque el autor no ha publicado mediciones de velocidad para visión.
- Servicio multi-usuario con `--batch 2`: el autor reporta 13-105 tok/s totales con dos usuarios simultáneos y un punto de trabajo de 131.072 tokens de contexto, adecuado para entornos de desarrollo compartido.
- Aceleración de inferencia mediante decodificación especulativa: con la cabeza MTP y los flags `--spec-min-p 0.7 --mtp-max-t 2 --spec 2`, el decode se mantiene en 117,7-124,3 tok/s con tasas de aceptación del 71-100 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). El autor únicamente reporta mediciones de rendimiento del motor DACAN:

| Escenario | Decode | Prefill | Notas |
|---|---|---|---|
| 2× RTX 2080 Ti 22 GB, 1 usuario | 127,6-128,8 tok/s | 3.610-3.871 tok/s | CUDA 13, driver 620.70.10 |
| 2× RTX 2080 Ti, `--batch 2` | 13-105 tok/s totales | No disponible | Contexto de trabajo 131.072 |
| 1× RTX 2080 Ti 22 GB, 128k | 82,6 tok/s | No disponible | RSS 38,7 GB |
| 1× RTX 2080 Ti 22 GB, 256k | 77,9 tok/s | No disponible | RSS 42,3 GB |
| 1× RTX 2080 Ti 22 GB, 512k | 83,3 tok/s | No disponible | RSS 45,2 GB |
| 1× RTX 2080 Ti 22 GB, 1M | 78,8 tok/s | No disponible | RSS 50,9 GB |
| MTP q2 (2× 2080 Ti) | 111,5-123,6 tok/s | No disponible | Aceptación 81-100 % |
| MTP q8 (2× 2080 Ti) | 117,7-124,3 tok/s | No disponible | Aceptación 71-77 % |

## Requisitos de hardware

- VRAM estimada: el autor reporta RSS de 38,7-50,9 GB para una sola RTX 2080 Ti de 22 GB con contextos de 128k a 1M, lo que implica que parte del modelo (la tabla PLE y la KV cache) reside en RAM del sistema.
- GPU recomendadas: RTX 2080 Ti de 22 GB (sm75) es la plataforma de referencia del autor; no se reportan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en dos RTX 2080 Ti de 22 GB (127,6-128,8 tok/s) o en una sola con contextos extendidos apoyándose en RAM.
- Opciones de despliegue: el modelo requiere el motor DACAN con arquitectura `qwen4exp` y tokenizer `qwen4`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 127,6-128,8 tok/s y prefill de 3.610-3.871 tok/s con dos tarjetas y un usuario; con dos slots, 13-105 tok/s totales. El arranque con 1M × 2 slots a través de RAM requiere 34 GB de RAM fijada (pinned) y unos 289 s de inicio.
- La decodificación fusionada del motor (`DACAN_QFUSE`) está desactivada en esta cuantización porque provoca colapso en respuestas largas (repetición tras ~500 palabras); sin ella el rendimiento es de 115-119 tok/s frente a 97-115 tok/s con ella.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. El modelo base es Qwen/Qwen4-35B-A3B, del que esta ficha es una cuantización, pero no se han publicado benchmarks que permitan compararlo con alternativas de la misma categoría (por ejemplo, otros MoE de 30-40B como Mixtral o DeepSeek-MoE). Tampoco se conocen cuantizaciones alternativas del mismo modelo base con las que comparar rendimiento.

## Limitaciones y advertencias

- El formato nativo de tool calling del modelo está roto y requiere el parser `tool_call_recovery` de DACAN para recuperar cinco formas de llamada.
- Con herramientas adjuntas y modo de pensamiento, el autor reporta 32/32 fallos por bucles en un día de uso, a cualquier longitud de prompt; las mitigaciones son `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`.
- La decodificación fusionada (`DACAN_QFUSE`) provoca colapso en respuestas largas (repetición de fragmentos o etiquetas especiales en bucle tras ~500 palabras); debe desactivarse.
- El modelo base inserta ocasionalmente caracteres CJK en texto ruso; se mitiga con un veto de logits sobre tokens CJK (−100 al id), con un coste de ~24 % de velocidad en respuestas cortas, o con LoRAs de la comunidad (Russian-Fix-LoRA, Multilingual-Fix-LoRA).
- La longitud de contexto de 1.048.576 tokens es un dato de metadatos, no una longitud medida ni un volumen que quepa por sí solo en VRAM.
- El modelo no ve imágenes por sí mismo; requiere el encoder `dacan-vision` y el proyector `mmproj`, y no se han publicado mediciones de velocidad para visión.
- La cabeza MTP no está cubierta por `SHA256SUMS` del directorio principal; `mtp-q2/` tiene su propio `SHA256SUMS`.
- La integridad del directorio debe verificarse con `sha256sum -c SHA256SUMS`.
- El modelo solo soporta inglés y ruso según la model card; no se declaran otros idiomas.
- La licencia es Apache 2.0, lo que permite uso comercial, pero el motor DACAN tiene su propia licencia y condiciones que deben revisarse por separado.
- No se dispone de datos sobre sesgos, tasas de alucinación ni comportamiento en dominios específicos más allá de las advertencias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirex2001/Qwen4-35B-A3B-Swift-DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor DACAN (repositorio): https://github.com/tirex999/DACAN
- Releases del motor DACAN (incluye `dacan-vision`): https://github.com/tirex999/DACAN/releases
- Sección de visión del README del motor: https://github.com/tirex999/DACAN#images-vision
- Russian-Fix-LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
