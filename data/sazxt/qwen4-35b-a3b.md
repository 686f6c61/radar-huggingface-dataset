# sazxt/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales de los que solo 3.000 millones se activan por token, lo que lo sitúa en la gama de modelos eficientes para inferencia local y autoalojada. A ello se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes a un módulo de predicción multi-token (MTP), lo que eleva el total real del checkpoint a 56.823 millones de parámetros según los pesos en safetensors. El repositorio analizado (sazxt/Qwen4-35B-A3B) es una réplica no oficial con cero descargas y cero likes en el momento de la consulta, aunque los pesos y la model card corresponden a la publicación original del modelo.

La arquitectura Qwen4 combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo profesionales que requieren múltiples pasos de razonamiento.

Su relevancia actual radica en la combinación de contexto de un millón de tokens, capacidades multimodales (image-text-to-text) y un coste de inferencia contenido gracias a la activación dispersa de solo 3.000 millones de parámetros, lo que lo hace desplegable en infraestructura moderada sin renunciar a contexto extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE con 256 expertos, codificador de visión y embeddings n-gram |
| Parametros totales | 35B en el LM (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

Otros datos técnicos: dimensión oculta 2048, 40 capas, layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), vocabulario de 248.320 tokens (con padding), 10 millones de embeddings n-gram (bigramas/trigramas en la capa 2), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimensión 128), Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimensión 256, RoPE 64, indexador MQA con 4 cabezas Q y 1 clave compartida, presupuesto de 512 bloques o 2048 tokens), 256 expertos con dimensión intermedia 512, residual con puerta de 4 ramas y rango de cuello de botella 256, y MTP de 1 capa entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Qwen Sparse Attention (atención dispersa con indexador MQA y presupuesto fijo de 2048 tokens). Este diseño reduce el coste computacional y la memoria de caché KV en secuencias largas, permitiendo el contexto nativo de un millón de tokens sin el crecimiento cuadrático típico de la atención completa. La capa MoE cuenta con 256 expertos de dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido por token, lo que explica que solo 3.000 millones de parámetros estén activos. Los embeddings n-gram (bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento (la model card indica "Pre-training & Post-training"), e incorpora un módulo MTP de una capa entrenado con múltiples pasos que acelera la generación mediante decodificación especulativa. La actualización del 7 de diciembre de 2026 mejoró la velocidad de generación del módulo MTP sin modificar los pesos principales. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo de pensamiento (thinking) claramente separados y más concisos que en versiones anteriores.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Generación de código, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas que requieren múltiples rondas de interacción y entrega diferida.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Decodificación especulativa mediante módulo MTP para acelerar la generación.
- Contexto ultralargo de 1.048.576 tokens para documentos, repositorios o conversaciones extensas.
- Capacidades multilingües: no disponibles en detalle en la información proporcionada.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar componentes y maquetación a partir de descripciones o capturas de pantalla gracias a su codificador de visión y a su contexto de un millón de tokens, que permite mantener todo el repositorio y el design system en la ventana.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos (investigación, automatización de flujos ofimáticos, gestión de incidencias) se benefician del contexto extendido y de la eficiencia de caché de la atención híbrida, que evita el desbordamiento de memoria en sesiones prolongadas.
- Análisis de documentación técnica extensa: ingesta de manuales, normativas o bases de código completas en una sola pasada para responder preguntas con trazabilidad, gracias al contexto nativo de 1.048.576 tokens.
- Asistencia en modelado 3D y videojuegos: generación de scripts para herramientas profesionales (Blender, motores de juego) y explicación de pipelines, apoyándose en la comprensión de imágenes de referencia.
- Automatización de atención al cliente con contexto largo: conversaciones multi-turno con historial completo e integración de tool calling para consultar sistemas internos sin perder el hilo.
- Pipelines de CI/CD con generación de código: el soporte de tool calling y la compatibilidad con vLLM y SGLang permiten integrar el modelo en flujos de revisión automática, generación de tests y corrección de errores.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre facturas, planos o capturas combinando el codificador de visión con el contexto largo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han podido extraer cifras concretas, por lo que no se presentan datos numéricos para no inventarlos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B con 3B activos requiere cargar todos los pesos: en FP16/BF16 serían aproximadamente 70 GB solo del LM (más los embeddings n-gram y el MTP), y en cuantizaciones de 4 bits podría reducirse a unos 20-25 GB, aunque no se confirman formatos de cuantización en la información disponible.
- GPU recomendadas: para serving en producción con contexto largo, GPU de centro de datos como A100 80 GB, H100 o H200; el contexto de un millón de tokens y la caché reducida de la atención híbrida favorecen estos aceleradores.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el tamaño del checkpoint (113,7 GB en el repositorio) y los 56.823 millones de parámetros totales hacen improbable un despliegue cómodo en una sola GPU de consumo sin cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. También se ofrece la API gestionada de Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes de SGLang, vLLM y TokenSpeed para cargas de producción.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (más 20B n-gram y 2B MTP) | 1.048.576 | Apache 2.0 | Pesos abiertos (repo no oficial) y API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Flagship de la serie Qwen4, orientado a agentes de largo horizonte |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Predecesor de la arquitectura Qwen4 citado en la model card |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia; para alternativas de otros fabricantes no hay datos disponibles.

## Limitaciones y advertencias

- El repositorio consultado (sazxt/Qwen4-35B-A3B) es una réplica no oficial con cero descargas y cero likes; conviene verificar la procedencia e integridad de los pesos antes de usarlos en producción y acudir al repositorio oficial de Qwen.
- No se detallan los idiomas soportados, lo que impide garantizar un rendimiento homogéneo fuera del inglés y el chino.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de razonamiento largo y contextos de un millón de tokens donde la información relevante puede quedar diluida.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo demográfico o cultural.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el uso de la API oficial implica someterse a los términos de Qwen Cloud.
- El tamaño del checkpoint (113,7 GB) y los 56.823 millones de parámetros totales exigen infraestructura de memoria considerable; no se confirma viabilidad en GPU de consumo.
- La información sobre cuantizaciones disponibles está ausente, lo que limita la planificación de despliegues con memoria reducida.
- El contexto de un millón de tokens no garantiza recuperación perfecta de información en posiciones intermedias; se recomienda validar con pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sazxt/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Documentación de SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
