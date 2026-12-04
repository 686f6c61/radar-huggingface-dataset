# slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ-DFlash2

## Resumen

Swift-Inkling-2-Mini-MXFP4-GPTQ-DFlash2 es un checkpoint cuantizado del modelo ukisai/Swift-Inkling-2-Mini, un fine-tune del modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario slybase y su proposito no es otro que servir el modelo en 4 bits sobre hardware AMD RDNA4 (Radeon AI PRO R9700, gfx1201) con una perdida de calidad notablemente menor que la cuantizacion round-to-nearest que aplica por defecto la imagen de inferencia vllm-sly-radiance.

El checkpoint empaqueta tres piezas en una sola descarga: las proyecciones de atencion y la LM head pre-cuantizadas a MXFP4 mediante GPTQ (145 tensores), los expertos enrutados en NVFP4 (los de las capas 20-23 recuantizados respecto al original, que los servia en MXFP8) y un drafter DFlash2 en bf16 para decodificacion especulativa. El resto de componentes (router, normas, controladores, embedding, vision, proyecciones pequenas y mtp.safetensors) se mantienen en bf16 byte a byte respecto al modelo de origen.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion (GPTQ sobre rejilla MXFP4 con Hessians recogidos sobre el modelo base) que reduce aproximadamente a un tercio la perdida de calidad frente a RTN; por otro, es un ejemplo de despliegue optimizado para ROCm en GPUs de consumo profesional, con decodificacion especulativa integrada y soporte de contexto largo (hasta 307.200 tokens segun la configuracion de ejemplo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con expertos enrutados (MoE) y modulo de decodificacion especulativa DFlash2; tags del repo indican `inkling2_loop` |
| Parametros totales | 26.388.647.472 (26,39 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 307.200 tokens (valor de `--max-model-len` en el ejemplo de despliegue) |
| Tipos de cuantizacion | MXFP4 (E2M1, escala E8M0 por bloque de 32) para atencion y LM head via GPTQ; NVFP4 para expertos enrutados; MXFP8 en expertos coda del modelo original (recuantizados a NVFP4 aqui); bf16 para router, normas, controladores, embedding, vision y proyecciones pequenas |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion de calidad menciona texto en aleman e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards de hasta 2 GB, con `model.safetensors.index.json`); drafter en `dflash2/` en bf16; `mtp.safetensors` en bf16 |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini, un transformer con capas de expertos enrutados (MoE) al que se anade un modulo MTP (`mtp.safetensors`) y un drafter DFlash2 para decodificacion especulativa. El checkpoint que nos ocupa no reentrena el modelo: parte de los pesos bf16 de Swift-Inkling-2-Mini y aplica cuantizacion post-entrenamiento. Las proyecciones de atencion y la LM head (145 tensores) se cuantizan a MXFP4 con GPTQ, usando Hessians (x^T x por peso denso) recogidos sobre el modelo base Inkling-2-Mini con aproximadamente 1 millon de tokens de una mezcla de prompts orientada a codigo y agentes. Los expertos enrutados de las capas 0-19 se copian en NVFP4 byte a byte desde Swift; los de las capas 20-23, que Swift servia en MXFP8, se recuantizan offline a NVFP4 con escalas de bloque por minimos cuadrados.

La innovacion tecnica destacable es el uso de GPTQ sobre la rejilla MXFP4 en lugar del redondeo al vecino mas cercano (RTN) que aplica la imagen de inferencia al cargar. El error ponderado por Hessian de los pesos densos baja de 0,555 (mejor RTN) a 0,153 (GPTQ). Ademas, el checkpoint incluye el drafter DFlash2 en bf16 (procedente de incoai/Inkling-2-Mini-DFlash2 en el commit 4f9088ea), de modo que una sola descarga sirve modelo y decodificacion especulativa. Los pesos se reparten en 11 shards de como maximo 2 GB para que el cargador mapee un shard cada vez; el conjunto ocupa unos 17 GB en disco, drafter incluido. El checkpoint solo soporta tensor parallel 1 y requiere la imagen vllm-sly-radiance >= 1.15.7, ya que el vLLM estandar no reconoce el formato denso `weight_packed` / `weight_scale`.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline `text-generation` y tag `conversational`.
- Razonamiento con modo de pensamiento: el ejemplo de despliegue activa `--reasoning-parser inkling`, lo que indica soporte de etiquetas think.
- Tool calling y function calling: `--enable-auto-tool-choice` y `--tool-call-parser inkling` en la configuracion de referencia.
- Capacidades de agente y razonamiento multi-paso: los tags incluyen `agent` en la mezcla de calibracion y el modelo base se describe como fine-tune orientado a codigo y agentes.
- Generacion de codigo: la evaluacion de calidad incluye tokens de codigo y la mezcla de calibracion es code- y agent-heavy.
- Capacidades multilingues: la evaluacion menciona texto en aleman e ingles; el listado completo de idiomas no esta disponible.
- Vision: el checkpoint conserva los tensores de vision en bf16, aunque la configuracion de ejemplo los desactiva explicitamente (`--limit-mm-per-prompt '{"image":0}'`).
- Decodificacion especulativa integrada mediante DFlash2 (k = 7, muestreo probabilistico, backend de atencion TRITON_ATTN).
- Soporte de contexto largo: hasta 307.200 tokens con cache KV en fp8 y prefix caching.

## Casos de uso

- Asistente de codigo en produccion sobre estaciones de trabajo AMD RDNA4: el checkpoint esta pensado para servirse con vllm-sly-radiance en una Radeon AI PRO R9700, con tool calling y parser de razonamiento activados, lo que permite integrarlo en pipelines de CI/CD o en un IDE sin depender de GPUs NVIDIA.
- Atencion al cliente automatizada con contexto largo: la ventana de hasta 307.200 tokens y el prefix caching permiten mantener historiales de conversacion extensos y documentos de referencia sin truncar, con latencia de decodificacion de aproximadamente 131 tok/s a 120k de contexto.
- Agentes autonomos multi-paso: el soporte de tool calling y el modo de razonamiento con etiquetas think encajan con flujos de planificacion y ejecucion de herramientas; la decodificacion especulativa DFlash2 acelera la generacion de pasos intermedios.
- Procesamiento de documentacion tecnica multilingue: la evaluacion de calidad cubre prosa y Markdown en aleman e ingles, lo que respalda su uso en resumenes y extraccion sobre corpus tecnicos en esos idiomas.
- Inferencia local de bajo coste energetico: al ocupar unos 17 GB en disco y caber en una unica GPU de 32 GB (R9700), permite desplegar un modelo de 26 mil millones de parametros en hardware de consumo profesional sin servidores multi-GPU.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint publica metricas de dNLL, KL y acuerdo top-1 frente al modelo exacto, lo que lo convierte en una referencia util para comparar GPTQ sobre MXFP4 con RTN y con escalas MSE.
- Servicio de generacion con contexto masivo: el prefill de aproximadamente 115.000 tokens tarda unos 43,9 s en la configuracion de referencia, adecuado para tareas de resumen o QA sobre documentos muy largos en lote.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Publica en su lugar metricas de fidelidad frente al checkpoint exacto de Swift (bf16 en pesos densos, expertos coda en MXFP8), medidas sobre 15.627 tokens teacher-forced (codigo, prosa y Markdown en aleman e ingles) con logprobs top-20, mas divergencia KL en 8 prompts de decodificacion libre.

| Build | dNLL vs exacto | KL(exacto ‖ build) | Acuerdo top-1 | KL en decodificacion |
|---|---|---|---|---|
| Este checkpoint | +0.0108 ± 0.0045 | 0.0297 | 94,5 % | 0.018 |
| Por defecto de la imagen: RTN al cargar (denso MXFP4 + coda NVFP4) | +0.0304 ± 0.0053 | 0.0408 | 93,2 % | 0.029 |
| Escalas MSE + coda offline (sin GPTQ) | +0.0252 ± 0.0052 | 0.0400 | 93,4 % | 0.026 |

Rendimiento medido el 2026-12-04 en una R9700 con configuracion de produccion (DFlash2, k = 7, cache KV fp8, prefix caching, CUDA graphs), comparando contra el checkpoint original servido con los valores por defecto de la imagen:

| Medicion | Original + defaults | Este checkpoint | Delta |
|---|---|---|---|
| Decode BetterBench ponderado (tok/s) | 215,7 | 224,0 / 223,4 (2 arranques) | +3,7 % |
| Decode BetterBench codigo (tok/s) | 221,9 | 239,2 / 238,5 | +7,6 % |
| Tokens aceptados por actualizacion, ponderado | 4,68 | 4,90 | +4,7 % |
| Decode a ~120k de contexto, 6 documentos (tok/s medio) | 127,9 | 131,2 | +2,6 % |
| Tiempo por actualizacion de decode a ~120k | 27,07 ms | 27,12 ms | +0,2 % |
| Prefill de ~115k tokens, 4 documentos | 43,75 s | 43,87 s | +0,3 % |
| Decode, prompt corto / contexto 34k (tok/s) | 155,3 / 116,8 | 159,0 / 138,7 | no disponible el delta exacto |

El tiempo por paso de decodificacion es practicamente identico por construccion (mismos kernels, mismos bytes); la mejora proviene de que el modelo de 4 bits queda mas cerca del modelo con el que se entreno el drafter, lo que eleva el numero de tokens aceptados. Segun el autor, aproximadamente dos tercios de la perdida restante proceden de los expertos coda en NVFP4 (capas 20-23), que se mantienen por velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa unos 17 GB en disco; con cache KV en fp8, 8 secuencias maximas y contexto de hasta 307.200 tokens, la configuracion de referencia usa `--gpu-memory-utilization 0.92` sobre una GPU de 32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, gfx1201) con vllm-sly-radiance >= 1.15.7 (imagen `ghcr.io/slybase/vllm-sly-radiance:1.15.7-rocm10.1`). No se documenta soporte para NVIDIA ni para otras arquitecturas AMD.
- Cabe en GPU de consumo: si, en una unica R9700 de 32 GB; no se indica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: exclusivamente vLLM mediante la imagen vllm-sly-radiance; el vLLM estandar no reconoce el formato denso `weight_packed` / `weight_scale`. Tensor parallel 1 unicamente. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 224 tok/s en decode ponderado, 239 tok/s en codigo, 131 tok/s a 120k de contexto y 43,9 s de prefill para 115k tokens en una R9700 con la configuracion indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-MXFP4-GPTQ-DFlash2 (este) | 26,39 mil millones | hasta 307.200 | MXFP4 (GPTQ) + NVFP4 + bf16 | Apache-2.0 | Incluye drafter DFlash2; solo ROCm/RDNA4 |
| ukisai/Swift-Inkling-2-Mini | no disponible | no disponible | bf16 / MXFP8 | Apache-2.0 | Modelo base exacto; sirve de referencia de calidad |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo original del linaje |
| incoai/Inkling-2-Mini-DFlash2 | no disponible (drafter) | no disponible | bf16 | no disponible en la informacion | Drafter de decodificacion especulativa incluido en este checkpoint |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de la competencia (por ejemplo, Llama, Qwen o Mistral de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware y software: solo funciona en AMD RDNA4 (gfx1201) con vllm-sly-radiance >= 1.15.7; el vLLM estandar no carga el formato denso pre-cuantizado.
- Tensor parallel 1: no se puede repartir el modelo entre varias GPUs con esta configuracion.
- Perdida de calidad respecto al checkpoint exacto: dNLL de +0.0108, KL de 0.0297 y acuerdo top-1 del 94,5 %; aproximadamente dos tercios de la perdida restante se atribuyen a los expertos coda en NVFP4.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de sesgos; al ser un modelo conversacional de 26 mil millones de parametros, el riesgo de alucinacion es inherente y no se cuantifica.
- Idiomas: solo se confirma evaluacion en aleman e ingles; el listado completo de idiomas soportados no esta disponible.
- Vision desactivada en la configuracion de referencia (`--limit-mm-per-prompt '{"image":0}'`), aunque los tensores de vision se conservan en bf16.
- Licencia Apache-2.0, que permite uso comercial, pero el `NOTICE` documenta los cambios de cuantizacion y la inclusion del drafter; conviene revisar las condiciones de los checkpoints de origen del linaje.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni reportes independientes de calidad o estabilidad.
- Fecha de creacion futura (2026-12-04) en los metadatos de Hugging Face, lo que sugiere que el repositorio es muy reciente o que las marcas de tiempo no son fiables.
- No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta comparar su calidad con modelos de la competencia.

## Enlaces

- Hugging Face: https://huggingface.co/slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ-DFlash2
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original del linaje: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio de la imagen de inferencia: https://github.com/SlyBase/vllm-sly-radiance
- Documentacion del formato pre-cuantizado: https://github.com/SlyBase/vllm-sly-radiance/blob/main/docs/INKLING2-MINI.md#pre-quantized-checkpoint
