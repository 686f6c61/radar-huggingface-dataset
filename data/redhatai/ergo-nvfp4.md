# RedHatAI/Ergo-NVFP4

## Resumen

RedHatAI/Ergo-NVFP4 es un checkpoint cuantizado en formato mixto NVFP4/FP8 del modelo Amazon-FMR/Ergo-bf16, un modelo de mezcla de expertos (MoE) de 1,1 billones de parametros totales y 55.000 millones de parametros activos, desarrollado por Amazon FMR y cuantizado por Red Hat AI. El modelo base esta disenado para ingenieria de software y flujos de trabajo agenticos, con una ventana de contexto de 1 millon de tokens y 256 expertos enrutados mas un experto compartido.

La relevancia de esta version radica en la compresion: pasa de 2,22 TB en BF16 a 598 GB, lo que lo hace comparable al checkpoint oficial MXFP4 (626 GB). Los expertos enrutados se cuantizan con NVFP4 (W4A4) y GPTQ, mientras que la atencion y el experto compartido usan FP8 en bloques de 128x128. NVFP4 se ejecuta de forma nativa en GPU NVIDIA Blackwell.

El checkpoint esta validado en vLLM sobre 8 GPU NVIDIA B200 en un unico nodo con tensor parallelism 8 y expert parallelism (unos 78 GB de pesos por GPU). Su uso en produccion requiere una version nightly de vLLM y cambios del loader de Ergo que todavia no estan en una release estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (MoE, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados, FP8_BLOCK (W8A8) en atencion y experto compartido; capas densas, routers, normas, embeddings y LM head sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weight-license (licencia "other") |
| Formato de pesos | safetensors, formato compressed-tensors |

Tabla de esquemas de cuantizacion por modulo:

| Modulo | Esquema | Algoritmo |
|---|---|---|
| Expertos enrutados (up_proj, down_proj; capas 1-63) | NVFP4 (W4A4) | GPTQ con observador nvfp4_expanded_imatrix |
| Experto compartido (shared_expert.up_proj, down_proj) | FP8_BLOCK (W8A8) | Round-to-nearest |
| Atencion (wqkv, wo) | FP8_BLOCK (W8A8) | Round-to-nearest |
| MLP denso de la capa 0, routers, normas, embeddings, LM head | Sin cuantizar | - |

## Arquitectura y entrenamiento

ErgoForCausalLM es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y un experto compartido. Tiene 1,1 billones de parametros totales, de los cuales 55.000 millones estan activos por token, y una ventana de contexto de 1M de tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO); esos datos no estan disponibles en la informacion proporcionada.

El checkpoint RedHatAI/Ergo-NVFP4 se genero con LLM Compressor en 8 GPU H200 (DDP, un proceso por GPU, con el modelo descargado a disco) en 5,1 horas. Tras la cuantizacion por experto, el checkpoint se reempaqueto en tensores de expertos apilados con `MoEExpertPacker` de compressed-tensors. La cuantizacion NVFP4 usa FP4 E2M1 en grupos de 16 con escalas FP8 E4M3, y GPTQ para los pesos de los expertos enrutados. El modelo soporta decodificacion especulativa DSpark con el borrador Amazon-FMR/Ergo-dspark (longitud media de aceptacion de ~3,8 en decodificacion con batch 64).

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software y agentes: el modelo base se describe como orientado a software engineering y agentic workflows, con etiquetas de coding y moe en la model card.
- Soporte de tool calling / function calling: la configuracion de vLLM usa `--enable-auto-tool-choice`, `--tool-call-parser ergo` y `--tool-strict-level function`.
- Soporte de razonamiento con parser dedicado (`--reasoning-parser ergo`).
- Ventana de contexto de 1M de tokens, adecuada para repositorios de codigo y sesiones agenticas largas.
- Modo de atencion con FlashInfer y KV cache en FP8 (omitido en capas de ventana deslizante).
- Capacidades multilingues: no disponibles mas alla del ingles.

## Casos de uso

- Mantenimiento de repositorios de gran tamano: con una ventana de 1M tokens, el modelo puede recibir arboles de ficheros y contextos de codigo extensos para tareas de refactorizacion o revision de cambios sin trocearb demasiado el contexto.
- Agentes de software autonomos multi-paso: el soporte de tool calling y el parser de razonamiento permiten ejecutar bucles agente-herramienta (ejecutar tests, editar ficheros, consultar APIs) en pipelines controlados.
- Atencion al cliente tecnica automatizada: conversaciones multi-turno de larga duracion con contexto persistente gracias a la ventana de 1M tokens y al modo conversacional.
- Generacion de codigo en integracion continua: el modelo puede invocarse via API compatible con OpenAI desde pipelines CI/CD para revisiones automatizadas, generacion de tests o correccion de errores con tool calling.
- Evaluacion de razonamiento tecnico: el modelo esta evaluado en GPQA Diamond con un 90,1%, lo que lo hace util en tareas de preguntas tecnicas de nivel avanzado (ciencia, ingenieria) en ingles.
- Despliegue de alto rendimiento en Blackwell: con el checkpoint NVFP4 y vLLM con expert parallelism, es adecuado para equipos con nodos de 8 GPU B200 que necesiten servir un modelo de 1,1T con 55B activos y requisitos de VRAM reducidos frente a BF16.
- Investigacion sobre cuantizacion: como referencia reproducible de cuantizacion mixta NVFP4/FP8 con GPTQ (script en llm-compressor#3622), util para estudiar el impacto de la precision en modelos MoE grandes.

## Benchmarks y rendimiento

Los datos disponibles cubren unicamente una metrica de precision (GPQA Diamond) de la evaluacion lado a lado publicada en la model card, realizada con Inspect y `inspect_evals`, con vLLM (API compatible con OpenAI, una replica TP8 en 8x B200) y el mismo harness, stacking de servicio, muestreo y limites para las tres variantes:

| Benchmark | Amazon-FMR/Ergo (MXFP4) | Amazon-FMR/Ergo-mxfp8 (MXFP8) | RedHatAI/Ergo-NVFP4 |
|---|---|---|---|
| GPQA Diamond (avg@3) | 90,9% | 90,7% | 90,1% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 598 GB; con TP=8 y expert parallelism en 8x B200 son unos 78 GB de pesos por GPU. No se dispone de estimaciones para otras configuraciones.
- GPU recomendadas: NVIDIA Blackwell (validado en 8x B200 en un unico nodo; la receta de evaluacion usa un preset b300 single-node). NVFP4 se ejecuta de forma nativa en GPU Blackwell.
- Cabida en GPU consumer: no disponible; por el tamano del checkpoint (598 GB) no cabe en una GPU consumer individual.
- Opciones de despliegue: vLLM (requiere nightly wheel, 0.35.0rc1.dev879 en el momento de la validacion, mas los cambios del loader upstream en vllm-project/vllm#74510). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas. Se documenta que la decodificacion especulativa DSpark con Amazon-FMR/Ergo-dspark alcanza una longitud media de aceptacion de ~3,8 con batch 64, y que el autotune del MoE anade ~7 min por capa (~63 capas) al arranque si no se desactiva.
- KV cache en FP8 con `--kv-cache-dtype fp8` y omision en capas de ventana deslizante; `--max-model-len 1048576`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192`.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Precision / tamano | Rendimiento (GPQA Diamond avg@3) | Licencia |
|---|---|---|---|---|---|
| RedHatAI/Ergo-NVFP4 | 1,1T / 55B | 1M | NVFP4/FP8, 598 GB | 90,1% | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo (MXFP4) | 1,1T / 55B | 1M | MXFP4, 626 GB | 90,9% | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo-mxfp8 (MXFP8) | 1,1T / 55B | 1M | MXFP8, tamano no disponible | 90,7% | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo-bf16 (base) | 1,1T / 55B | 1M | BF16, 2,22 TB | no disponible | amazon-ergo-open-weight-license |

No se han proporcionado modelos comparables externos a la familia Ergo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El rendimiento en GPQA Diamond es ligeramente inferior al de los checkpoints MXFP4 y MXFP8 (90,1% frente a 90,9% y 90,7%).
- Soporte de vLLM no disponible en una release estable: requiere nightly wheel y el PR vllm-project/vllm#74510 (en draft). El loader de Ergo todavia no lee los expertos NVFP4 apilados de compressed-tensors.
- Dos flags de la configuracion de evaluacion se desvian de la receta oficial por la nightly wheel: `use_trtllm_attention` desactivado (crash de FlashInfer 0.7.6.post1 en sm100 con carga) y `--disable-flashinfer-autotune` para evitar ~7 min por capa de MoE al arranque.
- Licencia amazon-ergo-open-weight-license (licencia "other"): hay que revisar los terminos completos antes de uso comercial; no se detallan en la informacion proporcionada.
- El modelo esta etiquetado como base de cuantizacion; no se documentan sesgos especificos, riesgos de alucinacion ni restricciones de seguridad.
- Requisitos de hardware muy elevados (598 GB, 8x B200 para la configuracion validada); no es desplegable en GPU consumer.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) ni de latencia/throughput absolutos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Ergo-NVFP4
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo borrador DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- PR de cambios del loader en vLLM: https://github.com/vllm-project/vllm/pull/74510
- Script de creacion en LLM Compressor: https://github.com/vllm-project/llm-compressor/pull/3622
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Framework de evaluacion Inspect: https://github.com/UKGovernmentBEIS/inspect
