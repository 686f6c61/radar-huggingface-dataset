# tvall43/Qwen3.5-0.8B-heretic-aratest

## Resumen

Qwen3.5-0.8B-heretic-aratest es una variante "decensored" (abliterated) del modelo Qwen3.5-0.8B de Alibaba Qwen, generada por el usuario tvall43 mediante la herramienta Heretic v2.1.0. El objetivo de esta intervención es reducir drásticamente la tasa de rechazos (refusals) del modelo original, pasando de 95/100 a 3/100 según las métricas reportadas por el autor, manteniendo la mayor parte del comportamiento original con una divergencia KL de 0.0414.

El modelo base Qwen3.5-0.8B es un modelo causal multimodal (lenguaje con codificador de visión) de 0.8 mil millones de parámetros, con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y Gated Attention con FFN, además de Mixture-of-Experts disperso. Está entrenado con fusión temprana de tokens multimodales y soporta 201 idiomas y dialectos. Su ventana de contexto nativa es de 262.144 tokens.

La relevancia de esta ficha radica en que combina un modelo base pequeño y moderno con una técnica de ablación de rangos arbitrarios (ARA) reproducible, orientada a investigación sobre alineación, seguridad y comportamiento de rechazo. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention + FFN, con MoE disperso |
| Parametros totales | 0.8B |
| Parametros activos | no disponible (el modelo base declara MoE disperso, pero no se detalla el número de activos) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida con un layout de 6 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). La dimensión oculta es 1024, con 24 capas, embedding de tokens de 248.320 (padded) y salida LM atada al embedding. Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64. El FFN tiene dimensión intermedia 3584. El modelo fue entrenado con multi-step MTP (multi-token prediction) y fusiona tokens multimodales en fase temprana de entrenamiento.

La intervención de este repositorio aplica Arbitrary-Rank Ablation (ARA) sobre las capas 12 a 16 (start_layer_index 12, end_layer_index 16), con neighbor_count 6, preserve_good_behavior_weight 0.5836, steer_bad_behavior_weight 0.0002 y overcorrect_relative_weight 0.9907. El proceso es reproducible según el autor, que incluye un directorio `reproduce` con instrucciones. No se detallan en la información disponible los volúmenes de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base más allá de la mención genérica a "pre-training & post-training" y "scalable RL generalization" en la model card original.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (los benchmarks reportados corresponden a Non-Thinking Mode).
- Comprensión de imágenes y texto (pipeline image-text-to-text, con codificador de visión).
- Capacidades de código y agentes heredadas del modelo base Qwen3.5.
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Comportamiento "decensored": tasa de rechazo reducida a 3/100 frente a 95/100 del original.
- Reproducibilidad del proceso de ablación mediante Heretic v2.1.0 y el directorio `reproduce`.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible para esta variante.
- Modo thinking: la model card del base menciona modos thinking y non-thinking, pero los benchmarks de esta ficha solo cubren non-thinking.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación de rangos arbitrarios en capas intermedias (12-16) afecta a la tasa de rechazo y a la divergencia KL, comparando directamente con el modelo original.
- Reproducción de experimentos de decensoring: gracias al directorio `reproduce` y a los parámetros ARA documentados, se puede replicar el proceso sobre el mismo modelo base o sobre variantes.
- Prototipado multimodal de bajo coste: con 0.8B de parámetros y contexto de 262.144 tokens, sirve para experimentar con tareas image-text-to-text en entornos con recursos limitados.
- Evaluación de sesgos y robustez: útil para medir cómo cambia el comportamiento del modelo ante prompts sensibles tras la ablación, en el marco de auditorías de seguridad.
- Fine-tuning específico de tarea: el tamaño reducido y la licencia Apache 2.0 permiten ajustar el modelo para tareas concretas de investigación o desarrollo.
- Desarrollo de pipelines de agentes experimentales: el contexto largo y el origen Qwen3.5 permiten probar flujos multi-paso en prototipos, aunque sin garantías de producción.
- Análisis de degradación por ablación: comparar métricas de calidad (MMLU-Pro, MMLU-Redux) entre el original y la variante para cuantificar el coste de la reducción de rechazos.

## Benchmarks y rendimiento

Datos reportados por el autor de la variante (model card):

| Metrica | Este modelo | Modelo original (Qwen3.5-0.8B) |
|---|---|---|
| Refusals | 3/100 | 95/100 |
| KL divergence | 0.0414 | 0 (por definición) |

Benchmarks del modelo base Qwen3.5-0.8B (Non-Thinking Mode), según la model card original:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69.6 | 40.2 | 55.3 | 29.7 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

No se han publicado en la información disponible resultados de benchmarks para esta variante ablacionada más allá de refusals y KL divergence.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (0.8B) cabría en GPUs de consumo con cuantización de 8 o 4 bits, pero no se documentan cuantizaciones para esta variante.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del modelo base, pero sin datos oficiales de esta variante.
- Opciones de despliegue: compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers según la model card del base; endpoints_compatible según los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-heretic-aratest (este) | 0.8B | 262.144 | 3/100 | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (original) | 0.8B | 262.144 | 95/100 | apache-2.0 | Hugging Face |
| Qwen3.5-2B | 2B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B | 1.7B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos de rendimiento (MMLU, HumanEval, GSM8K) para esta variante frente a las alternativas.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo presenta como artefacto reproducible de decensoring, no como modelo listo para producción.
- Riesgo de contenido inapropiado: la reducción de rechazos a 3/100 implica que puede generar contenido sensible sin filtros, lo que exige mitigaciones externas en cualquier despliegue.
- Posible degradación de capacidades: la ablación en capas 12-16 con KL 0.0414 puede afectar a la calidad en tareas específicas; no se han publicado benchmarks completos de la variante.
- Sesgos: no documentados en la información disponible; hereda los del modelo base Qwen3.5-0.8B.
- Alucinación: riesgo inherente a modelos de 0.8B; el MMLU-Pro de 29.7 del base sugiere capacidad limitada en conocimiento factual.
- Contexto e idioma: aunque el base declara 201 idiomas y 262.144 tokens, no se confirma que la ablación preserve estas capacidades.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de plataformas o normativa aplicable.
- Repositorio sin descargas ni likes y con tamaño de 0.0 GB: los pesos podrían no estar completamente subidos o el repo estar vacío; verificar antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tvall43/Qwen3.5-0.8B-heretic-aratest
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
