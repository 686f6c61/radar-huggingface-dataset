# Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs. El modelo base es un transformer de mezcla de expertos (MoE) desarrollado por Ornith AI, con 34.660.608.768 parámetros totales (unos 34,7 mil millones) de los que se activan aproximadamente 3 mil millones por token. Está pensado para ejecutarse en Apple Silicon mediante la librería mlx-lm, y esta versión concreta reduce el peso a 28,2 GB frente a los 36,8 GB de la variante de 8 bits.

El modelo base pertenece a la familia Ornith-1.5, construida sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. Según la model card del autor original, Ornith-1.5 amplía el bucle de auto-mejora de Ornith-1.0 optimizando conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo. La arquitectura combina atención lineal (linear_attn) con atención estándar y capas MoE con expertos compartidos.

La relevancia de esta ficha concreta es práctica: es una cuantización lista para usar en Mac con un equilibrio entre tamaño (28,2 GB) y fidelidad respecto al BF16 de referencia. El autor reporta una divergencia KL de 0,026272 en WikiText-2, con una tasa de acuerdo top-1 del 92,89%, y un 7/7 en una prueba de chat codiciosa. La licencia es MIT, lo que facilita su uso comercial sin las restricciones habituales de otros modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear_attn + self_attn), tipo qwen3_5_moe |
| Parámetros totales | 34.660.608.768 (~34,7B) |
| Parámetros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits affine (group size 64) en la mayoría de capas; 8 bits en compuertas; BF16/F32 en Conv1d, A_log, dt_bias y RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base Apache-2.0 heredado de Qwen3.5) |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamaño del repo | 28,2 GB |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B (commit 10fbf86fed7e) |
| Método de cuantización | Full-Hessian Block-OBS + Intra-Block GPTQ, 2 pasadas |
| Fecha de publicación | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con dos tipos de atención por capa: capas de atención lineal (linear_attn, con proyecciones in_proj_qkv, in_proj_z, in_proj_a, in_proj_b y out_proj) y capas de self-attention estándar (q_proj, k_proj, v_proj, o_proj). El bloque MoE incluye expertos enrutados (switch_mlp) y un experto compartido (shared_expert), además de compuertas gate y shared_expert_gate. Esta combinación híbrida reduce el coste computacional de la atención en contextos largos sin renunciar a la expresividad de la atención completa en determinadas capas.

El entrenamiento del modelo base, según la model card original, parte de Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento. La innovación principal de Ornith-1.5 es un bucle de auto-mejora que genera nuevas tareas de entrenamiento, descubre estrategias de resolución y mejora la política mediante aprendizaje por refuerzo, en lugar de depender de un conjunto fijo de tareas curadas manualmente. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. La cuantización de esta ficha aplica OBS de Hessiana completa en dos pasadas con reconstrucción por bloques, y mantiene en BF16/F32 las capas sensibles (normalizaciones, parámetros de convolución y sesgos de la atención lineal).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación y comprensión de código, con especial énfasis en tareas de coding agéntico según los benchmarks del autor.
- Razonamiento matemático y resolución de problemas en varios pasos.
- Soporte de tool calling y function calling (capacidad heredada del modelo base Qwen3.5, aunque no se detalla explícitamente en la información disponible).
- Capacidades agénticas: el modelo base está entrenado con un bucle de RL orientado a scaffolds y rollouts, lo que sugiere buen desempeño en tareas de agente multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni audio en esta ficha.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo cabe en 28,2 GB y puede ejecutarse con mlx-lm en equipos Apple Silicon con memoria unificada de 32 GB o más, permitiendo autocompletado, refactorización y explicación de código sin conexión.
- Agentes de coding autónomos: gracias a su entrenamiento orientado a scaffolds y rollouts, puede integrarse en pipelines que resuelven issues de repositorios, ejecutan tests y proponen parches en varios pasos.
- Atención al cliente automatizada: el formato conversacional y la ventana de contexto (no especificada) permiten gestionar diálogos multi-turno; su tamaño moderado facilita el despliegue en servidores con una sola GPU.
- Generación de documentación técnica: puede redactar y resumir documentación a partir de código fuente y comentarios, con la ventaja de ejecutarse en local y mantener los datos dentro de la infraestructura propia.
- Prototipado rápido de aplicaciones de IA en Apple Silicon: la cuantización MLX de 6 bits ofrece un equilibrio entre calidad (92,89% de acuerdo top-1 en WikiText-2) y uso de memoria, adecuado para iterar en un portátil Mac.
- Investigación en quantización: sirve como referencia para estudiar el impacto de distintas precisiones (4, 6 y 8 bits) sobre la fidelidad del modelo, ya que el autor publica métricas KL comparativas entre las tres variantes.
- Evaluación de modelos MoE de tamaño medio: útil para comparar el rendimiento de un MoE de ~3B activos frente a modelos densos de ~30B en tareas de razonamiento y código.

## Benchmarks y rendimiento

La model card de esta cuantización reporta métricas de fidelidad respecto al BF16 de referencia (PyTorch en GPU) y una prueba de chat codiciosa. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

| Métrica | MLX 6-bit | MLX 8-bit | MLX 4-bit |
|---|---:|---:|---:|
| Tamaño (GB) | 28,169 | 36,828 | 21,393 |
| WikiText-2 KL | 0,026272 | 0,022047 | 0,045724 |
| WikiText-2 top-1 | 92,89% | 93,62% | 90,73% |
| Chat KL | 0,018060 | 0,013537 | 0,035178 |
| Chat top-1 | 95,30% | 95,94% | 93,41% |
| Held-out KL | 0,020137 | 0,016231 | 0,043632 |
| Held-out top-1 | 93,98% | 94,55% | 91,73% |
| Prueba de respuestas (7 preguntas) | 7/7 | 7/7 | 7/7 |

El modelo base, según la model card original, supera a Qwen3.6-35B-A3B en todos los benchmarks de coding y agentic, y a modelos densos como Gemma 4-31B y Muse Glimmer-30B en coding agéntico, aunque no se detallan las cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,2 GB solo para los pesos; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a los estados intermedios.
- GPU recomendadas: Apple Silicon (series M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) con 32 GB o más de memoria unificada. No es compatible de forma nativa con CUDA sin conversión previa.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; no está pensado para GPUs NVIDIA de consumo en su formato MLX actual.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), así como herramientas del ecosistema MLX que carguen safetensors cuantizados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit | ~34,7B | ~3B | no disponible | MIT | MLX safetensors |
| Ornith-1.5-35B-A3B-MLX-8bit | ~34,7B | ~3B | no disponible | MIT | MLX safetensors |
| Ornith-1.5-35B-A3B-MLX-4bit | ~34,7B | ~3B | no disponible | MIT | MLX safetensors |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | no disponible |
| Gemma 4-31B | ~31B (denso) | ~31B | no disponible | no disponible | no disponible |

La comparativa directa con modelos de otros ecosistemas (por ejemplo, variantes GGUF para llama.cpp) no está disponible en la información proporcionada. El autor indica que el modelo base supera a Qwen3.6-35B-A3B en coding y agentic, pero no se aportan cifras numéricas en esta ficha.

## Limitaciones y advertencias

- La cuantización de 6 bits introduce una divergencia measurable respecto al BF16 (KL de 0,026272 en WikiText-2), por lo que en tareas de alta precisión puede haber degradación sutil frente al modelo original.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación del modelo base.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues con ventanas largas sin verificación previa.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD sin conversión.
- Aunque la licencia es MIT, el modelo base deriva de Qwen3.5 (Apache-2.0) y de Gemma4, por lo que conviene revisar los avisos NOTICE y UPSTREAM_QWEN_LICENSE incluidos en el repositorio antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica poca validación comunitaria independiente.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante cuantizada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8 bits: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
- Blog de Ornith: https://ornith.ai/ornith_1_5.html
- Blog alternativo citado en la model card: https://deep-reinforce.com/ornith.html
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
