# RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8

## Resumen

ZAYA1.5-8B-Diffusion-MXFP4xFP8 es un checkpoint cuantizado en precisión mixta del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicado por RedHatAI. El modelo base, desarrollado por Zyphra, es un transformer causal con mezcla de expertos (MoE) y atención CCA (convolución de estado/atención híbrida), orientado a generación de texto con modo de razonamiento y soporte nativo de function calling. El checkpoint cuantizado reduce el peso del modelo a 4.813.957.624 parámetros almacenados en un repositorio de 5,7 GB, frente a los 8B del modelo original en BF16.

La cuantización combina dos esquemas: las capas de atención (qkv_proj y o_proj) usan FP8 W8A8 con escalas de bloque 128x128 y activaciones dinámicas por grupo de 128; los expertos MoE (gate, up, down) usan MXFP4 con escalas E8M0 por grupo de 32 y activaciones FP8 dinámicas por grupo de 128 (esquema W4A8-dynamic). El router, las convoluciones CCA, los embeddings, el lm_head y la caché KV permanecen sin cuantizar. La cuantización se realizó con LLM Compressor mediante GPTQ, calibrado sobre `mlabonne/open-perfectblend` con 2.048 muestras de longitud 2.048.

Su relevancia radica en que permite servir un modelo MoE de 8B con modo thinking y tool calling en una sola GPU H100 (tensor-parallel-size 1) con ventana de contexto de hasta 131.072 tokens, manteniendo un 97,94% de recuperación media de precisión respecto al modelo BF16 en los cinco benchmarks evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal con MoE y atención CCA) |
| Parametros totales | 8B en el modelo base; 4.813.957.624 parámetros almacenados en este checkpoint cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (según configuración de despliegue en vLLM) |
| Tipos de cuantizacion | FP8 W8A8 (atención, bloques 128x128, activaciones dinámicas per-group-128) + MXFP4 W4A8 (expertos MoE, escalas E8M0 per-group-32, activaciones FP8 per-group-128) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors), pesos MXFP4 empaquetados (`weight_packed` + `weight_scale`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con mezcla de expertos (MoE) que incorpora atención CCA, con proyecciones `q_proj`, `k_proj`, `v_proj_current`, `v_proj_delayed` y `o_proj`, además de convoluciones CCA y QK-norm con temperatura. El router MLP y el gating (`mlp.gate.*`) permanecen en precisión completa, al igual que los embeddings, el lm_head y la caché KV. El checkpoint cuantizado se generó con LLM Compressor usando GPTQ (dampening 0,01, block size 128), calibrado sobre `mlabonne/open-perfectblend` con 2.048 muestras, secuencia de 2.048, batch size 1 y una capa decodificadora cada vez. Los observadores de pesos son `imatrix_mse` con ordenación estática de activaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El modelo soporta modo de razonamiento (thinking) sin niveles de esfuerzo configurables, y function calling nativo con parser `zaya` en vLLM. Los backends verificados en H100 (SM90) son `FlashInferFp8DeepGEMMDynamicBlockScaledKernel` para las lineales densas de atención y el backend HUMMING MXFP4 MoE para los expertos.

## Capacidades

- Generación de texto conversacional con modo thinking (etiquetas think) activable mediante `enable_thinking`.
- Razonamiento matemático: GSM8K con 0,933 de precisión en este checkpoint.
- Razonamiento científico de nivel avanzado: GPQA-Diamond con 0,650 (avg@3).
- Conocimiento general: MMLU-Pro con 0,657.
- Seguimiento de instrucciones: IFEval prompt-level strict con 0,884.
- Function calling nativo (tool calling) con categorías BFCL V1 (single-turn AST), V2 (live) y V3 (multi-turn), con puntuación global de 0,641.
- Razonamiento multi-paso y agentes: soportado mediante tool calling y modo thinking con hasta 32.768 tokens por turno (65.536 en GPQA y BFCL).
- Capacidades multilingües: no disponible.
- Sin capacidades de visión, audio ni thinking-effort levels.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto y function calling nativo para consultar sistemas internos (pedidos, tickets, CRM), con modo thinking para resolver consultas complejas.
- Agentes de automatización de tareas: integración en pipelines de agentes que requieren encadenar llamadas a herramientas (BFCL V3 multi-turn) con razonamiento intermedio de hasta 32.768 tokens por turno.
- Generación y revisión de código asistida por herramientas: el soporte de tool calling permite invocar linters, ejecutores de tests o APIs de repositorios dentro de un bucle de agente con contexto largo.
- Análisis de documentos extensos: con 131.072 tokens de ventana, el modelo puede resumir, extraer información estructurada o responder preguntas sobre contratos, informes o bases de conocimiento completas en una sola pasada.
- Razonamiento matemático y científico en producción: los resultados de GSM8K (0,933) y GPQA-Diamond (0,650) lo hacen adecuado para asistentes de resolución de problemas técnicos con verificación paso a paso en modo thinking.
- Evaluación y benchmarking de cuantizaciones: al ser un checkpoint de referencia de RedHatAI con métricas de recuperación publicadas (97,94% de media), sirve para validar pipelines de cuantización MXFP4xFP8 en despliegues vLLM.
- Servicio de chat de bajo coste en GPU única: el formato cuantizado de 5,7 GB permite servir el modelo con tensor-parallel-size 1 en una H100, reduciendo el coste frente al BF16 de 8B.

## Benchmarks y rendimiento

Evaluación con Inspect (inspect-ai, inspect-evals), 1 epoch (pass@1) salvo GPQA-Diamond (avg@3), temperatura 1,0 / top_p 1,0, thinking activado, max_tokens 32.768 por turno (GSM8K, IFEval, MMLU-Pro) y 65.536 (GPQA, BFCL), 64 peticiones en vuelo.

| Benchmark | Zyphra/ZAYA1.5-8B-Diffusion (BF16) | FP8-BLOCK | MXFP4xFP8 (este) | NVFP4 |
|---|---|---|---|---|
| GSM8K | 0,932 | 100,0% (0,932) | 100,1% (0,933) | 99,4% (0,926) |
| IFEval (prompt-level strict) | 0,906 | 99,0% (0,896) | 97,6% (0,884) | 100,2% (0,908) |
| GPQA-Diamond (avg@3) | 0,678 | 96,5% (0,655) | 95,9% (0,650) | 93,8% (0,636) |
| MMLU-Pro | 0,677 | 99,8% (0,676) | 97,0% (0,657) | 97,8% (0,662) |
| BFCL (V1-V3, overall) | 0,647 | 99,5% (0,644) | 99,1% (0,641) | 99,4% (0,643) |

Recuperación media no ponderada de los cinco benchmarks: 97,94% para este checkpoint.

Tokens de salida generados por muestra (media / p99):

| Benchmark | BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 2.452 / 17.855 | 2.590 / 17.584 | 2.461 / 16.622 | 2.761 / 17.255 |
| IFEval | 4.147 / 31.357 | 4.120 / 30.794 | 4.320 / 32.768 | 4.549 / 32.768 |
| GPQA-Diamond | 13.488 / 55.982 | 12.958 / 48.190 | 11.977 / 44.899 | 12.989 / 56.113 |
| MMLU-Pro | 6.124 / 32.768 | 6.270 / 32.768 | 6.189 / 32.768 | 6.463 / 32.768 |
| BFCL | 634 / 4.501 | 637 / 4.044 | 691 / 4.652 | 713 / 4.905 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos ocupa 5,7 GB; con caché KV sin cuantizar y contexto de 131.072 tokens, el consumo real depende del batch y de la longitud de secuencia, pero el modelo cabe en una GPU de 80 GB con margen amplio.
- GPU recomendadas: H100 (SM90) es el backend verificado, con `FlashInferFp8DeepGEMMDynamicBlockScaledKernel` para atención y HUMMING MXFP4 MoE para expertos. No se han verificado otros backends en la información disponible.
- GPU consumer: no disponible; la información solo confirma verificación en H100 (SM90).
- Despliegue: vLLM compilado desde el PR vllm-project/vllm#75266 (pendiente de merge a `main`), con `--tensor-parallel-size 1 --max-model-len 131072 --reasoning-parser zaya --enable-auto-tool-choice --tool-call-parser zaya --default-chat-template-kwargs '{"enable_thinking": true}'`.
- Latencia y throughput: no disponibles; no se publican medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recuperación media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8 (este) | 8B base, 4,81B almacenados | 131.072 | 97,94% | no disponible | Hugging Face, vLLM (PR #75266) |
| RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK | 8B base | 131.072 | 98,8% (media de 99,0/96,5/99,8/99,5 y 100,0) | no disponible | Hugging Face |
| RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4 | 8B base | 131.072 | 98,1% (media de 99,4/100,2/93,8/97,8 y 99,4) | no disponible | Hugging Face |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | 8B | 131.072 | referencia | no disponible | Hugging Face |

El checkpoint MXFP4xFP8 sacrifica aproximadamente 1 punto porcentual de recuperación media frente a FP8-BLOCK a cambio de reducir el tamaño de los pesos de los expertos MoE a 4 bits, lo que disminuye la huella de memoria y el ancho de banda de lectura de pesos en inferencia.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; no se puede confirmar si permite uso comercial sin consultar el repositorio del modelo base.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe fuera del inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje; en modo thinking los tokens de salida son altos (hasta 13.488 de media en GPQA-Diamond), lo que incrementa coste y latencia.
- La cuantización introduce pérdidas medibles: IFEval cae al 97,6% de recuperación y GPQA-Diamond al 95,9% frente al BF16.
- El despliegue requiere una versión de vLLM con el PR #75266 pendiente de merge; no funciona en versiones estables sin ese parche.
- Los backends verificados se limitan a H100 (SM90); el comportamiento en otras arquitecturas GPU no está confirmado.
- El router, las convoluciones CCA, los embeddings, el lm_head y la caché KV permanecen sin cuantizar, por lo que el ahorro de memoria no es proporcional al de un modelo completamente cuantizado.
- No hay niveles de esfuerzo de razonamiento configurables (thinking-effort levels); el modo thinking es binario.
- El número de parámetros activos del MoE no está documentado, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Script de cuantización: https://github.com/vllm-project/llm-compressor/blob/worktree-add-zaya-diffusion/examples/quantizing_moe/zaya1_mixed_mxfp4_fp8.py
- PR de LLM Compressor: https://github.com/vllm-project/llm-compressor/pull/3643
- PR de vLLM: https://github.com/vllm-project/vllm/pull/75266
