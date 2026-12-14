# Xylolabs/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B-GGUF es la conversión a formato GGUF del modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-5B, publicada por Xylolabs. Se trata de un modelo de extracción de características (feature-extraction) que genera embeddings densos a partir de texto e imágenes, pensado para tareas de recuperación, búsqueda semántica y ranking. La conversión está optimizada para ejecutarse en llama.cpp mediante llama-server, lo que permite desplegar un modelo de 4.205 millones de parámetros en hardware modesto.

La aportación principal de esta publicación no es el modelo en sí, sino la calidad de la cuantización. Xylolabs documenta con métricas de similitud coseno frente al modelo BF16 original que sus ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M-XL superan a los GGUF públicos de tamaño igual o mayor, con una similitud coseno media de 0,99969 para Q8_0 frente a 0,99568 del mejor Q4_K_M público. Incluye además una matriz de importancia (imatrix) y un proyector de visión F16 bit-idéntico al original.

El modelo soporta embeddings Matryoshka (MRL), de modo que un mismo vector de 2.560 dimensiones puede truncarse a 1.024, 512, 256, 128 o 64 valores conservando la mayor parte de la calidad. Esto resulta relevante para sistemas de recuperación que necesitan equilibrar precisión y coste de almacenamiento o latencia de búsqueda vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y Gated DeltaNet (mapeada al conversor Qwen3.5 de llama.cpp) |
| Parametros totales | 4.205.131.776 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (configurado en el ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M-XL, Q3_K_M; proyector de visión en F16 |
| Idiomas soportados | no disponible (la model card menciona textos de calibración en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que combina capas de atención con capas Gated DeltaNet, una variante de atención lineal con estado recurrente. La conversión a GGUF reutiliza el conversor de Qwen3.5 de llama.cpp con modificaciones locales: se omite el escalar `logit_scale`, no se declara bloque MTP (el checkpoint no lo tiene) y las proyecciones de entrada de atención y Gated DeltaNet se mantienen como tensores separados. El pooling es de tipo LAST sobre el token `` (ID 248077), que el GGUF añade a cada entrada.

El proceso de cuantización emplea llama-quantize con una matriz de importancia (imatrix) generada a partir de 2.600 párrafos de calibración, más 170 pasajes reservados de Wikipedia en coreano y código. Q8_0 cuantiza todas las matrices de pesos, incluida la tabla de tokens; Q8_0-XL mantiene atención y Gated DeltaNet en BF16. El proyector de visión F16 es bit-idéntico al público. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings densos de texto con pooling LAST sobre un token dedicado.
- Embeddings multimodales: procesa imágenes mediante el proyector de visión F16 (la precisión de imagen no se midió para este tamaño).
- Embeddings Matryoshka (MRL): truncables a 64, 128, 256, 512, 1.024 o 2.560 dimensiones.
- Recuperación semántica y ranking por similitud coseno.
- Soporte de instrucciones por turno de usuario en el formato `<|im_start|>user\n{instruction}\n{text}<|im_end|>`.
- Ejecución en llama.cpp mediante llama-server con `--embeddings --pooling last`.
- Cliente Python incluido (`wemm_embed.py`) que reproduce el pooling BF16 del checkpoint de forma bit-idéntica.
- Audio: no cubierto; la torre de audio requiere su propio runtime.

## Casos de uso

- Búsqueda semántica documental: indexar pasajes y consultas con el mismo ancho Matryoshka (por ejemplo 256 dimensiones) y rankear por similitud coseno, reduciendo el coste de almacenamiento vectorial sin perder calidad apreciable.
- Recuperación aumentada (RAG): generar embeddings de fragmentos de documentación y de la consulta del usuario para alimentar un pipeline de generación, con contexto de hasta 8.192 tokens por pasaje.
- Búsqueda multimodal texto-imagen: usar el proyector F16 para embeber imágenes y consultas textuales en el mismo espacio, adecuado para catálogos de productos o archivos fotográficos.
- Deduplicación y clustering de contenido: comparar embeddings de 64 dimensiones para agrupar documentos o detectar duplicados con bajo coste computacional.
- Moderación y clasificación semántica: usar los vectores como features de entrada para clasificadores downstream en tareas de etiquetado de contenido.
- Despliegue en hardware de consumo: servir el modelo Q4_K_M-XL (4,5 GB) o Q3_K_M (2,26 GB) en llama.cpp sobre GPUs de gama media para prototipos y entornos con memoria limitada.
- Evaluación de recuperación científica: los benchmarks SciFact incluidos (nDCG@10 y Recall@10) permiten validar el modelo en dominios técnicos antes de desplegarlo.

## Benchmarks y rendimiento

Resultados de la model card sobre similitud coseno frente al modelo BF16 y SciFact (300 consultas, 2.400 documentos, 2.560 dimensiones):

| Fichero | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 5.704.395.232 | 0,99984 | 0,99985 | 0,99985 | 0,8190 | 0,9260 |
| Q4_K_M-XL | 4.515.445.952 | 0,99699 | 0,99768 | 0,99832 | 0,8164 | 0,9293 |
| Q8_0 | 4.481.739.232 | 0,99969 | 0,99974 | 0,99978 | 0,8191 | 0,9249 |
| Q6_K | 3.463.541.952 | 0,99918 | 0,99940 | 0,99955 | 0,8209 | 0,9327 |
| Q5_K_M | 3.074.473.152 | 0,99815 | 0,99864 | 0,99901 | 0,8184 | 0,9293 |
| Q3_K_M | 2.261.550.272 | 0,97806 | 0,98391 | 0,98894 | 0,8124 | 0,9249 |

El proyector de visión F16 ocupa 672.423.008 bytes. No se han publicado resultados de benchmarks comparativos con otros modelos de embeddings en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5 GB para Q8_0 y Q4_K_M-XL, 3,5 GB para Q6_K, 3,1 GB para Q5_K_M y 2,3 GB para Q3_K_M, más unos 0,7 GB del proyector de visión si se procesan imágenes.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para las cuantizaciones mayores; A100 o H100 para servir múltiples peticiones concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) según la cuantización elegida.
- Opciones de despliegue: llama.cpp (llama-server) con `--embeddings --pooling last -ngl 99 -c 8192`; el cliente `wemm_embed.py` aplica el pooling BF16 correcto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-5B-GGUF | 4.205 M | 8.192 | Sí (texto e imagen) | Apache 2.0 | GGUF |
| Mejor GGUF público Q4_K_M (referencia de la model card) | no disponible | no disponible | no disponible | no disponible | GGUF |
| Modelos de embeddings de texto de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara contra "el mejor GGUF público Q4_K_M" sin nombrarlo. No se dispone de datos de otros modelos de embeddings multimodales comparables en la información proporcionada.

## Limitaciones y advertencias

- La precisión de las entradas de imagen no se midió para este tamaño; solo se verificó que los tensores del proyector son idénticos al F16 público.
- El audio no está cubierto: la torre de audio requiere un runtime propio no incluido.
- Los idiomas soportados no se declaran; la calibración usó textos en inglés y coreano, por lo que el rendimiento en otros idiomas es incierto.
- La normalización propia de llama-server (`embd_normalize` 2) opera en FP32 sobre las 2.560 dimensiones e ignora el ancho Matryoshka; para resultados bit-idénticos al checkpoint hay que usar `wemm_embed.py`.
- Q3_K_M está por debajo de 4,5 bits por peso y solo cumple un umbral de usabilidad (al menos el 80 % del Recall@10 del BF16); no se recomienda para producción sensible a la precisión.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los vectores pueden reflejar sesgos del corpus de entrenamiento original.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE de atribución.
- El contexto está limitado a 8.192 tokens en la configuración de ejemplo; pasajes más largos requieren truncado o fragmentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
