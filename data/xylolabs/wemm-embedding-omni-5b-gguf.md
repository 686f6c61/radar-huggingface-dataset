# Xylolabs/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B-GGUF es una cuantización en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-5B, publicada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por Tencent, genera representaciones vectoriales (embeddings) a partir de texto e imágenes, orientadas a tareas de recuperación y búsqueda semántica multimodal. Esta versión GGUF traslada ese pipeline a entornos donde llama.cpp es la infraestructura de inferencia, con un proyector de visión separado en F16.

El modelo cuenta con 4.205.131.776 parámetros de pesos completos y un repositorio de 24,2 GB que incluye múltiples cuantizaciones (Q8_0-XL, Q4_K_M-XL, Q8_0, Q6_K, Q5_K_M y Q3_K_M) más el archivo mmproj de 0,67 GB para entradas de imagen. Soporta Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones de 64 a 4096 sin reentrenar, y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que ofrece embeddings multimodales (texto e imagen) ejecutables en llama.cpp con cuantizaciones de 4 a 8 bits que mantienen una similitud coseno superior a 0,996 frente al modelo BF16 original, lo que facilita el despliegue en hardware con recursos limitados sin sacrificar calidad de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: tencent/WeMM-Embedding-Omni-5B); no se detalla en la informacion disponible |
| Parametros totales | 4.205.131.776 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q4_K_M-XL, Q8_0, Q6_K, Q5_K_M, Q3_K_M; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/WeMM-Embedding-Omni-5B ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se documenta es que se trata de un modelo de embeddings multimodales con soporte de Matryoshka Representation Learning (MRL), que permite obtener representaciones de dimensión variable (de 64 a 4096) a partir de un único modelo.

La cuantización de Xylolabs emplea imatrix (según las etiquetas del repositorio) y mantiene el proyector de visión en F16 de forma deliberada: la cuantización Q8_0 del proyector introduce deriva en las activaciones visuales por token que perjudica la recuperación cross-modal. El script `wemm_embed.py` lee el estado oculto crudo del token `` final (ID 248077), recorta a la dimensión solicitada, convierte a BF16 y normaliza L2 en BF16.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda.
- Generación de embeddings de imagen para recuperación cross-modal (texto-imagen e imagen-imagen).
- Soporte de Matryoshka Representation Learning: truncado de dimensiones de 64 a 4096.
- Pooling de prefijo BF16 mediante `wemm_embed.py`.
- Compatible con llama.cpp (`llama-server` con `--embeddings --pooling last`).
- Soporte de endpoints compatibles (etiqueta `endpoints_compatible`).
- No incluye soporte de audio en esta versión GGUF: el audio requiere el runtime upstream de WeMM-Embedding.
- No es un modelo generativo: la tarea es feature-extraction, no chat ni razonamiento.

## Casos de uso

- Búsqueda semántica de documentos: indexar corpus de texto con embeddings de 256 o 512 dimensiones (MRL) y recuperar por similitud coseno, reduciendo el coste de almacenamiento del índice vectorial.
- Recuperación multimodal texto-imagen: usar el proyector F16 para generar embeddings de imágenes y consultar con texto (por ejemplo, "Which recording contains people talking?"), adecuado para catálogos visuales o archivos multimedia.
- RAG sobre documentación técnica: integrar el modelo en un pipeline de generación aumentada con recuperación, usando la dimensión 256 para equilibrar calidad y latencia en bases vectoriales.
- Clasificación y deduplicación de contenido: comparar embeddings de 64 dimensiones para detectar duplicados o agrupar documentos por similitud con bajo coste computacional.
- Verificación de afirmaciones científicas: el benchmark SciFact (nDCG@10 de 0,819 con Q8_0-XL) indica que el modelo es apto para recuperación de evidencia en dominios científicos.
- Despliegue en entornos con memoria limitada: la cuantización Q3_K_M (2,26 GB) permite ejecutar el modelo en GPUs de consumo manteniendo una similitud coseno de 0,978-0,989 frente a BF16.
- Búsqueda visual en aplicaciones de escritorio: al funcionar sobre llama.cpp, puede integrarse en aplicaciones locales sin depender de APIs en la nube.

## Benchmarks y rendimiento

Datos de similitud coseno media frente a BF16 (2.170 textos en dimensiones 4096, 256 y 64) y SciFact (300 consultas):

| Cuantizacion | Tamano (bytes) | Cosine 2560 | Cosine 256 | Cosine 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 5.704.395.232 | 0,99984 | 0,99985 | 0,99985 | 0,8190 | 0,9260 |
| Xylolabs Q4_K_M-XL | 4.515.445.952 | 0,99699 | 0,99768 | 0,99832 | 0,8164 | 0,9293 |
| Xylolabs Q8_0 | 4.481.739.232 | 0,99969 | 0,99974 | 0,99978 | 0,8191 | 0,9249 |
| Xylolabs Q6_K | 3.463.541.952 | 0,99918 | 0,99940 | 0,99955 | 0,8209 | 0,9327 |
| Xylolabs Q5_K_M | 3.074.473.152 | 0,99815 | 0,99864 | 0,99901 | 0,8184 | 0,9293 |
| Xylolabs Q3_K_M | 2.261.550.272 | 0,97806 | 0,98391 | 0,98894 | 0,8124 | 0,9249 |

La model card indica que las cuantizaciones por debajo de 4,5 bpw están pensadas para entornos con memoria limitada. No se publican resultados de benchmarks del modelo base original en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,26 GB (Q3_K_M) y 5,70 GB (Q8_0-XL) para los pesos, más 0,67 GB del proyector de visión en F16 y el overhead de contexto (ventana de 8192 tokens).
- GPU recomendadas: no se especifican en la informacion disponible; por tamaño, cuantizaciones Q3_K_M y Q5_K_M caben en GPUs de consumo de 8 GB, mientras que Q8_0-XL requiere al menos 8-10 GB.
- Cabe en GPU de consumo: sí, en cuantizaciones Q3_K_M a Q8_0 en tarjetas de 8 GB o superiores (estimación a partir de los tamaños de archivo).
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), con `wemm_embed.py` para el pooling de prefijo BF16; compatible con endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base tencent/WeMM-Embedding-Omni-5B (BF16, licencia Apache-2.0) sería la alternativa directa, pero no se incluyen sus métricas en la informacion disponible.

## Limitaciones y advertencias

- No soporta audio en esta versión GGUF: el audio requiere el runtime upstream de WeMM-Embedding.
- El proyector de visión debe mantenerse en F16; cuantizarlo en Q8_0 degrada la recuperación cross-modal.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M) reducen la similitud coseno a 0,978-0,989 frente a BF16 y están destinadas a entornos con memoria limitada.
- No es un modelo generativo: no produce texto, solo embeddings; no debe usarse para chat ni razonamiento.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la calidad de recuperación depende de la dimensión elegida y de la cuantización.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- El script `wemm_embed.py` es necesario para el pooling de prefijo BF16 y el truncado MRL; el uso directo de `llama-server` sin él puede no reproducir los resultados de los benchmarks.
- Al pasar imágenes a `llama-server` debe configurarse `LLAMA_MEDIA_MARKER='<__media__>'`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/wemm-embedding-omni-5b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF/blob/main/MANIFEST
