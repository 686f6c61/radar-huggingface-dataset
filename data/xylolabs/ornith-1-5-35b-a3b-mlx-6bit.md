# Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con la librería mlx-lm en hardware Apple Silicon. El modelo base es un mixture-of-experts de aproximadamente 35 000 millones de parámetros totales con unos 3 000 millones de parámetros activos por token, construido sobre Qwen3.5 (Apache-2.0) y orientado a generación de código y flujos agénticos.

La cuantización se ha realizado con el método OBS (Optimal Brain Surgeon) en dos pasadas y usa precisión mixta: capas MoE, atención lineal y proyecciones de atención en 6 bits afines con grupo 64, compuertas en 8 bits y normalizaciones y parámetros de convolución en BF16/F32 sin pérdida. El resultado ocupa 29,074 GB en disco, lo que permite ejecutar un modelo de 35B en equipos Apple con memoria unificada de 32 GB o más, manteniendo una divergencia KL de 0,026 sobre WikiText-2 y una coincidencia top-1 del 92,89% frente al modelo BF16.

Es relevante ahora porque combina una ventana de inferencia muy superior a modelos densos de tamaño similar en hardware de consumo Apple, con un drafter MTP de decodificación especulativa para oMLX >= 0.8.6rc1 que acelera la generación en el mismo formato. La licencia del artefacto es MIT, con el upstream Qwen3.5 bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.5 / Qwen3.5 MoE), con atención lineal híbrida y capas MoE con shared expert |
| Parametros totales | ~35B (no verificado en la ficha de HF; el nombre indica 35B-A3B) |
| Parametros activos | ~3B (indicado en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (grupo 64) para capas MoE, atención lineal, self-attention, shared_expert y lm_head; 8-bit affine para compuertas MoE; BF16/F32 para Conv1d, A_log, dt_bias y RMSNorms; drafter MTP en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT (artefacto); Qwen3.5 upstream bajo Apache-2.0 |
| Formato de pesos | safetensors (MLX); `model-mtp.safetensors` para el drafter especulativo |
| Tamaño del repositorio | 29,1 GB |
| Biblioteca | mlx / mlx-lm |
| Pipeline | text-generation |
| Base model | ornith-ai/Ornith-1.5-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un modelo MoE de Qwen3.5 con expertos compartidos (`shared_expert`) y capas de atención lineal (`linear_attn`) combinadas con self-attention estándar. Según la model card del modelo base, Ornith-1.5 extiende Ornith-1.0 (construido sobre Qwen3.5 y Gemma4 con pretraining continuado, mid-training y post-training adicionales) mediante un bucle de auto-mejora que optimiza conjuntamente la generación de tareas, la construcción del scaffolding y los rollouts de solución, usando refuerzo, en lugar de depender de un conjunto fijo de tareas curadas a mano. El artículo de entrenamiento se referencia en el blog de Ornith (deep-reinforce.com/ornith.html).

La cuantización MLX 6-bit aplicada por Xylolabs mantiene en BF16/F32 los tensores sensibles (normalizaciones, parámetros de la convolución y parámetros de la atención lineal que no son matrices), lo que reduce la degradación típica de las cuantizaciones de baja precisión. Incluye un drafter MTP de 905 MB (44 tensores `language_model.mtp.*`) en 8 bits para decodificación especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generación de texto y conversación multi-turno.
- Generación de código y, según la model card del modelo base, capacidades de coding agéntico superiores a Qwen 3.6-35B en benchmarks de código y agentes.
- Razonamiento agéntico multi-paso: la model card del base destaca márgenes amplios frente a modelos densos como Gemma 4-31B y Muse Glimmer-30B en agentic coding.
- Decodificación especulativa integrada mediante un drafter MTP (`model-mtp.safetensors`), activable con `mtp_enabled = true` en oMLX >= 0.8.6rc1.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Agentes de programación local en Mac: el modelo puede ejecutarse con `mlx-lm` en un Mac con Apple Silicon para tareas de edición y generación de código en repositorios locales, aprovechando la ventana de contexto y el soporte agéntico descritos por el autor del modelo base.
- Asistencia de código integrada en el editor: al exponerse mediante `mlx_lm.generate` o mediante un servidor local compatible con la API de oMLX, puede servir de backend local para asistentes de código en entornos sin GPU CUDA.
- Experimentación reproducible con cuantización OBS: el repositorio serve como referencia para evaluar el impacto de la cuantización de 6 bits frente a BF16, con métricas KL y top-1 publicadas (WikiText-2, chat y held-out).
- Investigación sobre MoE y cuantización: el mapa de precisión documentado (6 bits en MoE, 8 bits en compuertas, BF16/F32 en normalizaciones) permite estudiar qué tensores son sensibles y reproducciones de cuantización.
- Despliegue de inferencia en Apple Silicon para bots conversacionales, usando `mlx_lm.generate` como backend y sin dependencia de servicios en la nube.
- Pruebas de decodificación especulativa con MTP: el drafter de 905 MB en 8 bits permite medir el speedup de la decodificación especulativa en oMLX sin modificar el modelo principal.
- Generación en batch controlada en memoria unificada: para equipos Apple con 64 GB o más, puede servir para tareas de generación de texto en lotes coexistiendo con otros procesos.

## Benchmarks y rendimiento

El repositorio publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% |
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% |
| Xylolabs MLX 4-bit | 22,298 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% |

La model card del modelo base menciona que Ornith-1.5-35B-A3B supera a Qwen 3.6-35B en coding y agentic benchmarks y a Gemma 4-31B y Muse Glimmer-30B en agentic coding, pero no se reproducen los números concretos en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio de pesos ocupa 29,074 GB; en Apple Silicon se requiere al menos 32 GB de memoria unificada para carga del modelo con margen mínimo, y 64 GB o más para trabajar cómodamente con contexto largo y batch.
- GPU recomendadas: hardware Apple Silicon (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max); el benchmark de cuantización del autor se realizó en NVIDIA H200, pero este formato MLX está pensado para Apple Silicon.
- Cabe en consumer GPU: el formato MLX no está pensado para GPU NVIDIA/AMD de consumo; no dispone de pesos GGUF ni estándares para describirlo. Para CUDA habría que usar el modelo base en safetensors normales.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate` / `mlx_lm` como librería Python) y `oMLX >= 0.8.6rc1` mediante `omlx serve --model-dir` (recomendado para activar el drafter MTP con `mtp_enabled = true`).
- Latencia y throughput: no disponible en la información proporcionada.
- El drafter MTP añade 905 MB al repositorio cuando se usa decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---:|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit (este) | MoE MLX 6-bit | ~35B totales / ~3B activos | no disponible | KL 0,026 en WikiText-2 frente a BF16 | MIT (artefacto), Apache-2.0 (upstream Qwen3.5) |
| Xylolabs MLX 8-bit | MoE MLX 8-bit | ~35B totales / ~3B activos | no disponible | KL 0,022 en WikiText-2 | MIT |
| Xylolabs MLX 4-bit | MoE MLX 4-bit | ~35B totales / ~3B activos | no disponible | KL 0,046 en WikiText-2 | MIT |
| ornith-ai/Ornith-1.5-35B-A3B | MoE BF16 | ~35B totales / ~3B activos | no disponible | referencia de calidad; benchmarks no reproducidos en esta ficha | MIT/Apache-2.0 según upstream |
| Qwen 3.6-35B | referencia citada por el autor | 35B | no disponible | inferior a Ornith-1.5-35B-A3B en coding y agentes según el autor | no disponible |
| Gemma 4-31B y Muse Glimmer-30B | densos citados por el autor | ~30-31B | no disponible | inferiores en agentic coding según el autor | no disponible |

## Limitaciones y advertencias

- La cuantización de 6 bits introduce una divergencia medible: KL 0,026 en WikiText-2 y top-1 de 92,89%, lo que implica una pérdida de fidelidad respecto al modelo BF16.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al estar entrenado sobre Qwen3.5 y con post-entrenamiento por RL, es probable (sin confirmación) que se comporte como los modelos similares, pero no hay datos publicados.
- Idiomas soportados no documentados; no se recomienda asumir soporte más allá del inglés sin evaluación previa.
- Longitud de contexto no disponible: el despliegue con contexto largo debe validarse empíricamente.
- El formato MLX sólo se ejecuta en hardware Apple Silicon o en entornos con soporte MLX; no es portable a CUDA sin convertir a otros formatos.
- Restricciones de licencia: MIT para el artefacto; el modelo base tiene origen Qwen3.5 bajo Apache-2.0, por lo que deben revisarse las condiciones combinadas de MIT y Apache-2.0 para redistribución en productos comerciales. Existen archivos `NOTICE` y `UPSTREAM_QWEN_LICENSE` en el repositorio que deben consultarse.
- El drafter MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no está disponible.
- No hay benchmarks de contexto largo, tool calling ni seguridad publicados para esta cuantización concreta.

## Enlaces

- Repositorio HF: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-6bit/
- GitHub de mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Ornith: https://deep-reinforce.com/ornith.html
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
