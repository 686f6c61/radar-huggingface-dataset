# rascalbytes/Qwen4-35B-A3B-FP8-repacked

## Resumen

Qwen4-35B-A3B-FP8-repacked es una copia reempaquetada del modelo Qwen4-35B-A3B-FP8 publicado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador de visión, de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP). El repositorio lo mantiene el usuario rascalbytes y su única diferencia respecto al original es que los pesos safetensors están divididos en fragmentos más pequeños (de hasta unos 1,9 GB) para facilitar el almacenamiento y la transferencia.

La relevancia de este modelo radica en su arquitectura híbrida de atención lineal y atención dispersa, que le permite operar con una ventana de contexto nativa de 1.048.576 tokens manteniendo un coste de inferencia reducido. Está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales sostenidos.

El modelo se distribuye en formato FP8 cuantizado, es compatible con Transformers, vLLM, SGLang y TokenSpeed, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El tamaño del repositorio es de 62,1 GB y el número real de parámetros almacenados en safetensors asciende a 56.823.261.843.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con MoE |
| Parametros totales | 35B en el modelo de lenguaje + 20B en embeddings n-gram + 2B en MTP (56.823.261.843 parametros almacenados en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | FP8 (version publicada); no se detallan otras variantes en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fragmentados en shards de hasta ~1,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura causal con codificador de visión y un diseño híbrido de atención. El layout oculto se organiza en 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet (atención lineal) seguidas de 1 subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimensión oculta es de 2048, con 40 capas en total. La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. El vocabulario tiene 248.320 tokens (con padding). El modelo ha pasado por preentrenamiento y postentrenamiento; no se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento de propósito general con modo de pensamiento (thinking mode) y niveles de esfuerzo diferenciados.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo integra un codificador de visión.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y entrega de trabajo prolongado.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.
- Predicción multi-token (MTP) para acelerar la generación.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Compatibilidad con endpoints y despliegue en vLLM, SGLang, TokenSpeed y Transformers.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones o capturas de pantalla, gracias a su codificador de visión y a su capacidad de código; su contexto de 1M tokens permite mantener todo el repositorio en memoria durante la sesión.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos encadenados, como investigación, recopilación de datos y redacción de informes, se benefician de la ventana de contexto nativa y del bajo coste por token derivado de activar solo 3B parámetros.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso y acceso a herramientas internas mediante function calling, con latencia reducida por la arquitectura MoE dispersa.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos de cientos de miles de tokens que incluyen diagramas y tablas, procesados conjuntamente por el codificador de visión y el modelo de lenguaje.
- Generación de código en producción: integración en pipelines de CI/CD para revisión automática, generación de tests y corrección de errores, aprovechando la compatibilidad con vLLM y SGLang para servir el modelo a escala.
- Modelado 3D y herramientas creativas: asistencia en flujos de trabajo con software profesional de diseño y desarrollo de videojuegos, donde el modelo puede interpretar referencias visuales y generar instrucciones o scripts.
- Automatización de flujos de trabajo profesionales: tareas de conocimiento sostenidas como análisis financiero, elaboración de briefs o gestión de proyectos, evaluadas por el benchmark interno Work360 del equipo Qwen.

## Benchmarks y rendimiento

La model card original incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 57 GB, por lo que se necesitan al menos 64 GB de VRAM para cargar el modelo completo sin cuantización adicional; con cuantizaciones de menor precisión (no publicadas en este repositorio) el requisito bajaría.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o GPUs con 64 GB o más para FP8; para despliegues multi-GPU se puede repartir por tensor parallelism en vLLM o SGLang.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8; requeriría cuantizaciones adicionales no disponibles en este repositorio o despliegue multi-GPU.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y endpoints compatibles; también existe servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura MoE con 3B parámetros activos y el módulo MTP están diseñados para reducir latencia y coste, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (original) | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B-FP8-repacked (este) | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (flagship, blog oficial) |

No se dispone de datos de benchmarks comparativos en la información proporcionada para contrastar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una copia reempaquetada por un tercero (rascalbytes); aunque los pesos pretenden ser idénticos al original, la responsabilidad de mantenimiento y verificación recae en el usuario.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no especificados; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base original incluye un codificador de visión y componentes cuyo comportamiento en dominios sensibles (médico, legal, financiero) requiere evaluación propia.
- El modo de pensamiento puede generar respuestas más largas de lo deseado si no se ajusta el nivel de esfuerzo.
- El requisito de VRAM (≈57 GB en FP8) limita el despliegue a hardware profesional o multi-GPU.
- No se han publicado resultados de benchmarks en formato numérico verificable en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rascalbytes/Qwen4-35B-A3B-FP8-repacked
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit upstream sincronizado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/commit/96ea0a8503
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Leaderboard de Mercor (APEX-Agents): https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis: https://artificialanalysis.ai/
