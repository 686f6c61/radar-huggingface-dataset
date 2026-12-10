# tencent/WeMM-Embedding-Omni-0.9B-FP8

## Resumen

WeMM-Embedding-Omni-0.9B-FP8 es la versión cuantizada en FP8 del modelo de embeddings omnimodales WeMM-Embedding-Omni-0.9B, desarrollado por el equipo de visión de WeChat en Tencent. El modelo proyecta texto, imágenes, documentos visuales, audio y vídeo (incluida la pista de sonido de un vídeo) en un espacio vectorial compartido, lo que permite búsqueda y recuperación cruzada entre modalidades con una única torre de codificación.

Se construye sobre un backbone de lenguaje denso de tipo Qwen3.5 con 960,6 millones de parámetros totales, y genera cada embedding a partir del estado oculto de la última capa, normalizado en L2, de un token dedicado de embedding situado al final de la secuencia. Soporta dimensiones Matryoshka (MRL) de 64, 128, 256, 512 y 1024, lo que permite truncar el vector sin reentrenar y ajustar el coste de almacenamiento e índice en producción.

Esta variante FP8 aplica almacenamiento de pesos en E4M3FN con escalas FP32 estáticas por tensor en las proyecciones gate, up y down de la FFN del backbone de lenguaje, mientras que el frontend multimedia y los pesos protegidos mantienen la precisión original. El resultado es un checkpoint de 1,7 GB que reduce el peso en memoria frente al BF16 y mantiene la compatibilidad con Sentence Transformers y Transformers, además de ofrecer despliegue nativo con vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5) con frontend multimodal para imagen, vídeo y audio; embedding a partir del estado oculto de un token dedicado |
| Parametros totales | 960.586.120 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con escalas FP32 estáticas por tensor (weight-only) en proyecciones FFN gate/up/down; frontend multimedia y pesos protegidos en precisión original; existe versión BF16 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB); también disponible GGUF en repositorio aparte |
| Dimensiones de embedding | 1024 completas; Matryoshka: 64, 128, 256, 512, 1024 |
| Pipeline | feature-extraction |
| Librería | sentence-transformers (Transformers 5.11.0, adaptador Sentence Transformers 5.7.0) |

## Arquitectura y entrenamiento

El modelo es un codificador multimodal de una sola torre: un backbone de lenguaje denso Qwen3.5 procesa secuencias que pueden intercalar texto, imágenes, fotogramas de vídeo y audio, y el embedding se extrae del estado oculto de la última capa asociado a un token `` colocado por defecto al final de la secuencia, tras normalización L2. El soporte de dimensiones Matryoshka permite obtener representaciones de 64 a 1024 dimensiones mediante pooling y normalización nativos, no mediante simple truncado.

La variante FP8 cuantiza únicamente las proyecciones gate, up y down de la FFN del backbone de lenguaje con almacenamiento E4M3FN y escalas FP32 estáticas por tensor; en tiempo de ejecución CUDA se calculan escalas de activación dinámicas y se ejecuta matmul en FP8. El frontend multimedia y los pesos protegidos conservan la precisión del modelo base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card remite al informe técnico (arXiv:2612.15097) para esos datos.

## Capacidades

- Generación de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y vídeo.
- Codificación conjunta de vídeo con su banda sonora mediante el parámetro `use_audio_in_video=True`, o con una pista de audio externa.
- Procesamiento de entradas que intercalan varias modalidades (por ejemplo, imagen con pie de foto pasando `text=` junto a `image=`).
- Embeddings de audio independientes a partir de ficheros como MP3.
- Dimensiones Matryoshka nativas (64, 128, 256, 512, 1024) para adaptar el coste del índice.
- API de recuperación con `encode_query` y `encode_document` en Sentence Transformers, con puntuación por similitud coseno.
- Compatibilidad con Transformers directo mediante `AutoModel` y `AutoProcessor` con `trust_remote_code=True`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-turno; su función es la extracción de características.

## Casos de uso

- Búsqueda multimodal empresarial: indexar un catálogo mixto de documentos, imágenes, vídeos y audios en un único índice vectorial y consultar con texto, imagen o audio, usando la dimensión MRL adecuada (por ejemplo 256) para reducir memoria del índice.
- Búsqueda dentro de vídeo con audio: localizar fragmentos de vídeo por su contenido visual y sonoro pasando `use_audio_in_video=True`, útil en archivos audiovisuales o plataformas de formación.
- Moderación y clasificación de contenido multimedia: generar embeddings de imágenes, vídeos y audios entrantes y compararlos por similitud coseno contra vectores de referencia de contenido prohibido.
- Recuperación aumentada (RAG) sobre documentación visual: indexar capturas de pantalla, presentaciones y PDF renderizados como imágenes junto a texto para que un sistema RAG recupere la evidencia correcta.
- Búsqueda por voz en bases de conocimiento: usar el embedding de audio de una consulta hablada para recuperar pasajes de texto o documentos relevantes sin transcripción intermedia.
- Deduplicación y clustering de activos multimedia: agrupar imágenes, audios o vídeos near-duplicate calculando similitud entre embeddings de 64 o 128 dimensiones para abaratar el proceso.
- Sistemas de recomendación cross-modal: representar ítems de distinta naturaleza (texto, imagen, vídeo) en el mismo espacio para recomendar contenido relacionado a partir de una consulta en cualquier modalidad.

## Benchmarks y rendimiento

La model card incluye una gráfica de resultados en MMEB-v3 por número de parámetros activos, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks detallados (MMEB-v3, recuperación por modalidad) en los datos accesibles.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 1,7 GB en disco; en inferencia se necesita además memoria para activaciones y el frontend multimedia, por lo que se recomienda al menos 8 GB de VRAM para lotes pequeños.
- La GPU debe soportar multiplicación de matrices FP8 en CUDA; sin ese soporte, la ruta FP8 no es viable y conviene usar la versión BF16 o GGUF.
- GPU recomendadas: H100, A100 (con soporte FP8), L40S y GPUs de datacenter con FP8 nativo; en consumer, las arquitecturas Ada o posteriores con soporte FP8 en CUDA.
- Despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0, vLLM y SGLang con configuración nativa documentada en el repositorio de GitHub; también existe variante GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-FP8 | 960,6 M | no disponible | texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face (FP8, BF16, GGUF) |
| WeMM-Embedding-Omni-0.9B (BF16) | 960,6 M | no disponible | texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-0.9B-GGUF | 960,6 M | no disponible | texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores de otras familias en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo exclusivamente de extracción de características: no genera texto ni mantiene conversaciones, por lo que no sirve para tareas generativas o de agentes.
- La ruta FP8 requiere hardware CUDA con soporte de matmul FP8; en GPUs sin esa capacidad hay que recurrir al checkpoint BF16 o GGUF.
- El adaptador de Sentence Transformers procesa cada entrada de forma individual para calcular su escala de activación dinámica, lo que puede limitar el throughput en lotes grandes.
- No se especifican los idiomas soportados ni el contexto máximo, lo que impide garantizar cobertura multilingüe o secuencias largas sin validación previa.
- Riesgo de sesgos y alucinaciones en la recuperación: al ser un modelo de similitud, puede devolver resultados espurios en dominios alejados de sus datos de entrenamiento; conviene evaluar con MMEB-v3 en el dominio propio.
- Aunque la licencia es Apache 2.0, el uso de `trust_remote_code=True` implica ejecutar código del repositorio; auditar antes de desplegar en producción.
- El número de descargas y likes del repositorio es cero en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Versión GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Informe técnico (arXiv): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv): https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents
