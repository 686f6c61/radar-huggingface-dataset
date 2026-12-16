# VixtyyFX/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo el identificador `VixtyyFX/Qwen4-35B-A3B` en Hugging Face, con licencia Apache 2.0. Según su model card, pertenece a la serie abierta Qwen4 y emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), además de una capa de mezcla de expertos (MoE) con 256 expertos y embeddings n-gram.

El modelo declara 35.000 millones de parámetros en el modelo de lenguaje, de los cuales 3.000 millones se activan por token, más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP). Su contexto nativo alcanza 1.048.576 tokens, lo que lo orienta a tareas de largo horizonte y agentes. Los metadatos del Hub indican 56.823.261.843 parámetros totales en los pesos y un tamaño de repositorio de 113,7 GB.

La relevancia de esta ficha radica en que el modelo se presenta como una alternativa abierta y de pesos descargables a servicios gestionados, con soporte declarado para Transformers, vLLM, SGLang y TokenSpeed. No obstante, la información disponible es limitada: no hay datos de benchmarks numéricos en texto, no se especifican idiomas soportados y el repositorio no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y MTP |
| Parametros totales | 35B en el modelo de lenguaje (56.823.261.843 en los pesos del Hub), más 20B de embeddings n-gram y 2B de MTP |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

La arquitectura se describe como un híbrido de atención lineal y atención dispersa. El diseño de capas es `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`, con 40 capas en total, dimensión oculta de 2048 y vocabulario de 248.320 tokens (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Se añade un residual con compuerta de 4 ramas y rango de cuello de botella 256, además de embeddings n-gram de 10 millones de bigramas/trigramas en la capa 2. El módulo MTP tiene 1 capa y se entrenó con múltiples pasos; una actualización de diciembre de 2026 mejoró la velocidad de generación sin cambiar los pesos principales.

La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican técnicas de decodificación especulativa más allá del MTP. La innovación destacada es la reducción de la huella de caché y la mejora de eficiencia en secuencias largas gracias a la combinación de atención lineal y dispersa.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento general.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión integrado.
- Capacidades de agente y razonamiento multi-paso orientadas a tareas de largo horizonte.
- Soporte declarado de tool calling y function calling en el servicio gestionado Qwen Cloud; no se detalla en la model card para el despliegue local.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos extensos y conversaciones largas.
- Modo de pensamiento con niveles de esfuerzo separados, según la descripción de eficiencia de tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión para gráficos y documentos, con referencia a un benchmark propio de ChartoGraphy.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente sin truncar.
- Generación de código en producción: con soporte de tool calling en el servicio gestionado, puede integrarse en pipelines de CI/CD para revisión y generación de código, aunque el soporte local no está detallado.
- Agentes de largo horizonte: su contexto nativo y su orientación a tareas sostenidas lo hacen adecuado para flujos de trabajo que requieren múltiples pasos y memoria de estado.
- Análisis de documentos extensos con visión: el pipeline image-text-to-text permite procesar informes, gráficos y capturas junto con texto, útil para extracción de información de PDFs escaneados.
- Desarrollo frontend y creativo: la model card menciona mejoras en coding para entregables visuales, desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Asistente de conocimiento profesional: el benchmark propio Work360 sugiere evaluación en flujos industriales y profesionales, aplicable a asistentes de productividad.
- Despliegue local autoalojado: al ser un modelo abierto con licencia Apache 2.0 y formato safetensors, puede servirse con vLLM, SGLang o TokenSpeed en infraestructura propia.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta los valores numéricos en texto. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros en el modelo de lenguaje y pesos totales de 113,7 GB en el repositorio, la inferencia en precisión completa requeriría al menos ~70 GB de VRAM para el modelo de lenguaje, más el codificador de visión y la caché.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, serían necesarias GPU de clase A100 80GB, H100 80GB o múltiples GPU consumer.
- Cabe en GPU consumer: no disponible; el tamaño del repositorio (113,7 GB) sugiere que no cabe en una única GPU consumer sin cuantización, y no se detallan tipos de cuantización.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles. La model card menciona mejoras de velocidad con el MTP actualizado, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoría. La información proporcionada no incluye parámetros, contexto ni rendimiento de alternativas concretas, y no se han publicado resultados numéricricos de benchmarks. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo, existe riesgo inherente no cuantificado.
- Limitaciones de contexto o idioma: el contexto es amplio (1.048.576 tokens), pero los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: la model card recomienda usar versiones recientes de los frameworks de inferencia; el rendimiento varía significativamente entre ellos. El módulo MTP se actualizó sin cambiar los pesos principales, lo que puede afectar a la reproducibilidad.
- El repositorio no registra descargas ni valoraciones, y el autor es un usuario individual (`VixtyyFX`), no la organización oficial Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- No se especifican tipos de cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/VixtyyFX/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
