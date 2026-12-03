# Xylolabs/OmniEVIE-4B-MLX-4bit

## Resumen

OmniEVIE-4B es un modelo de recuperación multimodal multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. La ficha que nos ocupa, Xylolabs/OmniEVIE-4B-MLX-4bit, es una conversión a formato MLX con cuantización de 4 bits del checkpoint original tencent/OmniEVIE-4B, orientada a la ejecución en Apple Silicon. El modelo resuelve el problema de la búsqueda semántica sobre documentos densos (páginas con tablas, gráficos, texto) e imágenes, devolviendo vectores de alta dimensión que permiten localizar la región exacta de una página o el segundo concreto de un vídeo donde se encuentra la evidencia.

La arquitectura se basa en Qwen3.5 con capas de atención bidireccional completa, proyección Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y una puerta de saliencia de consulta aprendida. El modelo original ocupa 4.5B parámetros y lidera la MMEB-Leaderboard (excluyendo audio) en 190 tareas. Esta versión cuantizada reduce el peso de 9.09 GB (BF16) a 3.36 GB, manteniendo un rendimiento de recuperación prácticamente idéntico al original según los datos publicados por el autor de la conversión.

La relevancia de esta ficha radica en que permite desplegar un modelo de recuperación multimodal de vanguardia en hardware de consumo Apple (cualquier Mac con 16 GB de memoria unificada), algo impensable con el checkpoint original en BF16. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con atención bidireccional completa, proyección Prefix-MRL y clustering ST-HAC |
| Parámetros totales | 5.180.209.664 (5.18B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K tokens (según la model card: "fits any Mac with 16 GB of unified memory at an 8K-token context") |
| Tipos de cuantización | 4 bits (esta versión); existe una variante de 8 bits (Xylolabs/OmniEVIE-4B-MLX-8bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent incluido) |
| Formato de pesos | safetensors (MLX) |
| Dimensión de embedding | 2048D (completa); vectores Matryoshka truncables a 64, 128 ... 1024 dimensiones |
| Modo comprimido | Hasta 128 × 64D vectores int8 por documento (≤ 9.472 bytes/registro) |
| Pipeline | feature-extraction |
| Tamaño del repo | 3.4 GB |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura transformer derivada de Qwen3.5 con capas de atención bidireccional completa, lo que permite que cada token atienda a todos los demás sin máscara causal, condición necesaria para generar representaciones de documento de alta calidad. Sobre esta base se añaden tres componentes clave: una proyección Prefix-MRL que permite truncar los vectores de embedding a dimensiones menores (Matryoshka), un esquema de clustering espacio-temporal Ward (ST-HAC) que agrupa tokens visuales y textuales en regiones coherentes, y una puerta de saliencia de consulta aprendida (query_gate.safetensors) que pondera qué tokens de la consulta son más relevantes para la recuperación.

El entrenamiento produce un único checkpoint que sirve dos modos de recuperación: el modo Full, que conserva todos los tokens con precisión de 2048D sin compresión (puntuación de 60.68 en la métrica global), y el modo Compressed, que destila cada documento en como máximo 128 vectores de 64D en int8, ocupando ≤ 9.472 bytes por registro (8.82 GiB por millón de registros) y manteniendo una puntuación de 60.06. El modelo original lidera la MMEB-Leaderboard (excluyendo audio) en 190 tareas, con primeros puestos en Visual Doc (84.70), Text (52.97) y Agent (54.14). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Recuperación multimodal de texto, imagen y documento: genera embeddings de consulta y de documento en un espacio compartido para búsqueda semántica.
- Recuperación multi-vector con late interaction (MaxSim): cada documento se representa como un conjunto de vectores, permitiendo localizar la región exacta de la página o el fotograma del vídeo donde reside la evidencia.
- Vectores Matryoshka truncables: la dimensión del embedding puede reducirse a 64, 128, 256, 512 o 1024 sin reentrenar, facilitando el equilibrio entre precisión y coste de almacenamiento.
- Modo comprimido con cuantización int8: hasta 128 vectores de 64D por documento, con un rendimiento de recuperación casi idéntico al modo completo.
- Procesamiento de imágenes y documentos visuales (páginas escaneadas, tablas, gráficos); la entrada de vídeo queda excluida en esta conversión MLX según la model card.
- Puerta de saliencia de consulta (QueryGate): pondera los tokens de la consulta para mejorar la precisión de la recuperación.
- Búsqueda a escala de millones de registros: el modo comprimido permite barrer un millón de registros en 54,2 ms en un solo hilo de CPU.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso; el modelo está especializado en recuperación, no en generación.

## Casos de uso

- Búsqueda semántica en bases documentales corporativas: el modelo indexa páginas de PDF, manuales y presentaciones como vectores multi-vector y permite consultas en lenguaje natural que devuelven la región exacta de la página donde se encuentra la respuesta, gracias al modo Full de 2048D y a la late interaction.
- Recuperación visual en catálogos de producto: las imágenes de producto se codifican como documentos y las consultas textuales se comparan mediante MaxSim, permitiendo encontrar productos por descripción semántica sin depender de metadatos.
- Asistentes de atención al cliente con base de conocimiento visual: el modelo recupera el fragmento exacto de una política, factura o captura de pantalla relevante para la consulta del usuario, con trazabilidad a la región de la página.
- Indexación y búsqueda en archivos históricos digitalizados: documentos escaneados con tablas y gráficos se procesan como imágenes y se recuperan por similitud semántica, con la ventaja de que el modo comprimido (≤ 9.472 bytes/registro) permite indexar millones de páginas en un espacio de almacenamiento reducido.
- Verificación de citas y evidencia en investigación: dado un fragmento de texto, el modelo localiza la página y región del documento fuente que respalda la afirmación, útil en revisiones sistemáticas y auditorías documentales.
- Despliegue en portátiles Apple para prototipado y demos: al ocupar 3.36 GB y caber en cualquier Mac con 16 GB de memoria unificada, permite desarrollar y validar pipelines de recuperación multimodal localmente antes de escalar a infraestructura GPU.
- Búsqueda en documentación técnica y código: aunque no genera código, puede indexar documentación de APIs y fragmentos de repositorios como documentos visuales o textuales para recuperación semántica en herramientas de desarrollo.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (Xylolabs) comparando el formato MLX con el checkpoint original de Tencent en BF16. Recuperación sobre ViDoRe V3 computer science (1.360 páginas, 1.290 consultas) y MMEB MSCOCO_t2i y Wiki-SS-NQ (1.000 consultas cada uno), con MaxSim completo de 2048 dimensiones:

| Formato | Tamaño | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno query-token vs Tencent fp32 | Coseno page-token vs Tencent fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Tencent BF16 (sentence-transformers) | 9,09 GB | 80,03 | 79,5 | 86,1 | 0,9976 | 0,9604 |
| MLX 8-bit | 5,15 GB | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |
| MLX 4-bit | 3,36 GB | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |

El modelo original declara el primer puesto en la MMEB-Leaderboard (excluyendo audio) con puntuaciones globales de 60,68 en modo Full y 60,06 en modo Compressed, y primeros puestos en Visual Doc (84,70), Text (52,97) y Agent (54,14). El barrido del modo comprimido sobre un millón de registros se completa en 54,2 ms en un solo hilo de CPU.

## Requisitos de hardware

- VRAM estimada: 3,36 GB para la versión 4-bit; 5,15 GB para la versión 8-bit; 9,09 GB para el checkpoint original en BF16.
- GPU recomendadas: cualquier Mac con Apple Silicon y al menos 16 GB de memoria unificada (requisito indicado por el autor para contexto de 8K tokens). No se mencionan GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier Mac con 16 GB de memoria unificada. No se dispone de datos sobre compatibilidad con GPU NVIDIA consumer.
- Opciones de despliegue: MLX (librería mlx y mlx-vlm), con el paquete específico `omnievie-mlx` (git+https://github.com/XylolabsInc/omnievie-mlx@v0.1.2). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: el modo comprimido permite barrer un millón de registros en 54,2 ms en un solo hilo de CPU. No se proporcionan datos de latencia de codificación por consulta o documento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/OmniEVIE-4B-MLX-4bit | 5,18B | 8K | MLX 4-bit, 3,36 GB | Apache 2.0 | Conversión MLX del modelo de Tencent; recuperación multimodal |
| Xylolabs/OmniEVIE-4B-MLX-8bit | 5,18B | 8K | MLX 8-bit, 5,15 GB | Apache 2.0 | Misma conversión con mayor precisión (coseno 0,9948 en query-token) |
| tencent/OmniEVIE-4B | 4,5B (según model card original) | No disponible | BF16, 9,09 GB | Apache 2.0 | Checkpoint original; referencia de precisión (coseno 1,0) |

No se dispone de información sobre otros modelos de recuperación multimodal comparables (por ejemplo, ColPali, ColQwen u otros) en la documentación proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- La conversión MLX excluye explícitamente la entrada de vídeo, aunque el modelo original la soporta; esta versión solo procesa texto, imagen y documento.
- La cuantización a 4 bits introduce una degradación medible en la similitud de los embeddings respecto al original: coseno de 0,9356 en query-token y 0,8860 en page-token, frente a 0,9976 y 0,9604 en BF16. Aunque las métricas de recuperación se mantienen, tareas que dependan de una alta fidelidad en el espacio de embeddings podrían verse afectadas.
- No se dispone de información sobre sesgos conocidos del modelo, composición del dataset de entrenamiento ni evaluación de sesgos demográficos o culturales.
- Riesgo de alucinación: al ser un modelo de recuperación y no de generación, el riesgo se traslada a la selección de evidencia; una recuperación incorrecta puede llevar a citar regiones de página irrelevantes como si fueran la fuente.
- Idiomas soportados no disponibles: se desconoce si el modelo cubre castellano u otras lenguas con la misma calidad que el inglés.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el NOTICE de Tencent incluido en el repositorio.
- El modelo está diseñado para Apple Silicon vía MLX; no se ha validado en GPU NVIDIA ni en otros backends según la información disponible.
- El contexto máximo de 8K tokens limita el tamaño de los documentos o consultas que se pueden codificar en una sola pasada; documentos más largos requerirán segmentación.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Hugging Face (versión 8-bit): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Hugging Face (modelo base): https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio del paquete MLX: https://github.com/XylolabsInc/omnievie-mlx
- Repositorio oficial de Tencent: https://github.com/Tencent/OmniEVIE
- Informe técnico (arXiv): https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Papers with Code (MMEB-v3): https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50841
- Papers with Code (ViDoRe V3): https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50842
- MLX (framework): https://github.com/ml-explore/mlx
