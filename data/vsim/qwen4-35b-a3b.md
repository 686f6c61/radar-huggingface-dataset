# VSIM/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo causal con codificador de visión, publicado por VSIM en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales de los cuales se activan 3.000 millones, más 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un módulo de Multi-Token Prediction (MTP). El repositorio ocupa 113,7 GB y el total de parámetros registrados en los metadatos del Hub asciende a 56.823.261.843.

El modelo destaca por su arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a cargas de trabajo agénticas de largo horizonte, eficiencia en tokens y tareas de desarrollo visual y creativo. La model card menciona que la arquitectura Qwen4 ya ha sido adoptada por la comunidad para despliegues locales y autoalojados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Qwen Sparse Attention + MoE |
| Parámetros totales | 35B activables + 20B n-gram embedding + 2B MTP (56.823.261.843 según metadatos del Hub) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un layout de 10 bloques que repiten la secuencia `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. El componente Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave/valor con dimensión 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128). El presupuesto de atención dispersa es de 512 bloques o 2048 tokens.

El bloque MoE consta de 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048, el embedding de tokens es 248.320 (con padding) y el embedding n-gram contiene 10.000.000 de bigramas/trigramas en la capa 2. Incluye un Gated Residual de 4 ramas con rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos. El modelo ha pasado por fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con niveles de esfuerzo diferenciados.
- Comprensión de imágenes (pipeline `image-text-to-text`), incluyendo tareas de desarrollo visual y creativo.
- Generación de código orientada a frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte con múltiples pasos de razonamiento.
- Soporte de tool calling y function calling (mencionado en el contexto de la API oficial Qwen Cloud).
- Eficiencia en tokens: menos rondas de interacción y razonamiento más conciso según el nivel de esfuerzo.
- Multilingüismo: no se especifican idiomas concretos en la información disponible.

## Casos de uso

- Asistentes de conocimiento profesional de largo horizonte: el modelo puede mantener tareas prolongadas de análisis y entrega continua gracias a su contexto nativo de 1.048.576 tokens y su arquitectura de atención lineal/dispersa que reduce la caché KV.
- Desarrollo frontend asistido por IA: genera y modifica código de interfaz a partir de capturas o especificaciones visuales, integrándose en flujos de trabajo con herramientas de desarrollo.
- Modelado 3D y videojuegos: el soporte de visión y la generación de código con herramientas profesionales permiten asistir en pipelines de creación de activos y scripting de motores.
- Automatización agéntica con tool calling: puede encadenar llamadas a funciones y APIs en tareas multi-paso, adecuado para agentes que ejecutan flujos de trabajo empresariales.
- Despliegue local autoalojado: con 3B parámetros activos y formatos compatibles con vLLM, SGLang y TokenSpeed, es viable en infraestructura propia para equipos que no quieren depender de APIs gestionadas.
- Análisis de documentos extensos con imágenes: la ventana de 1M tokens permite procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada.
- Generación de código en producción: la eficiencia en tokens y el MTP aceleran la generación, reduciendo coste por tarea en pipelines de CI/CD.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) que referencia las siguientes evaluaciones: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (puntuaciones citadas de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con `min_pixels` fijado a 4096×32×32). Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, por lo que no se pueden presentar en tabla.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35B parámetros activables y 113,7 GB de pesos en safetensors, la inferencia en precisión completa requiere múltiples GPUs; la cuantización reduciría el requisito, pero no se detallan formatos.
- GPU recomendadas: no disponible. La model card menciona SGLang, vLLM y TokenSpeed como motores de serving recomendados para producción y alto rendimiento.
- Cabe en GPU consumer: no disponible; el tamaño del repositorio (113,7 GB) sugiere que no cabe en una GPU consumer de forma directa sin cuantización.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed. También existe servicio gestionado vía Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (flagship de la serie) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | mencionado en la model card |

No se dispone de datos suficientes para comparar parámetros, contexto y rendimiento con alternativas concretas de la misma categoría. La model card solo menciona Qwen4-Max como flagship de la serie y Qwen3.8-Flash-Next como release previo que impulsó la adopción comunitaria de la arquitectura Qwen4.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente; como todo LLM, existe riesgo inherente en tareas de generación abierta.
- Limitaciones de contexto o idioma: el contexto es de 1.048.576 tokens, pero no se especifican idiomas soportados ni limitaciones idiomáticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, el uso del servicio gestionado Qwen Cloud tiene sus propias condiciones.
- Caveats para producción: la model card advierte que la eficiencia y el throughput varían significativamente entre frameworks y recomienda versiones recientes de SGLang, vLLM o TokenSpeed. El módulo MTP se actualizó el 2026/12/07 para mejorar la velocidad de generación sin cambios en los pesos principales.
- El modelo está etiquetado como `image-text-to-text`, por lo que su uso principal esperado incluye entrada de imagen; no se detallan limitaciones específicas del codificador de visión.

## Enlaces

- Hugging Face: https://huggingface.co/VSIM/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- SGLang Qwen4-35B-A3B Cookbook: https://docs.sglang.io/cookb (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
