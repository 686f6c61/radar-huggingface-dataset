# vrfai/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y cuantizado por vrfai mediante la herramienta llm-compressor del proyecto vLLM. El objetivo es reducir el peso del checkpoint de 114 GB a 47 GB y la memoria de pesos en vLLM de 66,3 GiB a 23,2 GiB, manteniendo la práctica totalidad de la precisión del modelo original. Está pensado para despliegues en GPUs Blackwell con kernels nativos NVFP4, aunque puede ejecutarse en otras GPUs mediante emulación.

El modelo base es un transformer híbrido con encoder de visión, arquitectura MoE con 256 expertos (8 enrutados + 1 compartido activos), atención lineal Gated DeltaNet combinada con Qwen Sparse Attention, y una tabla de embeddings de n-gramas de 10 millones de entradas. Declara 35B parámetros con 3B activos, más 20B de embeddings n-gram y 2B de módulo MTP (multi-token prediction), lo que explica que el recuento real de safetensors ascienda a 56.823.261.843 parámetros. La longitud de contexto se mantiene en 1.048.576 tokens.

La relevancia actual reside en que demuestra que la cuantización NVFP4 (4 bits en coma flotante con bloques de 16) puede aplicarse selectivamente solo a los expertos MoE enrutados, dejando atención, router, encoder de visión y capas críticas en BF16, con una degradación medida de solo 2,56 puntos en MMMU y ruido estadístico en GSM8K. Es una referencia útil para quien planifique servir modelos MoE multimodales de contexto muy largo en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con encoder de visión; MoE con 256 expertos; capas Gated DeltaNet (atención lineal) y Qwen Sparse Attention; MTP integrado |
| Parametros totales | 56.823.261.843 (según safetensors); 35B LM + 20B embeddings n-gram + 2B MTP según model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones, bloques de 16) en expertos MoE enrutados; FP8 en tabla de embeddings n-gram; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base emplea un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet aporta atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de query y 2 de KV con dimensión 256, RoPE de 64 dimensiones, un indexador MQA (4 cabezas de query, 1 de clave compartida, dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas. La tabla de n-gramas contiene 10 millones de bigramas y trigramas inyectados en la capa 2, y el módulo MTP de 2B habilita decodificación especulativa nativa.

El proceso de cuantización de vrfai aplica NVFP4 exclusivamente a los expertos MoE enrutados (40 capas × 256 expertos), mantiene la tabla n-gram en FP8 con una única escala para toda la tabla y deja en BF16 atención, atención lineal, router, experto compartido, residual con puerta, encoder de visión, MTP, embeddings y lm_head. La calibración usó 256 muestras de HuggingFaceH4/ultrachat_200k con hasta 2048 tokens cada una. No se dispone de información sobre el dataset de preentrenamiento ni sobre las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento controlable mediante los niveles `xhigh`, `high`, `low` y `off` del parámetro `reasoning_effort`, más el interruptor `preserve_thinking`.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al encoder de visión integrado.
- Razonamiento matemático y resolución de problemas de múltiples pasos, con soporte de cadenas de pensamiento largas.
- Generación de código y tareas de programación, incluyendo el ejemplo de la model card sobre fusionar listas enlazadas ordenadas.
- Tool calling y function calling nativos, con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Capacidad de agente multi-paso, apoyada por el contexto de 1.048.576 tokens y el razonamiento configurable.
- Recuperación de información en prompts extremadamente largos: la model card reporta localización de un número oculto en un prompt de 190.000 tokens al 15 % y al 85 % de su longitud.
- Decodificación especulativa mediante el módulo MTP integrado (3 tokens especulativos por iteración con `index_share_for_mtp_iteration`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el contexto de 1.048.576 tokens permite mantener historiales de conversación multi-turno muy extensos, con documentación de producto y tickets previos incluidos en el mismo prompt sin truncar.
- Análisis de documentos largos con imágenes: informes financieros, contratos o papers con figuras pueden procesarse en una sola pasada gracias a la combinación de encoder de visión y contexto de un millón de tokens.
- Generación de código en producción: el soporte de tool calling y el parser `qwen4` en vLLM permiten integrarlo en pipelines de CI/CD como agente que consulta APIs, ejecuta tests y propone parches.
- Agentes autónomos multi-paso: los niveles `reasoning_effort` permiten ajustar el coste de cómputo por tarea, usando `low` para pasos rutinarios y `xhigh` para decisiones críticas.
- Despliegue económico en GPUs Blackwell: con 23,2 GiB de pesos en vLLM, un solo acelerador Blackwell puede servir el modelo con contexto largo, reduciendo el coste por token frente al BF16.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de NVFP4 selectivo en modelos MoE multimodales, con evaluación publicada en GSM8K y MMMU.
- Procesamiento de corpus masivos con recuperación de detalles: la capacidad demostrada de localizar información en prompts de 190.000 tokens lo hace adecuado para tareas de needle-in-a-haystack sobre archivos extensos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con vLLM sobre una H100 (sin kernels NVFP4 nativos, usando emulación `--moe-backend emulation`), decodificación greedy, thinking desactivado y máximo 4096 tokens de salida, con lmms-eval:

| Benchmark (accuracy, %) | Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B-NVFP4 | Diferencia |
|---|---|---|---|
| GSM8K | 95,83 | 96,29 | +0,45 |
| MMMU (val) | 74,56 | 72,00 | -2,56 |

La model card indica que la diferencia en GSM8K (1.319 preguntas) está dentro del ruido entre ejecuciones y que la caída en MMMU (900 preguntas) tiene p = 0,08. Los prompts piden terminar con una línea "Answer: ...", por lo que las cifras no son comparables con resultados publicados de terceros. No se midió velocidad en Blackwell.

## Requisitos de hardware

- VRAM para pesos en vLLM: 23,2 GiB con NVFP4, frente a 66,3 GiB del modelo base en BF16.
- Checkpoint en disco: 47 GB (frente a 114 GB del base).
- GPUs recomendadas: cualquier GPU Blackwell para kernels NVFP4 nativos; en GPUs sin soporte NVFP4 (por ejemplo H100) es necesario `--moe-backend emulation`, que no es representativo en velocidad y no funciona junto con los drafts MTP.
- GPU de consumo: no disponible; la información proporcionada no confirma compatibilidad con RTX 4090 u otras GPUs consumer.
- RAM de host: la tabla de n-gramas se mantiene por defecto en RAM del sistema; con poca memoria puede usarse `--engram-config '{"disk_offload": true}'`.
- Opciones de despliegue: vLLM con soporte Qwen4 (imagen `vllm/vllm-openai:qwen4`), API compatible con OpenAI, parser de razonamiento `qwen4` y parser de tool calls `qwen4`.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se midió la velocidad en Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B LM / 3B activos + 20B n-gram + 2B MTP | 1.048.576 | NVFP4 selectivo + FP8 + BF16 | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B (BF16) | 35B LM / 3B activos + 20B n-gram + 2B MTP | 1.048.576 | BF16 | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-FP8 | 35B LM / 3B activos + 20B n-gram + 2B MTP | 1.048.576 | FP8 | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La evaluación NVFP4 se realizó con emulación en H100; el rendimiento real en velocidad sobre Blackwell no está medido ni publicado.
- El modo de emulación NVFP4 no es compatible con los drafts MTP, por lo que no puede combinarse con decodificación especulativa en GPUs sin soporte nativo.
- Caída de 2,56 puntos en MMMU respecto al BF16, estadísticamente marginal (p = 0,08) pero relevante en tareas de visión donde cada punto cuenta.
- Los benchmarks publicados usan un formato de prompt propio ("Answer: ..."), por lo que no son directamente comparables con cifras de terceros.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplican las advertencias habituales de los modelos generativos.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- La tabla de n-gramas de 20B parámetros requiere RAM de host considerable o descarga desde disco, lo que puede afectar a la latencia en despliegues con memoria limitada.
- Requiere una build de vLLM con soporte Qwen4 y `--trust-remote-code`; no es compatible con versiones estándar sin ese soporte.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base enlazada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vrfai/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Versión FP8 del mismo autor: https://huggingface.co/vrfai/Qwen4-35B-A3B-FP8
- Perfil del autor: https://huggingface.co/vrfai
- llm-compressor: https://github.com/vllm-project/llm-compressor
- lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
