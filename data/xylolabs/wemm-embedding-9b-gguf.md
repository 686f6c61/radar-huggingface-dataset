# Xylolabs/WeMM-Embedding-9B-GGUF

## Resumen

WeMM-Embedding-9B-GGUF es la conversión a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por Tencent, resuelve la tarea de generación de representaciones vectoriales (embeddings) conjuntas de texto e imagen en un mismo espacio semántico, lo que permite búsqueda cross-modal, recuperación de información y clasificación por similitud.

Esta versión GGUF cuantiza los pesos del modelo base (7.935.693.312 parámetros) en múltiples niveles de precisión (Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M y Q2_K), con el objetivo de reducir los requisitos de memoria manteniendo la fidelidad de los embeddings. Incluye además un proyector multimodal separado (`WeMM-Embedding-9B-mmproj-F16.gguf`, 0,92 GB) para entradas de imagen y un script (`wemm_embed.py`) que implementa pooling por prefijo Matryoshka (MRL) en BF16, permitiendo truncar las dimensiones del embedding entre 64 y 4096 sin reentrenar.

Es relevante ahora porque combina dos tendencias: embeddings multimodales de alta dimensión con soporte MRL, y despliegue local mediante llama.cpp con cuantización agresiva (hasta ~3,5 GB en Q2_K), lo que acerca la búsqueda semántica multimodal a entornos con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de embeddings multimodales, base tencent/WeMM-Embedding-9B) |
| Parametros totales | 7.935.693.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso de llama-server emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (más proyector multimodal mmproj en F16) |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento del modelo base tencent/WeMM-Embedding-9B en la información proporcionada (número de tokens, composición del dataset, si hubo RLHF/DPO o técnicas de alineación). El modelo es de tipo feature-extraction y produce embeddings multimodales de texto e imagen en un espacio compartido.

La conversión GGUF de Xylolabs emplea cuantización con imatrix y preserva el proyector de visión en F16, ya que, según la model card, la cuantización Q8_0 del proyector introduce deriva en las activaciones visuales por token que perjudica la recuperación cross-modal. El script `wemm_embed.py` lee el estado oculto crudo del token final `` (ID 248077), recorta a la dimensión deseada (64 a 4096) y normaliza L2 en BF16, implementando el comportamiento Matryoshka (MRL) del modelo base.

## Capacidades

- Generación de embeddings de texto con dimensiones truncables entre 64 y 4096 (Matryoshka Representation Learning).
- Generación de embeddings de imagen mediante el proyector multimodal `mmproj-F16`.
- Búsqueda y recuperación cross-modal (texto a imagen, imagen a texto, imagen a imagen).
- Recuperación de información semántica (evaluada con SciFact).
- Feature extraction para pipelines de similitud coseno.
- Compatible con llama.cpp y `llama-server` con modo `--embeddings`.
- Soporte de marcador de medios (`LLAMA_MEDIA_MARKER='<__media__>'`) para pasar imágenes a llama-server.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica multimodal en catálogos de producto: indexar imágenes y descripciones en un mismo espacio vectorial y recuperar productos por consulta textual o por imagen de referencia, usando el truncado MRL a 256 o 512 dimensiones para reducir el coste del índice.
- Recuperación aumentada (RAG) sobre documentación técnica con imágenes: generar embeddings de fragmentos de texto y diagramas para un sistema de recuperación que devuelva tanto pasajes como figuras relevantes.
- Moderación y deduplicación de contenido visual: comparar embeddings de imágenes para detectar duplicados o contenido casi idéntico en plataformas con grandes volúmenes de subidas.
- Búsqueda de evidencia científica: el modelo está evaluado en SciFact (nDCG@10 ~0,62 con Q8_0), por lo que es adecuado para recuperación de afirmaciones y artículos en dominios científicos.
- Clasificación zero-shot por similitud: construir prototipos textuales de clases y clasificar imágenes o textos comparando embeddings, sin entrenamiento adicional.
- Sistemas de recomendación visual: representar ítems e intereses del usuario en el mismo espacio y calcular similitud para generar recomendaciones.
- Filtrado y clustering de datasets multimodales: agrupar imágenes y textos por similitud semántica para curar o depurar conjuntos de datos de entrenamiento.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente a BF16 (similitud coseno media sobre 2.170 textos en dimensiones 4096, 256 y 64, y SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 11.345.722.176 | 0,99980 | 0,99985 | 0,99991 | 0,6188 | 0,7731 |
| Xylolabs Q8_0 | 8.445.754.176 | 0,99948 | 0,99961 | 0,99977 | 0,6209 | 0,7698 |
| Xylolabs Q6_K | 6.524.085.696 | 0,99879 | 0,99909 | 0,99948 | 0,6174 | 0,7764 |
| Xylolabs Q5_K_M | 5.767.882.176 | 0,99764 | 0,99820 | 0,99895 | 0,6240 | 0,7848 |
| Xylolabs Q4_K_M | 5.485.995.456 | 0,99553 | 0,99663 | 0,99803 | 0,6171 | 0,7764 |
| Xylolabs Q3_K_M | 4.185.662.912 | 0,97315 | 0,97968 | 0,98750 | 0,6451 | 0,7820 |
| Xylolabs IQ3_M | 3.977.520.576 | 0,97208 | 0,97925 | 0,98772 | 0,6212 | 0,7742 |
| Xylolabs Q2_K | 3.492.701.632 | 0,93622 | 0,95184 | 0,97145 | 0,6452 | 0,8178 |

Además, con Q8_0 + mmproj-F16 sobre 300 imágenes de Flickr30k, la similitud coseno media frente a BF16 es 0,99575, con I2C R@1 del 94,3 % y C2I R@1 del 96,3 %. Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, Q2_K) están marcadas como destinadas a entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 3,5 GB en Q2_K; 4,0-4,2 GB en IQ3_M/Q3_K_M; 5,5-5,8 GB en Q4_K_M/Q5_K_M; 6,5 GB en Q6_K; 8,4 GB en Q8_0; 11,3 GB en Q8_0-XL. Añadir ~0,92 GB si se usa el proyector multimodal F16.
- GPU recomendadas: A100/H100 para indexación a gran escala; RTX 4090 o RTX 3090 para Q8_0/Q8_0-XL con margen; GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) para Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con Q3_K_M/Q4_K_M; en GPUs de 24 GB caben todas las cuantizaciones incluyendo el proyector.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), y cualquier runtime compatible con GGUF y embeddings.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-9B-GGUF (esta ficha) | 7,94 B | no disponible | Si (texto + imagen) | Apache-2.0 | GGUF en Hugging Face |
| tencent/WeMM-Embedding-9B (base) | 7,94 B | no disponible | Si | Apache-2.0 | Pesos originales en Hugging Face |
| Otros modelos de embedding multimodal de ~8-9 B | no disponible | no disponible | Si | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no responde preguntas ni genera texto.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, Q2_K) degradan notablemente la similitud coseno frente a BF16 (0,936 en Q2_K a 4096 dimensiones) y pueden afectar la calidad de recuperación en producción.
- El proyector multimodal debe mantenerse en F16: cuantizarlo a Q8_0 introduce deriva en las activaciones visuales y perjudica la recuperación cross-modal.
- La longitud de contexto máxima no está documentada; el ejemplo usa 8192 tokens, pero no se confirma como límite del modelo.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe homogéneo.
- Riesgo de sesgo y alucinación semántica: como todo modelo de embeddings, puede producir similitudes espurias en dominios alejados de los datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos correspondientes.
- El script `wemm_embed.py` depende del ID del token `` (248077) y de la lectura del estado oculto crudo; cambios en el tokenizador o en el runtime de llama.cpp pueden romper la extracción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-9B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-9b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF/blob/main/accuracy.csv
