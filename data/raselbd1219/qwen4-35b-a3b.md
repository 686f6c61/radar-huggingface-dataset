# raselbd1219/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura MoE dispersa, publicado por el usuario raselbd1219 en Hugging Face bajo licencia Apache 2.0. Según la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con 35.000 millones de parámetros totales de los que se activan 3.000 millones por token, más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo MTP (Multi-Token Prediction).

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens y por un enfoque orientado a tareas agénticas de largo horizonte, con énfasis declarado en eficiencia de tokens, generación de código para entregables visuales y flujos de trabajo profesionales. La model card cita mejoras en velocidad de generación mediante el módulo MTP actualizado en diciembre de 2026.

Es relevante porque propone una arquitectura de muy bajo coste de caché KV para secuencias largas (atención lineal más atención dispersa con presupuesto de 2048 tokens) y porque, pese a su tamaño nominal, solo activa 3B parámetros por token, lo que reduce el coste de inferencia frente a modelos densos de tamaño comparable. No obstante, el repositorio presenta señales de ser una réplica no oficial: 0 descargas, 0 likes, autor individual y metadatos de pesos (56.823.261.843 parámetros) que no coinciden con los 35B declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parametros totales | 35B en el LM (3B activados) + 20B de embeddings n-gram + 2B de MTP; metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un patrón de repetición de 10 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de MoE y 1 sub-bloque de Qwen Sparse Attention seguido de MoE. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimensión intermedia 512 y activa 8 enrutados más 1 compartido. La dimensión oculta es 2048 y el vocabulario es de 248.320 tokens (con padding). Se añade un Gated Residual de 4 ramas con rango de cuello de botella 256, embeddings n-gram de 10.000.000 entradas (bigramas y trigramas en la capa 2) y un MTP de 1 capa entrenado en múltiples pasos.

La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineamiento. Tampoco se especifica la arquitectura del encoder de visión, más allá de que el pipeline es image-text-to-text. La innovación técnica más destacable es la combinación de atención lineal y atención dispersa para reducir la huella de caché KV en secuencias de hasta 1M de tokens, junto con los embeddings n-gram como refuerzo de calidad sin coste adicional de cómputo o memoria.

## Capacidades

- Generación de texto y razonamiento en contextos muy largos (hasta 1.048.576 tokens nativos).
- Comprensión de imagen y texto (pipeline image-text-to-text), incluyendo tareas de gráficos y documentos según el benchmark ChartoGraphy citado.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: la model card cita benchmarks como Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1 y Work360.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, según la model card.
- Decodificación especulativa mediante el módulo MTP de 1 capa.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, aunque la orientación agéntica y la compatibilidad con endpoints sugieren soporte; el servicio Qwen Cloud menciona "official built-in tools".
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).

## Casos de uso

- Análisis de repositorios completos y refactorización: con 1.048.576 tokens de contexto, el modelo puede cargar un repositorio de tamaño medio en una sola ventana y razonar sobre dependencias entre ficheros, algo inviable en modelos con contexto de 32K o 128K.
- Agentes de automatización de flujos de trabajo: la orientación a tareas de largo horizonte y los benchmarks agénticos citados (AutomationBench-AA, APEX-Agents) lo hacen adecuado para pipelines multi-paso donde el modelo ejecuta herramientas y mantiene estado durante muchas iteraciones.
- Desarrollo frontend asistido: la model card destaca rendimiento en entregables visuales y creativos; el modelo puede generar componentes de interfaz a partir de capturas o especificaciones, aprovechando su entrada de imagen.
- Procesamiento de documentos extensos con imágenes: informes anuales, expedientes o manuales técnicos con tablas y figuras, donde el pipeline image-text-to-text permite extraer y razonar sobre contenido mixto.
- Generación de código para herramientas 3D y videojuegos: escenarios citados explícitamente en la model card, donde el modelo combina conocimiento de APIs de software profesional con generación de código.
- Despliegue autoalojado de bajo coste: al activar solo 3B parámetros por token, es una opción para servir en infraestructura propia con vLLM, SGLang o TokenSpeed en lugar de recurrir a una API gestionada.
- Asistente de conocimiento profesional: el benchmark Work360, definido por el autor como evaluación de flujos industriales y profesionales, sugiere uso en tareas de conocimiento especializado de varios pasos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes externas (Artificial Analysis, Mercor) para Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están presentes en la información textual proporcionada, por lo que no se pueden reproducir en tabla.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño del repo (113,7 GB en safetensors, probablemente en BF16 con los embeddings n-gram incluidos), la inferencia en precisión completa requeriría del orden de 110-120 GB de VRAM; con cuantización a 8 bits bajaría a unos 55-60 GB y a 4 bits a unos 28-30 GB, aunque estos cálculos son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, el despliegue en precisión completa exigiría múltiples aceleradores (por ejemplo, 2× H100 80 GB o 4× A100 80 GB); no hay confirmación en la información disponible.
- Cabe en GPU de consumo: no disponible. Con cuantización agresiva a 4 bits podría aproximarse a una RTX 4090 de 24 GB solo si se excluyen los embeddings n-gram, pero no hay datos que lo confirmen.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card afirma que la eficiencia varía significativamente entre frameworks y recomienda SGLang, vLLM y TokenSpeed para producción, pero no aporta cifras.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con alternativas concretas. La model card menciona Qwen4-Max (modelo insignia de la serie, ultra-disperso) y Qwen3.8-Flash-Next (predecesor de la arquitectura Qwen4), pero no incluye especificaciones de esos modelos que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Repositorio Hugging Face con 0 descargas |
| Qwen4-Max | no disponible | no disponible | no disponible | Citado en blog, sin datos en la información |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Citado como predecesor, sin datos en la información |

## Limitaciones y advertencias

- Procedencia dudosa: el repositorio pertenece a un autor individual (raselbd1219), tiene 0 descargas y 0 likes, y los metadatos del Hub (56.823.261.843 parámetros) no coinciden con los 35B declarados en la model card. No hay verificación de que los pesos correspondan realmente a la arquitectura descrita.
- La model card parece copiada de una publicación oficial de Qwen (menciona Qwen Cloud, Qwen4-Max y enlaces a dominios de Alibaba), lo que refuerza la sospecha de que se trata de una réplica no oficial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje, es esperable en tareas de conocimiento factual, pero no hay evaluación publicada en el repositorio.
- Limitaciones de idioma: el campo de idiomas está vacío en el Hub y la model card no especifica cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de un repositorio no verificado conviene confirmar la procedencia legal de los pesos antes de usarlos en producción.
- Caveat de producción: la model card recomienda SGLang, vLLM y TokenSpeed y advierte de que la eficiencia varía mucho entre frameworks; no hay datos de latencia ni throughput publicados.
- El módulo MTP se actualizó el 2026/12/07 según la model card; si el repositorio no refleja esa actualización, la velocidad de generación podría ser inferior a la anunciada.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el encoder de visión, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/raselbd1219/Qwen4-35B-A3B
- Blog de Qwen4-Max (citado en la model card): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, servicio gestionado: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang (enlace truncado en la información disponible): https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks citada): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
