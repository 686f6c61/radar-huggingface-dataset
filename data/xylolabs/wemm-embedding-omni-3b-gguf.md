# Xylolabs/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-3B, publicada por Xylolabs. Se trata de un modelo de extracción de características (feature-extraction) que convierte texto e imágenes en vectores densos de hasta 2.048 dimensiones, con soporte de Matryoshka Representation Learning (MRL) para truncar el embedding a 64, 128, 256, 512, 1.024 o 2.048 valores sin reentrenar.

El modelo base, desarrollado por Tencent, emplea una arquitectura híbrida que combina atención estándar con capas Gated DeltaNet (mapeada al convertidor de Qwen3.5 en llama.cpp), e incorpora una torre de visión y una torre de audio. Esta versión GGUF cubre el modelo de lenguaje y el proyector de visión; el audio requiere un runtime propio que no está incluido.

La relevancia de esta publicación es doble: por un lado, permite ejecutar un modelo de embeddings multimodales de 1.880 millones de parámetros en llama.cpp sobre hardware modesto; por otro, Xylolabs documenta un proceso de cuantización con imatrix y comparaciones medidas frente a otros GGUF públicos, con un Q8_0 que ocupa 2.011.480.192 bytes (aproximadamente 0,80 veces el mejor Q4_K_M público) y mantiene una similitud coseno media de 0,99964 frente al modelo BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y Gated DeltaNet (mapeado a Qwen3.5 en llama.cpp) |
| Parámetros totales | 1.881.329.472 (dato real de safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (según el ejemplo de `llama-server -c 8192`) |
| Tipos de cuantización | Q8_0-XXL, Q8_0-XL, Q8_0, Q4_K_M-XL, Q6_K, Q5_K_M, Q2_K; proyector de visión en F16 |
| Idiomas soportados | no disponible (la model card menciona pruebas con textos en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido: intercala capas de atención con capas Gated DeltaNet, un mecanismo de estado lineal recurrente. La conversión a GGUF mantiene las proyecciones de entrada de atención y de Gated DeltaNet como tensores separados, omite el escalar `logit_scale` y declara el pooling de tipo LAST junto con el token de embedding (ID 248077) en la cabecera del fichero. El modelo genera un embedding a partir del estado oculto final del token ``, que se añade al final de cada entrada.

La cuantización se realizó con llama.cpp b13072 (`ad10e73c`) y una modificación local del convertidor. Los ficheros Q4_K_M-XL, Q6_K, Q5_K_M y Q2_K se generaron con una importance matrix (`imatrix.gguf`) incluida en el repositorio. Q8_0 cuantiza todas las matrices de pesos, incluidos los embeddings de tokens. El proyector de visión (`mmproj-F16`) es bit a bit idéntico al proyector F16 público. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La evaluación de la cuantización se hizo sobre 2.170 textos: 2.000 párrafos de calibración y 170 pasajes retenidos de Wikipedia en coreano y de código. Se midió la similitud coseno media frente al modelo BF16 en las anchuras 2.048, 256 y 64, y se evaluó con SciFact (300 consultas de test frente a 2.400 documentos) usando nDCG@10 y Recall@10 a 2.048 dimensiones.

## Capacidades

- Generación de embeddings de texto con pooling sobre el token `` y normalización L2 en BF16.
- Embeddings multimodales: texto e imagen a través del proyector de visión F16.
- Embeddings Matryoshka (MRL): truncado a 64, 128, 256, 512, 1.024 o 2.048 dimensiones conservando la calidad relativa.
- Recuperación semántica y búsqueda por similitud coseno (evaluado con SciFact).
- Procesamiento de instrucciones: el cliente `wemm_embed.py` formatea la entrada como turno de usuario con instrucción y texto.
- Soporte de audio en el modelo base, aunque la torre de audio no está cubierta por esta conversión GGUF y requiere un runtime propio.
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso; su pipeline es feature-extraction.

## Casos de uso

- Búsqueda semántica multilingüe en documentación técnica: indexar pasajes con embeddings de 256 o 512 dimensiones (prefijo Matryoshka) para reducir el tamaño del índice vectorial manteniendo la recuperación, y consultar con la misma anchura y similitud coseno.
- Recuperación aumentada (RAG) sobre corpus con imágenes: usar el proyector F16 para embeber capturas, diagramas o páginas escaneadas junto a texto en un mismo espacio vectorial, sirviendo de recuperador previo a un LLM generativo.
- Deduplicación y clustering de documentos: calcular embeddings de 2.048 dimensiones y agrupar por similitud coseno; el Q8_0 con coseno 0,99964 frente a BF16 es adecuado cuando se necesita fidelidad alta respecto al modelo original.
- Moderación y clasificación de contenido por similitud: comparar embeddings de entradas nuevas contra un conjunto de referencia etiquetado, aprovechando el rendimiento en SciFact (nDCG@10 de 0,7974 y Recall@10 de 0,9110 en Q8_0).
- Despliegue en entornos con memoria limitada: el Q2_K ocupa 968.130.080 bytes (4,12 bits por peso) y conserva el 96,9 %, 96,3 % y 93,9 % del Recall@10 de BF16 en las anchuras 2.048, 256 y 64, útil para dispositivos embebidos o contenedores pequeños.
- Servicio de embeddings autohospedado: exponer `llama-server` con `--embeddings --pooling last` y el cliente `wemm_embed.py` para integrar la extracción de vectores en pipelines internos sin depender de APIs externas.
- Búsqueda multimodal en catálogos: embeber fotos de producto y descripciones textuales para recuperación cruzada, teniendo en cuenta que la precisión de imagen no se midió específicamente en esta conversión.

## Benchmarks y rendimiento

Resultados de cuantización publicados por Xylolabs (similitud coseno media frente a BF16 sobre 2.170 textos; SciFact a 2.048 dimensiones):

| Fichero | Tamaño (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XXL | 2.732.171.392 | 0,99988 | 0,99991 | 0,99994 | 0,7976 | 0,9103 |
| Q8_0-XL | 2.449.055.872 | 0,99982 | 0,99987 | 0,99991 | 0,7987 | 0,9110 |
| Q8_0 | 2.011.480.192 | 0,99964 | 0,99973 | 0,99983 | 0,7974 | 0,9110 |
| Q4_K_M-XL | 1.911.952.928 | 0,99611 | 0,99697 | 0,99803 | 0,7974 | 0,9077 |
| Q6_K | 1.555.978.784 | 0,99882 | 0,99914 | 0,99945 | 0,7942 | 0,9097 |
| Q5_K_M | 1.410.709.024 | 0,99732 | 0,99803 | 0,99875 | 0,7988 | 0,9097 |
| Q2_K | 968.130.080 | 0,91915 | 0,93684 | 0,95775 | 0,7591 | 0,8819 |

El proyector `mmproj-F16` ocupa 668.226.656 bytes. No se han publicado resultados de benchmarks del modelo base frente a otros modelos de embeddings en la información disponible; los datos anteriores miden únicamente la fidelidad de la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,8 GB para los ficheros Q8_0 (2,01-2,73 GB de pesos) más el proyector F16 (0,67 GB) si se usa visión; alrededor de 1,0 GB para Q2_K.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q8_0 con visión; A100, H100 o RTX 4090 para despliegues de alto throughput con `-ngl 99`.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares; Q2_K y Q5_K_M caben incluso en GPUs de 2-4 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`, más el cliente `wemm_embed.py` para aplicar el pooling `bf16_prefix` del checkpoint. No se documentan despliegues con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B-GGUF (este) | 1,88 B | 8.192 | Texto e imagen (audio con runtime aparte) | Apache 2.0 | GGUF |
| tencent/WeMM-Embedding-Omni-3B (base) | 1,88 B | no disponible | Texto, imagen y audio | Apache 2.0 | safetensors/BF16 |
| GGUF públicos Q4_K_M y Q6_K de igual o mayor tamaño | no disponible | no disponible | Texto | no disponible | GGUF |

La model card compara los ficheros de Xylolabs con GGUF públicos de igual o mayor tamaño: Q8_0 supera al mejor Q6_K y Q4_K_M públicos en coseno y no empeora SciFact más allá del intervalo bootstrap del 95 %; Q8_0-XXL supera al mejor Q8_0 público de igual o mayor tamaño. No se dispone de comparación con otros modelos de embeddings de distinta familia (por ejemplo, CLIP o E5) en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de precisión cubre solo texto; la precisión de las entradas de imagen no se midió para este tamaño, aunque usa los mismos tensores del proyector F16 público.
- El audio no está cubierto: la torre de audio necesita su propio runtime y no se incluye en el repositorio.
- Q2_K está por debajo de 4,5 bits por peso y solo cumple un umbral de usabilidad (al menos el 80 % del Recall@10 de BF16 en cada anchura); su coseno de 0,91915 a 2.048 dimensiones indica una degradación notable.
- La normalización propia de `llama-server` (`embd_normalize` 2) opera en FP32 sobre las 2.048 dimensiones e ignora la anchura Matryoshka; para reproducir el comportamiento del checkpoint hay que usar `wemm_embed.py` con `"embd_normalize": -1`.
- Es necesario usar la misma anchura (64-2.048) para consultas y documentos al rankear por similitud coseno.
- Los idiomas soportados no están documentados; las pruebas de calibración incluyen coreano e inglés, pero no hay lista oficial de cobertura lingüística.
- Riesgo de sesgos y alucinación: no disponible en la información proporcionada; al ser un modelo de embeddings, no genera texto, pero puede heredar sesgos del corpus de entrenamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribución; deben conservarse los ficheros `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Comparativa de cuantizaciones: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
