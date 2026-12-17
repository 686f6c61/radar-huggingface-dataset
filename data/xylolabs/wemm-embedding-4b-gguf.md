# Xylolabs/WeMM-Embedding-4B-GGUF

## Resumen

WeMM-Embedding-4B-GGUF es la conversión a formato GGUF de los pesos de embedding del modelo tencent/WeMM-Embedding-4B, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo multimodal de extracción de características (feature-extraction) que genera embeddings de texto e imagen, con soporte de Matryoshka Representation Learning (MRL) para truncar el vector de salida a dimensiones que van de 64 a 4096 sin reentrenar.

El modelo base tiene 4.205.131.776 parámetros (aproximadamente 4,2 mil millones) y esta conversión GGUF incluye además un proyector multimodal (`WeMM-Embedding-4B-mmproj-F16.gguf`, 0,67 GB) que habilita la entrada de imágenes. La relevancia de esta publicación radica en que permite ejecutar un modelo de embedding multimodal de 4B en hardware de consumo mediante cuantización, con datos de precisión medidos frente a BF16 para cada nivel de cuantización.

Al tratarse de una conversión cuantizada, no incorpora entrenamiento propio: reproduce el comportamiento del modelo base de Tencent y añade herramientas de inferencia (`wemm_embed.py`) y métricas de fidelidad numérica respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de embedding; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 4.205.131.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de ejemplo de llama-server (`-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, Q2_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `mmproj-F16.gguf` para imágenes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base tencent/WeMM-Embedding-4B ni sus datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta en esta publicación es el proceso de conversión y cuantización: los pesos se convierten a GGUF con cuantización basada en imatrix, y se generan siete variantes que van desde Q8_0-XL (5,70 GB) hasta Q2_K (1,91 GB).

Un detalle técnico relevante es el mecanismo de pooling de prefijo Matryoshka en BF16 implementado en `wemm_embed.py`: el script lee el estado oculto crudo del token `` final (ID 248077), recorta el vector a la dimensión solicitada (de 64 a 4096), lo convierte a BF16 y lo normaliza L2 en BF16. Para entradas de imagen se usa el proyector `mmproj-F16.gguf` junto con la variable de entorno `LLAMA_MEDIA_MARKER='<__media__>'` en llama-server.

## Capacidades

- Generación de embeddings de texto con dimensiones truncables de 64 a 4096 (MRL).
- Embeddings multimodales: soporte de entrada de imagen mediante el proyector mmproj.
- Extracción de características (pipeline feature-extraction) para búsqueda semántica y recuperación.
- Compatibilidad con llama.cpp y endpoints compatibles.
- Pooling de último token (`--pooling last`) con normalización L2 en BF16.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica de texto: el modelo genera embeddings normalizados que se indexan en un motor vectorial; la truncación MRL permite usar vectores de 256 dimensiones para reducir memoria y latencia en el índice sin cambiar de modelo.
- Recuperación multimodal (texto-imagen): con el proyector mmproj se pueden embedir imágenes y consultas textuales en el mismo espacio, útil para búsqueda de imágenes por descripción (los datos del autor reportan R@1 del 95,0 % en Flickr30k con Q8_0).
- Clasificación y agrupamiento de documentos: los embeddings de 4096 dimensiones sirven para clustering y clasificación zero-shot de corpus grandes.
- Reranking y filtrado de candidatos: la métrica SciFact nDCG@10 (0,5978 en Q8_0-XL) indica que el modelo es adecuado para recuperación científica y verificación de afirmaciones.
- Despliegue en entornos con memoria limitada: las variantes IQ3_M y Q2_K (2,16 GB y 1,91 GB) permiten ejecutar el modelo en máquinas con poca RAM/VRAM, sacrificando fidelidad (coseno 0,91058 en 2560 dims para Q2_K).
- Integración en pipelines de CI/CD o servicios locales: al ejecutarse con llama-server y `--embeddings`, se puede exponer como endpoint de embeddings en infraestructura propia sin depender de APIs externas.

## Benchmarks y rendimiento

Datos publicados por el autor: similitud coseno media frente a BF16 sobre 2.170 textos (dimensiones 4096, 256 y 64) y SciFact (300 consultas).

| Cuantizacion | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 5.704.395.264 | 0,99981 | 0,99984 | 0,99986 | 0,5978 | 0,7700 |
| Xylolabs Q8_0 | 4.481.739.264 | 0,99961 | 0,99971 | 0,99977 | 0,5957 | 0,7717 |
| Xylolabs Q6_K | 3.463.541.984 | 0,99891 | 0,99923 | 0,99943 | 0,5837 | 0,7599 |
| Xylolabs Q5_K_M | 3.074.473.184 | 0,99741 | 0,99821 | 0,99874 | 0,5921 | 0,7606 |
| Xylolabs Q4_K_M | 2.976.937.184 | 0,99494 | 0,99637 | 0,99736 | 0,5973 | 0,7621 |
| Xylolabs IQ3_M | 2.162.672.864 | 0,96942 | 0,97826 | 0,98404 | 0,5886 | 0,7482 |
| Xylolabs Q2_K | 1.914.957.024 | 0,91058 | 0,93528 | 0,95317 | 0,6816 | 0,8521 |

Nota del autor: las variantes por debajo de 4,5 bpw están pensadas para entornos con memoria limitada. Para imagen, sobre 300 imágenes de Flickr30k con Q8_0 + mmproj-F16, la similitud coseno media frente a BF16 es 0,99744, con I2C R@1 del 95,0 % y C2I R@1 del 95,0 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Q8_0-XL ~5,7 GB; Q8_0 ~4,5 GB; Q6_K ~3,5 GB; Q5_K_M ~3,1 GB; Q4_K_M ~3,0 GB; IQ3_M ~2,2 GB; Q2_K ~1,9 GB. Añadir 0,67 GB si se usa el proyector de imagen.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o inferiores; Q8_0 requiere 8 GB o más.
- GPU recomendadas para mayor rendimiento: A100, H100 o RTX 4090 para Q8_0-XL con contexto largo.
- Despliegue: llama.cpp (`llama-server --embeddings --pooling last -ngl 99 -c 8192`), compatible con endpoints compatibles; Ollama y vLLM no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-4B-GGUF | 4,2B | 8192 (config. ejemplo) | Apache-2.0 | GGUF | Multimodal, MRL 64-4096 dims |
| tencent/WeMM-Embedding-4B | 4,2B | no disponible | Apache-2.0 | safetensors (original) | Modelo base BF16 |
| Alternativas de embedding 4B | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente a otros modelos de embedding en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no sirve para chat, generación de texto, código ni tool calling.
- Las cuantizaciones por debajo de 4,5 bpw (IQ3_M, Q2_K) degradan notablemente la fidelidad (coseno 0,91 en Q2_K frente a 0,9998 en Q8_0-XL); usar solo en entornos con memoria muy limitada.
- El modelo base no documenta idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero la calidad de recuperación depende del corpus y de la dimensión elegida.
- La licencia Apache-2.0 permite uso comercial con atribución, pero conviene revisar el `NOTICE` del repositorio.
- Los datos de benchmarks proceden del propio autor de la conversión; no hay validación independiente publicada.
- El soporte de imagen requiere llama-server con `LLAMA_MEDIA_MARKER='<__media__>'` y el archivo mmproj; no todos los clientes de llama.cpp lo manejan.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-4B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/accuracy.csv
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
