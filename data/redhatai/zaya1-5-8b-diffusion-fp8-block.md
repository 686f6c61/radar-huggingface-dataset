# RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK

## Resumen

ZAYA1.5-8B-Diffusion-FP8-BLOCK es una version cuantizada en FP8 del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por RedHatAI. El modelo base, desarrollado por Zyphra, es un modelo de generacion de texto de aproximadamente 8.840 millones de parametros con arquitectura ZayaForCausalLM, que combina componentes densos y expertos (MoE), segun se deduce de la presencia de un router MLP y de kernels especificos para expertos en la documentacion de despliegue.

La relevancia de esta ficha radica en la cuantizacion: los pesos se almacenan en FP8E4M3 con escalas por bloques de 128x128 y las activaciones en FP8 dinamico con escalas por grupo de 128 (W8A8 dinamico). Segun la model card, esta configuracion recupera de media un 98,96% del rendimiento del modelo BF16 original en cinco benchmarks, reduciendo el almacenamiento del checkpoint y los requisitos de memoria en inferencia.

El modelo soporta razonamiento con etiquetas think, function calling nativo y una ventana de contexto de hasta 131.072 tokens segun la configuracion de vLLM indicada por el autor. La cuantizacion se realizo con LLM Compressor y el checkpoint usa el formato compressed-tensors, compatible con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer con componentes MoE: router MLP y expertos) |
| Parametros totales | 8.840.489.464 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun configuracion de vLLM en la model card) |
| Tipos de cuantizacion | FP8E4M3 en pesos (bloques 128x128, formato compressed-tensors `float-quantized`); activaciones FP8 dinamico por grupo de 128 (W8A8-dinamico) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors, `float-quantized`) |

## Arquitectura y entrenamiento

El modelo base es Zyphra/ZAYA1.5-8B-Diffusion, con arquitectura ZayaForCausalLM. La documentacion de la cuantizacion menciona explicitamente un router MLP y gating (`mlp.gate.*`) que se dejan sin cuantizar, asi como expertos que en el backend de vLLM se ejecutan con `TrtLlmFp8ExpertsModular`, lo que confirma una arquitectura con mezcla de expertos (MoE) ademas de capas lineales densas.

La cuantizacion se realizo con LLM Compressor usando un observador `imatrix_mse` con ordenacion estatica de activaciones. Los pesos se cuantizan a FP8E4M3 con escalas por bloques de 128x128 y las activaciones a FP8 dinamico con escalas por grupo de 128. Quedan sin cuantizar el router MLP y el gating, los embeddings, `lm_head` y la KV cache. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activable mediante etiquetas think (`enable_thinking` en el chat template).
- Razonamiento multi-paso con presupuestos de tokens de hasta 32.768 y 65.536 por turno en las evaluaciones publicadas.
- Function calling nativo, con soporte de las categorias V1 (single-turn AST), V2 (live) y V3 (multi-turn) de BFCL.
- Soporte de tool calling opcional: las herramientas se pueden desactivar para cargas de chat plano.
- Capacidad de seguir instrucciones evaluada con IFEval (prompt-level strict).
- Razonamiento matematico (GSM8K) y de conocimiento general (MMLU-Pro, GPQA-Diamond).
- Capacidad multilingue: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional con razonamiento: el modelo puede activar el modo de razonamiento para consultas complejas y desactivarlo para respuestas rapidas, ajustando el coste de tokens por turno.
- Agentes con function calling: la evaluacion en BFCL V1-V3 con function calling nativo lo hace adecuado para agentes que invocan APIs y encadenan llamadas a herramientas en varios turnos.
- Generacion y resolucion de problemas matematicos: con un 0,932 en GSM8K en BF16 y 0,932 en esta version FP8, es util para tutoria o resolucion paso a paso con razonamiento explicito.
- Atencion al cliente automatizada: la ventana de contexto de 131.072 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de soporte adjunta.
- Evaluacion y filtrado de contenido con criterios complejos: el rendimiento en IFEval (0,896 en prompt-level strict) lo hace viable para tareas de seguimiento estricto de instrucciones en pipelines de moderacion.
- Despliegue en produccion con vLLM: el checkpoint compressed-tensors FP8 se sirve directamente con vLLM y el parser de razonamiento `zaya`, reduciendo memoria frente al BF16.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de cuantizacion FP8 por bloques con LLM Compressor, con metricas de recuperacion publicadas frente a BF16, MXFP4xFP8 y NVFP4.

## Benchmarks y rendimiento

Evaluados con Inspect (inspect-ai, inspect-evals), 1 epoch (pass@1) salvo GPQA-Diamond (avg@3), temperatura 1.0, top_p 1.0, thinking activado, max_tokens por turno de 32.768 (GSM8K, IFEval, MMLU-Pro) y 65.536 (GPQA, BFCL), 64 peticiones en vuelo.

| Benchmark | Zyphra BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 0,932 | 100,0% (0,932) | 100,1% (0,933) | 99,4% (0,926) |
| IFEval (prompt-level strict) | 0,906 | 99,0% (0,896) | 97,6% (0,884) | 100,2% (0,908) |
| GPQA-Diamond (avg@3) | 0,678 | 96,5% (0,655) | 95,9% (0,650) | 93,8% (0,636) |
| MMLU-Pro | 0,677 | 99,8% (0,676) | 97,0% (0,657) | 97,8% (0,662) |
| BFCL (V1-V3, overall) | 0,647 | 99,5% (0,644) | 99,1% (0,641) | 99,4% (0,643) |

Recuperacion media no ponderada frente a BF16: 98,96% para FP8-BLOCK. Los porcentajes indican la recuperacion relativa al modelo BF16 y el valor entre parentesis es la puntuacion absoluta.

Tokens de salida generados por muestra (media / p99):

| Benchmark | Zyphra BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 2.452 / 17.855 | 2.590 / 17.584 | 2.461 / 16.622 | 2.761 / 17.255 |
| IFEval (prompt-level strict) | 4.147 / 31.357 | 4.120 / 30.794 | 4.320 / 32.768 | 4.549 / 32.768 |
| GPQA-Diamond (avg@3) | 13.488 / 55.982 | 12.958 / 48.190 | 11.977 / 44.899 | 12.989 / 56.113 |
| MMLU-Pro | 6.124 / 32.768 | 6.270 / 32.768 | 6.189 / 32.768 | 6.463 / 32.768 |
| BFCL (V1-V3, overall) | 634 / 4.501 | 637 / 4.044 | 691 / 4.652 | 713 / 4.905 |

## Requisitos de hardware

- Tamano del repositorio: 9,5 GB (checkpoint FP8 en safetensors).
- VRAM estimada para inferencia: aproximadamente 9 GB solo para pesos; hay que sumar la KV cache, que no esta cuantizada, para el contexto configurado.
- Backends verificados en B200: `DeepGemmFp8BlockScaledMMKernel` para las lineales densas y `TrtLlmFp8ExpertsModular [w=float8_e4m3fn, a=float8_e4m3fn]` para los expertos.
- GPU recomendadas: B200 (verificado); no se indica compatibilidad verificada con otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no disponible (depende del soporte de kernels FP8 en la GPU y del backend).
- Despliegue: vLLM compilado desde el PR vllm-project/vllm#75266 (pendiente de merge a `main`), con `--tensor-parallel-size 1`, `--max-model-len 131072`, `--reasoning-parser zaya`, `--enable-auto-tool-choice` y `--tool-call-parser zaya`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK | 8.840 M | 131.072 | 98,96% | no disponible | Hugging Face (RedHatAI) |
| RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8 | 8.840 M (base) | 131.072 | no calculada en la tabla; por debajo de FP8-BLOCK en 4 de 5 tareas | no disponible | Hugging Face (RedHatAI) |
| RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4 | 8.840 M (base) | 131.072 | no calculada en la tabla; por debajo de FP8-BLOCK en GPQA y BFCL | no disponible | Hugging Face (RedHatAI) |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | 8.840 M | 131.072 | referencia (100%) | no disponible | Hugging Face (Zyphra) |

## Limitaciones y advertencias

- Licencia no disponible en la informacion proporcionada; no se puede confirmar el uso comercial sin consultar el repositorio del modelo base.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del ingles.
- La cuantizacion reduce ligeramente el rendimiento respecto a BF16: la mayor caida se observa en GPQA-Diamond (0,655 frente a 0,678, 96,5% de recuperacion) e IFEval (0,896 frente a 0,906).
- El despliegue requiere una version de vLLM compilada desde un PR pendiente de merge (vllm-project/vllm#75266); no funciona con una instalacion estandar de vLLM.
- Los kernels FP8 verificados son especificos de B200; en otras GPU el soporte puede variar o no estar verificado.
- La KV cache no esta cuantizada, por lo que el consumo de memoria crece con la longitud de contexto hasta 131.072 tokens.
- El modelo no tiene niveles de esfuerzo de razonamiento (thinking-effort levels); el modo de razonamiento es binario.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible.
- El checkpoint se creo el 2026-12-17 y tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- PR de vLLM para soporte: https://github.com/vllm-project/vllm/pull/75266
