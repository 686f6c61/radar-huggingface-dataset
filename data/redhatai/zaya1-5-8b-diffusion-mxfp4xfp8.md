# RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8

## Resumen

ZAYA1.5-8B-Diffusion-MXFP4xFP8 es una version cuantizada en precision mixta del modelo Zyphra/ZAYA1.5-8B-Diffusion, producida por RedHatAI con LLM Compressor mediante GPTQ. El modelo original lo desarrolla Zyphra y emplea la arquitectura ZayaForCausalLM, con atencion de tipo CCA (convoluciones en la linea de atencion) y una capa MoE en el bloque MLP. Este checkpoint combina cuantizacion FP8 (bloques 128x128) en las lineales de atencion con MXFP4 en los expertos MoE, reduciendo el tamano del repo a 7,0 GB.

La relevancia de esta ficha radica en que demuestra una recuperacion media del 97,94 % frente al modelo base en BF16 sobre cinco benchmarks (GSM8K, IFEval, GPQA-Diamond, MMLU-Pro y BFCL), lo que permite desplegar un modelo de 8B con capacidades de razonamiento, tool calling y decodificacion difusiva de un solo paso en GPUs de menor VRAM. Ademas, el checkpoint incluye las cabezas de borrador TiDAR, lo que habilita decodificacion especulativa nativa con `single_forward` en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer con atencion CCA y capa MoE) |
| Parametros totales | no disponible (el ID indica 8B, dato no verificado) |
| Parametros activos | no disponible (MoE, numero de expertos no indicado) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de despliegue con `--max-model-len`) |
| Tipos de cuantizacion | FP8 E4M3 W8A8-dynamic en atencion; MXFP4 W4A8-dynamic en expertos MoE; router, gating, convoluciones CCA, embeddings y `lm_head` sin cuantizar; KV cache sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors), con `draft-heads.safetensors` para decodificacion difusiva |

## Arquitectura y entrenamiento

El modelo base es Zyphra/ZAYA1.5-8B-Diffusion, un transformer causal con atencion CCA (que incorpora convoluciones y una temperatura QK-norm) y una capa MoE en el MLP. Esta version cuantizada mantiene sin tocar el router MLP y el gating (`mlp.gate.*`), las convoluciones CCA, la temperatura QK-norm, los embeddings y el `lm_head`, ademas de la KV cache. Las lineales de atencion (`qkv_proj` con `q_proj`, `k_proj`, `v_proj_current`, `v_proj_delayed`, y `o_proj`) se cuantizan a FP8 E4M3 con escalas de peso en bloques 128x128 y activaciones FP8 dinamicas por grupo de 128 (W8A8-dynamic). Los expertos MoE (`mlp.experts.<i>.{gate,up,down}_proj`) se cuantizan a MXFP4: pesos FP4 con escalas E8M0 por grupo de 32 almacenadas en `weight_packed` y `weight_scale`, con activaciones FP8 E4M3 dinamicas por grupo de 128 (W4A8-dynamic).

La cuantizacion se realizo con GPTQ (dampening 0,01, tamano de bloque 128), calibrada sobre `mlabonne/open-perfectblend` con 2.048 muestras, longitud de secuencia 2.048, tamano de lote 1 y una capa decodificadora cada vez. El checkpoint conserva las cabezas de borrador TiDAR del modelo base (`draft-heads.safetensors`), que permiten decodificacion especulativa difusiva: cada pasada genera un bloque de 7 tokens desde un lienzo enmascarado y lo verifica en la misma pasada, manteniendo la misma distribucion de salida que la decodificacion autorregresiva. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking habilitable (`enable_thinking`).
- Razonamiento matematico (GSM8K) y de conocimiento avanzado (MMLU-Pro, GPQA-Diamond).
- Tool calling / function calling nativo, verificado en BFCL V1 (single-turn AST), V2 (live) y V3 (multi-turn).
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento y parser de tool calls especificos para ZAYA en vLLM.
- Decodificacion especulativa difusiva de un solo paso (`--speculative-config '{"method": "single_forward"}'`), con bloques de 7 tokens.
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingues: no disponibles.
- No dispone de niveles de esfuerzo de razonamiento (thinking-effort levels).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 131.072 tokens y tool calling nativo para consultar sistemas internos (pedidos, tickets) mediante el parser `zaya` de vLLM.
- Generacion de codigo en produccion: al soportar tool calling y function calling verificado en BFCL V1-V3, puede integrarse en pipelines de CI/CD como agente que invoca herramientas de build, test y despliegue.
- Razonamiento matematico y analisis cuantitativo: su rendimiento en GSM8K (0,933 en esta cuantizacion, frente a 0,932 del BF16) lo hace adecuado para asistentes de calculo y resolucion de problemas paso a paso con thinking activado.
- Agentes autonomos multi-paso: el modo thinking y el soporte de BFCL multi-turn permiten orquestar tareas que requieren varias llamadas a herramientas encadenadas, con hasta 65.536 tokens por turno en evaluaciones de tool calling.
- Despliegue en entornos con VRAM limitada: la cuantizacion MXFP4xFP8 reduce el repo a 7,0 GB, lo que permite servir el modelo en GPUs consumer de gama alta o en una sola A100/H100 con tensor-parallel-size 1.
- Evaluacion de calidad y benchmarking interno: la recuperacion del 97,94 % frente al BF16 permite usar este checkpoint como sustituto del modelo completo en pruebas de regresion, con menor coste de inferencia.
- Chat conversacional de proposito general: sin las flags de tool calling, el modelo funciona como chat plano con parser de razonamiento ZAYA.

## Benchmarks y rendimiento

Evaluado con Inspect (inspect-ai, inspect-evals), 1 epoca (pass@1) salvo GPQA-Diamond (avg@3), temperatura 1,0 y top_p 1,0, thinking activado, max_tokens por turno de 32.768 (GSM8K, IFEval, MMLU-Pro) y 65.536 (GPQA, BFCL), 64 peticiones en vuelo. BFCL cubre V1, V2 y V3 con function calling nativo.

| Benchmark | Zyphra/ZAYA1.5-8B-Diffusion (BF16) | FP8-BLOCK | MXFP4xFP8 (este) | NVFP4 |
|---|---|---|---|---|
| GSM8K | 0,932 | 100,0 % (0,932) | 100,1 % (0,933) | 99,4 % (0,926) |
| IFEval (prompt-level strict) | 0,906 | 99,0 % (0,896) | 97,6 % (0,884) | 100,2 % (0,908) |
| GPQA-Diamond (avg@3) | 0,678 | 96,5 % (0,655) | 95,9 % (0,650) | 93,8 % (0,636) |
| MMLU-Pro | 0,677 | 99,8 % (0,676) | 97,0 % (0,657) | 97,8 % (0,662) |
| BFCL (V1-V3, overall) | 0,647 | 99,5 % (0,644) | 99,1 % (0,641) | 99,4 % (0,643) |

La recuperacion media no ponderada en los cinco benchmarks es del 97,94 % frente al BF16.

Tokens de salida generados por muestra (media / p99):

| Benchmark | BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 2.452 / 17.855 | 2.590 / 17.584 | 2.461 / 16.622 | 2.761 / 17.255 |
| IFEval | 4.147 / 31.357 | 4.120 / 30.794 | 4.320 / 32.768 | 4.549 / 32.768 |
| GPQA-Diamond | 13.488 / 55.982 | 12.958 / 48.190 | 11.977 / 44.899 | 12.989 / 56.113 |
| MMLU-Pro | 6.124 / 32.768 | 6.270 / 32.768 | 6.189 / 32.768 | 6.463 / 32.768 |
| BFCL | 634 / 4.501 | 637 / 4.044 | 691 / 4.652 | 713 / 4.905 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 7,0 GB en disco. El tamano exacto de pesos no debe inferirse del recuento de parametros sin verificar.
- GPU recomendadas: H100 (SM90) verificada con `FlashInferFp8DeepGEMMDynamicBlockScaledKernel` para las lineales de atencion W8A8 FP8 y backend HUMMING MXFP4 para los expertos MoE; A100 verificada con decodificacion difusiva single-forward (cabezas de borrador en BF16).
- GPU consumer: no se indica compatibilidad verificada con GPUs consumer; la cuantizacion MXFP4 requiere soporte del backend MoE correspondiente.
- Opciones de despliegue: vLLM con soporte ZAYA y el fix de carga MoE por experto de compressed-tensors (PR vllm-project/vllm#75266 fusionado; fix de carga pendiente en `kylesayrs/vllm@zaya-diffusion-verify`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se indica que la decodificacion difusiva single-forward genera bloques de 7 tokens por pasada.

Comando de despliegue documentado:

```bash
pip install "vllm @ git+https://github.com/kylesayrs/vllm.git@zaya-diffusion-verify"

vllm serve RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8 \
  --speculative-config '{"method": "single_forward"}' \
  --tensor-parallel-size 1 \
  --max-model-len 131072 \
  --reasoning-parser zaya \
  --enable-auto-tool-choice --tool-call-parser zaya \
  --default-chat-template-kwargs '{"enable_thinking": true}'
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | 8B (segun ID) | no disponible | referencia (100 %) | no disponible | Hugging Face |
| RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK | 8B | no disponible | no indicada (GSM8K 100,0 %, IFEval 99,0 %, GPQA 96,5 %, MMLU-Pro 99,8 %, BFCL 99,5 %) | no disponible | Hugging Face |
| RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8 (este) | 8B | 131.072 | 97,94 % | no disponible | Hugging Face |
| RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4 | 8B | no disponible | no indicada (GSM8K 99,4 %, IFEval 100,2 %, GPQA 93,8 %, MMLU-Pro 97,8 %, BFCL 99,4 %) | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no se documenta; como todo modelo generativo, existe riesgo en tareas de conocimiento (MMLU-Pro 0,657 en esta cuantizacion, ligeramente inferior al BF16).
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo verificado es de 131.072 tokens en el ejemplo de despliegue.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial sin consultar el modelo base Zyphra/ZAYA1.5-8B-Diffusion.
- Caveats para produccion: requiere una version de vLLM con soporte ZAYA y el fix de carga MoE por experto (rama `kylesayrs/vllm@zaya-diffusion-verify`); el fix de carga esta pendiente de fusion upstream. El script de cuantizacion y el paquete de modelado ZAYA1 estan pendientes de fusion en `main` de llm-compressor (PR #3643). Los backends verificados se limitan a H100 para FP8/MXFP4 y A100 para decodificacion difusiva con cabezas BF16. El modelo no tiene niveles de esfuerzo de razonamiento y el thinking se activa mediante `enable_thinking`.
- El recuento de parametros del ID no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Script de cuantizacion: https://github.com/vllm-project/llm-compressor/blob/worktree-add-zaya-diffusion/examples/quantizing_moe/zaya1_mixed_mxfp4_fp8.py
- PR de LLM Compressor: https://github.com/vllm-project/llm-compressor/pull/3643
- PR de vLLM: https://github.com/vllm-project/vllm/pull/75266
- Rama de vLLM con fix de carga: https://github.com/kylesayrs/vllm/tree/zaya-diffusion-verify
