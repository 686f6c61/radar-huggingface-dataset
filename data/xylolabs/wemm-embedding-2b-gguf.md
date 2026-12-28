# Xylolabs/WeMM-Embedding-2B-GGUF

## Resumen
WeMM-Embedding-2B-GGUF son los pesos en formato GGUF del modelo multimodal de embeddings tencent/WeMM-Embedding-2B, cuantizados y publicados por Xylolabs. Incorpora un proyector multimodal (mmproj) para codificar imágenes y una ADAPTACIÓN de cálculo de embeddings mediante Matryoshka Representation Learning (MRL), que permite truncar el vector a dimensiones de 64, 128, 256, 512, 1024 o 2048.

El modelo está orientado a tareas de extracción de rasgos y retrieval multimodal: recuperación texto-texto, texto-imagen e imagen-texto con un único espacio de representaciones. Es relevante para desarrolladores que despliegan búsqueda semántica o RAG sobre hardware modesto, ya que la versión Q8_0 ocupa unos 2 GB y cabe en una GPU de 8 GB con contexto de 32k. Con 1.881.329.472 parámetros y licencia Apache-2.0, puede integrarse en pipelines de producción sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/WeMM-Embedding-2B; cuantización GGUF para llama.cpp) |
| Parametros totales | 1.881.329.472 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | hasta 32k segun el autor (ejemplo de despliegue con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q2_K (quantizada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (más mmproj F16 para imágenes) |

## Arquitectura y entrenamiento
La ficha no documenta la arquitectura interna del modelo base ni los datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Sí se especifica que la cuantización se ha realizado con imatrix y que se incluye `WeMM-Embedding-2B-mmproj-F16.gguf` (0,67 GB) para la torre visual, lo que permite codificar imágenes junto con texto.

La característica técnica destacada es el soporte MRL: el script `wemm_embed.py` extrae el token ``, aplica normalización en BF16 y permite truncar la salida a 64, 128, 256, 512, 1024 o 2048 dimensiones. El modelo se usa con `--embeddings --pooling last` en llama.cpp. No se documenta decodificación especulativa ni atención lineal.

## Capacidades
- Generación de embeddings de texto con salida configurable en 64, 128, 256, 512, 1024 o 2048 dimensiones (MRL).
- Embeddings multimodales: codificación de imágenes mediante el mmproj incluido, con soporte de retrieval imagen-texto y texto-imagen.
- Búsqueda semántica y recuperación de documentos en el mismo espacio vectorial para texto e imagen.
- Integración con llama.cpp como servidor de embeddings (`llama-server --embeddings`).
- Extracción de rasgos (`pipeline: feature-extraction`).
- Soporte de marcador de media (`LLAMA_MEDIA_MARKER='<__media__>'`) para entradas con imagen.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas del repositorio).

## Casos de uso
- Búsqueda semántica sobre corpus documentales: generar embeddings de chunks con dimensión reducida (256 o 128) para ahorrar memoria en el índice y reducir latencia en consultas de producción.
- RAG multimodal: indexar documentos e imágenes en un mismo espacio y recuperar fragmentos relevantes para un LLM generador.
- Clasificación y deduplicación de contenido: usar los embeddings a 64 dimensiones como entrada de clasificadores ligeros o para agrupar documentos e imágenes similares.
- Búsqueda visual en catálogos: indexar fotografías de producto con el mmproj y recuperar por descripción textual (el autor reporta I2C R@1 del 94,0 % y C2I R@1 del 93,7 % en Flickr30k en Q8_0).
- Recuperación scientific/QA: uso para localizar pasajes relevantes en bases de conocimiento; el autor evalúa con SciFact (nDCG@10 0,6504 y Recall@10 0,7998 en Q8_0-XL).
- Despliegue en edge o memoria limitada: la versión Q2_K (~1 GB) permite ejecutar el modelo en dispositivos con poca memoria sacrificando fidelidad frente al BF16.
- Servicio de embeddings as a service: exponer `llama-server` como API interna para que múltiples aplicaciones generen vectores de texto e imagen.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card del repositorio GGUF:

| Cuantizacion | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 2.732.171.424 | 0,99988 | 0,99992 | 0,99994 | 0,6504 | 0,7998 |
| Q8_0 | 2.011.480.224 | 0,99965 | 0,99977 | 0,99986 | 0,6476 | 0,7898 |
| Q6_K | 1.555.978.816 | 0,99878 | 0,99919 | 0,99953 | 0,6609 | 0,8051 |
| Q5_K_M | 1.410.709.056 | 0,99730 | 0,99823 | 0,99892 | 0,6536 | 0,7964 |
| Q2_K | 968.130.112 | 0,90717 | 0,93687 | 0,96059 | 0,6454 | 0,7974 |

Las métricas de coseno son la similitud media frente a BF16 sobre 2.170 textos a 2048, 256 y 64 dimensiones; SciFact usa 300 queries. Para 300 imágenes de Flickr30k con Q8_0 y mmproj F16, el coseno medio frente a BF16 es 0,99805 (I2C R@1 94,0 %, C2I R@1 93,7 %).

## Requisitos de hardware
- Q8_0 ocupa alrededor de 2 GB y, según el autor, cabe en una GPU de 8 GB con contexto de 32k. Hay que añadir ~0,67 GB si se usa el mmproj F16.
- Q8_0-XL (~2,7 GB) y Q6_K (~1,56 GB) requieren más memoria, pero caben en GPUs de 8-12 GB.
- Q5_K_M (~1,4 GB) y Q2_K (~0,97 GB) están pensadas para GPUs de 4-8 GB o entornos con memoria muy limitada.
- No se especifican GPUs recomanedadas por modelo; el despliegue del autor usa `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last`) y el script `wemm_embed.py` para extracción con MRL.
- Latencia y throughput no están documentados en la información disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-2B-GGUF | 1.881.329.472 | hasta 32k segun autor | Apache-2.0 | GGUF, llama.cpp |
| tencent/WeMM-Embedding-2B | no disponible | no disponible | Apache-2.0 | Hugging Face (base) |

No se han documentado en la información disponible otros modelos comparables de la misma categoría o tamaño.

## Limitaciones y advertencias
- La cuantización Q2_K reduce sustancialmente la fidelidad: coseno de 0,907 frente a BF16 a 2048 dimensiones (frente a 0,999 en Q8_0). El autor la recomienda solo para entornos con memoria limitada y por debajo de 4,5 bpw.
- Los benchmarks se limitan a SciFact, Flickr30k y similitud de coseno frente a BF16; no hay evaluación en MMLU u otras tareas estándar.
- No se documentan sesgos, cobertura idiomática ni datos de entrenamiento, por lo que no es posible evaluar sesgos con la información disponible.
- Riesgo de alucinación no aplica de forma directa al tratarse de un modelo de embeddings, pero la calidad de recuperación depende de los datos y de la dimensión elegida.
- La licencia Apache-2.0 permite uso comercial, pero se deben respetar los avisos del archivo NOTICE y LICENSE del repositorio.
- La extracción correcta de embeddings MRL depende de aplicar `wemm_embed.py` con normalización BF16; usar otro pipeline de pooling puede degradar la calidad.
- No se ha documentado el idioma; la calidad en castellano no está verificada en la información proporcionada.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Guía de ejecución model zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release binario llama.cpp b13072: https://github.com/ggml-org/llama.cpp/releases/download/b13072/llama-b13072-bin-ubuntu-x64.tar.gz
- BENCHMARKS.md, accuracy.csv y MANIFEST: en el propio repositorio de Hugging Face
