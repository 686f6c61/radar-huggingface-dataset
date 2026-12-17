# Xylolabs/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es una conversión a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-3B, realizada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por Tencent, genera representaciones vectoriales (embeddings) de textos e imágenes, con soporte para Matryoshka Representation Learning (MRL), lo que permite truncar el vector de salida a dimensiones variables (de 64 a 4096) sin reentrenar.

La relevancia de esta versión GGUF radica en que permite ejecutar un modelo de embeddings multimodal de aproximadamente 1.880 millones de parámetros en hardware de consumo mediante cuantización, con resultados de similitud coseno superiores a 0,999 frente al modelo BF16 original en las cuantizaciones Q8_0. Incluye un proyector multimodal separado (mmproj-F16.gguf, 0,67 GB) para entradas de imagen, aunque el audio no está soportado en esta conversión.

El repositorio ocupa 13,7 GB e incluye múltiples cuantizaciones (Q2_K hasta Q8_0-XXL), scripts auxiliares (wemm_embed.py) para el pooling de prefijos MRL y datos de precisión comparada frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Matryoshka Representation Learning (MRL); detalles internos no disponibles |
| Parametros totales | 1.881.329.472 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `-c 8192` |
| Tipos de cuantizacion | Q2_K, Q5_K_M, Q6_K, Q4_K_M-XL, Q8_0, Q8_0-XL, Q8_0-XXL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16.gguf separado para imagen) |

## Arquitectura y entrenamiento

La model card de esta conversión no documenta la arquitectura interna del modelo base ni los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se indica es que el modelo emplea Matryoshka Representation Learning (MRL), técnica que entrena los embeddings para que las primeras dimensiones del vector sean informativas por sí solas, permitiendo truncar la salida a 64, 256, 2048 o 4096 dimensiones según necesidades de almacenamiento y velocidad de búsqueda.

La conversión GGUF se ha realizado con cuantización asistida por imatrix (etiqueta `imatrix` en el repositorio). El script `wemm_embed.py` extrae el estado oculto del token final `` (ID 248077), lo recorta a la dimensión solicitada, lo convierte a BF16 y lo normaliza L2 en BF16. Para imágenes se requiere cargar el proyector `WeMM-Embedding-Omni-3B-mmproj-F16.gguf` y definir la variable `LLAMA_MEDIA_MARKER='<__media__>'` al pasar imágenes a llama-server.

## Capacidades

- Generación de embeddings de texto con dimensiones truncables (MRL) entre 64 y 4096.
- Generación de embeddings de imagen mediante el proyector multimodal incluido.
- Búsqueda y recuperación multimodal (texto-imagen, imagen-imagen, texto-texto).
- Compatible con llama.cpp (llama-server con `--embeddings --pooling last`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Evaluación de similitud semántica (SciFact) y recuperación de documentos.
- Soporte de audio: no incluido en esta conversión (requiere el runtime upstream de WeMM-Embedding).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en bases de datos vectoriales: el modelo genera embeddings de 256 o 64 dimensiones (MRL) que reducen el coste de almacenamiento e índice en un 85-98 % respecto a 4096 dimensiones, con pérdida de precisión mínima (coseno > 0,999 en Q8_0).
- Recuperación aumentada (RAG) sobre documentación técnica: al soportar 8192 tokens de contexto configurados, puede indexar fragmentos largos de documentación y recuperar pasajes relevantes para un LLM generativo.
- Búsqueda multimodal texto-imagen: cargando el mmproj-F16.gguf, permite consultas como "fotos con personas hablando" sobre un archivo de imágenes, útil en gestión de activos digitales.
- Filtrado y deduplicación de datasets: comparar embeddings de textos o imágenes para detectar duplicados o near-duplicates en pipelines de curación de datos.
- Clasificación y clustering por similitud: agrupar tickets de soporte, reseñas o imágenes por temática usando distancia coseno sobre los embeddings normalizados.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (968 MB) permite ejecutar el modelo en máquinas sin GPU dedicada o con poca RAM, a costa de una caída notable de precisión (coseno ~0,92).
- Verificación de recuperación científica (SciFact): con nDCG@10 de ~0,798 en Q8_0, es adecuado para sistemas de búsqueda de evidencia en dominios científicos.

## Benchmarks y rendimiento

Métricas de la model card: similitud coseno media frente a BF16 sobre 2.170 textos (dimensiones 4096, 256 y 64) y SciFact (300 consultas).

| Cuantizacion | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XXL | 2.732.171.392 | 0,99988 | 0,99991 | 0,99994 | 0,7976 | 0,9103 |
| Xylolabs Q8_0-XL | 2.449.055.872 | 0,99982 | 0,99987 | 0,99991 | 0,7987 | 0,9110 |
| Xylolabs Q8_0 | 2.011.480.192 | 0,99964 | 0,99973 | 0,99983 | 0,7974 | 0,9110 |
| Xylolabs Q4_K_M-XL | 1.911.952.928 | 0,99611 | 0,99697 | 0,99803 | 0,7974 | 0,9077 |
| Xylolabs Q6_K | 1.555.978.784 | 0,99882 | 0,99914 | 0,99945 | 0,7942 | 0,9097 |
| Xylolabs Q5_K_M | 1.410.709.024 | 0,99732 | 0,99803 | 0,99875 | 0,7988 | 0,9097 |
| Xylolabs Q2_K | 968.130.080 | 0,91915 | 0,93684 | 0,95775 | 0,7591 | 0,8819 |

Nota de la model card: las cuantizaciones por debajo de 4,5 bpw están pensadas para entornos con memoria limitada. No se han publicado resultados de benchmarks comparativos con otros modelos de embeddings en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1 GB (Q2_K, 968 MB) y ~2,7 GB (Q8_0-XXL) para los pesos; añadir ~0,67 GB del proyector mmproj-F16 si se procesan imágenes y el overhead de contexto KV (no cuantificado en la ficha).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para Q8_0 con imágenes; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; Q2_K y Q5_K_M funcionan incluso en equipos solo-CPU con 2-4 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling last`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros). Compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B-GGUF (este) | 1,88 B | no disponible (ejemplo con 8192) | GGUF | Apache-2.0 | Embeddings multimodales texto+imagen, MRL 64-4096, sin audio |
| tencent/WeMM-Embedding-Omni-3B (upstream) | 1,88 B | no disponible | safetensors (BF16) | Apache-2.0 | Modelo base completo, incluye audio con runtime propio |
| BGE-M3 | ~0,57 B | 8192 | safetensors, GGUF | MIT | Solo texto, multilingüe, embeddings densos y sparse |
| jina-embeddings-v3 | ~0,57 B | 8192 | safetensors | CC BY-NC 4.0 | Solo texto, MRL, licencia no comercial |

La ventaja diferencial de este modelo frente a alternativas de solo texto es el soporte multimodal texto-imagen en un único espacio de embeddings con MRL. Frente al upstream de Tencent, esta versión GGUF sacrifica el audio a cambio de ejecución en llama.cpp con cuantizaciones de 1-2,7 GB.

## Limitaciones y advertencias

- No soporta audio: la model card indica explícitamente que el audio requiere el runtime upstream de WeMM-Embedding.
- La cuantización Q2_K degrada notablemente la precisión (coseno ~0,92 frente a BF16); no recomendada para producción sensible a la calidad.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de falsos positivos/negativos en recuperación semántica en dominios muy especializados.
- Sesgos del modelo base no documentados en la ficha.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el NOTICE y las condiciones del modelo base de Tencent.
- El uso con imágenes requiere configurar `LLAMA_MEDIA_MARKER='<__media__>'` y cargar el mmproj; omitirlo produce errores o embeddings incorrectos.
- El pooling debe ser `last` con `--pooling last`; otros modos de pooling no están validados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/accuracy.csv
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
