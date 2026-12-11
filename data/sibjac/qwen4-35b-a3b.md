# sibjac/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal con codificador de visión, publicado por el desarrollador sibjac en Hugging Face bajo licencia Apache 2.0. Forma parte de la familia Qwen4 y está disenado para inferencia eficiente en entornos autoalojados, combinando una arquitectura híbrida de atención lineal y atención dispersa con una ventana de contexto nativa de 1.048.576 tokens. El modelo emplea una arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales de los cuales solo se activan 3.000 millones por token, lo que reduce el coste computacional de cada paso de inferencia.

El modelo incorpora innovaciones como Gated DeltaNet para atención lineal, Qwen Sparse Attention con un presupuesto de 2.048 tokens, embeddings n-gram de 10.000 millones de entradas y un módulo de Multi-Token Prediction (MTP) de 2.000 millones de parámetros que acelera la generación. Está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend y flujos de trabajo profesionales que requieren mantener contexto extenso durante interacciones prolongadas.

La relevancia de este modelo radica en su eficiencia: con solo 3.000 millones de parámetros activos por token y un diseno de caché reducido, ofrece un contexto de un millón de tokens que resulta adecuado para despliegues en hardware de consumo o servidores modestos, algo poco habitual en modelos de esta capacidad. El repositorio ocupa 113,7 GB e incluye pesos en formato safetensors compatibles con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE y Gated Residual |
| Parámetros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en un transformer causal con codificador de visión, entrenado en dos fases: pre-entrenamiento y post-entrenamiento. La arquitectura del language model combina 40 capas organizadas en un layout de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es de 2.048, con un token embedding de 248.320 entradas (padded) y un n-gram embedding de 10.000.000 de bigramas y trigramas aplicados en la capa 2.

Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64, y una estructura de indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2.048 tokens. La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El Gated Residual tiene 4 ramas con rango de cuello de botella 256. El módulo MTP consta de 1 capa entrenada con múltiples pasos.

La combinación de atención lineal y dispersa reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas. Los embeddings n-gram mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento multi-paso y capacidades agénticas para tareas de larga duración.
- Soporte de tool calling y function calling (integrado en la API oficial de Qwen Cloud; no se detalla en la model card para uso local).
- Modo de pensamiento (thinking) con niveles de esfuerzo claramente separados y thinking más conciso.
- Multi-Token Prediction (MTP) para acelerar la generación.
- Capacidades multilingües: no se especifican los idiomas concretos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el historial completo de interacciones sin truncamiento y reduciendo la necesidad de resúmenes intermedios.
- Generación de código en producción: su capacidad para frontend, 3D y game development con herramientas profesionales permite integrarlo en pipelines de CI/CD para generar, revisar y corregir código en repositorios extensos que caben en el contexto.
- Agentes autónomos de largo horizonte: el modelo está disenado para tareas que requieren entrega sostenida a lo largo del tiempo, como automatización de flujos de trabajo profesionales o investigación multi-paso, donde la ventana de contexto y la eficiencia de caché son críticas.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de un millón de tokens, puede procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Asistente de desarrollo de videojuegos: generación de lógica de juego, scripts y assets descriptivos, aprovechando el soporte de herramientas profesionales y el contexto largo para mantener coherencia entre módulos.
- Despliegue autoalojado en hardware de consumo: con 3.000 millones de parámetros activos por token y un diseno de caché reducido, es viable ejecutarlo en GPUs de gama alta para consumo, sirviendo como asistente local con privacidad de datos.
- Procesamiento de bases de código completas: la ventana de un millón de tokens permite cargar repositorios enteros para tareas de refactorización, búsqueda de bugs o generación de documentación.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no se proporcionan los valores numéricos en texto. Los benchmarks mencionados en las notas al pie son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (Mercor leaderboard), Work360 (benchmark interno) y ChartoGraphy (con min_pixels 4096×32×32). No se han publicado los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35B parámetros del LM más 20B de embeddings n-gram y 2B de MTP, el repo completo pesa 113,7 GB en safetensors (probablemente FP8 o BF16). En cuantización de 4 bits, el LM podría ocupar alrededor de 18-20 GB, pero los embeddings n-gram añaden una huella significativa que no se detalla.
- GPU recomendadas: no especificadas en la model card. Por el tamano del repo (113,7 GB), se requiere al menos una GPU con 80 GB (A100, H100) para los pesos completos, o múltiples GPUs.
- Cabe en GPU de consumo: no confirmado. Los 3B parámetros activos sugieren viabilidad en GPUs de 24 GB con cuantización agresiva, pero los embeddings n-gram de 20B podrían impedirlo; no hay datos oficiales.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed. La model card recomienda usar las versiones más recientes de cada framework.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia y el throughput varían significativamente entre frameworks y recomienda actualizar versiones, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud (flagship) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe fuera de los idiomas no documentados.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo incluye un banner publicitario de un servicio de terceros (ablitmodels.com) en la model card que no forma parte del modelo; conviene verificar la procedencia real de los pesos, ya que el autor del repo (sibjac) no coincide con el autor citado en el banner (jacksrim).
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11), lo que sugiere que podría ser una réplica no oficial o un artefacto recién subido; se recomienda verificar la integridad y procedencia antes de usarlo en producción.
- La model card menciona un servicio API oficial (Qwen Cloud) y un modelo flagship (Qwen4-Max) que no están disponibles en este repositorio.
- No se detallan los tipos de cuantización soportados ni los requisitos exactos de VRAM, lo que dificulta planificar el despliegue.
- El contexto de 1.048.576 tokens es nativo, pero el rendimiento real en secuencias extremas no está cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sibjac/Qwen4-35B-A3B
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Banner de ablitmodels: https://ablitmodels.com
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
