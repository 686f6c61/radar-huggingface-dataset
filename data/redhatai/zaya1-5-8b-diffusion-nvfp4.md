# RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una version cuantizada en precision mixta de Zyphra/ZAYA1.5-8B-Diffusion, publicada por RedHatAI. El checkpoint combina cuantizacion FP8 en las proyecciones de atencion (CCA) con cuantizacion NVFP4 en los expertos MoE, manteniendo sin cuantizar el router, las convoluciones CCA, los embeddings y el `lm_head`. La cuantizacion se realizo con LLM Compressor mediante GPTQ, calibrando sobre `mlabonne/open-perfectblend` con 2.048 muestras y longitud de secuencia 2.048.

El modelo base es un transformer causal de tipo MoE con atencion CCA (convolucional) y soporte de modo de razonamiento con etiquetas think. El checkpoint resultante ocupa 5,9 GB en el Hub y se sirve con vLLM (rama de PR 75266), con soporte nativo de function calling y un parser de razonamiento especifico `zaya`. Su relevancia actual radica en que recupera el 98,12% de media del rendimiento del modelo BF16 original en cinco benchmarks (GSM8K, IFEval, GPQA-Diamond, MMLU-Pro y BFCL), con un coste de memoria sustancialmente menor.

La ficha se centra en el checkpoint cuantizado; los datos del modelo base que no aparecen en la model card se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal con atencion CCA y capas MoE) |
| Parametros totales | 4.813.957.624 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (max-model-len configurado en vLLM) |
| Tipos de cuantizacion | FP8 (W8A8-dynamic, bloques 128x128) en atencion; NVFP4 (W4A4, grupos de 16) en expertos MoE; router, embeddings, `lm_head` y KV cache sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura transformer causal con mecanismo de atencion CCA (convolucional) y capas de mezcla de expertos (MoE). El checkpoint cuantizado conserva la estructura del modelo base y aplica dos esquemas de cuantizacion distintos segun el modulo: las proyecciones `self_attn.qkv_proj.{q_proj,k_proj,v_proj_current,v_proj_delayed}` y `self_attn.o_proj` se cuantizan a FP8E4M3 con escalas de peso por bloque 128x128 y activaciones FP8 dinamicas por grupo de 128 (W8A8-dynamic); los expertos `mlp.experts.<i>.{gate,up,down}_proj` se cuantizan a NVFP4, con pesos de 4 bits, escalas FP8E4M3 por grupo de 16, escala global FP32 por tensor y escalas estaticas calibradas para las activaciones FP4 (W4A4).

La cuantizacion se realizo con GPTQ (dampening 0,01, tamano de bloque 128), calibrando sobre `mlabonne/open-perfectblend` con 2.048 muestras, longitud de secuencia 2.048, batch size 1 y una capa decodificadora cada vez. Se usaron los observadores de peso `imatrix_mse` para atencion y `nvfp4_expanded_imatrix` para expertos, con ordenacion estatica de activaciones. El router MLP y el gating (`mlp.gate.*`), las convoluciones CCA, la temperatura de QK-norm, los embeddings y el `lm_head` permanecen sin cuantizar. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activable mediante `enable_thinking` y etiquetas think.
- Razonamiento matematico y de sentido comun (evaluado en GSM8K, GPQA-Diamond y MMLU-Pro).
- Seguimiento de instrucciones estrictas (IFEval prompt-level strict).
- Function calling nativo con parser `zaya` en vLLM, cubriendo BFCL V1 (single-turn AST), V2 (live) y V3 (multi-turn).
- Soporte de agentes y razonamiento multi-paso mediante tool calling y contexto largo de hasta 131.072 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin niveles de esfuerzo de razonamiento (thinking-effort) y sin decodificacion especulativa (el checkpoint no incluye cabezas draft TiDAR).
- Vision y audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historial extenso y documentacion de soporte en la misma ventana sin truncar.
- Agentes con function calling en produccion: el soporte nativo de tool calling con parser `zaya` en vLLM permite integrar el modelo en pipelines de agentes que invocan APIs externas, con evaluacion BFCL V1-V3 que cubre llamadas de un turno, en vivo y multi-turno.
- Razonamiento matematico asistido: con modo de razonamiento activado y hasta 32.768 tokens por turno en tareas tipo GSM8K, el modelo mantiene el 99,4% del rendimiento BF16 del original, adecuado para tutoria o resolucion de problemas paso a paso.
- Generacion de codigo y tareas de instrucciones estrictas: el 100,2% de recuperacion en IFEval (prompt-level strict) lo hace util para pipelines que exigen cumplimiento de formato y restricciones de salida.
- Despliegue en GPU de gama alta con un solo nodo: al ocupar 5,9 GB en el Hub y servirse con tensor-parallel-size 1, cabe en una unica GPU B200 (backend verificado) o en GPUs con suficiente VRAM para NVFP4, reduciendo coste frente al BF16.
- Evaluacion cientifica y QA de dominio: con GPQA-Diamond al 93,8% de recuperacion respecto al BF16, es adecuado para prototipos de asistencia en preguntas de nivel experto, siempre con revision humana.
- Servicio de chat con razonamiento opcional: las herramientas son opcionales (se omiten los flags de tool calling para cargas de chat simples), lo que permite alternar entre modo conversacional y modo agente segun la carga.

## Benchmarks y rendimiento

Evaluacion con Inspect (inspect-ai, inspect-evals), 1 epoch (pass@1) salvo GPQA-Diamond (avg@3), temperatura 1,0, top_p 1,0, thinking activado, max_tokens por turno de 32.768 (GSM8K, IFEval, MMLU-Pro) y 65.536 (GPQA, BFCL), 64 peticiones en vuelo. BFCL cubre V1, V2 y V3 con function calling nativo.

| Benchmark | Zyphra/ZAYA1.5-8B-Diffusion (BF16) | FP8-BLOCK | MXFP4xFP8 | NVFP4 (este checkpoint) |
|---|---|---|---|---|
| GSM8K | 0,932 | 100,0% (0,932) | 100,1% (0,933) | 99,4% (0,926) |
| IFEval (prompt-level strict) | 0,906 | 99,0% (0,896) | 97,6% (0,884) | 100,2% (0,908) |
| GPQA-Diamond (avg@3) | 0,678 | 96,5% (0,655) | 95,9% (0,650) | 93,8% (0,636) |
| MMLU-Pro | 0,677 | 99,8% (0,676) | 97,0% (0,657) | 97,8% (0,662) |
| BFCL (V1-V3, overall) | 0,647 | 99,5% (0,644) | 99,1% (0,641) | 99,4% (0,643) |

Recuperacion media no ponderada en los cinco benchmarks: 98,12% para este checkpoint.

Tokens de salida generados por muestra (media / p99):

| Benchmark | BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 2.452 / 17.855 | 2.590 / 17.584 | 2.461 / 16.622 | 2.761 / 17.255 |
| IFEval | 4.147 / 31.357 | 4.120 / 30.794 | 4.320 / 32.768 | 4.549 / 32.768 |
| GPQA-Diamond | 13.488 / 55.982 | 12.958 / 48.190 | 11.977 / 44.899 | 12.989 / 56.113 |
| MMLU-Pro | 6.124 / 32.768 | 6.270 / 32.768 | 6.189 / 32.768 | 6.463 / 32.768 |
| BFCL | 634 / 4.501 | 637 / 4.044 | 691 / 4.652 | 713 / 4.905 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,9 GB en el Hub; con KV cache sin cuantizar y contexto de hasta 131.072 tokens, la VRAM efectiva depende de la longitud de contexto configurada y del batch concurrente (no se proporciona una cifra cerrada en la informacion disponible).
- GPU recomendadas: B200 es el backend verificado en la model card, con `DeepGemmFp8BlockScaledMMKernel` para `CompressedTensorsW8A8Fp8` (proyecciones CCA densas) y `FLASHINFER_TRTLLM` para la ruta NVFP4 MoE de los expertos.
- GPU consumer: el soporte NVFP4 y los kernels verificados estan orientados a GPUs de centro de datos (B200); no se confirma compatibilidad con RTX 4090 u otras consumer en la informacion disponible.
- Opciones de despliegue: vLLM compilado desde vllm-project/vllm#75266 (pendiente de merge a `main`), con `--tensor-parallel-size 1`, `--max-model-len 131072`, `--reasoning-parser zaya`, `--enable-auto-tool-choice --tool-call-parser zaya` y `--default-chat-template-kwargs '{"enable_thinking": true}'`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica 64 peticiones en vuelo durante la evaluacion, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

Comparativa con los otros checkpoints cuantizados del mismo modelo base, segun los datos de la model card:

| Modelo | Cuantizacion | Recuperacion media | GSM8K | IFEval | GPQA-Diamond | MMLU-Pro | BFCL | Licencia |
|---|---|---|---|---|---|---|---|---|
| Zyphra/ZAYA1.5-8B-Diffusion | BF16 (referencia) | 100% | 0,932 | 0,906 | 0,678 | 0,677 | 0,647 | no disponible |
| RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK | FP8 por bloques | 98,96% (calculado) | 100,0% | 99,0% | 96,5% | 99,8% | 99,5% | no disponible |
| RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8 | MXFP4 en expertos + FP8 | 97,94% (calculado) | 100,1% | 97,6% | 95,9% | 97,0% | 99,1% | no disponible |
| RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4 | NVFP4 en expertos + FP8 | 98,12% | 99,4% | 100,2% | 93,8% | 97,8% | 99,4% | no disponible |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se publican tasas de alucinacion; el modelo es de generacion de texto y requiere validacion en tareas factuales.
- Limitaciones de contexto o idioma: el contexto maximo configurado es de 131.072 tokens, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial; debe verificarse en el repositorio del modelo base Zyphra/ZAYA1.5-8B-Diffusion antes de desplegar en produccion.
- Dependencia de una rama de vLLM no fusionada: el despliegue requiere vllm-project/vllm#75266, pendiente de merge a `main`; la API puede cambiar.
- Backends verificados solo en B200: no se confirma el funcionamiento de los kernels NVFP4 en otras GPU.
- Sin decodificacion especulativa: el checkpoint no incluye cabezas draft TiDAR, por lo que no se puede acelerar la generacion por esa via.
- Sin niveles de esfuerzo de razonamiento: el modo thinking es binario (activado o desactivado).
- La cuantizacion introduce perdidas: la mayor caida se observa en GPQA-Diamond (93,8% de recuperacion) y MMLU-Pro (97,8%); en tareas de razonamiento cientifico conviene validar frente al BF16.
- El checkpoint es una cuantizacion producida por RedHatAI, no el modelo original de Zyphra; los desarrolladores del modelo base son Zyphra.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Script de cuantizacion: https://github.com/vllm-project/llm-compressor/blob/worktree-add-zaya-diffusion/examples/quantizing_moe/zaya1_mixed_nvfp4_fp8.py
- PR de LLM Compressor: https://github.com/vllm-project/llm-compressor/pull/3643
- PR de vLLM: https://github.com/vllm-project/vllm/pull/75266
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
