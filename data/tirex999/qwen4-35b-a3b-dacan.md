# tirex999/Qwen4-35B-A3B-DACAN

## Resumen

Qwen4-35B-A3B-DACAN es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B (revisión `849378c8db0d4537b7c6731738147378729d8920`), publicada por el usuario tirex999 y pensada para ejecutarse con el motor de inferencia DACAN, desarrollado por el mismo autor. El modelo original es un transformer MoE (Mixture of Experts) con 40 capas y 256 expertos enrutados por capa, activando los 8 principales (top-8) en cada token. Los metadatos del Hub indican 55.518.096.512 parámetros totales, coherentes con el nombre comercial de 35B-A3B (35.000 millones totales, 3.000 millones activos).

La cuantización emplea NVFP4 para las matrices de los expertos (gate/up/down) con una escala FP32 por cada una de las 30.720 matrices, Q8_0 para la tabla PLE (160.003.584 filas × 128 valores, 21.760.487.424 bytes), y Q8_0 para proyecciones densas, embeddings y salida, con tensores sensibles en BF16/F16/F32 según el mapa de tipos del repositorio. El resultado ocupa 45,9 GB repartidos en dos shards GGUF que deben cargarse juntos.

Su relevancia práctica radica en que permite ejecutar un MoE de 35B con contexto nominal de 1.048.576 tokens en dos RTX 2080 Ti de 22 GB (sm75), logrando 127,6–128,8 tok/s en decodificación y 3.610–3.871 tok/s en prefill según las mediciones del autor. Incluye además un cabezal MTP (multi-token prediction) para decodificación especulativa y un proyector de visión separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en el motor DACAN), 40 capas × 256 expertos enrutados, top-8 |
| Parametros totales | 55.518.096.512 (metadatos del Hub) |
| Parametros activos | 3B (según denominación 35B-A3B) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo en metadatos; no medido ni residente en VRAM por sí solo) |
| Tipos de cuantizacion | NVFP4 (expertos gate/up/down, escala FP32 por matriz), Q8_0 (PLE, proyecciones densas, embeddings, salida), BF16/F16/F32 (tensores sensibles) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards; requiere motor con arquitectura `qwen4exp` y tokenizador `qwen4` BPE con `ignore_merges`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa, de los cuales se activan 8 por token. La cuantización se realizó desde los pesos BF16 originales (no desde un GGUF ya existente) y las tarjetas gráficas no participan en la creación de los pesos. La tabla PLE (160.003.584 filas × 128 valores, en Q8_0) puede residir en RAM del sistema, lo que reduce la presión sobre VRAM.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se menciona que el cabezal MTP fue entrenado junto con el modelo base y no forma parte del conjunto principal de pesos. El motor DACAN implementa decodificación especulativa mediante este cabezal MTP, que propone hasta dos tokens por adelantado y el modelo principal verifica en una pasada; el texto final no se ve afectado porque los borradores incorrectos se descartan.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento y modo de pensamiento (la model card menciona fallos en bucle cuando se adjuntan herramientas con razonamiento activado; se recomienda `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`).
- Tool calling / function calling, aunque el formato nativo del modelo está roto (`<tool_call>read_file>`, `17=browser_vision({"…"})`, `terminal<command>…`); el parser de DACAN con `tool_call_recovery` recupera cinco de esas formas a `tool_calls` normales.
- Capacidades de agente y razonamiento multi-paso, con las advertencias anteriores sobre bucles.
- Visión: el modelo no ve imágenes por sí solo; requiere el codificador `dacan-vision` (incluido en el archivo del motor DACAN) y el proyector `mmproj/mmproj-Qwen4-35B-A3B-Q8_0.gguf` (Q8_0, 614.194.208 bytes).
- Decodificación especulativa mediante cabezal MTP (carpetas `mtp-q8-small/` y `mtp-q2/`).
- Contexto largo nominal de 1.048.576 tokens, con soporte de KV en RAM (`--kv-resident 131072`) para dos slots a 1M.

## Casos de uso

- Atención al cliente multi-turno en ruso e inglés: el modelo gestiona conversaciones con contexto de hasta 1M tokens nominales, aunque en la práctica el autor recomienda un punto de trabajo de 131.072 tokens con dos slots simultáneos. Es adecuado porque mantiene coherencia en diálogos largos y el coste de VRAM se controla con KV en RAM.
- Generación de código en pipelines de CI/CD: soporta tool calling (con recuperación mediante `tool_call_recovery`) y puede integrarse en flujos que invocan herramientas externas. La cuantización NVFP4 de los expertos reduce el espacio a 45,9 GB, permitiendo ejecutarlo en dos GPUs de 22 GB.
- Asistente de razonamiento con presupuesto acotado: el modo de pensamiento con `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64` evita los bucles observados cuando se adjuntan herramientas, lo que lo hace viable para tareas de análisis que requieren pasos intermedios.
- Procesamiento de documentos extensos (hasta 1M tokens) en una sola GPU de 22 GB: con `--kv-resident 131072` y KV en RAM, el modelo arranca y responde a ~100 tok/s por slot, con un coste de 34 GB de RAM fijada y ~289 s de arranque. Útil para resúmenes o análisis de corpus largos.
- Despliegue en hardware de gama alta antigua (RTX 2080 Ti, sm75): el motor DACAN está optimizado para estas tarjetas, alcanzando 127,6–128,8 tok/s en decodificación y 3.610–3.871 tok/s en prefill con dos tarjetas y un usuario. Es una alternativa para equipos sin GPUs de última generación.
- Visión por computador en entornos con recursos limitados: con el proyector `mmproj` y el codificador `dacan-vision`, el modelo puede describir imágenes, aunque el autor no ha publicado mediciones de velocidad para visión.
- Servicio multi-usuario con dos slots: con `--batch 2` y contexto de 131.072 tokens, el rendimiento agregado es de 13–105 tok/s, adecuado para cargas ligeras de dos usuarios concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas mediciones son de rendimiento de inferencia del autor:

| Escenario | Hardware | Decodificación | Prefill |
|---|---|---|---|
| 1 usuario | 2× RTX 2080 Ti 22 GB (sm75) | 127,6–128,8 tok/s | 3.610–3.871 tok/s |
| 2 usuarios (`--batch 2`) | 2× RTX 2080 Ti 22 GB | 13–105 tok/s total | no disponible |
| 1 tarjeta, 128k contexto | 1× RTX 2080 Ti 22 GB, `--threads 32` | 82,6 tok/s (RSS 38,7 GB) | no disponible |
| 1 tarjeta, 256k contexto | 1× RTX 2080 Ti 22 GB | 77,9 tok/s (RSS 42,3 GB) | no disponible |
| 1 tarjeta, 512k contexto | 1× RTX 2080 Ti 22 GB | 83,3 tok/s (RSS 45,2 GB) | no disponible |
| 1 tarjeta, 1M contexto | 1× RTX 2080 Ti 22 GB | 78,8 tok/s (RSS 50,9 GB) | no disponible |
| MTP q2 (A/B) | 2× RTX 2080 Ti | 111,5–123,6 tok/s, aceptación 81–100 % | no disponible |
| MTP q8 (A/B) | 2× RTX 2080 Ti | 117,7–124,3 tok/s, aceptación 71–77 % | no disponible |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 45,9 GB en dos shards, por lo que la inferencia completa requiere al menos ~46 GB de VRAM o repartir parte en RAM del sistema (la tabla PLE puede residir en RAM).
- GPU recomendadas: dos RTX 2080 Ti de 22 GB (sm75) es el hardware de referencia del autor; una sola RTX 2080 Ti de 22 GB funciona con KV en RAM (`--kv-resident 131072`) a costa de 34 GB de RAM fijada y ~289 s de arranque.
- Cabe en consumer GPU: sí, en dos RTX 2080 Ti de 22 GB; en una sola tarjeta de 22 GB con contexto reducido y KV en RAM.
- Opciones de despliegue: el motor DACAN es el único soportado explícitamente (`dacan --native <shard 1> ... --serve`), con arquitectura `qwen4exp` y tokenizador `qwen4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 127,6–128,8 tok/s en decodificación y 3.610–3.871 tok/s en prefill con dos RTX 2080 Ti y un usuario; ~100 tok/s por slot con KV en RAM a 1M de contexto.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los únicos modelos relacionados mencionados son adaptadores LoRA comunitarios sobre el mismo base: Russian-Fix-LoRA y Multilingual-Fix-LoRA, que tratan externamente las fugas de caracteres CJK en texto ruso.

## Limitaciones y advertencias

- El modelo base a veces inserta jeroglíficos en texto ruso; la causa está en los pesos. El tratamiento recomendado es un sesgo de logit de −100 sobre tokens CJK (30/30 respuestas limpias en una medición de 30×120 tokens, a costa de ~24 % de velocidad en respuestas cortas; el motor solo acepta el sesgo con un slot).
- Con herramientas adjuntas y razonamiento activado se producen bucles: 32/32 fallos en un día de uso, a cualquier longitud de prompt. Mitigación: `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`.
- El formato nativo de tool calling está roto; requiere el parser de DACAN con `tool_call_recovery`.
- La decodificación fusionada `DACAN_QFUSE` está desactivada en esta cuantización: con ella, tras ~500 palabras la respuesta colapsa en repeticiones; sin ella, las mismas peticiones responden limpiamente y sin pérdida de velocidad (115–119 vs 97–115 tok/s).
- El contexto de 1.048.576 tokens es metadato, no una longitud medida ni un volumen que quepa en VRAM por sí solo.
- La visión requiere el codificador `dacan-vision` y el proyector `mmproj`; no hay mediciones de velocidad publicadas para visión.
- El cabezal MTP no está cubierto por el `SHA256SUMS` del directorio principal; `mtp-q2/` tiene su propio `SHA256SUMS`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN
- Repositorio del motor DACAN: https://github.com/tirex999/DACAN
- Releases de DACAN (incluye `dacan-vision`): https://github.com/tirex999/DACAN/releases
- Sección de visión del README del motor: https://github.com/tirex999/DACAN#images-vision
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
