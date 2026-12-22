# RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo Zyphra/ZAYA1.5-8B-Diffusion, desarrollado por Zyphra y empaquetado por Red Hat AI (RedHatAI) para su despliegue con vLLM. El modelo base es un transformer causal de tipo MoE (mezcla de expertos) de 8.000 millones de parámetros con soporte de decodificación por difusión TiDAR y modo de razonamiento explícito, orientado a generación de texto, razonamiento, matemáticas y uso de herramientas.

La relevancia de este checkpoint radica en que reduce el peso del modelo a 7,3 GB mediante una combinación de cuantización FP8 en las proyecciones de atención y NVFP4 en los expertos MoE, manteniendo una recuperación media del 98,12 % frente al modelo original en BF16 sobre cinco benchmarks (GSM8K, IFEval, GPQA-Diamond, MMLU-Pro y BFCL). Esto permite servirlo en GPUs de una sola unidad con vLLM y habilitar la decodificación especulativa de difusión "single forward" que acelera la generación sin alterar la distribución de salida.

El checkpoint está pensado para desarrolladores que ya trabajan con el ecosistema vLLM y compressed-tensors y necesitan una versión de bajo coste de memoria del modelo ZAYA1.5-8B-Diffusion sin renunciar apenas a precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal MoE con atención CCA y decodificación por difusión TiDAR) |
| Parámetros totales | no disponible (el recuento del repositorio no está verificado; no debe inferirse del tamaño de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue con `--max-model-len 131072`) |
| Tipos de cuantización | Mixta: FP8 E4M3 (bloque 128x128, activaciones dinámicas por grupo de 128) en atención; NVFP4 (grupo de 16 con escalas FP8 E4M3 y escala global FP32, activaciones estáticas) en expertos MoE; router, embeddings, `lm_head`, convoluciones CCA y caché KV sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 7,3 GB, librería transformers) |
| Modelo base | Zyphra/ZAYA1.5-8B-Diffusion |
| Método de cuantización | GPTQ con LLM Compressor (dampening 0.01, block size 128), calibrado sobre `mlabonne/open-perfectblend` (2.048 muestras, longitud 2.048, batch 1, una capa decodificadora a la vez) |
| Backends verificados | B200: DeepGemmFp8BlockScaledMMKernel (W8A8 FP8) y FLASHINFER_TRTLLM NVFP4 MoE; A100: decodificación single-forward con cabezas draft en BF16 y expertos NVFP4 Marlin |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con atención CCA (proyecciones `qkv_proj` que incluyen `v_proj_current` y `v_proj_delayed`, más `o_proj`) y capas MoE con router MLP. Sobre esa arquitectura, el checkpoint aplica una cuantización mixta: las proyecciones de atención se cuantizan a FP8 E4M3 con escalas de peso en bloques 128x128 y activaciones dinámicas por grupo de 128 (W8A8-dynamic, observador `imatrix_mse`); los expertos MoE (`mlp.experts.<i>.{gate,up,down}_proj`) se cuantizan a NVFP4 con escalas por grupo de 16 en FP8 E4M3, escala global FP32 por tensor y escalas estáticas calibradas para las activaciones (W4A4, observador `nvfp4_expanded_imatrix`). El router, las convoluciones CCA, la temperatura de QK-norm, los embeddings, el `lm_head` y la caché KV permanecen sin cuantizar.

El checkpoint incluye las cabezas draft de difusión TiDAR (`draft-heads.safetensors`, copiadas sin cambios del modelo base). Con `--speculative-config '{"method": "single_forward"}'` se habilita la decodificación por difusión single-forward: cada pasada redacta un bloque de 7 tokens desde un lienzo enmascarado y lo verifica en la misma pasada, siguiendo la misma distribución de salida que la decodificación autorregresiva. Sin ese flag, el modelo decodifica de forma autorregresiva. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (`enable_thinking` en el chat template; el modelo no tiene niveles de esfuerzo de pensamiento).
- Razonamiento matemático y de sentido común evaluado en GSM8K y MMLU-Pro.
- Uso de herramientas y function calling nativo (parsers `zaya` para tool calling y reasoning en vLLM; BFCL V1, V2 y V3 con categorías de un turno, en vivo y multi-turno).
- Razonamiento multi-paso y agentes, con hasta 65.536 tokens de salida por turno en tareas complejas como GPQA o BFCL.
- Decodificación especulativa por difusión single-forward con bloques de 7 tokens (opcional, vía `--speculative-config`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: con 131.072 tokens de contexto configurados, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos, y usar function calling nativo para consultar sistemas internos (pedidos, tickets, CRM) mediante el parser de herramientas de vLLM.
- Agentes de automatización de tareas: el soporte de BFCL V1-V3 y de razonamiento multi-paso permite encadenar llamadas a herramientas en flujos de trabajo con varios turnos, con hasta 65.536 tokens de salida por turno para planificar y ejecutar acciones.
- Generación y revisión de código en pipelines de CI/CD: el modelo puede integrarse como servicio vLLM para revisar parches, generar tests o explicar errores, aprovechando el modo de pensamiento para tareas de depuración complejas.
- Razonamiento matemático y análisis cuantitativo: con una recuperación del 99,4 % en GSM8K frente al BF16, es adecuado para resolver problemas aritméticos y de varios pasos en herramientas de análisis financiero o educativo.
- Servicio de chat con decodificación acelerada: habilitando `--speculative-config '{"method": "single_forward"}'` se reduce la latencia de generación mediante bloques draft de 7 tokens verificados en la misma pasada, útil en aplicaciones interactivas con requisitos de tiempo real.
- Despliegue en GPUs de una sola unidad: al ocupar 7,3 GB en disco y usar FP8/NVFP4, el checkpoint cabe en GPUs como A100 o B200 en tensor-parallel 1, lo que facilita entornos de desarrollo, pruebas y producción con presupuesto de VRAM limitado.
- Evaluación de instrucciones y cumplimiento de formatos: con un 100,2 % de recuperación en IFEval (prompt-level strict), es apto para tareas de generación estructurada y seguimiento de instrucciones en pipelines de datos sintéticos.

## Benchmarks y rendimiento

Evaluación con Inspect (inspect-ai, inspect-evals), 1 epoch (pass@1) salvo GPQA-Diamond (avg@3), temperatura 1,0, top_p 1,0, pensamiento activado, `max_tokens` por turno de 32.768 (GSM8K, IFEval, MMLU-Pro) y 65.536 (GPQA, BFCL), 64 peticiones en vuelo. BFCL cubre V1 (single-turn AST), V2 (live) y V3 (multi-turn) con function calling nativo.

| Benchmark | Zyphra/ZAYA1.5-8B-Diffusion (BF16) | FP8-BLOCK | MXFP4xFP8 | NVFP4 (este checkpoint) |
|---|---|---|---|---|
| GSM8K | 0,932 | 100,0 % (0,932) | 100,1 % (0,933) | 99,4 % (0,926) |
| IFEval (prompt-level strict) | 0,906 | 99,0 % (0,896) | 97,6 % (0,884) | 100,2 % (0,908) |
| GPQA-Diamond (avg@3) | 0,678 | 96,5 % (0,655) | 95,9 % (0,650) | 93,8 % (0,636) |
| MMLU-Pro | 0,677 | 99,8 % (0,676) | 97,0 % (0,657) | 97,8 % (0,662) |
| BFCL (V1-V3, overall) | 0,647 | 99,5 % (0,644) | 99,1 % (0,641) | 99,4 % (0,643) |

Recuperación media no ponderada: 98,12 % para este checkpoint.

Tokens de salida generados por muestra (media / p99):

| Benchmark | BF16 | FP8-BLOCK | MXFP4xFP8 | NVFP4 |
|---|---|---|---|---|
| GSM8K | 2.452 / 17.855 | 2.590 / 17.584 | 2.461 / 16.622 | 2.761 / 17.255 |
| IFEval | 4.147 / 31.357 | 4.120 / 30.794 | 4.320 / 32.768 | 4.549 / 32.768 |
| GPQA-Diamond | 13.488 / 55.982 | 12.958 / 48.190 | 11.977 / 44.899 | 12.989 / 56.113 |
| MMLU-Pro | 6.124 / 32.768 | 6.270 / 32.768 | 6.189 / 32.768 | 6.463 / 32.768 |
| BFCL | 634 / 4.501 | 637 / 4.044 | 691 / 4.652 | 713 / 4.905 |

## Requisitos de hardware

- Tamaño del repo: 7,3 GB en disco; el peso efectivo en memoria es del orden de esa cifra más la caché KV sin cuantizar, cuyo tamaño depende de la longitud de contexto y del número de capas (no disponible).
- GPU verificadas: B200 (kernels DeepGemmFp8BlockScaledMMKernel y FLASHINFER_TRTLLM NVFP4 MoE) y A100 (decodificación single-forward con cabezas draft BF16 y expertos NVFP4 Marlin).
- Tensor-parallel 1 en el ejemplo de despliegue, por lo que cabe en una sola GPU de gama alta; no se confirma compatibilidad con GPUs de consumo (RTX 4090 u otras) en la información disponible.
- Despliegue: vLLM con soporte ZAYA y el fix de carga MoE por experto de compressed-tensors. Se requiere instalar la rama `kylesayrs/vllm@zaya-diffusion-verify` (el PR #75266 está fusionado; el fix de carga está pendiente upstream). Ejemplo: `vllm serve RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4 --speculative-config '{"method": "single_forward"}' --tensor-parallel-size 1 --max-model-len 131072 --reasoning-parser zaya --enable-auto-tool-choice --tool-call-parser zaya --default-chat-template-kwargs '{"enable_thinking": true}'`.
- Latencia y throughput: no disponibles; la decodificación single-forward de 7 tokens por pasada reduce el número de pasos respecto a la autorregresiva, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recuperación media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4 (este) | no disponible | 131.072 | 98,12 % | no disponible | Hugging Face (320 descargas) |
| RedHatAI/ZAYA1.5-8B-Diffusion-FP8-BLOCK | no disponible | 131.072 | 98,68 % (media de las cinco tareas) | no disponible | Hugging Face |
| RedHatAI/ZAYA1.5-8B-Diffusion-MXFP4xFP8 | no disponible | 131.072 | 97,94 % (media de las cinco tareas) | no disponible | Hugging Face |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | no disponible | 131.072 | 100 % (referencia) | no disponible | Hugging Face |

La comparativa se limita a los tres checkpoints cuantizados del mismo modelo base publicados por RedHatAI, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; es imprescindible verificar los términos del modelo base Zyphra/ZAYA1.5-8B-Diffusion antes de cualquier uso comercial.
- El checkpoint requiere una versión específica de vLLM (rama `kylesayrs/vllm@zaya-diffusion-verify`) para cargar correctamente los expertos MoE cuantizados; con versiones estándar de vLLM puede fallar la carga o degradarse el rendimiento.
- Los backends verificados son B200 (DeepGemm + FLASHINFER_TRTLLM) y A100 (Marlin NVFP4 + draft BF16); en otras GPUs el rendimiento y la corrección de los kernels NVFP4 no están garantizados.
- La cuantización NVFP4 en expertos reduce la precisión en GPQA-Diamond al 93,8 % de recuperación, la menor de las cinco tareas evaluadas; en cargas de razonamiento científico complejo conviene validar con datos propios o considerar el checkpoint FP8-BLOCK.
- La caché KV no está cuantizada, por lo que el consumo de memoria crece con la longitud de contexto hasta 131.072 tokens.
- Los benchmarks se han medido con pensamiento activado y `max_tokens` muy altos (hasta 65.536 por turno); en producción con presupuestos de salida menores el rendimiento puede diferir.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; debe evaluarse en el dominio de aplicación antes de desplegar.
- El modelo no dispone de niveles de esfuerzo de pensamiento, lo que limita el control fino del coste de razonamiento por consulta.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Script de cuantización: https://github.com/vllm-project/llm-compressor/blob/worktree-add-zaya-diffusion/examples/quantizing_moe/zaya1_mixed_nvfp4_fp8.py
- PR de LLM Compressor con el paquete de modelado ZAYA1: https://github.com/vllm-project/llm-compressor/pull/3643
- PR de vLLM con soporte ZAYA: https://github.com/vllm-project/vllm/pull/75266
- Rama de vLLM con el fix de carga MoE: https://github.com/kylesayrs/vllm/tree/zaya-diffusion-verify
