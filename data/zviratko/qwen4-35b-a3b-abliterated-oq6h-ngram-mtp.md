# zviratko/Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp es una cuantización de 6 bits del modelo Qwen4-35B-A3B-abliterated, publicada por el usuario zviratko. El modelo original es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, 256 expertos (8 activos), 40 capas, ventana de contexto de 1 millón de tokens, torre de visión y cabeza de predicción multi-token (MTP). Esta variante concreta aplica una cuantización trellis-coded de 6 bits (formato oQh) para el runtime oMLX sobre Apple Silicon.

El modelo base intermedio, orcarouter/Qwen4-35B-A3B-abliterated, es una edición "abliterated": se ha proyectado fuera un subespacio de rechazo tridimensional de todos los pesos que escriben en el flujo residual, reduciendo sustancialmente la alineación de seguridad del modelo. Esta cuantización conserva esa edición y añade la tabla de embeddings n-gram (PLE) en BF16 original de Qwen, manteniendo la torre de visión y la cabeza MTP.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (trellis-coded con bloques afines de 8 bits) orientada a hardware Apple; por otro, advierte de que el modelo ha sido deliberadamente desalineado en seguridad, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (DeltaNet), atención dispersa, torre de visión y cabeza MTP |
| Parametros totales | 35.173.647.747 (35B) |
| Parametros activos | Aproximadamente 3B (8 de 256 expertos) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ6h: trellis-coded code t6 en 33 capas, affine 8-bit group 64/128 en 7 capas; PLE y torre de visión en BF16 |
| Idiomas soportados | en (inglés, según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 71,6 GB en disco |
| Capas | 40 |
| Expertos | 256 totales, 8 activos |
| Memoria residente | 29,0 GiB con PLE SSD offload |
| Runtime requerido | oMLX 0.8.6 o superior (oQh v2, PR #6211 y #6293); mlx-lm y mlx-vlm estándar no cargan el modelo |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 40 capas y 256 expertos enrutados (8 activos por token), complementado con expertos compartidos, proyecciones de atención DeltaNet (atención lineal), un indexador de atención dispersa y una torre de visión. Incluye una cabeza de predicción multi-token (MTP) que permite decodificación especulativa nativa. La tabla de embeddings n-gram por capa (PLE) actúa como memoria asociativa adicional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada. La edición abliterated del modelo intermedio no implicó entrenamiento: se aplicó una proyección geométrica para eliminar un subespacio de rechazo tridimensional de los pesos que escriben en el flujo residual (salidas de atención, proyecciones de expertos, embedding de tokens y cabeza MTP). La cuantización oQ6h se calibró con un imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens), con una cobertura del 99,95% de los expertos (31.473 de 31.488), rotación de Hadamard y búsqueda trellis distribuida entre un Mac M5 Max y tres GPU CUDA RTX PRO 6000 alquiladas. El proceso completo de construcción tardó 1 h 27 min.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1 millón de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Generación de código, con calibración específica sobre un dataset multilingüe de código.
- Decodificación especulativa mediante cabeza MTP, que acelera la inferencia.
- Memoria asociativa n-gram (PLE) para recuperación de patrones frecuentes.
- Soporte de atención lineal (DeltaNet) y atención dispersa para contextos largos.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de flujos de agentes en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar contratos, informes o artículos con figuras gracias a la ventana de 1M tokens y la torre de visión, resumiendo y respondiendo preguntas sobre el contenido completo.
- Asistencia de código en local sobre Apple Silicon: la cuantización de 6 bits y el PLE offload permiten ejecutar un modelo de 35B en un Mac con 128 GB, integrándolo en editores o pipelines de revisión de código sin depender de la nube.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos desalineados y comparar respuestas frente al modelo original.
- Procesamiento de imágenes técnicas: descripción de diagramas, capturas de pantalla o gráficos en flujos de documentación automatizada, aprovechando la torre de visión sin cuantizar.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y la cabeza MTP permiten mantener historiales extensos y generar varios tokens por paso, útil en entornos de experimentación con Apple Silicon.
- Evaluación de técnicas de cuantización: este modelo es un caso de estudio de cuantización trellis-coded con bloques afines de 8 bits, útil para investigadores que comparan formatos de compresión en MLX.
- Despliegue en estaciones de trabajo Apple para tareas de generación asistida sin conexión, donde la licencia Apache 2.0 facilita la integración en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta build no se evaluó por separado; las mediciones de la sección de resultados se realizaron sobre la build hermana con tabla de 6 bits. Se menciona una métrica KL de 0,043 (tabla BF16) frente a 0,0435 (tabla de 4 bits) medida por jundot sobre una variante similar, y una aceleración aproximada del 50% frente a BF16 en pruebas paralelas del autor, pero no se ofrecen cifras de MMLU, HumanEval u otros benchmarks estándar.

## Requisitos de hardware

- Memoria residente: 29,0 GiB en oMLX con PLE SSD offload; sin offload, el modelo completo ocupa 71,6 GB en disco (41,0 GB corresponden a la tabla PLE).
- Hardware de referencia: Mac con chip M5 Max y 128 GB de memoria unificada.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) en esta cuantización; requeriría al menos 32 GB de memoria unificada o VRAM para la parte residente, más almacenamiento SSD rápido para el offload del PLE.
- Runtime: exclusivamente oMLX 0.8.6 o superior con soporte oQh v2; mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Aceleración: aproximadamente un 50% más rápido que BF16 según el autor, sin cifras absolutas de tokens por segundo.
- La construcción de la cuantización se realizó con ayuda de GPU CUDA (RTX PRO 6000) para la búsqueda trellis, pero la inferencia está pensada para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ6h ngram MTP) | 35B totales, 3B activos | 1M | oQ6h trellis + BF16 PLE | Apache 2.0 | Hugging Face, requiere oMLX |
| zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp | 35B totales, 3B activos | 1M | oQ6h con tabla PLE de 6 bits | Apache 2.0 | Hugging Face, requiere oMLX |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | 1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1M | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la métrica KL mencionada y la aceleración relativa del 50% frente a BF16.

## Limitaciones y advertencias

- Modelo abliterated: la alineación de seguridad está sustancialmente reducida; puede generar contenido que el modelo original rechazaría. El autor remite a las advertencias del modelo fuente.
- Riesgo elevado de alucinación y de respuestas dañinas en producción; no recomendado para aplicaciones orientadas al usuario sin filtros adicionales.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la desalineación de seguridad puede contravenir políticas internas o normativas sectoriales.
- Dependencia estricta del runtime oMLX 0.8.6 o superior; no es portable a llama.cpp, vLLM ni mlx-lm estándar.
- La tabla PLE en BF16 requiere offload a SSD, lo que introduce latencia dependiente del almacenamiento.
- La model card no reporta benchmarks propios de esta build; las cifras de rendimiento proceden de la build hermana.
- El proceso de cuantización no repitió la verificación de equivalencia bit a bit con el paso de búsqueda ampliado, según admite el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermana con tabla de 6 bits: https://huggingface.co/zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp
- Build de referencia de jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
