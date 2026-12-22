# RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK

## Resumen

ZAYA1.5-8B-Diffusion-FP8-BLOCK es una version cuantizada en FP8 del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por RedHatAI. Se trata de un checkpoint de generacion de texto con arquitectura ZayaForCausalLM (familia MoE, segun las referencias a expertos y router en la model card) que incorpora decodificacion por difusion de un solo paso ("single-forward diffusion decoding") mediante cabezas draft TiDAR. El modelo original lo desarrolla Zyphra; RedHatAI produce la version comprimida con LLM Compressor.

La cuantizacion aplica FP8E4M3 a los pesos con escalas en bloques de 128x128 y activaciones FP8 dinamicas por grupo de 128 (W8A8-dynamic), dejando sin cuantizar el router MLP, embeddings, `lm_head` y la KV cache. Segun la model card, esta version recupera un 98,96% de la precision del modelo BF16 en cinco benchmarks, lo que la hace relevante para despliegues en produccion con vLLM sobre GPUs que soportan FP8, reduciendo memoria y almacenamiento sin perdida apreciable de calidad.

El checkpoint esta pensado para servirse con vLLM (con soporte ZAYA y el parser de razonamiento `zaya`), admite tool calling nativo y decodificacion especulativa de bloques de 7 tokens. El repositorio ocupa 10,8 GB y acumula 329 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer MoE con router MLP y cabezas draft TiDAR para difusion) |
| Parametros totales | no disponible (el nombre indica 8B, dato no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun `--max-model-len 131072` en el ejemplo de despliegue) |
| Tipos de cuantizacion | FP8 (pesos FP8E4M3 con escalas 128x128; activaciones FP8 dinamicas por grupo de 128, W8A8-dynamic); router MLP, embeddings, `lm_head` y KV cache sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors `float-quantized`); incluye `draft-heads.safetensors` |

## Arquitectura y entrenamiento

El modelo base es Zyphra/ZAYA1.5-8B-Diffusion, de arquitectura ZayaForCausalLM. La model card de esta version cuantizada confirma la presencia de un router MLP y gating (`mlp.gate.*`) y de expertos, lo que indica un diseno Mixture-of-Experts, aunque no se detallan el numero de expertos ni los parametros activos. El checkpoint incluye las cabezas draft TiDAR copiadas sin cambios del modelo base, que habilitan la decodificacion por difusion de un solo paso: cada pasada redacta un bloque de 7 tokens desde un lienzo enmascarado y lo verifica en la misma pasada forward, siguiendo la misma distribucion de salida que la decodificacion autoregresiva.

La cuantizacion se realizo con LLM Compressor usando un observador `imatrix_mse` con ordenacion estatica de activaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card tampoco documenta detalles de la innovacion de difusion mas alla de la verificacion de que la decodificacion single-forward mantiene la distribucion de salida.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking activable mediante `enable_thinking` en el chat template; la model card menciona "thinking enabled" en la evaluacion y el parser `--reasoning-parser zaya`. No hay niveles de esfuerzo de razonamiento.
- Tool calling y function calling nativo: la evaluacion BFCL cubre categorias V1 (single-turn AST), V2 (live) y V3 (multi-turn) con function calling nativo; se sirve con `--enable-auto-tool-choice --tool-call-parser zaya`.
- Razonamiento multi-paso y agentes: soportado por el tool calling nativo y la ventana de 131.072 tokens.
- Matematicas y conocimiento general: evaluado en GSM8K, MMLU-Pro, GPQA-Diamond e IFEval.
- Decodificacion especulativa por difusion (bloques de 7 tokens) mediante `--speculative-config '{"method": "single_forward"}'`.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible (entrada y salida son texto).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos y documentacion de soporte en la misma ventana; el tool calling nativo permite consultar sistemas de ticketing o bases de conocimiento.
- Agentes con uso de herramientas: con el parser `zaya` y `--enable-auto-tool-choice`, el modelo puede encadenar llamadas a funciones en varios turnos (categoria BFCL V3), adecuado para automatizacion de flujos internos.
- Generacion de codigo asistida en pipelines: el checkpoint se sirve con vLLM y decodificacion especulativa, lo que reduce la latencia en tareas de generacion de codigo y permite integrarlo en herramientas de desarrollo o CI/CD.
- Razonamiento matematico y analisis cuantitativo: los resultados en GSM8K (0,932 en BF16, 0,932 en FP8) y MMLU-Pro (0,677 / 0,676) lo hacen util para resolver problemas de varios pasos con thinking activado.
- Evaluacion de instrucciones y generacion controlada: el rendimiento en IFEval (0,906 en BF16, 0,896 en FP8) lo hace adecuado para tareas que exigen seguir formatos y restricciones estrictas, como generacion de informes estructurados.
- Despliegue en produccion con requisitos de memoria: al ser FP8 con escalas en bloque, reduce el almacenamiento del checkpoint (10,8 GB) y la memoria de inferencia respecto al BF16, permitiendo servir el modelo en GPUs con soporte FP8 (verificado en B200 y A100 con expertos Marlin FP8).
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer informacion de documentos extensos en una sola pasada.

## Benchmarks y rendimiento

Evaluados con Inspect (inspect-ai, inspect-evals), 1 epoch (pass@1) salvo GPQA-Diamond (avg@3), temperatura 1,0 / top_p 1,0, thinking activado, max_tokens por turno de 32.768 (GSM8K, IFEval, MMLU-Pro) y 65.536 (GPQA, BFCL), 64 peticiones en vuelo. BFCL cubre V1 (single-turn AST), V2 (live) y V3 (multi-turn) con function calling nativo.

| Benchmark | Zyphra BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 0,932 | 100,0% (0,932) | 100,1% (0,933) | 99,4% (0,926) |
| IFEval (prompt-level strict) | 0,906 | 99,0% (0,896) | 97,6% (0,884) | 100,2% (0,908) |
| GPQA-Diamond (avg@3) | 0,678 | 96,5% (0,655) | 95,9% (0,650) | 93,8% (0,636) |
| MMLU-Pro | 0,677 | 99,8% (0,676) | 97,0% (0,657) | 97,8% (0,662) |
| BFCL (V1-V3, overall) | 0,647 | 99,5% (0,644) | 99,1% (0,641) | 99,4% (0,643) |

La recuperacion media no ponderada en los cinco benchmarks es del 98,96% para este checkpoint. Los valores entre parentesis son las puntuaciones absolutas; los porcentajes indican la recuperacion respecto al BF16.

Tokens de salida generados por muestra (media / p99):

| Benchmark | Zyphra BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 2.452 / 17.855 | 2.590 / 17.584 | 2.461 / 16.622 | 2.761 / 17.255 |
| IFEval | 4.147 / 31.357 | 4.120 / 30.794 | 4.320 / 32.768 | 4.549 / 32.768 |
| GPQA-Diamond | 13.488 / 55.982 | 12.958 / 48.190 | 11.977 / 44.899 | 12.989 / 56.113 |
| MMLU-Pro | 6.124 / 32.768 | 6.270 / 32.768 | 6.189 / 32.768 | 6.463 / 32.768 |
| BFCL | 634 / 4.501 | 637 / 4.044 | 691 / 4.652 | 713 / 4.905 |

No se han publicado resultados de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 10,8 GB, por lo que el checkpoint en FP8 cabe en GPUs con 16 GB o mas de VRAM, aunque la model card no confirma cifras de memoria en ejecucion.
- GPUs verificadas: B200 (kernel `DeepGemmFp8BlockScaledMMKernel` para lineales densos y `TrtLlmFp8ExpertsModular` con float8_e4m3fn para expertos) y A100 (decodificacion single-forward con cabezas draft en BF16 y expertos Marlin FP8).
- GPU consumer: no disponible; no se documenta compatibilidad con RTX 4090 ni con GPUs sin soporte FP8 nativo.
- Despliegue: vLLM con la rama `kylesayrs/vllm@zaya-diffusion-verify` (el fix de carga MoE por experto de compressed-tensors esta pendiente upstream; el PR vllm#75266 esta mergeado). Se recomienda `--tensor-parallel-size 1`, `--max-model-len 131072`, `--reasoning-parser zaya`, `--enable-auto-tool-choice --tool-call-parser zaya` y `--default-chat-template-kwargs '{"enable_thinking": true}'`.
- Decodificacion especulativa: `--speculative-config '{"method": "single_forward"}'` activa la difusion de bloques de 7 tokens; sin esa bandera el modelo decodifica de forma autoregresiva.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card proporciona una comparativa directa con otras cuantizaciones del mismo modelo base:

| Modelo | Formato | Recuperacion media | GSM8K | IFEval | GPQA-Diamond | MMLU-Pro | BFCL |
|---|---|---|---|---|---|---|---|
| Zyphra/ZAYA1.5-8B-Diffusion | BF16 | referencia | 0,932 | 0,906 | 0,678 | 0,677 | 0,647 |
| RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK | FP8 (128x128) | 98,96% | 0,932 | 0,896 | 0,655 | 0,676 | 0,644 |
| RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8 | MXFP4xFP8 | no disponible | 0,933 | 0,884 | 0,650 | 0,657 | 0,641 |
| RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4 | NVFP4 | no disponible | 0,926 | 0,908 | 0,636 | 0,662 | 0,643 |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario consultar la licencia del modelo base Zyphra/ZAYA1.5-8B-Diffusion antes de desplegarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue.
- Requiere una version especifica de vLLM (rama `zaya-diffusion-verify`) y el fix de carga MoE por experto de compressed-tensors, que sigue pendiente upstream; esto anade riesgo operativo en produccion.
- El soporte FP8 depende del backend: verificado en B200 (DeepGemm/TrtLlm) y A100 (Marlin FP8 para expertos); en GPUs sin soporte FP8 podria requerir fallback o no funcionar correctamente.
- Riesgo de alulcinacion: no se documenta una evaluacion especifica de alucinacion; los benchmarks disponibles (GSM8K, MMLU-Pro, GPQA, IFEval, BFCL) no la cubren.
- Sesgos conocidos: no disponibles.
- La decodificacion por difusion single-forward solo se activa con la bandera `--speculative-config`; sin ella, el modelo decodifica autoregresivamente, lo que puede afectar a la latencia esperada.
- La cuantizacion deja sin cuantizar el router MLP, embeddings, `lm_head` y la KV cache, por lo que el ahorro de memoria es menor que el de una cuantizacion completa.
- No hay niveles de esfuerzo de razonamiento: el modo thinking es binario (activado o desactivado).
- El recuento de parametros del repositorio no esta verificado; el tamano "8B" del nombre no debe usarse para inferir VRAM sin medirlo.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- PR de vLLM con soporte ZAYA: https://github.com/vllm-project/vllm/pull/75266
- Rama de vLLM con el fix de carga MoE: https://github.com/kylesayrs/vllm/tree/zaya-diffusion-verify
