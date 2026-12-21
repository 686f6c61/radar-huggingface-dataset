# RedHatAI/Ergo-NVFP4

## Resumen

Ergo-NVFP4 es un checkpoint cuantizado de Ergo, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado originalmente por Amazon-FMR y empaquetado por RedHatAI en formato NVFP4/FP8 mixto. El modelo base, Amazon-FMR/Ergo-bf16, cuenta con 1,1 billones de parametros totales, 55 mil millones de parametros activos, 256 expertos enrutados mas uno compartido y una ventana de contexto de 1 millon de tokens, disenado especificamente para ingenieria de software y flujos de trabajo agenticos.

La relevancia de esta version radica en la compresion: el checkpoint NVFP4 ocupa 598 GB frente a los 2,22 TB del BF16 original y los 626 GB del checkpoint MXFP4 oficial, manteniendo un rendimiento casi identico en evaluaciones (por ejemplo, 90,1% frente a 90,9% en GPQA Diamond). NVFP4 se ejecuta de forma nativa en GPUs NVIDIA Blackwell, lo que permite desplegar un modelo de escala billon en un solo nodo de 8 GPUs.

La cuantizacion se realizo con LLM Compressor y se almacena en formato compressed-tensors, con expertos enrutados en NVFP4 (W4A4) y atencion y experto compartido en FP8 (W8A8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (mixture-of-experts, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A4, FP4 E2M1 en grupos de 16 con escalas FP8 E4M3) para expertos enrutados; FP8 (W8A8, bloques 128x128) para atencion y experto compartido; capas densas, routers, normas, embeddings y LM head sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | compressed-tensors (safetensors), 598 GB |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 256 expertos enrutados y un experto compartido, con 1,1 billones de parametros totales y 55 mil millones activos por token. La cuantizacion de esta version aplica NVFP4 (W4A4) con GPTQ y el observador de pesos `nvfp4_expanded_imatrix` a las proyecciones `up_proj` y `down_proj` de los expertos enrutados en las capas 1 a 63. El experto compartido y las proyecciones de atencion (`wqkv`, `wo`) se cuantizan a FP8_BLOCK (W8A8) mediante round-to-nearest, mientras que la MLP densa de la capa 0, los routers, las normas, los embeddings y el LM head permanecen sin cuantizar.

El proceso de creacion se ejecuto con LLM Compressor sobre 8 GPUs H200 en modo DDP (un proceso por GPU, con el modelo descargado a disco) en 5,1 horas. Posteriormente, el checkpoint por experto se reempaqueto en tensores de expertos apilados mediante `MoEExpertPacker` de compressed-tensors. El modelo soporta decodificacion especulativa DSpark con el draft Amazon-FMR/Ergo-dspark, con una longitud media de aceptacion de aproximadamente 3,8 en decodificacion con batch de 64.

## Capacidades

- Generacion de texto en ingles con razonamiento de multiples pasos.
- Especializacion en ingenieria de software y tareas de programacion (tag `coding`).
- Flujos de trabajo agenticos con soporte de tool calling y function calling (parsers `ergo` para tool calls y reasoning en vLLM).
- Modo de razonamiento explicito mediante etiquetas think, con parser de razonamiento dedicado.
- Ventana de contexto de 1M tokens, adecuada para repositorios completos y sesiones agenticas largas.
- Decodificacion especulativa con draft model DSpark para acelerar la generacion.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede operar sobre repositorios completos gracias a su contexto de 1M tokens y su soporte de tool calling, ejecutando ciclos de edicion, compilacion y prueba en pipelines agenticos multi-paso.
- Asistentes de revision de codigo en CI/CD: integrado via API compatible con OpenAI en vLLM, permite analizar pull requests completos y sugerir cambios con contexto de todo el repositorio.
- Generacion de codigo en produccion: el soporte de function calling estricto (`--tool-strict-level function`) facilita la integracion en herramientas de desarrollo y entornos de ejecucion automatizada.
- Investigacion matematica y tecnica: el rendimiento en GPQA Diamond (90,1%) lo hace adecuado para preguntas de nivel experto en ciencias e ingenieria.
- Atencion al cliente tecnica avanzada: con 1M tokens de contexto puede mantener conversaciones multi-turno con historiales extensos y documentacion de producto.
- Despliegue en infraestructura Blackwell: al ejecutarse nativamente en NVFP4 sobre B200/B300, permite servir un modelo de escala billon en un solo nodo de 8 GPUs con aproximadamente 78 GB de pesos por GPU.
- Evaluacion y benchmarking de modelos: el checkpoint se ha validado con el harness Inspect e `inspect_evals`, sirviendo como referencia para comparativas de cuantizacion.

## Benchmarks y rendimiento

Evaluacion con Inspect e `inspect_evals`, servido en vLLM con una replica TP8 sobre 8x B200, mismo harness, sampling y limites para las tres variantes:

| Benchmark | Amazon-FMR/Ergo (MXFP4) | Amazon-FMR/Ergo-mxfp8 (MXFP8) | RedHatAI/Ergo-NVFP4 |
|---|---|---|---|
| GPQA Diamond (avg@3) | 90,9% | 90,7% | 90,1% |

No se han publicado en la informacion disponible mas resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 598 GB; en la configuracion validada con TP=8 y expert parallelism sobre 8x B200 se reparten aproximadamente 78 GB de pesos por GPU, mas la cache KV (cuantizada a fp8 en la receta de referencia).
- GPU recomendadas: NVIDIA B200 o B300 (NVFP4 nativo en Blackwell). La cuantizacion se creo en 8x H200, pero la inferencia NVFP4 requiere Blackwell para ejecucion nativa.
- No cabe en GPU de consumo (RTX 4090 o similares) por el tamano del modelo.
- Opciones de despliegue: vLLM (requiere wheel nightly 0.35.0rc1.dev879 o posterior y los cambios del loader de vllm-project/vllm#74510, en estado draft). No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Configuracion de referencia: `--tensor-parallel-size 8 --enable-expert-parallel --max-model-len 1048576 --kv-cache-dtype fp8 --max-num-seqs 64 --max-num-batched-tokens 8192 --attention-backend FLASHINFER`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se menciona que la decodificacion especulativa DSpark alcanza una longitud media de aceptacion de ~3,8 con batch de 64.
- Nota operativa: `--disable-flashinfer-autotune` evita el re-perfilado del autotuner MoE por capa (~7 min x 63 capas) al arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento (GPQA Diamond) | Licencia |
|---|---|---|---|---|---|
| RedHatAI/Ergo-NVFP4 | 1,1T totales / 55B activos | 1M | NVFP4/FP8, 598 GB | 90,1% | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo (MXFP4) | 1,1T / 55B activos | 1M | MXFP4, 626 GB | 90,9% | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo-mxfp8 (MXFP8) | 1,1T / 55B activos | 1M | MXFP8 | 90,7% | amazon-ergo-open-weight-license |
| Amazon-FMR/Ergo-bf16 | 1,1T / 55B activos | 1M | BF16, 2,22 TB | no disponible | amazon-ergo-open-weight-license |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles segun la model card; no se garantiza calidad multilingue.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, requiere verificacion en tareas criticas.
- Restricciones de licencia: amazon-ergo-open-weight-license (licencia "other"); es necesario revisar los terminos en el enlace de licencia antes de uso comercial.
- El soporte en vLLM no esta en una release estable: requiere wheel nightly y cambios del loader aun en estado draft (vllm-project/vllm#74510), lo que implica riesgo de cambios incompatibles.
- La atencion TRT-LLM debe desactivarse (`use_trtllm_attention: false`) porque FlashInfer 0.7.6.post1 presenta fallos en prefill ragged en sm100 bajo carga.
- El autotuner MoE de FlashInfer ralentiza el arranque (~7 min por capa) si no se desactiva con `--disable-flashinfer-autotune`.
- Requiere hardware NVIDIA Blackwell para NVFP4 nativo; no es desplegable en GPUs de consumo ni en generaciones anteriores sin soporte NVFP4.
- La cuantizacion introduce una pequena perdida de precision (90,1% frente a 90,9% en GPQA Diamond respecto al MXFP4).
- El recuento de parametros del repo (2555,0 GB de tamano total) incluye artefactos; el checkpoint efectivo es de 598 GB.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Ergo-NVFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Draft model DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Receta de despliegue vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Script de creacion (PR): https://github.com/vllm-project/llm-compressor/pull/3622
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Cambios del loader en vLLM (draft): https://github.com/vllm-project/vllm/pull/74510
- Inspect: https://github.com/UKGovernmentBEIS/inspect
