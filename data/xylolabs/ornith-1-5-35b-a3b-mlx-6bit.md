# Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit es una cuantización en 6 bits, en formato MLX y safetensors, del modelo de mezcla de expertos ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware de Apple Silicon. El modelo base pertenece a la familia Ornith-1.5, un linaje construido sobre arquitecturas Qwen (Qwen3.5/Qwen3.6) y Gemma que se caracteriza por un bucle de auto-mejora end-to-end en el que se optimizan conjuntamente la generación de tareas, la construcción de andamiajes (harnesses) y los rollouts de solución mediante aprendizaje por refuerzo.

El modelo base es un MoE de 35 000 millones de parámetros totales con aproximadamente 3 000 millones activos por token, orientado a tareas de codificación y agentes. Esta ficha describe la variante cuantizada por Xylolabs, no el modelo original: la conversión aplica cuantización por observación (OBS) en dos pasadas sobre las proyecciones de atención, el MLP de expertos y la cabeza de salida, manteniendo conv1d, A_log, dt_bias y normalizaciones en BF16/F32. Incluye además un borrador (drafter) MTP de 8 bits para decodificación especulativa en `oMLX`.

Es relevante ahora porque ofrece un modelo MoE de 35B con una huella de 29,07 GB (frente a 37,7 GB en 8 bits y 22,3 GB en 4 bits) pensado para equipos Apple y porque su autor publica métricas de fidelidad de cuantización (KL divergence y top-1 agreement) verificables, lo que permite evaluar el compromiso precisión/tamaño antes de desplegar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas de atención lineal (`linear_attn`) y autoatención clásica (`self_attn`), derivada de Qwen3.5 (`qwen3_5_moe`) |
| Parametros totales | 35B (según el nombre del modelo y la model card; no disponible el desglose exacto) |
| Parametros activos | ~3B por token (según la model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine con group size 64 (pesos principales); 8-bit affine (gs=64) para `gate` y `shared_expert_gate`; BF16/F32 sin pérdida para `Conv1d`, `A_log`, `dt_bias` y `RMSNorms`; drafter MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT (el modelo base se construye sobre Qwen3.5, bajo Apache-2.0) |
| Formato de pesos | safetensors (MLX), con fichero adicional `model-mtp.safetensors` de 905 MB para `oMLX` |

## Arquitectura y entrenamiento

El modelo base es un MoE que combina capas de atención lineal (`linear_attn` con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`) y capas de autoatención estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con un MLP de expertos enrutado (`switch_mlp` con `gate_proj`, `up_proj`, `down_proj`) más un experto compartido (`shared_expert`) y puertas de enrutado. Activa unos 3B parámetros de los 35B totales. El modelo card indica que Ornith-1.5 extiende Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma 4 con preentrenamiento continuado y post-entrenamiento adicional) y que se entrena mediante un bucle de auto-mejora end-to-end con aprendizaje por refuerzo. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas como DPO o RLHF estándar.

La innovación técnica destacable de la familia, según la documentación disponible, es la expansión del bucle de auto-mejora: en lugar de usar un conjunto fijo de tareas curadas a mano y andamiajes diseñados manualmente, Ornith-1.5 genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora la política mediante refuerzo. Respecto al modelo base, no hay en la información proporcionada datos sobre el número de tokens de entrenamiento ni sobre la distribución exacta de los datasets.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`).
- Razonamiento y resolución de tareas de programación y agentes, según la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso (la model card menciona tareas agentic y harnesses de evaluación).
- Codificación en producción: la familia Ornith-1.5 se posiciona expresamente para benchmarks de codificación y agentic coding.
- Soporte de tool calling / function calling: no se menciona explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento explícito (etiquetas think): no mencionado en la información disponible.
- Visión y audio: no soportados (no se mencionan en la información disponible).

## Casos de uso

- Asistentes de programación en local sobre Apple Silicon: el formato MLX 6-bit permite cargar el MoE de 35B-A3B (29,07 GB) en un Mac con memoria unificada suficiente y usarlo vía `mlx-lm` con `mlx_lm.generate`, lo que resulta adecuado para autocompletado, revisión de código y generación de parches sin GPU dedicada.
- Evaluación de agentes de codificación: el modelo base se posiciona específicamente para tareas agentic; en un harness local se le puede pedir planificar, editar ficheros y ejecutar bucles de corrección multi-paso.
- Inferencia con decodificación especulativa MTP: con `oMLX >= 0.8.6rc1` y `mtp_enabled = true`, el drafter MTP de 8 bits (905 MB) permite acelerar la generación, útil en tareas de código de salida larga.
- Experimentación reproducible en investigación: la cuantización publica métricas de fidelidad frente a BF16 (WikiText-2 KL, chat KL, held-out KL y top-1 agreement), lo que permite reproducir experimentos y decidir entre 4/6/8 bits según el presupuesto de memoria.
- Prototipado de chatbots en local: con `mlx_lm.generate --model ... --prompt "Hello"`, se puede validar calidad y latencia antes de pasar a despliegues más grandes.
- Generación de documentación técnica y explicaciones: el modelo produce texto conversacional en inglés y (no confirmado) otros idiomas; útil como asistente de redacción en local con memoria controlada.
- Extracción y análisis de código en pipelines de CI/CD: aunque la información no detalla integración específica con herramientas, el modelo puede integrarse como generador en scripts de revisión de código locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card del modelo base afirma que Ornith-1.5-35B-A3B supera a Qwen 3.6-35B en benchmarks de codificación y agentes, y a modelos densos como Gemma 4-31B y Muse Glimmer-30B en agentic coding, pero no se incluyen cifras numéricas en la información proporcionada.

Sí se publican métricas de fidelidad de la cuantización frente a BF16 (medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% | 7/7 |
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% | 7/7 |
| Xylolabs MLX 4-bit | 22,298 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% | 7/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 29,1 GB; el fichero de pesos 6-bit pesa 29,074 GB. Hay que prever memoria adicional para KV cache y activaciones (no disponible la cifra exacta).
- GPU recomendadas: no se especifican GPU concretas en la información disponible. Las métricas del autor se midieron en NVIDIA H200 con `mlx-lm`, lo que indica que la ejecución MLX puede correr en entornos NVIDIA, aunque el formato MLX está optimizado para Apple Silicon.
- Cabe en consumer GPU: con 22,3 GB (4-bit) puede caber en GPUs de 24 GB; con 29,07 GB (6-bit) requiere al menos 32 GB de memoria unificada o VRAM. No disponible una lista detallada de GPUs compatibles.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models`) y descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Se menciona que el drafter MTP de 8 bits permite habilitar decodificación especulativa (`mtp_enabled = true`), lo que puede mejorar el throughput, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit | 35B totales, ~3B activos | no disponible | Fidelidad frente a BF16: top-1 92,89% (WikiText-2) | MIT | Hugging Face, `mlx-lm`/`oMLX` |
| Ornith-1.5-35B-A3B (base, BF16) | 35B totales, ~3B activos | no disponible | Referencia BF16 | MIT (sobre Qwen3.5 Apache-2.0) | Hugging Face, `ornith-ai/Ornith-1.5-35B-A3B` |
| Xylolabs MLX 8-bit | 35B totales, ~3B activos | no disponible | top-1 93,62% (WikiText-2); 37,734 GB | MIT | Hugging Face |
| Xylolabs MLX 4-bit | 35B totales, ~3B activos | no disponible | top-1 90,73% (WikiText-2); 22,298 GB | MIT | Hugging Face |
| Qwen 3.6-35B | no disponible | no disponible | Según la model card del base, superado por Ornith-1.5-35B-A3B | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantización en 6 bits: la model card reporta una pérdida de fidelidad frente a BF16 (KL 0,026272 en WikiText-2 y top-1 92,89%), por lo que puede degradar tareas sensibles a precisión numérica.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las afirmaciones de superioridad del modelo base no se pueden verificar con cifras.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento solvente en castellano ni en idiomas distintos del inglés.
- Sesgos conocidos: no se documentan en la información disponible, aunque el modelo hereda los sesgos de Qwen3.5 y Gemma 4 por linaje.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos de generación de texto.
- Licencia MIT para los pesos cuantizados, pero construidos sobre Qwen3.5 (Apache-2.0); conviene revisar `LICENSE`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- Formato MLX específico: la cuantización está pensada para `mlx-lm`/`oMLX`; no es un GGUF estándar y su uso en otros motores (vLLM, llama.cpp, TGI) no está documentado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o documentos muy largos.
- El drafter MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no está disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Hugging Face (modelo base): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Ornith: https://ornith.ai/ornith_1_5.html
- Blog de Deep Reinforce (Ornith): https://deep-reinforce.com/ornith.html
- Gráfica de KL media: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit/resolve/main/accuracy-top1-dark.png
- Imagen de benchmarks del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/resolve/10fbf86fed7ecee4a061f8b499a618f46001cac1/assets/ornith_35b_eval.png
