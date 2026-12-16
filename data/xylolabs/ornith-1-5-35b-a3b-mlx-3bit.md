# Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un mixto de expertos (MoE) de 35.000 millones de parametros totales que activa aproximadamente 3.000 millones por token, desarrollado por Ornith (ornith.ai) sobre Qwen3.5 (licencia Apache-2.0) y con entrenamiento adicional de preentrenamiento, mid-training y post-entrenamiento, incluyendo un bucle de auto-mejora con generacion de tareas y refuerzo.

La relevancia de esta variante concreta es practica: reduce el peso del modelo a 16,696 GB mediante cuantizacion OBS (Optimal Brain Surgeon) con una asignacion de precision mixta (3 bits para las proyecciones MoE y 8 bits para atencion, capas lineales, embeddings y cabezal de salida), lo que permite ejecutar un modelo de 35B en equipos con memoria unificada limitada. El modelo base esta orientado a tareas de codigo y agentes, y el autor de la cuantizacion reporta que la version de 3 bits mantiene una tasa de acuerdo top-1 del 86,13% en WikiText-2 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal (tag `qwen3_5_moe`) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (gs=64) en proyecciones MoE; 8-bit affine (gs=64) en atencion, atencion lineal, expertos compartidos, embeddings y lm_head; BF16/F32 sin perdida en Conv1d, A_log, dt_bias y RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo cuantizado); base construida sobre Qwen3.5 (Apache-2.0) |
| Formato de pesos | MLX safetensors (repo de 16,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de arquitectura Qwen3.5 con capas de atencion lineal (`linear_attn`) y atencion estandar (`self_attn`), junto con expertos compartidos (`shared_expert`) y un mecanismo de enrutamiento (`gate`, `shared_expert_gate`) sobre el bloque `switch_mlp`. La cuantizacion aplica 3 bits solo a las proyecciones gate/up/down del `switch_mlp` de cada capa, mientras que el resto de modulos lineales mantiene 8 bits, y las operaciones sensibles (convoluciones, parametros de atencion lineal, normalizaciones) permanecen en BF16/F32. El proceso de cuantizacion usa OBS en dos pasadas con cuatro barridos de reajuste de escalas y sesgos, segun la model card.

El entrenamiento de Ornith-1.5 parte de Ornith-1.0 (construido sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento) y amplia el bucle de auto-mejora para optimizar conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de solucion, con mejora de la politica mediante aprendizaje por refuerzo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas de codigo, segun la model card del modelo base.
- Capacidades agenticas: el modelo base se evalua en benchmarks de codigo y agentes y se describe como orientado a tareas de agente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponible.
- Inferencia optimizada para Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Ejecucion local en Mac con memoria unificada limitada: la cuantizacion de 3 bits reduce el peso a 16,7 GB, lo que permite cargar un MoE de 35B en equipos Apple Silicon de 32 GB o mas, usando `mlx_lm.generate` o `mlx_lm.server`.
- Asistentes de codigo en local: el modelo base esta orientado a tareas de programacion y agenticas, por lo que puede usarse como asistente de autocompletado y generacion de codigo sin depender de la nube.
- Prototipado de agentes en estaciones de trabajo: al activar solo ~3B parametros por token, el coste de inferencia por paso es menor que el de un modelo denso de 35B, lo que favorece bucles multi-paso de agente en local.
- Evaluacion y comparacion de cuantizaciones: el repo incluye metricas KL y top-1 frente a BF16 en WikiText-2, chat y texto held-out, lo que permite medir el impacto de la cuantizacion antes de desplegar.
- Servicio de generacion de texto en red local: mediante `mlx_lm.server` se puede exponer el modelo como endpoint compatible con la API de chat para pruebas internas.
- Investigacion sobre cuantizacion OBS en MoE: la precision map documentada (3 bits en switch_mlp, 8 bits en el resto) sirve como referencia reproducible para estudiar el impacto de la cuantizacion selectiva en modelos MoE.

## Benchmarks y rendimiento

Datos de la model card de la cuantizacion (medidos en NVIDIA H200 con `mlx-lm` frente a BF16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit (esta) | 16,696 | 0,108708 | 86,13% | 0,082174 | 89,66% | 0,114123 | 86,49% | 38/40 (BF16 38/40; 0 regresiones) |
| MLX 4-bit | 21,393 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% | 7/7 |
| MLX 6-bit | 28,169 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% | 7/7 |
| MLX 8-bit | 36,828 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% | 7/7 |

La model card del modelo base menciona comparativas con Ornith-1.0-35B-A3B, Qwen3.6-35B-A3B, Gemma 4-31B y Muse Glimmer-30B, pero los valores numericos de esos benchmarks se presentan en una imagen y no estan disponibles como texto en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 16,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM mas overhead de ejecucion.
- Hardware objetivo: Apple Silicon (libreria `mlx`); la medicion de precision se realizo en NVIDIA H200 con `mlx-lm`, pero el formato MLX esta pensado para chips Apple M-series.
- Cabe en equipos consumer Apple Silicon con 24-32 GB de memoria unificada (segun overhead del sistema); no esta pensado para GPUs NVIDIA consumer con la libreria `mlx`.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.server`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-3bit (esta) | 35B totales / ~3B activos | no disponible | MLX 3-bit | MIT | Hugging Face (Xylolabs) |
| Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit | 35B / ~3B | no disponible | MLX 4-bit | MIT | Hugging Face (Xylolabs) |
| Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit | 35B / ~3B | no disponible | MLX 8-bit | MIT | Hugging Face (Xylolabs) |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B / ~3B | no disponible | safetensors BF16 | MIT (segun model card) | Hugging Face (ornith-ai) |

La model card del modelo base cita como comparables Qwen3.6-35B-A3B, Gemma 4-31B y Muse Glimmer-30B, pero no se dispone de sus especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce degradacion medible: KL de 0,1087 en WikiText-2 y top-1 del 86,13% frente a BF16, frente a 0,0220 y 93,62% en 8 bits. Para tareas sensibles a precision puede ser preferible la variante de 4 bits o superior.
- El recuento de parametros del repo no esta verificado; el tamano de 35B proviene del nombre del modelo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- La licencia MIT del cuantizado convive con la licencia Apache-2.0 de Qwen3.5 en la que se basa; deben revisarse `LICENSE`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no es directamente portable a vLLM, llama.cpp o TGI.
- El modelo tiene solo 56 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.
- La model card del modelo base esta orientada a codigo y agentes; no se documentan capacidades de vision, audio ni modo de pensamiento.

## Enlaces

- Repo de la cuantizacion: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Blog de Ornith: https://deep-reinforce.com/ornith.html
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
