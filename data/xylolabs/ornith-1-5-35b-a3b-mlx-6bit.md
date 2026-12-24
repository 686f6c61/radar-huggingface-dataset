# Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con la librería `mlx-lm` en Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con una etiqueta de arquitectura `qwen3_5_moe`, construido por el equipo Ornith sobre Qwen3.5 y con un bucle de auto-mejora end-to-end que amplía el de Ornith-1.0.

El modelo base activa aproximadamente 3B parámetros por token, lo que lo sitúa en la categoría de MoE de tamaño medio con un coste de inferencia contenido pese a tener 35B parámetros totales. Según la model card del autor original, supera a Qwen 3.6-35B en benchmarks de código y agentes, y a modelos densos como Gemma 4-31B y Muse Glimmer-30B en tareas de codificación agéntica.

Esta variante concreta destaca por su método de cuantización: 6 bits affine con group size 64 y optimización OBS en dos pasadas, con capas sensibles (gates de expertos, `shared_expert_gate`) mantenidas en 8 bits y normalizaciones, sesgos y parámetros SSM en BF16/F32 sin pérdida. Incluye además un drafter MTP de 8 bits de 905 MB para decodificación especulativa en `oMLX >= 0.8.6rc1`. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiqueta `qwen3_5_moe`, basada en Qwen3.5 con componentes de atención lineal (`linear_attn`) y módulos SSM (`Conv1d`, `A_log`, `dt_bias`) |
| Parámetros totales | 35B (según denominación del modelo; recuento sin verificar por la plataforma) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6-bit affine (group size 64) con OBS en dos pasadas; capas de gate en 8-bit affine; `Conv1d`, `A_log`, `dt_bias` y RMSNorms en BF16/F32 lossless. Existen variantes hermanas de 4-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT (construido sobre Qwen3.5, Apache-2.0) |
| Formato de pesos | safetensors en formato MLX; incluye `model-mtp.safetensors` (905 MB, drafter MTP de 8 bits, 44 tensores `language_model.mtp.*`) |
| Tamaño del repositorio | 29,1 GB |
| Librería | mlx (`mlx-lm`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ornith-1.5-35B-A3B original: un transformer con mezcla de expertos en el bloque MLP (`switch_mlp` con proyecciones `gate_proj`, `up_proj` y `down_proj`), un experto compartido (`shared_expert`) con su propio gate, y atención lineal (`linear_attn` con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`) que convive con la atención estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`). La presencia de `Conv1d`, `A_log` y `dt_bias` en la lista de precisión indica componentes de tipo espacio de estados (SSM) integrados en el stack, lo que apunta a un diseño híbrido atención/SSM.

El entrenamiento del modelo base se describe como un proceso de auto-mejora end-to-end que extiende Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con pretraining continuado, mid-training y post-training adicionales). La innovación de Ornith-1.5 consiste en optimizar conjuntamente la generación de tareas, la construcción del scaffold y los rollouts de solución, en lugar de depender de un conjunto fijo de tareas curadas a mano: el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias para resolverlas y mejora la política mediante refuerzo. El número exacto de tokens de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

La cuantización aportada por Xylolabs utiliza OBS (optimización de segunda orden) en dos pasadas sobre los pesos del MoE (`switch_mlp`), con cuantización affine de 6 bits y group size 64. La model card indica que todas las comparativas de precisión se midieron en NVIDIA H200 con `mlx-lm` frente a BF16 en tres conjuntos: WikiText-2, chat y texto reservado (held-out).

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tags `conversational`).
- Razonamiento y razonamiento multi-paso orientado a agentes: el modelo base se posiciona explícitamente por delante de Qwen 3.6-35B en benchmarks de código y agentes.
- Codificación agéntica: la model card del autor original declara ventajas amplias frente a modelos densos como Gemma 4-31B y Muse Glimmer-30B.
- Recuperación de información y uso en tareas de código (categories declareadas por el autor del modelo base; sin detalle de tool calling en la información disponible).
- Decodificación especulativa mediante el drafter MTP de 8 bits incluido (`model-mtp.safetensors`), activable con `mtp_enabled = true` en `oMLX >= 0.8.6rc1`.
- Arquitectura híbrida con atención lineal y componentes SSM, que reduce el coste de atención en secuencias largas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de código locales en equipos Apple Silicon: el modelo se ejecuta con `mlx-lm.generate --model Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit`, aprovechando la cuantización de 6 bits para reducir el footprint a 29,1 GB y mantener una fidelidad alta (KL de 0,026 en WikiText-2 y 0,018 en chat frente a BF16).
- Agentes de codificación en pipelines de revisión: el modelo base se presenta como superior a Qwen 3.6-35B en benchmarks de código y agentes, lo que permite integrarlo en tareas de generación y corrección de parches dentro de flujos automatizados.
- Servidor LLM local en Mac Studio o MacBook Pro de gama alta: mediante `omlx serve --model-dir ./models`, con decodificación especulativa MTP activada para aumentar el throughput en generación interactiva.
- Evaluación comparativa de cuantizaciones: el repo incluye gráficas de KL medio y top-1 por tamaño de fichero junto a las variantes 4-bit (22,3 GB) y 8-bit (37,7 GB), lo que permite seleccionar el punto de la curva precisión/memoria adecuado para cada máquina.
- Prototipado de investigación sobre auto-mejora y RL: el modelo base Ornith-1.5 documenta un bucle de optimización conjunto de tareas, scaffolds y rollouts, útil como artefacto de referencia para estudios sobre entrenamiento auto-generado.
- Despliegue en macOS sin GPU dedicada: al depender de MLX (Metal), el modelo cubre escenarios de borde y entornos de desarrollo sin acceso a CUDA, manteniendo 7/7 en la comprobación de respuestas del conjunto de evaluación de Xylolabs.

## Benchmarks y rendimiento

La model card de Xylolabs publica datos de fidelidad frente a BF16 medidos en H200 con `mlx-lm`:

| Cuantización | Tamaño (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% | 7/7 |
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% | 7/7 |
| Xylolabs MLX 4-bit | 22,298 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% | 7/7 |

En benchmarks de capacidad del modelo base, la model card de Ornith-1.5-35B-A3B menciona la figura `ornith_35b_eval.png` y afirma ventajas sobre Qwen 3.6-35B, Gemma 4-31B y Muse Glimmer-30B, pero los valores numéricos de esa tabla no están disponibles en el texto extraído. No se han publicado resultados numéricos de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX (Metal): la cuantización de 6 bits ocupa 29,074 GB en disco; se recomienda al menos 32 GB de memoria unificada, y 48 GB o más para trabajar con contexto largo y el drafter MTP.
- El drafter MTP añade 905 MB (`model-mtp.safetensors`, 8 bits) para decodificación especulativa en `oMLX >= 0.8.6rc1`.
- GPUs recomendadas: no hay datos específicos para MLX en CUDA; las mediciones de fidelidad se realizaron en NVIDIA H200 con `mlx-lm` frente a BF16.
- Cabe en consumer GPU: no disponible en la información proporcionada para el formato MLX; el formato está orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` (`omlx serve --model-dir`). vLLM, llama.cpp, Ollama y TGI no están indicados para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit (este) | 35B / ~3B | No disponible | MIT | MLX safetensors, 29,1 GB |
| Ornith-1.5-35B-A3B (base) | 35B / ~3B | No disponible | MIT (sobre Apache-2.0) | Disponible en Hugging Face (ornith-ai) |
| Xylolabs MLX 8-bit | 35B / ~3B | No disponible | MIT | 37,7 GB; KL 0,022 en WikiText-2 |
| Xylolabs MLX 4-bit | 35B / ~3B | No disponible | MIT | 22,3 GB; KL 0,046 en WikiText-2 |
| Qwen 3.6-35B | 35B / no disponible | No disponible | No disponible | No disponible |

Según la model card del modelo base, Ornith-1.5-35B-A3B supera a Qwen 3.6-35B en todos los benchmarks de código y agentes, y a Gemma 4-31B y Muse Glimmer-30B en codificación agéntica; los números concretos de esas comparativas no están disponibles en la información proporcionada. La variante de 8 bits tiene un KL un 16% menor que la de 6 bits (0,022 frente a 0,026 en WikiText-2) a cambio de 8,7 GB adicionales de disco.

## Limitaciones y advertencias

- El recuento de parámetros de la plataforma está sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card de Xylolabs no indica qué idiomas soporta el modelo; aunque las etiquetas de la plataforma no listan idiomas, la documentación del base no confirma cobertura multilingüe.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide garantizar el comportamiento en ventanas largas.
- La cuantización de 6 bits introduce una divergencia medible frente a BF16 (KL de 0,026 en WikiText-2, top-1 de 92,89%), que puede ser relevante en tareas de precisión numérica o código sensible.
- El formato MLX está orientado a Apple Silicon; no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI sin reconversión.
- El repositorio hereda avisos de licencia de Qwen3.5 (Apache-2.0) y del modelo base Ornith (MIT); deben revisarse `LICENSE`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- No hay datos publicados de MMLU, HumanEval, GSM8K ni de sesgos o tasas de alucinación en la información disponible.
- La decodificación especulativa MTP requiere `oMLX >= 0.8.6rc1` y un drafter de 8 bits (905 MB) que no está incluido en el cómputo de 29,074 GB de la cuantización principal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-6bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Blog de Ornith: https://deep-reinforce.com/ornith.html
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
