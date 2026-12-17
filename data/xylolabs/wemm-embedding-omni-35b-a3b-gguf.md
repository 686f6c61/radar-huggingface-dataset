# Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B-GGUF es una cuantización en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de extracción de características (pipeline feature-extraction) que genera representaciones vectoriales densas a partir de texto e imágenes, con soporte de Matryoshka Representation Learning (MRL) para truncar las dimensiones del embedding entre 64 y 4096 sin reentrenamiento.

El modelo base tiene 34.151.555.712 parámetros totales (~34,15 mil millones), lo que corresponde a una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parámetros activos, según indica el sufijo A3B del nombre. Esta cuantización GGUF incluye además el fichero mmproj en F16 (0,90 GB) para entradas de imagen; el procesamiento de audio no está incluido y requiere el runtime original de WeMM-Embedding.

Su relevancia radica en que permite ejecutar un modelo de embeddings multimodales de gran tamaño en entornos con memoria limitada mediante cuantización de 3 a 4,5 bits por peso, manteniendo una similitud coseno respecto a BF16 superior a 0,99 en configuraciones Q4_K_M-XL e IQ4_XS, y con soporte de pooling Matryoshka para ajustar el coste de almacenamiento y búsqueda vectorial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parámetros totales | 34.151.555.712 (~34,15 mil millones) |
| Parámetros activos | ~3 mil millones (inferido del sufijo A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea -c 8192, pero no se especifica el máximo del modelo) |
| Tipos de cuantización | Q4_K_M-XL, IQ4_XS, Q3_K_M (GGUF); mmproj en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF F16 para imagen |
| Dimensión de embedding | 64 a 4096 (MRL, truncable) |
| Token de embedding | `` (ID 248077) |
| Tamaño del repo | 59,0 GB |
| Descargas | 2.072 |

## Arquitectura y entrenamiento

El modelo base tencent/WeMM-Embedding-Omni-35B-A3B es un modelo de embeddings multimodales con arquitectura MoE de aproximadamente 34 mil millones de parámetros totales y unos 3 mil millones activos por token. La cuantización GGUF preserva la estructura MoE y emplea imatrix (matriz de importancia) para calibrar la cuantización, lo que explica la alta fidelidad de similitud coseno frente a BF16 incluso en cuantizaciones por debajo de 4,5 bits por peso.

El modelo implementa Matryoshka Representation Learning (MRL), que permite truncar el vector de embedding a dimensiones menores (64, 256, 2048, 4096) manteniendo la coherencia semántica. El script `wemm_embed.py` incluido en el repo lee el estado oculto del token `` (ID 248077), recorta a la dimensión solicitada, convierte a BF16 y normaliza L2 en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto con dimensiones truncables de 64 a 4096 (MRL).
- Generación de embeddings de imagen mediante el fichero mmproj F16 (0,90 GB).
- Procesamiento multimodal conjunto texto-imagen para búsqueda y recuperación.
- Soporte de pooling de tipo "last" sobre el token ``.
- Compatibilidad con llama.cpp y llama-server (`--embeddings --pooling last`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No incluye capacidad de audio (requiere el runtime original de WeMM-Embedding).
- No es un modelo generativo: su pipeline es feature-extraction, no chat ni tool calling.

## Casos de uso

- Búsqueda semántica multimodal: indexar documentos e imágenes en una base vectorial y recuperar resultados relevantes combinando consultas de texto e imagen, gracias a que el modelo produce embeddings en el mismo espacio para ambas modalidades.
- Recuperación aumentada (RAG) con imágenes: generar embeddings de fragmentos de texto e ilustraciones de documentación técnica para que un sistema RAG recupere tanto pasajes como figuras relevantes.
- Clasificación y clustering de contenido visual: agrupar grandes colecciones de imágenes por similitud semántica usando embeddings de 256 o 64 dimensiones para reducir el coste de almacenamiento y la latencia de búsqueda.
- Detección de duplicados y near-duplicates: comparar embeddings de 64 dimensiones con similitud coseno para deduplicar catálogos de productos o archivos multimedia.
- Búsqueda de evidencias en dominios científicos: el benchmark SciFact (nDCG@10 de 0,8402 en Q4_K_M-XL) demuestra su idoneidad para recuperación de literatura científica y verificación de afirmaciones.
- Sistemas de recomendación basados en contenido: representar ítems (texto e imagen) como vectores y calcular similitud para recomendaciones personalizadas sin necesidad de un modelo generativo.
- Moderación y filtrado semántico: comparar embeddings de publicaciones contra vectores de referencia de contenido no deseado para filtrar a escala.

## Benchmarks y rendimiento

Similitud coseno media frente a BF16 en 2.170 textos (dimensiones 4096, 256 y 64) y SciFact (300 consultas), según la model card:

| Cuantización | Tamaño (bytes) | Cosine 2048 | Cosine 256 | Cosine 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M-XL | 22.662.696.864 | 0,99723 | 0,99787 | 0,99851 | 0,8402 | 0,9567 |
| IQ4_XS | 18.458.193.824 | 0,99109 | 0,99295 | 0,99518 | 0,8339 | 0,9500 |
| Q3_K_M | 16.545.830.816 | 0,97760 | 0,98294 | 0,98804 | 0,8363 | 0,9533 |

La model card advierte que las cuantizaciones por debajo de 4,5 bits por peso están pensadas para entornos con memoria limitada. No se han publicado resultados de benchmarks del modelo base frente a otros modelos de embeddings en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22,7 GB para Q4_K_M-XL, 18,5 GB para IQ4_XS y 16,5 GB para Q3_K_M, más ~0,9 GB del mmproj F16 si se procesan imágenes.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q4_K_M-XL con contexto amplio; RTX 4090 (24 GB) puede alojar Q4_K_M-XL de forma ajustada o IQ4_XS con holgura.
- Consumer GPU: IQ4_XS (18,5 GB) y Q3_K_M (16,5 GB) caben en GPUs de 24 GB como RTX 4090 o RTX 3090; Q3_K_M podría ejecutarse parcialmente en GPUs de 16 GB con offload a CPU.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling last -ngl 99`), scripts propios con `wemm_embed.py`; no se menciona soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo de uso emplea contexto de 8192 tokens y descarga todas las capas en GPU (`-ngl 99`).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio modelo base tencent/WeMM-Embedding-Omni-35B-A3B en BF16 sería la alternativa de mayor fidelidad (sin pérdida de cuantización) pero con un requisito de memoria de aproximadamente 68 GB para los pesos en BF16, frente a los 16,5-22,7 GB de las cuantizaciones GGUF.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-GGUF (Q4_K_M-XL) | ~34,15 B (MoE) | No disponible | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-Omni-35B-A3B (BF16) | ~34,15 B (MoE) | No disponible | Apache-2.0 | safetensors (presumible) |
| Otros modelos de embeddings multimodales | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No incluye soporte de audio: el procesamiento de audio requiere el runtime original de WeMM-Embedding, no incluido en esta cuantización.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M) degradan la similitud coseno (0,991 y 0,978 en 2048 dimensiones respectivamente) y pueden afectar a tareas de recuperación sensibles.
- El script `wemm_embed.py` depende de leer el estado oculto del token `` (ID 248077) y de normalizar en BF16; cualquier desviación en el pipeline (pooling, token o normalización) altera los embeddings.
- Para pasar imágenes a llama-server es necesario definir la variable de entorno `LLAMA_MEDIA_MARKER='<__media__>'`.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de entrenamiento.
- Riesgo de alucinación no aplicable directamente (modelo de embeddings, no generativo), pero la calidad de recuperación depende de la distribución de los datos de entrenamiento del modelo base.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia; revisar `LICENSE` y `NOTICE` del repositorio.
- El tamaño del repo (59,0 GB) incluye múltiples cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/MANIFEST
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
