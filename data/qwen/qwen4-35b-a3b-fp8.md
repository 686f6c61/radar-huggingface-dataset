# Qwen/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador visual, construido sobre la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) en un esquema híbrido, con una capa de mezcla de expertos (MoE) de 256 expertos. El modelo activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones, a los que se suman 20.000 millones en embeddings n-gram y 2.000 millones en una capa MTP (multi-token prediction).

La relevancia de esta ficha radica en que la versión FP8 reduce el peso del repositorio a 60,2 GB (frente a los aproximadamente 113 GB que ocuparían los pesos en BF16), manteniendo compatibilidad con Transformers, vLLM, SGLang y TokenSpeed. El modelo está orientado a cargas de trabajo agénticas de largo horizonte, con una ventana de contexto nativa de 1.048.576 tokens y soporte de entrada imagen-texto.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo convierte en una opción atractiva para despliegues autoalojados en producción. El pipeline declarado es image-text-to-text, por lo que cubre tanto generación de texto como comprensión de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y Gated Residual |
| Parámetros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | FP8 (esta versión); el modelo base admite otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con Transformers, vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

El modelo se organiza en 40 capas con un patrón de layout de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimensión oculta es de 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, dimensión RoPE de 64 y un indexador MQA (4 cabezas de query, 1 cabeza de clave compartida) con presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimensión intermedia 512; se activan 8 expertos enrutados más 1 compartido por token. El modelo incorpora además embeddings n-gram (bigramas y trigramas en la capa 2, con 10 millones de entradas) que mejoran la calidad sin coste adicional de cómputo ni memoria, y una capa MTP entrenada con múltiples pasos para decodificación especulativa. El vocabulario está acolchado a 248.320 tokens. El entrenamiento incluyó fases de preentrenamiento y postentrenamiento; la model card no detalla el número exacto de tokens ni la composición del dataset, ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con niveles de esfuerzo de pensamiento diferenciados (etiquetas think).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entrega de resultados a lo largo de múltiples rondas.
- Soporte de tool calling y function calling (integrado en el servicio Qwen Cloud con herramientas oficiales).
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Capacidades multilingües: no se detallan idiomas concretos en la información disponible.
- Decodificación especulativa mediante capa MTP.

## Casos de uso

- Asistentes de conocimiento profesional: el modelo puede gestionar flujos de trabajo de industrias y profesiones diversas con contexto de hasta 1M de tokens, lo que permite cargar documentación extensa y mantener coherencia a lo largo de sesiones largas.
- Desarrollo frontend y creativo: genera código para interfaces, modelado 3D y videojuegos integrando herramientas profesionales, adecuado para pipelines donde el modelo debe alternar entre razonamiento y ejecución de herramientas.
- Automatización agéntica de tareas de oficina: con soporte de tool calling y multi-step reasoning, puede orquestar llamadas a APIs y software de productividad para completar entregables de forma autónoma.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de 1M tokens, permite procesar informes, gráficos y tablas en una sola pasada sin fragmentación.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de contexto y a la eficiencia de caché que aporta la atención lineal.
- Generación de código en producción: integrable en pipelines de CI/CD mediante vLLM o SGLang, con tool calling para consultar repositorios, ejecutar tests y aplicar parches.
- Evaluación de flujos industriales: la propia model card menciona el benchmark Work360 para capacidades en flujos profesionales e industriales, lo que sugiere uso en validación de procesos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 60,2 GB, por lo que se necesita al menos 64 GB de VRAM para cargar el modelo completo; con cuantizaciones adicionales (p. ej. INT4) podría reducirse a unos 30-35 GB, aunque no se confirma en la información disponible.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o GPUs con 64 GB o más para FP8. Para despliegues multi-GPU, configuraciones tensor-parallel en 2× A100/H100 de 40 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8; sería necesario recurrir a cuantizaciones más agresivas no documentadas o a descarga parcial en CPU.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed. La model card recomienda SGLang, vLLM y TokenSpeed para producción y alto throughput.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura híbrida de atención lineal y dispersa reduce la huella de caché y acelera la inferencia en secuencias largas según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud (flagship) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo numérico entre estos modelos en la información proporcionada. La comparativa se limita a lo declarado en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos derivados de los datos de preentrenamiento, no especificados.
- Riesgo de alucinación: inherente a los modelos generativos; no se cuantifica en la model card.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero el rendimiento efectivo en el extremo superior no está verificado; los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la versión FP8 puede presentar una ligera degradación de calidad frente al modelo base BF16; se recomienda validar en el caso de uso concreto. La eficiencia y el throughput varían significativamente entre frameworks, por lo que se aconseja usar las versiones más recientes de vLLM, SGLang o TokenSpeed. El servicio gestionado Qwen Cloud ofrece herramientas oficiales integradas que no están disponibles en el despliegue autoalojado.

## Enlaces

- Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- Chat Qwen: https://chat.qwen.ai/
- Qwen home: https://qwen.ai/home
- Wikipedia (EN): https://en.wikipedia.org/wiki/Qwen
- Wikipedia (FR): https://fr.wikipedia.org/wiki/Qwen
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
