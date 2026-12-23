# TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300

## Resumen

NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 es una derivación cuantizada y podada del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por TTGAI. Se trata de un modelo MoE de tipo Mistral Large 5 con arquitectura multimodal image-text-to-text, diseñado específicamente para ejecutarse íntegramente en una única GPU NVIDIA B300 (288 GB) usando los Tensor Cores nativos FP4 y FP8 de Blackwell a través de vLLM.

El modelo conserva los 512 expertos enrutados de cada capa y deja intactas las 20 capas MoE tardías (L42-L86) y los expertos enrutados de MTP (`512 × 7168`). La reducción de huella se logra podando neuronas muertas o casi nulas en 16 capas tempranas (L05-L40) y moviendo los lineales densos a MXFP8 nativo, lo que reduce el peso en GPU de 240,52 GiB a 196,05 GiB (44,5 GiB menos) sin necesidad de kernels CUDA personalizados.

Su relevancia radica en que permite servir un modelo de 422B parámetros totales y 24B activos con contexto de hasta 1M de tokens en una sola tarjeta, manteniendo una calidad muy cercana al teacher BF16 (99,26% Top-1 agregado, KL de 0,0095) y con rendimiento de decodificación de 127-136 tok/s a concurrencia 1 y 39-40 tok/s mediana a 40 usuarios concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral Large 5), multimodal image-text-to-text, con Multi-Token Prediction (MTP, k=3) |
| Parametros totales | 422B (según nombre del modelo) |
| Parametros activos | 24B (según nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) verificado; 262.144 tokens con 22,08× de concurrencia |
| Tipos de cuantizacion | MXFP4 (expertos MoE) + MXFP8 (lineales densos); cuantización nativa Blackwell |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other) |
| Formato de pesos | no disponible (repo de 210 GB, librería vLLM) |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada y podada del base mistralai/NemoChonk-Flash-422B-A24B-Preview (commit fijado `418b84aa0a1f4c912fe220f544f515a44b259389`). La arquitectura subyacente es un transformer MoE de Mistral Large 5 con 36 capas MoE, 512 expertos enrutados por capa, capas MoE tempranas con activación ReLU², y un módulo de Multi-Token Prediction (MTP) con k=3. Incluye visión Pixtral para entrada de imagen y texto.

La innovación técnica principal es la estrategia de compresión: en lugar de re-cuantizar todos los expertos por debajo de 4 bits (como EXL3 o GGUF Q3/IQ3/Q2) o eliminar expertos completos (como REAP), este checkpoint mantiene los 512 expertos y poda neuronas muertas o casi nulas únicamente en 16 capas tempranas (L05-L40), aplicando anchuras uniformes de un solo bucket (`512×3584` en lugar de splits multi-bucket). Las 20 capas MoE tardías (L42-L86) y los expertos enrutados de MTP quedan 100% intactos. Los expertos se almacenan en MXFP4 nativo y los lineales densos en MXFP8 nativo, ejecutándose con los kernels stock `FlashInferCuteDSLMxfp4Experts` y `FlashInferCutedslMxfp8LinearKernel` de vLLM (parche de 14 líneas, sin CUDA personalizado). No se dispone de información sobre el dataset de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modos nativos `low`, `high` y `max` (etiquetas think).
- Capacidad multimodal image-text-to-text mediante visión Pixtral.
- Soporte de tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso.
- Multi-Token Prediction (MTP) con k=3 para acelerar la decodificación (37,9%-42,3% de precisión MTP a c=1; 73,0% a contexto 1M).
- Contexto extenso verificado de hasta 1.048.576 tokens.
- Concurrencia alta: 22,08× a 262.144 tokens de contexto.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262K tokens y 22 usuarios concurrentes simultáneos en una sola B300, manteniendo 39-40 tok/s mediana a c=40, lo que permite atender sesiones largas con historial extenso sin degradar la latencia.
- Generación de código en producción: soporta tool calling y function calling, con una calidad medida de +0,32% de PPL en código y 99,04% Top-1 frente al teacher, adecuado para pipelines de CI/CD y asistentes de código integrados.
- Razonamiento sobre documentos largos: el contexto verificado de 1M tokens (187,49 tok/s a esa longitud, 5,92× KV, 0 OOM) permite analizar contratos, informes o bases de código completas en una sola pasada.
- Análisis de imágenes con texto: la pipeline image-text-to-text con visión Pixtral permite extracción de información de capturas, documentos escaneados o gráficos combinada con razonamiento textual.
- Agentes autónomos multi-paso: los modos de razonamiento `low`/`high`/`max` junto con tool calling y MTP k=3 permiten desplegar agentes que planifican y ejecutan tareas con latencias de 127-136 tok/s a concurrencia 1.
- Servicio de inferencia de alto rendimiento en una sola GPU: con 1.320 tok/s agregados a c=108 y 28-29 tok/s mediana por usuario, es adecuado para despliegues que requieren servir un modelo de 422B sin clúster multi-GPU.
- Evaluación e investigación de técnicas de compresión: el checkpoint documenta comparativas controladas frente a EXL3 y pruning de expertos, útil como referencia para estudiar cuantización nativa en Blackwell.

## Benchmarks y rendimiento

| Metrica (1× NVIDIA B300, TP=1, MTP k=3) | Valor |
|---|---|
| Huella de pesos en GPU (incl. MTP k=3) | 196,05 GiB (vs 240,52 GiB del original) |
| KV cache disponible / extendida (262K ctx) | 68,59 GiB / 54,96 GiB (5,79M tokens) |
| Concurrencia maxima a 262.144 contexto | 22,08× |
| Contexto 1M (1.048.576 tokens) | 187,49 tok/s verificado (5,92× KV, 73,0% MTP acc, 0 OOM) |
| Calidad vs teacher BF16 + MXFP4 8×H200 | +0,46% PPL agregado, 0,0095 KL, 99,26% Top-1 |
| Decode c=1 | 127,7-136,2 tok/s (37,9%-42,3% MTP k=3 acc) |
| Decode c=40 concurrentes | 39,1-40,1 tok/s mediana; 26,2-29,9 tok/s peor usuario |
| Decode c=100 / c=108 | 28,2-29,4 / 27,2-27,3 tok/s mediana (1.320 tok/s agregados) |

Comparativa controlada en la misma B300 frente a EXL3 mixto 3.0/3.5-bit:

| Metrica | EXL3 3.0/3.5-bit | Este MXFP4+MXFP8 | Mejora |
|---|---|---|---|
| Code PPL delta / KL | +1,47% / 0,0199 | +0,32% / 0,0095 (99,04% Top-1) | 2,1× menor KL |
| Aggregate PPL delta / KL | +0,86% / 0,0125 | +0,46% / 0,0095 (99,26% Top-1) | 1,3× menor KL |
| Decode c=1 | 66,7-67,9 tok/s | 127,7-136,2 tok/s | 2,0× más rápido |
| Decode c=40 (tok/s/user) | ~9-10 tok/s | 39,1-40,1 mediana | ~4× más rápido |
| KV extendida (262K ctx) | 31,06 GiB (12,48×) | 54,96 GiB (22,08×) | +23,9 GiB (+77%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 196,05 GiB de pesos en GPU (incluyendo MTP k=3) sobre una única NVIDIA B300 SXM6 AC de 288 GB; quedan 68,59 GiB disponibles para KV cache a 262K de contexto (54,96 GiB extendida, 5,79M tokens).
- GPU recomendada: NVIDIA B300 (Blackwell, SM103a) con 288 GB; imprescindible para los Tensor Cores nativos FP4 y FP8.
- No cabe en GPU consumer (RTX 4090, etc.) ni en H200/A100 individuales: el modelo original requiere 2× B300 (240,52 GiB) y esta versión está optimizada para 1× B300.
- Despliegue: vLLM con los kernels stock `FlashInferCuteDSLMxfp4Experts` y `FlashInferCutedslMxfp8LinearKernel` (parche de 14 líneas, sin CUDA personalizado). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 127,7-136,2 tok/s a c=1; 39,1-40,1 tok/s mediana a c=40; 1.320 tok/s agregados a c=108; 187,49 tok/s a contexto 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 (este) | 422B totales / 24B activos | 1M verificado; 262K con 22,08× concurrencia | 99,26% Top-1 vs teacher; 127-136 tok/s c=1; 39-40 tok/s c=40 | mistral-5-ecosystem-open-weight | 1× B300 (196,05 GiB) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B | no disponible en la información | Baseline BF16 + MXFP4 | mistral-5-ecosystem-open-weight | 2× B300 (240,52 GiB) |
| EXL3 mixto 3.0/3.5-bit (derivado benchmarkeado) | 422B / 24B | 262K con 12,48× concurrencia | +0,86% PPL / 0,0125 KL; 66,7-67,9 tok/s c=1; ~9-10 tok/s c=40 | no disponible | 1× B300 (31,06 GiB KV extendida) |
| REAP 30-35% (pruning de expertos, referencia) | 422B reducido (~336 expertos) | no disponible | >0,15 KL / <90% Top-1 (típico) | no disponible | Tensor Cores nativos MXFP4+MXFP8 |

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight` (license: other): es necesario revisar el archivo LICENSE.md del repositorio para conocer las restricciones exactas de uso comercial.
- La poda de neuronas en 16 capas tempranas introduce una degradación medible frente al teacher (+0,46% PPL agregado, 0,0095 KL, 99,26% Top-1); no es una copia exacta del modelo base.
- Dependencia estricta de hardware Blackwell (B300, SM103a) y de vLLM con kernels FlashInfer específicos; no es portable a otras arquitecturas sin re-cuantización.
- Los idiomas soportados no están documentados en la información disponible, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación inherente a modelos de este tamaño: no se han publicado evaluaciones de factualidad ni de sesgos en la información disponible.
- El contexto de 1M tokens se verificó con 187,49 tok/s y 5,92× KV, pero la concurrencia a esa longitud no está documentada (solo a 262K con 22,08×).
- El modelo base es un "Preview" (commit fijado), por lo que puede haber cambios en versiones posteriores del base que no se reflejen en este checkpoint.
- El repo ocupa 210 GB y no se especifica el formato de pesos (safetensors, GGUF, etc.), lo que complica la inspección previa a la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md (referenciado en la model card del repositorio)
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la búsqueda web proporcionada.
