# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step968

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step968 es un checkpoint de ajuste fino supervisado (SFT) del modelo google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU. Se trata de un checkpoint de investigación, no de un modelo listo para producción, entrenado sobre un conjunto de datos orientado a seguridad y razonamiento ("newmix") generado a partir de trayectorias de un modelo profesor Gemma-4-31B-it. El resultado es un modelo de aproximadamente 8.000 millones de parámetros con licencia Gemma.

El modelo parte de la arquitectura de Gemma 4 E4B, un transformer con mezcla de expertos (MoE) de la familia Gemma 4, y ha sido entrenado mediante SFT durante 2 épocas (968 actualizaciones, equivalente a la iteración 967 de Megatron) con una tasa de aprendizaje de 1e-5. El entrenamiento se realizó con la infraestructura slime Megatron, incluyendo entrenamiento de las capas PLE (per-layer embeddings). Los tensores correspondientes a las torres de visión y audio no fueron modificados durante el entrenamiento y permanecen idénticos a los del modelo base.

La relevancia de este checkpoint es acotada: se trata de un artefacto de investigación que documenta un experimento de ajuste de seguridad sobre un modelo Gemma 4, útil para reproducir o comparar metodologías de safety tuning, pero sin garantías de calidad, estabilidad ni idoneidad para despliegues reales. No se han publicado métricas de evaluación ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4 |
| Parámetros totales | 7.996.156.490 (~8.000 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-E4B-it (revisión 4ecc2ba6), un transformer con mezcla de expertos de la familia Gemma 4. El entrenamiento consistió en SFT sobre un conjunto de datos denominado "newmix", orientado a seguridad y razonamiento, compuesto por 61.863 ejemplos generados a partir de trayectorias de un modelo profesor Gemma-4-31B-it. Se realizaron 2 épocas (968 actualizaciones, equivalentes a la iteración 967 de Megatron) con una tasa de aprendizaje de 1e-5, utilizando la infraestructura slime Megatron. El proceso incluyó el entrenamiento de las capas PLE (per-layer embeddings).

Los tensores correspondientes a las torres de visión y audio no fueron producidos durante el entrenamiento y permanecen como los tensores originales del modelo base; el archivo export.json del repositorio registra qué tensores fueron modificados. No se dispone de información sobre la composición detallada del dataset, la presencia de RLHF o DPO, ni innovaciones técnicas adicionales más allá del uso de trayectorias de un modelo profesor de mayor tamaño para la generación de datos de entrenamiento.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Gemma 4 E4B.
- Capacidades de seguridad y rechazo de contenido dañino, objetivo del ajuste SFT.
- Soporte de tool calling / function calling: no disponible (no confirmado en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: no disponible.
- Capacidades de visión y audio: los tensores de las torres correspondientes permanecen intactos respecto al modelo base, por lo que el modelo conserva la arquitectura multimodal del base, aunque no se documenta su comportamiento tras el ajuste.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Investigación en safety tuning: el checkpoint sirve como artefacto reproducible para estudiar el efecto del SFT con datos de seguridad y trayectorias de un modelo profesor sobre un modelo Gemma 4, comparando con el base.
- Evaluación de metodologías de destilación: permite analizar cómo influyen 61.863 ejemplos generados por Gemma-4-31B-it en el comportamiento de un modelo de ~8.000 millones de parámetros.
- Análisis de alineación y rechazo: útil para medir tasas de rechazo y comportamientos de seguridad en un modelo ajustado frente al base, en entornos de laboratorio.
- Reproducibilidad de experimentos: al documentarse la iteración, épocas y tasa de aprendizaje, facilita la replicación del pipeline slime Megatron.
- Estudio de capas PLE: permite investigar el efecto del entrenamiento de per-layer embeddings en un modelo MoE de la familia Gemma 4.
- Base para experimentos posteriores: puede servir como punto de partida para futuros ajustes (DPO, RLHF) en investigación académica, siempre dentro de los términos de la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~8.000 millones de parámetros, en fp16 se requieren aproximadamente 16 GB de VRAM solo para los pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no disponible; por tamaño, una A100 40 GB, H100 o RTX 4090 (24 GB) podrían alojar el modelo en fp16 con margen limitado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en fp16, y en GPUs de 16 GB con cuantización, aunque no se documentan cuantizaciones disponibles.
- Opciones de despliegue: transformers (formato nativo); vLLM, llama.cpp, Ollama o TGI no confirmados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT (este) | ~8.000 M | no disponible | gemma | Hugging Face (checkpoint de investigación) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | gemma | Hugging Face |
| Gemma-4-31B-it (profesor) | ~31.000 M (estimado) | no disponible | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo etiqueta como tal; no está validado para producción.
- Sin métricas de evaluación: no se han publicado benchmarks ni evaluaciones de seguridad cuantitativas.
- Riesgo de alucinación: inherente al modelo base y no mitigado de forma documentada por el ajuste.
- Sesgos conocidos: no documentados; se heredan los del modelo base Gemma 4.
- Idiomas soportados: no disponibles; no se confirma el comportamiento multilingüe tras el ajuste.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones y obligaciones específicas.
- Torres de visión y audio sin ajustar: su comportamiento tras el SFT no está evaluado y podría ser incoherente con el resto del modelo.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni cuantizadas, lo que limita el despliegue en hardware modesto.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step968
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
