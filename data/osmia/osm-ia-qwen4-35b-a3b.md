# OSMIA/OSM-IA-Qwen4-35B-A3B

## Resumen

OSM-IA-Qwen4-35B-A3B es un re-upload del modelo Qwen4-35B-A3B publicado por el usuario OSMIA en Hugging Face. Se trata de un modelo de lenguaje causal multimodal (image-text-to-text) de arquitectura Qwen4 MoE, desarrollado originalmente por Qwen, con 35.000 millones de parámetros totales y 3.000 millones activos por token, además de 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (Multi-Token Prediction). El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parámetros totales en los pesos.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens, habilitada por una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention. Está orientado a cargas agénticas de largo horizonte, eficiencia de tokens y tareas de conocimiento profesional, con soporte de visión mediante un codificador de imagen.

La relevancia de esta ficha radica en que el re-upload mantiene la licencia Apache 2.0 del original y la compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, lo que facilita su evaluación y despliegue en entornos self-hosted.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con Mixture of Experts y encoder de visión |
| Parametros totales | 35B en el LM (3B activos) + 20B en embeddings n-gram + 2B en MTP; 56.823.261.843 según metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Qwen4 con un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de key compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048 y el vocabulario de 248.320 tokens (padded).

Incluye 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2, un residual con puerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación (actualizado el 2026/12/07 sin cambios en los pesos principales). El modelo ha pasado por pre-entrenamiento y post-entrenamiento; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo causal, con niveles de esfuerzo de razonamiento diferenciados y pensamiento más conciso que en versiones anteriores.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante encoder de visión.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y entrega de trabajo prolongado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: menos rondas de interacción y menor coste por tarea completada.
- Contexto largo nativo de hasta 1.048.576 tokens con huella de caché reducida gracias a la atención lineal.
- Compatibilidad con motores de inferencia de producción (Transformers, vLLM, SGLang, TokenSpeed) y con endpoints compatibles.
- Soporte de tool calling / function calling no confirmado explícitamente en la información disponible (la model card menciona herramientas integradas solo para la API oficial de Qwen Cloud).

## Casos de uso

- Asistentes agénticos de largo horizonte: el modelo puede mantener tareas de conocimiento prolongadas en múltiples pasos y con muchas interacciones, aprovechando su contexto de 1M tokens y su entrenamiento específico para flujos de trabajo profesionales.
- Análisis de documentos extensos y repositorios completos: con 1.048.576 tokens de contexto nativo y atención lineal, es adecuado para ingerir bases de código, informes o expedientes completos sin truncar y con menor coste de caché KV.
- Desarrollo frontend y generación de código visual: la combinación de encoder de visión y capacidades de código permite generar interfaces a partir de capturas o mockups y asistir en tareas de CI/CD mediante integración con Transformers o vLLM.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo está entrenado para entregables creativos con software profesional, por lo que puede usarse como copiloto en pipelines de producción de activos.
- Atención al cliente automatizada multi-turno: la ventana de contexto amplia y la eficiencia de tokens permiten gestionar conversaciones largas con historial extenso y coste controlado.
- Automatización de flujos de trabajo industriales y profesionales: el modelo se evalúa en benchmarks propios de flujos Work360 y agentes (APEX-Agents, AutomationBench), lo que lo hace apto para orquestación de tareas administrativas y operativas.
- Procesamiento de imagen y texto combinados: clasificación, extracción de información y descripción de documentos escaneados o capturas mediante el pipeline image-text-to-text.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en la información proporcionada (solo la imagen y las notas al pie), por lo que no se pueden presentar cifras.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56.823.261.843 parámetros reportados y repo de 113,7 GB, la inferencia en precisión completa requeriría del orden de 110 GB o más, y en cuantizaciones de 8 o 4 bits sería sustancialmente menor, pero no se detallan tipos de cuantización soportados.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se orienta a GPUs de datacenter (A100, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible; el tamaño total y el repo de 113,7 GB hacen improbable su ejecución en una única GPU de consumo sin cuantización agresiva.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed y endpoints compatibles; también existe servicio gestionado Qwen Cloud (modelo `qwen4-35b-a3b`).
- Latencia y throughput estimados: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B (este) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (re-upload) |
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face + Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog Qwen (flagship) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

El único comparable directo con datos completos es el modelo original Qwen/Qwen4-35B-A3B, del que este repositorio es un re-upload. Qwen4-Max y Qwen3.8-Flash-Next se mencionan en la model card, pero sin especificaciones detalladas en la información disponible.

## Limitaciones y advertencias

- Este repositorio es un re-upload de terceros (OSMIA) del modelo original de Qwen; no se garantiza la integridad ni la actualización de los pesos respecto al repositorio oficial.
- No se detallan los idiomas soportados ni la composición del dataset de entrenamiento, lo que impide evaluar cobertura lingüística y sesgos.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto en tareas de conocimiento.
- La licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo original y de los componentes de visión.
- La model card advierte de que la eficiencia y el throughput varían significativamente entre frameworks y recomienda versiones recientes; no se ofrecen cifras de latencia.
- El módulo MTP se actualizó el 2026/12/07 sin cambios en los pesos principales, pero el re-upload no indica si incorpora esa actualización.
- Los benchmarks se presentan solo como imagen y notas al pie, sin valores numéricos verificables en el texto.
- El tamaño del repositorio (113,7 GB) y los 56,8B parámetros reportados implican requisitos de memoria elevados para despliegue local.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Discord de OSMIA: https://discord.gg/hKrYsatX9X
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
