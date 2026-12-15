# Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit es una cuantizacion en 6 bits del modelo de mezcla de expertos (MoE) Ornith-1.5-35B-A3B, publicada por Xylolabs en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base, desarrollado por ornith-ai, es un MoE de ~35B parametros totales que activa aproximadamente ~3B parametros por token, construido sobre Qwen3.5 (Apache-2.0) y orientado a tareas de codigo y agentes.

La relevancia de esta ficha radica en que Ofrece una alternativa cuantizada de bajo coste computacional: con 28.169 GB de pesos en 6 bits, mantiene una fidelidad alta respecto al BF16 original (KL de 0.026 en WikiText-2, 92.89% de acuerdo top-1) y permite ejecutar un modelo de 35B en equipos con memoria unificada de Apple Silicon. La licencia MIT facilita su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), con lineas de atencion lineal y expertos compartidos |
| Parametros totales | ~35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B por token (segun el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit affine (gs=64) con OBS en dos pasadas; 8-bit affine en gate y shared_expert_gate; BF16/F32 lossless en Conv1d, A_log, dt_bias y RMSNorms |
| Idiomas soportados | No disponible |
| Licencia | MIT (base sobre Qwen3.5, Apache-2.0) |
| Formato de pesos | safetensors en formato MLX (repo de 28.2 GB) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un MoE con atencion lineal y atencion estandar combinadas (`linear_attn` y `self_attn`), expertos enrutados (`switch_mlp`) y expertos compartidos (`shared_expert`). Segun la model card del modelo base, Ornith-1.5 extiende Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con pretraining continuado, mid-training y post-training) mediante un bucle de auto-mejora end-to-end que genera tareas de entrenamiento, descubre estrategias de resolucion y optimiza la politica con reinforcement learning. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion de Xylolabs emplea un mapa de precision por grupos de capas: los expertos MoE, las proyecciones de atencion y el `lm_head` se cuantizan a 6 bits con OBS en dos pasadas, mientras que las puertas (`gate`, `shared_expert_gate`) se mantienen en 8 bits y las capas sensibles (Conv1d, A_log, dt_bias, RMSNorms) en BF16 o F32 sin perdida. El repo ocupa 28.2 GB.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (segun el perfil del modelo base orientado a codigo y agentes).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada, aunque el modelo base se presenta como orientado a tareas agenticas.
- Razonamiento multi-paso y uso en agentes: el modelo base se evalua especificamente en benchmarks de codigo agentico.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo en produccion: el modelo base rinde por encima de Qwen3.6-35B-A3B en benchmarks de codigo y agentes, por lo que puede integrarse en pipelines de CI/CD para revision, generacion de tests o refactorizacion asistida.
- Agentes de codigo autonomos: su naturaleza MoE con ~3B parametros activos reduce el coste por token, lo que lo hace adecuado para bucles agenticos de varios pasos donde la latencia y el coste importan.
- Asistente de desarrollo en local con Apple Silicon: al estar en formato MLX 6-bit, puede ejecutarse en un Mac con memoria unificada suficiente mediante `mlx-lm`, sin depender de la nube.
- Prototipado rapido de aplicaciones conversacionales: el formato 6-bit mantiene un acuerdo top-1 del 92.89% en WikiText-2 y 95.30% en chat respecto a BF16, suficiente para desarrollo y pruebas.
- Evaluacion de cuantizaciones y benchmarking de hardware: el repo incluye comparativas entre 4-bit, 6-bit y 8-bit con metricas KL y top-1, util para decidir el equilibrio precision/memoria en despliegues.
- Investigacion en auto-mejora de modelos: el modelo base forma parte de una familia disenada con un bucle de auto-mejora end-to-end, relevante para experimentos de RL y generacion de tareas.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion 6-bit frente a BF16 (medidos en NVIDIA H200 con `mlx-lm`):

| Metrica | MLX 6-bit | MLX 8-bit | MLX 4-bit |
|---|---:|---:|---:|
| Tamano (GB) | 28.169 | 36.828 | 21.393 |
| WikiText-2 KL | 0.026272 | 0.022047 | 0.045724 |
| WikiText-2 top-1 | 92.89% | 93.62% | 90.73% |
| Chat KL | 0.018060 | 0.013537 | 0.035178 |
| Chat top-1 | 95.30% | 95.94% | 93.41% |
| Held-out KL | 0.020137 | 0.016231 | 0.043632 |
| Held-out top-1 | 93.98% | 94.55% | 91.73% |
| Answer check | 7/7 | 7/7 | 7/7 |

La model card del modelo base menciona que Ornith-1.5-35B-A3B supera a Qwen3.6-35B-A3B en benchmarks de codigo y agentes, y a Gemma-4-31B y Muse-Glimmer-30B en codigo agentico, pero no se incluyen cifras numericas concretas de esos benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~28.2 GB de pesos en 6 bits, mas overhead de contexto y KV cache.
- GPU recomendadas: no se especifican; el formato MLX esta pensado para Apple Silicon (memoria unificada). La medicion de fidelidad se realizo en NVIDIA H200.
- Cabe en GPU consumer: no hay datos especificos; en GPUs NVIDIA consumer de 24 GB no cabria sin cuantizacion adicional o offloading.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con soporte de Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit | ~35B (MoE, ~3B activos) | No disponible | MIT | MLX safetensors | Cuantizacion 6-bit, 28.169 GB |
| Ornith-1.5-35B-A3B (base) | ~35B (MoE, ~3B activos) | No disponible | No disponible | No disponible | Modelo original BF16 |
| Qwen3.6-35B-A3B | ~35B (MoE) | No disponible | No disponible | No disponible | Referencia de comparacion en la model card |
| Gemma-4-31B | ~31B (denso) | No disponible | No disponible | No disponible | Referencia de comparacion en la model card |
| Muse-Glimmer-30B | ~30B | No disponible | No disponible | No disponible | Referencia de comparacion en la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documenta una evaluacion especifica.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: MIT para esta cuantizacion; el modelo base se construye sobre Qwen3.5 (Apache-2.0), por lo que conviene revisar las obligaciones de atribucion de la licencia upstream.
- Caveat para produccion: el formato MLX es especifico de Apple Silicon y `mlx-lm`; no es directamente portable a ecosistemas NVIDIA sin conversion. El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- La cuantizacion 6-bit introduce una perdida medible frente a BF16 (KL de 0.026 en WikiText-2), aceptable para muchas tareas pero a considerar en aplicaciones sensibles a la precision.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Blog de Ornith: https://deep-reinforce.com/ornith.html
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
