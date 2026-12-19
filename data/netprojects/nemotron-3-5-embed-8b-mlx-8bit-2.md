# netprojects/Nemotron-3.5-Embed-8B-MLX-8bit

## Resumen

Nemotron-3.5-Embed-8B-MLX-8bit es una conversión a formato MLX del modelo de embeddings NVIDIA Nemotron-3.5-Embed-8B-BF16, realizada por NetProjects para ejecutarse en Apple Silicon. Se trata de un modelo de recuperación multimodal que proyecta consultas de texto y documentos (texto o imágenes de página) en un mismo espacio vectorial, lo que permite búsqueda semántica sobre corpus mixtos texto-imagen.

La conversión cuantiza la torre de lenguaje a 8 bits con cuantización afín y grupo de tamaño 64, mientras mantiene en bf16 el codificador de visión, el proyector, las normas y el pooling/normalización L2 en float32. El resultado pesa 8,7 GB y conserva prácticamente la misma salida que el modelo original en float32 (coseno mínimo de 0,9990 en imágenes de página y 0,9998 en documentos largos). Soporta vectores Matryoshka (dimensiones reducidas como 1024 o 512) y una ventana de hasta 32.768 tokens.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo de embeddings de 8B con capacidad multimodal (texto + imagen de página) y calidad de recuperación equiparable a la versión original de NVIDIA, sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Mistral3 + codificador de visión y proyector); modelo de embeddings con pooling y normalización L2 |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 8-bit afín con grupo de 64 en la torre de lenguaje; bf16 en visión, proyector y normas; float32 en pooling y normalización L2 |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW License Agreement 1.1 (licencia `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Tamaño del repositorio | 9,3 GB (build de 8,7 GB según la model card) |
| Modelo base | nvidia/Nemotron-3.5-Embed-8B-BF16 (revisión `781e779ee4ca9c2d2a4f38321993556baeab49a1`) |
| Pipeline | feature-extraction |
| Plataforma objetivo | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión y formato, no un entrenamiento nuevo. La arquitectura subyacente es la de Nemotron-3.5-Embed-8B de NVIDIA, construida sobre mistralai/Ministral-3-8B-Instruct-2512-BF16 (Apache-2.0), con una torre de lenguaje tipo transformer Mistral3 y un codificador de visión con proyector que permite procesar imágenes de página junto con texto. La salida se obtiene mediante mean pooling y normalización L2 calculados en float32.

La conversión de NetProjects aplica cuantización afín de 8 bits con grupo de 64 únicamente a la torre de lenguaje, dejando el codificador de visión y el proyector en bf16 para preservar la fidelidad en la parte multimodal. La tokenización es idéntica a la del original en todas las entradas probadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no están disponibles en la información proporcionada.

Una innovación destacable es el soporte de Matryoshka Representation Learning, que permite truncar los vectores de embedding a dimensiones menores (1024, 512) con una degradación controlada del rendimiento, y la capacidad de procesar hasta una imagen por documento dentro de la misma ventana de 32.768 tokens.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline feature-extraction).
- Embeddings multimodales: procesa texto y una imagen de página por documento en el mismo espacio vectorial.
- Recuperación texto-a-imagen de página (page-image retrieval) y texto-a-texto.
- Vectores Matryoshka: truncado a dimensiones reducidas (por ejemplo 1024 o 512) para ahorrar almacenamiento.
- Normalización L2 de los vectores, lista para similitud coseno.
- Soporte de consultas con prefijo `query:` y documentos con prefijo `passage:` mediante la plantilla de chat de NVIDIA.
- Servidor local con endpoints estilo OpenAI (`/v1/embeddings`) y estilo Cohere/Jina (`/v1/rerank`), con imágenes en data URL o base64.
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: indexar manuales y páginas escaneadas y recuperar fragmentos relevantes mediante similitud coseno entre la consulta y los vectores de documento, aprovechando la ventana de 32.768 tokens para documentos largos.
- Recuperación sobre corpus de páginas de PDF: usar la capacidad multimodal para embeber imágenes de página (por ejemplo, informes con gráficos) y recuperarlas con consultas de texto, como demuestra el resultado en ViDoRe v3.
- Reranking de resultados de búsqueda: desplegar el servidor local con el endpoint `/v1/rerank` para reordenar candidatos recuperados por un buscador léxico o vectorial previo.
- Asistente de búsqueda local en Mac para desarrolladores: ejecutar el modelo en Apple Silicon sin GPU dedicada para consultar bases de conocimiento internas con privacidad total.
- Sistemas de recomendación de contenido: generar embeddings de artículos y consultas y calcular similitud para sugerir documentos relacionados.
- Clasificación y deduplicación semántica: agrupar documentos o páginas por similitud vectorial usando los vectores normalizados.
- Búsqueda sobre literatura científica: el rendimiento medido en SciFact (nDCG@10 de 0,9135) lo hace adecuado para recuperación de abstracts y artículos.

## Benchmarks y rendimiento

Resultados medidos por el autor de la conversión frente al código de transformers de NVIDIA en float32:

| Prueba | Entradas | Coseno a NVIDIA (min / media) | Mismo top-1 | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact (consultas y abstracts) | 200 | 0,9997 / 0,9998 | 40/40 | 0,99 |
| Documentos largos (4K+ tokens) e imágenes de página | 52 (3 largos, 8 imagen) | 0,9990 / 0,9998 | 10/10 | 0,95 |

Recuperación de imágenes de página, ViDoRe v3 Computer Science (inglés), nDCG@10:

| Configuración | nDCG@10 | Recall@100 |
|---|---|---|
| Esta build | 0,7730 | 0,9776 |
| Puntuación publicada por NVIDIA (MTEB, modelo original) | 0,7736 | no disponible |
| Esta build, vectores Matryoshka de 1024-d | 0,7459 | no disponible |
| Esta build, vectores Matryoshka de 512-d | 0,6688 | no disponible |

Recuperación de texto, SciFact (BEIR), primeras 100 consultas de test: nDCG@10 de 0,9135 (el original con el mismo código: 0,9134).

Velocidad (texto), documentos por segundo:

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 5,97 | 3.019 | 8,82 GB |
| 506 | 16 | 5,05 | 2.553 | 9,73 GB |
| 506 | 64 | 5,1 | 2.579 | 12,56 GB |
| 4090 | 1 | 0,56 | 2.288 | 9,44 GB |
| 4090 | 16 | 0,55 | 2.242 | 16,76 GB |
| 4090 | 64 | 0,55 | 2.254 | 41,69 GB |

## Requisitos de hardware

- Memoria pico en inferencia: entre 8,82 GB (batch 1, textos de 506 tokens) y 12,56 GB (batch 64) para texto; hasta 41,69 GB con batch 64 y entradas de 4090 tokens.
- Tamaño en disco del build: 8,7 GB (repositorio de 9,3 GB).
- Plataforma objetivo: Apple Silicon con MLX; probado en Apple M5 Max con 128 GB de memoria unificada.
- Cabe en Mac con memoria unificada de 16 GB o superior para uso con batch pequeño; para batches grandes o documentos muy largos se recomienda 32 GB o más.
- No está pensado para GPUs NVIDIA: la librería es MLX, específica de Apple Silicon.
- Despliegue: paquete `nemotron-retrieval-mlx` (instalable desde el repositorio de GitHub) y servidor local con `python -m nemotron_mlx.server` que expone `/v1/embeddings` y `/v1/rerank`.
- Throughput medido: aproximadamente 5-6 documentos/s con textos de 506 tokens en el equipo de pruebas; 0,55-0,56 documentos/s con entradas de 4090 tokens.
- No se dispone de datos de latencia para otros equipos Apple Silicon distintos del M5 Max usado en las pruebas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-MLX-8bit (esta build) | no disponible (base de 8B) | 32.768 tokens | Sí (texto + imagen de página) | OpenMDW 1.1 | MLX 8-bit, Apple Silicon |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8B (según nombre) | 32.768 tokens | Sí | OpenMDW 1.1 | safetensors bf16, transformers |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base del modelo) | 8B | no disponible | No (modelo de instrucciones) | Apache-2.0 | safetensors bf16 |

No se dispone de datos de benchmarks de otros modelos de embeddings comparables en la información proporcionada; la comparación se limita a las variantes del mismo modelo y su base.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); el rendimiento en otros idiomas no está garantizado.
- Es un modelo de embeddings, no generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- La cuantización a 8 bits introduce una pequeña degradación respecto al original en float32 (coseno mínimo de 0,9990 en imágenes de página), aunque el impacto en recuperación es mínimo en las pruebas publicadas.
- Los vectores Matryoshka de 512-d reducen el nDCG@10 de 0,7730 a 0,6688 en ViDoRe v3; usar dimensiones reducidas implica un compromiso de calidad.
- Procesa como máximo una imagen por documento; no admite múltiples imágenes en una misma entrada.
- La licencia OpenMDW 1.1 es una licencia "other" con términos propios; conviene revisar el archivo LICENSE antes de uso comercial.
- El modelo base deriva de Ministral-3-8B-Instruct-2512-BF16 (Apache-2.0); el aviso NOTICE del repositorio detalla las atribuciones.
- Esta build está orientada exclusivamente a Apple Silicon (MLX); no es ejecutable directamente con vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene pocas descargas (140) y 0 likes en el momento de la consulta; es una conversión de terceros no afiliada a NVIDIA.
- Como todo modelo de embeddings, puede heredar sesgos del corpus de entrenamiento del modelo base; no se dispone de información específica sobre sesgos medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Repositorio de código: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Colección de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
