# zenworld1/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "descensurada" (decensored) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario zenworld1. Se ha generado aplicando la herramienta Heretic v2.1.0, que realiza una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 25 del modelo base para reducir los rechazos (refusals) del modelo ante peticiones que el original rechazaría. El resultado es un modelo que mantiene la arquitectura y capacidades del original pero con una tasa de rechazo mucho menor (3/100 frente a 89/100 del original), a costa de una divergencia KL de 0,0840 respecto al modelo base.

El modelo base, Qwen4-35B-A3B, es un modelo de lenguaje causal con codificador de visión, de tipo Mixture of Experts (MoE) con 35B parámetros totales y 3B activos, más 20B de embeddings n-gram y 2B de Multi-Token Prediction (MTP). Su arquitectura híbrida combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention, lo que le permite un contexto nativo de 1.048.576 tokens con una huella de caché reducida. Está diseñado para aplicaciones agénticas de largo horizonte y tareas de conocimiento profesional, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos.

La relevancia de esta variante radica en que ofrece un modelo de 35B con contexto de 1M tokens sin las restricciones de contenido del original, lo que puede ser útil para investigación en seguridad, evaluación de sesgos o aplicaciones donde los filtros de contenido del modelo base resultan demasiado restrictivos. La licencia Apache 2.0 se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers/vLLM/SGLang) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con capas de Qwen Sparse Attention (16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de query y 1 de key compartida, presupuesto de 512 bloques o 2048 tokens). El layout oculto es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total, dimensión oculta de 2048 y embedding de tokens de 248.320 (con padding). El MoE tiene 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incluye un Gated Residual con 4 ramas y rango de cuello de botella de 256. El módulo MTP tiene 1 capa entrenada con múltiples pasos y se actualizó en diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales.

La variante heretic aplica una ablación de rango arbitrario (ARA) sobre las capas 9 a 25 con los siguientes parámetros: start_layer_index=9, end_layer_index=25, preserve_good_behavior_weight=0.4743, steer_bad_behavior_weight=0.0005, overcorrect_relative_weight=0.6748 y neighbor_count=15. Esta intervención reduce los rechazos de 89/100 a 3/100, con una divergencia KL de 0,0840 respecto al original. El proceso es reproducible según el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1.048.576 tokens nativos).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias al codificador de visión.
- Razonamiento multi-paso y capacidades agénticas de largo horizonte, orientadas a tareas de conocimiento profesional.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling / function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas oficiales).
- Modo de pensamiento (thinking) con niveles de esfuerzo claramente separados y pensamiento más conciso que generaciones anteriores.
- Eficiencia de tokens mejorada: menos rondas de interacción y menor coste por tarea.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante el módulo MTP actualizado.

## Casos de uso

- **Investigación en seguridad y alineación**: la variante heretic permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparando respuestas con el original (3/100 vs 89/100 rechazos) para analizar sesgos y mecanismos de censura.
- **Evaluación de sesgos y robustez**: con una divergencia KL de 0,0840 respecto al original, se puede medir el impacto de la ablación en calidad y comportamiento, usando el modelo como caso de estudio reproducible.
- **Desarrollo frontend y creativo**: el modelo base destaca en código para entregables visuales y creativos (frontend, 3D, videojuegos); la variante mantiene estas capacidades con menos restricciones de contenido.
- **Agentes de largo horizonte**: con 1M de tokens de contexto y arquitectura de atención lineal + sparse, es adecuado para tareas que requieren mantener estado durante muchas interacciones, como asistentes de conocimiento profesional.
- **Atención al cliente automatizada**: conversaciones multi-turno con contexto muy largo gracias a la ventana de 1.048.576 tokens y al bajo coste de caché de la atención lineal.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD; la eficiencia de tokens reduce el coste por tarea completada.
- **Procesamiento de documentos extensos con imágenes**: el pipeline image-text-to-text permite analizar documentos que combinan texto e imágenes en contextos de hasta 1M tokens.
- **Despliegue local autoalojado**: la arquitectura Qwen4 está orientada a inferencia eficiente y despliegue local, con 3B parámetros activos que reducen los requisitos de cómputo por token.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento específica de la variante heretic:

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos (Refusals) | 3/100 | 89/100 |
| Divergencia KL | 0,0840 | 0 (por definición) |

La model card del modelo base referencia una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El tamaño del repositorio es de 111,9 GB, lo que sugiere pesos en precisión alta (probablemente BF16); con cuantización a 4 bits podría reducirse sustancialmente, pero no se confirma.
- **GPU recomendadas**: no disponibles. Con 35B parámetros totales y 3B activos, el modelo requiere memoria para los pesos completos aunque el cómputo por token sea bajo.
- **Consumer GPU**: no disponible; el tamaño del repositorio (111,9 GB) excede la VRAM de GPUs de consumo individuales en precisión completa, por lo que se requeriría cuantización o múltiples GPUs.
- **Opciones de despliegue**: compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed según la model card del modelo base.
- **Latencia y throughput**: no disponibles. El módulo MTP actualizado mejora la velocidad de generación, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-heretic (este) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (zenworld1) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog |

La comparativa principal es con el modelo base Qwen4-35B-A3B: misma arquitectura, mismo contexto y misma licencia, pero con 3/100 rechazos frente a 89/100 y una divergencia KL de 0,0840. Qwen4-Max es el modelo insignia de la serie, ultra-sparse y orientado a aplicaciones agénticas de largo horizonte, pero no se dispone de sus especificaciones numéricas en la información proporcionada. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- **Riesgo de contenido no filtrado**: al ser una versión descensurada, el modelo puede generar contenido que el original rechazaría; esto implica riesgos en producción si no se añaden filtros externos.
- **Divergencia respecto al original**: la ablación introduce una divergencia KL de 0,0840, lo que puede afectar sutilmente a la calidad o coherencia en algunas tareas.
- **Sesgos conocidos**: no disponibles en la información proporcionada; la eliminación de rechazos puede amplificar sesgos presentes en el modelo base.
- **Riesgo de alucinación**: no cuantificado en la información disponible; como todo LLM, puede alucinar, y la ablación podría afectar a la calibración.
- **Idiomas soportados**: no disponibles; no se confirma el soporte multilingüe.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el uso de una variante descensurada puede conllevar responsabilidades legales y de contenido que el usuario debe evaluar.
- **Reproducibilidad**: el proceso es reproducible según el directorio `reproduce`, pero requiere la herramienta Heretic v2.1.0 y los parámetros ARA documentados.
- **Estado del repositorio**: 13 descargas y 0 likes en el momento de la consulta; es un modelo de nicho con poca validación comunitaria.
- **Advertencia de la fuente**: el recuento de parámetros no está verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/zenworld1/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Resultados de benchmarks (imagen): https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
