# Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit es una cuantización en 6 bits del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con la librería mlx-lm de Apple. El modelo base es un mixture-of-experts de 35B parámetros totales y aproximadamente 3B parámetros activos por token, desarrollado por Ornith AI como parte de la familia Ornith-1.5, que se apoya en Qwen3.5 y Gemma4 con preentrenamiento continuado y post-entrenamiento adicional. La cuantización emplea cuantización affine de 6 bits con group size 64 y optimización OBS (Optimal Brain Surgeon), reduciendo el tamaño del repo a 29,1 GB.

El modelo está pensado para inferencia local en hardware Apple Silicon mediante MLX, y la model card incluye un drafter MTP de 8 bits (905 MB) para decodificación especulativa en oMLX. Su relevancia radica en la combinación de un MoE de 35B con solo ~3B activos, lo que permite un rendimiento alto en tareas de código y agentes con un coste de inferencia reducido, y su disponibilidad en formato cuantizado para entornos de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal híbrida (Qwen3.5) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (gs=64) con OBS; capas sensibles en 8-bit; normas y Conv1d en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizado 6-bit |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5 MoE, con capas de atención lineal (`linear_attn`) combinadas con atención estándar (`self_attn`), y un MLP MoE con expertos compartidos (`shared_expert`) y enrutado (`switch_mlp`). La model card de la cuantización detalla el mapa de precisión: las proyecciones de expertos, atención lineal y atención estándar se cuantizan a 6 bits con group size 64 mediante OBS en dos pasadas; las puertas (`gate`, `shared_expert_gate`) se mantienen en 8 bits; `embed_tokens` y `lm_head` en 6 bits; y `Conv1d`, `A_log`, `dt_bias` y RMSNorms en BF16/F32 sin pérdida.

El entrenamiento del modelo base, según la información disponible, parte de Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training) y amplía el bucle de auto-mejora para optimizar conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de solución mediante aprendizaje por refuerzo. No se detallan en la información proporcionada el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y resolución de tareas de código, con rendimiento destacado en benchmarks de coding y agentes según la model card del modelo base.
- Soporte de tool calling y function calling (inferido del pipeline text-generation y del enfoque agéntico del modelo base; no detallado explícitamente en la información disponible).
- Capacidades agénticas y de razonamiento multi-paso, con mejora reportada frente a Qwen 3.6-35B en benchmarks agénticos.
- Decodificación especulativa mediante drafter MTP de 8 bits incluido en el repo (para oMLX >= 0.8.6rc1).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 6-bit (29,1 GB) permite ejecutar el modelo en equipos con memoria unificada alta (por ejemplo, Mac Studio con 64 GB o más) usando `mlx_lm.generate` o `omlx serve`, sin necesidad de GPU dedicada.
- Asistentes de código en el editor: el modelo base destaca en benchmarks de coding y agentes, por lo que puede integrarse en flujos de autocompletado y generación de parches con tool calling.
- Agentes autónomos multi-paso: su entrenamiento orientado a scaffolds y rollouts de solución lo hace adecuado para tareas que requieren planificación y ejecución iterativa con herramientas.
- Prototipado rápido de aplicaciones conversacionales: el pipeline text-generation y la licencia MIT facilitan su uso en demos y pruebas de concepto sin restricciones comerciales.
- Evaluación de cuantizaciones: el repo incluye BENCHMARKS.md con métricas KL y top-1 frente a BF16, útil para decidir entre las variantes 4-bit, 6-bit y 8-bit según el presupuesto de memoria.
- Despliegue con decodificación especulativa: el drafter MTP incluido permite reducir latencia en oMLX, adecuado para entornos interactivos donde la latencia por token es crítica.

## Benchmarks y rendimiento

La model card de la cuantización proporciona métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con mlx-lm:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% | 7/7 |
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% | 7/7 |
| Xylolabs MLX 4-bit | 22,298 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% | 7/7 |

La model card del modelo base menciona que Ornith-1.5-35B-A3B supera a Qwen 3.6-35B en todos los benchmarks de coding y agentes, y a modelos densos como Gemma 4-31B y Muse Glimmer-30B en coding agéntico, pero los valores numéricos concretos de esos benchmarks no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 29,1 GB en disco; la inferencia en MLX requiere memoria unificada suficiente para los pesos (aproximadamente 29-30 GB) más overhead de contexto y KV cache.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con chip Max/Ultra). El repo indica que las métricas se midieron en NVIDIA H200, pero el formato MLX está orientado a Apple Silicon.
- ¿Cabe en GPU consumer? En GPUs NVIDIA consumer no es el formato nativo (MLX es para Apple Silicon); en Mac con 32 GB el margen es ajustado, y 64 GB o más es recomendable.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX (`omlx serve`, con MTP speculative decoding habilitable mediante `mtp_enabled = true`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit | 35B | ~3B | no disponible | MIT | MLX safetensors 6-bit |
| Ornith-1.5-35B-A3B (base) | 35B | ~3B | no disponible | no disponible | safetensors |
| Xylolabs MLX 8-bit | 35B | ~3B | no disponible | MIT | MLX safetensors 8-bit (37,7 GB) |
| Xylolabs MLX 4-bit | 35B | ~3B | no disponible | MIT | MLX safetensors 4-bit (22,3 GB) |
| Qwen 3.6-35B | 35B | no disponible | no disponible | no disponible | no disponible |

La model card del modelo base cita como comparables a Qwen 3.6-35B, Gemma 4-31B y Muse Glimmer-30B, indicando superioridad en coding y agentes, aunque sin cifras concretas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios fuera de su entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT para la cuantización; el modelo base se construye sobre Qwen3.5 (Apache-2.0) y Gemma4, por lo que deben respetarse las licencias upstream (ver `UPSTREAM_QWEN_LICENSE` y `NOTICE` en el repo).
- Caveat de producción: el formato MLX está orientado a Apple Silicon; para despliegue en GPUs NVIDIA o servidores x86 se necesitaría otra cuantización (GGUF, safetensors estándar) no incluida en este repo.
- El recuento de parámetros indicado en los metadatos de Hugging Face no está verificado; el tamaño real de pesos es 29,1 GB en 6 bits.
- La decodificación especulativa MTP requiere oMLX >= 0.8.6rc1.

## Enlaces

- Hugging Face (cuantización 6-bit): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Ornith: https://ornith.ai/ornith_1_5.html
- Blog adicional citado en la model card: https://deep-reinforce.com/ornith.html
