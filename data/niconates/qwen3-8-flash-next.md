# niconates/Qwen3.8-Flash-Next

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje causal con codificador de visión publicado por el equipo de Qwen (Alibaba). Se presenta como una vista previa experimental de la arquitectura que sustentará la próxima generación Qwen4, y constituye el primer lanzamiento con pesos abiertos bajo este diseño. El modelo combina atención híbrida (Gated DeltaNet más Qwen Sparse Attention), un esquema de embeddings de n-gramas y una receta de entrenamiento optimizada con Muon y AdamW.

El modelo tiene 125.000 millones de parámetros en el modelo de lenguaje con 6.000 millones activados por token, más 51.000 millones en embeddings de n-gramas y 4.000 millones en módulos MTP (multi-token prediction). El total reportado en safetensors asciende a 179.999.981.459 parámetros. Su ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.000.000, lo que lo sitúa en la categoría de modelos de contexto largo orientados a cargas agénticas.

La relevancia actual del modelo radica en su propuesta arquitectónica: en lugar de escalar únicamente en parámetros y contexto, introduce innovaciones como QSA (atención dispersa a nivel de microbloque), Gated Residual y embeddings de n-gramas que reducen el coste computacional del escalado. Está pensado para despliegue en infraestructura propia mediante Transformers, vLLM, SGLang o TokenSpeed, y existe una versión gestionada (Qwen3.8-Flash) con contexto de 1M por defecto y herramientas integradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet + Qwen Sparse Attention, MoE, Gated Residual, N-gram Embedding, MTP |
| Parámetros totales | 179.999.981.459 (125B LM + 51B n-gram embedding + 4B MTP) |
| Parámetros activos | 6B (10 expertos enrutados + 1 compartido de 512) |
| Longitud de contexto | 262.144 tokens nativos, extensible a 1.000.000 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 48 capas con un layout de 12 bloques que alternan 3 capas de (Gated DeltaNet → MoE) por cada capa de (Qwen Sparse Attention → MoE). La dimensión oculta es de 2560. Gated DeltaNet usa 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128. Qwen Sparse Attention opera a nivel de microbloque (no de token individual) con 24 cabezas Q y 2 KV, dimensión de cabeza 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 512 expertos, activando 10 enrutados más 1 compartido, con dimensión intermedia de 640.

Las innovaciones destacadas incluyen Gated Residual, que modula el flujo de información en streams residuales ensanchados mediante una puerta de lectura elemento a elemento dependiente de datos y una puerta de escritura escalar por rama (4 ramas, rango de cuello de botella 320); N-gram Embedding, que indexa bigramas y trigramas en la capa 2 con 20.000.000 de entradas para escalar parámetros de forma eficiente en memoria sin recurrir a MoE; y MTP de 1 capa entrenado con múltiples pasos. La receta de entrenamiento aplica Muon y AdamW a categorías específicas de pesos, elimina los warmups de batch-size tradicionales y arranca directamente en el tamaño de batch objetivo, guiándose por leyes de escalado reajustadas. El modelo pasó por pre-entrenamiento y post-entrenamiento; no se detalla en la información disponible la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento causal en contexto largo (hasta 262K nativos, 1M extensible).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión.
- Razonamiento multi-paso y cargas agénticas, favorecido por la reducción de latencia en contexto largo que aporta QSA.
- Predicción multi-token (MTP) que puede acelerar la decodificación.
- Escalado eficiente en memoria mediante embeddings de n-gramas, útil en aceleradores con memoria limitada.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible (la versión gestionada Qwen3.8-Flash incluye herramientas integradas).
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: la ventana de 262K tokens permite mantener conversaciones multi-turno con historial extenso y documentación de soporte adjunta sin truncar contexto.
- Análisis de documentos largos con imágenes: al combinar codificador de visión y contexto largo, puede extraer información de informes, contratos o manuales con figuras y tablas en una sola pasada.
- Agentes autónomos multi-paso: la arquitectura QSA reduce la latencia en contextos largos, lo que resulta adecuado para bucles agénticos que acumulan trazas y resultados de herramientas.
- Generación de código asistida: el modelo puede integrarse en pipelines de desarrollo para completar, revisar o refactorizar código, aunque el soporte de tool calling debe verificarse en la práctica.
- Procesamiento de bases de conocimiento internas: indexación de n-gramas y contexto largo permiten consultar corpus extensos con recuperación aumentada en una única ventana.
- Investigación en arquitecturas eficientes: como vista previa de la arquitectura Qwen4, sirve para estudiar atención híbrida, Gated Residual y n-gram embeddings en entornos de investigación.
- Despliegue en infraestructura propia con vLLM o SGLang para servicios de inferencia de alto rendimiento con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de resultados de benchmarks, pero su contenido no está incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 180.000 millones de parámetros totales, los pesos en precisión completa superan los 300 GB, por lo que se requiere cuantización o despliegue multi-GPU.
- GPU recomendadas: no disponibles en la información. Por tamaño, se espera despliegue en clústeres con A100/H100 o GPUs de memoria muy alta; el modelo no cabe en GPUs de consumo en precisión completa.
- ¿Cabe en GPU de consumo? No en precisión completa. La viabilidad en GPUs de consumo depende de cuantizaciones agresivas no documentadas en la información disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed; también existe servicio gestionado vía Qwen Cloud.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparativas con modelos alternativos de la misma categoría, por lo que no es posible establecer una comparación rigurosa con parámetros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Es una vista previa experimental de la arquitectura Qwen4; puede presentar inestabilidades o comportamientos no pulidos respecto a versiones de producción.
- La versión gestionada Qwen3.8-Flash ofrece contexto de 1M por defecto y herramientas integradas; la versión abierta puede requerir configuración adicional para alcanzar esas capacidades.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas.
- Idiomas soportados: no disponibles, lo que limita la planificación multilingüe.
- Licencia qwen-community-1.0: es necesario revisar los términos del archivo LICENSE para uso comercial, redistribución y restricciones de despliegue.
- El tamaño del repositorio (360 GB) y el número de parámetros implican requisitos de infraestructura elevados para producción.
- No se documentan tipos de cuantización oficiales, lo que complica la estimación de recursos en despliegues con memoria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/niconates/Qwen3.8-Flash-Next
- Blog oficial: https://qwen.ai/blog?id=qwen3.8-flash-next
- Informe técnico: https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf
- Repositorio GitHub: https://github.com/QwenLM/Qwen3.8-Flash-Next
- Qwen Cloud (versión gestionada): https://www.qwencloud.com/models/qwen3.8-flash
- Arquitectura (imagen): https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.8-Flash-Next/architecture.png
