# T-stacxxx/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el autor T-stacxxx en Hugging Face bajo licencia Apache 2.0. Se presenta como parte de la serie abierta Qwen4, construida sobre la arquitectura Qwen4 que combina atención lineal y atención dispersa (sparse attention), con un diseño Mixture of Experts (MoE) de 256 expertos y 8 expertos enrutados activos más uno compartido. El modelo declara 35B de parámetros en el modelo de lenguaje con 3B activados, a los que se suman 20B de embeddings n-gram y 2B de MTP, lo que explica que el recuento real de parámetros en safetensors sea de 56.823.261.843 (unos 56,8 mil millones).

El modelo resuelve el problema de la inferencia eficiente en contextos muy largos y en tareas agénticas de largo horizonte. Su ventana de contexto nativa es de 1.048.576 tokens (1M), y la combinación de atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas. Incorpora además embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo ni memoria.

Es relevante ahora porque la model card lo sitúa como parte de la expansión de la arquitectura Qwen4 hacia la comunidad abierta, con capacidades multimodales (image-text-to-text), soporte de tool calling, razonamiento agéntico de múltiples pasos y una eficiencia de tokens mejorada respecto a generaciones anteriores. El repositorio ocupa 113,7 GB y está pensado para despliegue en Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 56.823.261.843 en safetensors (35B en el modelo de lenguaje + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido con codificador de visión. El layout oculto se organiza en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE), con 40 capas en total y dimensión oculta de 2048. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimensión intermedia 512, y se activan 8 expertos enrutados más 1 compartido. Además incorpora un Gated Residual de 4 ramas con rango de cuello de botella 256, embeddings n-gram de 10 millones de entradas (bigramas/trigramas en la capa 2) y una capa MTP entrenada con múltiples pasos. El vocabulario es de 248.320 tokens (padded).

El modelo pasa por pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO explícitos; sí menciona que las técnicas de entrenamiento son las mismas que las de Qwen4-Max, el modelo insignia de la serie. Las innovaciones técnicas destacables son la ventana de contexto nativa de 1M tokens, la reducción de la huella de caché gracias a la atención lineal, los embeddings n-gram para mejorar la calidad sin coste adicional y la capa MTP para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de pensamiento (etiquetas think) y niveles de esfuerzo claramente separados.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entrega de resultados a lo largo de múltiples rondas.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio gestionado Qwen Cloud.
- Capacidades multilingües: la model card no detalla la lista de idiomas, por lo que se considera no disponible.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en todos los niveles de esfuerzo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el hilo de la conversación y el historial de casos sin truncamientos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, con especial rendimiento en frontend y herramientas creativas.
- Agentes autónomos de largo horizonte: adecuado para tareas que requieren muchas rondas de interacción y entrega sostenida, como automatización de flujos de trabajo de conocimiento, gracias a su eficiencia de tokens y su arquitectura pensada para aplicaciones agénticas.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de 1M tokens, puede procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada.
- Asistencia en desarrollo de videojuegos y 3D: la model card destaca su rendimiento en modelado 3D y desarrollo de juegos con software profesional, útil para generar scripts, assets descriptivos y lógica de juego.
- Despliegue autoalojado en infraestructura propia: compatible con vLLM, SGLang y TokenSpeed, lo que permite servir el modelo en clústeres propios con control de datos y costes.
- Automatización de tareas de oficina y productividad: la model card menciona el benchmark Work360 para flujos industriales y profesionales, lo que lo hace apto para asistentes de trabajo que gestionan correo, documentación y coordinación de tareas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado, solo la referencia a la imagen. Por tanto, no se presentan cifras concretas.

No se han publicado resultados de benchmarks en texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors; en precisión completa (BF16) se necesitan aproximadamente 114 GB solo para pesos, más caché KV y overhead. Con cuantización a 8 bits se reduciría a unos 57 GB y a 4 bits a unos 29 GB, aunque los tipos de cuantización no están confirmados en la información disponible.
- GPU recomendadas: para BF16, GPU de 80 GB como A100 80GB o H100; para despliegues multi-GPU se puede repartir el modelo entre varias GPU.
- ¿Cabe en consumer GPU? En BF16 no cabe en una RTX 4090 (24 GB). Con cuantización agresiva a 4 bits podría aproximarse a los 29 GB, lo que aún excede 24 GB; sería necesario repartir entre varias GPU consumer o usar cuantizaciones más agresivas no confirmadas.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y servicio gestionado Qwen Cloud (modelo `qwen4-35b-a3b`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo, se podría comparar con otros modelos MoE de tamaño similar de la familia Qwen y con modelos multimodales abiertos, pero sin cifras verificables no se incluye tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales (3B activos) | 1M | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinación: no se cuantifica en la model card; debe validarse en producción, especialmente en tareas agénticas de largo horizonte donde los errores se acumulan.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero la lista de idiomas soportados no está disponible, lo que impide garantizar calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del servicio Qwen Cloud si se usa la API gestionada.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like, lo que sugiere que es un artefacto reciente o poco validado por la comunidad; la fecha de creación es 2026-12-06. Los tipos de cuantización no están documentados, lo que complica el despliegue en hardware limitado. La model card está incompleta (se corta en la sección de Quickstart) y no incluye datos numéricos de benchmarks en texto.

## Enlaces

- Hugging Face: https://huggingface.co/T-stacxxx/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
