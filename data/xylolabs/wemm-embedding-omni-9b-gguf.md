# Xylolabs/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs para su uso en llama.cpp. El modelo original lo desarrolla el equipo de WeMM (Tencent) y este repositorio facilita su despliegue en entornos locales y con hardware modesto, algo que no ofrece el runtime de referencia del modelo original.

El modelo realiza extraccion de caracteristicas (feature-extraction) sobre texto e imagen, generando embeddings que pueden truncarse mediante Matryoshka Representation Learning (MRL) a dimensiones reducidas (4096, 256, 64, etc.) sin reentrenar. Con 7.935.693.312 parametros y contexto de hasta 32.000 tokens segun la documentacion de hardware, es relevante para sistemas de busqueda semantica multimodal y recuperacion de informacion ejecutables en GPUs de consumo.

La version GGUF incluye cuantizaciones calibradas con imatrix (IQ3_M) y un proyector multimodal en F16 (`WeMM-Embedding-Omni-9B-mmproj-F16.gguf`, 0,92 GB) para entradas de imagen. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de embeddings multimodales; transformador con proyector multimodal) |
| Parametros totales | 7.935.693.312 (~7,9 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32.000 tokens (segun la seccion de hardware de la model card) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyector mmproj en F16 |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no documenta la arquitectura interna del modelo base `tencent/WeMM-Embedding-Omni-9B`. El repositorio es una cuantizacion con `llama.cpp` del modelo original identificado por el commit `b9a50bdfe95e`, y anade un script `wemm_embed.py` para aplicar pooling de prefijo y truncado Matryoshka en BF16 sobre el estado final `` (ID 248077). Las entradas de imagen se procesan con el proyector F16 mediante el marcador `LLAMA_MEDIA_MARKER='<__media__>'`.

Los datos de entrenamiento (tokens, composicion, RLHF/DPO) no se detallan en la informacion proporcionada. Destaca el uso de imatrix para las cuantizaciones de baja precision (`IQ3_M`) y la publicacion de una matriz de fidelidad frente a BF16: la similitud coseno media con Q8_0 es de 0,99963 en 4096 dimensiones, 0,99975 en 256 y 0,99985 en 64; con Q4_K_M, 0,99702, 0,99793 y 0,99879 respectivamente.

## Capacidades

- Generacion de embeddings de texto con dimensiones truncables (MRL) a 4096, 256, 64, etc.
- Generacion de embeddings de imagen mediante el proyector F16 (`mmproj`).
- Recuperacion y busqueda semantica texto-a-texto y imagen-a-texto / texto-a-imagen (evaluado en Flickr30k con I2C R@1 98,0 % y C2I R@1 99,0 %).
- Evaluacion en tareas de recuperacion cientifica (SciFact nDCG@10 y Recall@10 documentados).
- No soporta audio en esta version GGUF: requiere el runtime upstream de WeMM-Embedding.
- No es un modelo generativo: la pipeline es `feature-extraction`, no generacion de texto ni tool calling.

## Casos de uso

- Busqueda semantica multimodal local: indexar un catalogo de imagenes y consultas textuales usando `--mmproj` y el marcador `<__media__>` en llama-server, con dimensiones truncadas a 256 o 64 para reducir el tamano del indice.
- Recuperacion aumentada de generacion (RAG): generar embeddings de fragmentos de documentos y consultas en un bucle offline o en un servicio llama.cpp con `--embeddings --pooling last`, aprovechando el contexto de 32.000 tokens para fragmentos largos.
- Motores de busqueda de literatura cientifica: los datos de SciFact (nDCG@10 0,80-0,83 y Recall@10 0,93) indican idoneidad para recuperacion sobre abstracts y afirmaciones cientificas.
- Deduplicacion y clustering de documentos o imagenes: la fidelidad de Q4_K_M y Q8_0 frente a BF16 (coseno medio superior a 0,997) permite su uso en pipelines de deduplicacion a gran escala sin GPU de alta gama.
- Clasificacion zero-shot por similitud: comparar embeddings de consultas contra una lista de etiquetas y elegir la mas cercana, util en sistemas de moderacion o triaje documental.
- Sistemas de recomendacion visual: la evaluacion en Flickr30k (I2C/C2I R@1 cercanos al 98-99 %) respalda escenarios de recuperacion imagen-texto para catalogos de productos o galerias.
- Herramienta embebida en un IDE o notebook para exploracion local de documentos, al caber Q8_0 en una GPU de 12 GB.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente a BF16 (similitud coseno media sobre 2.170 textos y SciFact con 300 consultas), segun los datos del repositorio:

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 11.345.722.176 | 0,99986 | 0,99990 | 0,99994 | 0,8053 | 0,9310 |
| Q8_0 | 8.445.754.176 | 0,99963 | 0,99975 | 0,99985 | 0,8040 | 0,9277 |
| Q6_K | 6.524.085.696 | 0,99915 | 0,99942 | 0,99966 | 0,8062 | 0,9310 |
| Q5_K_M | 5.767.882.176 | 0,99833 | 0,99888 | 0,99937 | 0,8056 | 0,9260 |
| Q4_K_M | 5.485.995.456 | 0,99702 | 0,99793 | 0,99879 | 0,8020 | 0,9277 |
| Q3_K_M | 4.185.662.912 | 0,97987 | 0,98607 | 0,99159 | 0,8031 | 0,9320 |
| IQ3_M | 3.977.520.576 | 0,97970 | 0,98641 | 0,99222 | 0,8001 | 0,9327 |
| Q2_K | 3.492.701.632 | 0,95193 | 0,96739 | 0,98119 | 0,8334 | 0,9367 |

Las cuantizaciones marcadas con `*` en la model card (por debajo de 4,5 bpw) estan pensadas para entornos con memoria limitada. En 300 imagenes de Flickr30k con Q8_0 + mmproj-F16, la similitud coseno media frente a BF16 es de 0,99774 (I2C R@1 98,0 %, C2I R@1 99,0 %). No se publican benchmarks comparativos con otros modelos de embeddings en la informacion disponible.

## Requisitos de hardware

- Q8_0 cabe en una GPU de 12 GB con contexto de 32K segun la model card; Q8_0-XL y otras cuantizaciones requieren mas, o bien CPU con RAM suficiente (tamano en disco entre 3,5 GB y 11,3 GB segun la cuantizacion).
- El proyector F16 anade 0,92 GB para entradas de imagen.
- Despliegue con llama.cpp (`llama-server` con `--embeddings --pooling last`, `-ngl 99` para offload total) y script cliente `wemm_embed.py`. Compatible con endpoints (`endpoints_compatible`).
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No se proporcionan datos comparativos con otros modelos de embeddings en la informacion disponible. El unico punto de referencia es el propio modelo base sin cuantizar `tencent/WeMM-Embedding-Omni-9B` (BF16), frente al cual se miden las cuantizaciones de esta publicacion; no hay comparativa frente a alternativas como modelos de embeddings solo-texto o multimodales de otros proveedores.

## Limitaciones y advertencias

- No procesa audio en formato GGUF: para audio es necesario el runtime original de WeMM-Embedding.
- La salida a partir de cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, Q2_K) degrada notablemente la similitud coseno (por debajo de 0,98 en 4096 dimensiones), aunque la recuperacion SciFact se mantiene.
- Los idiomas soportados no estan documentados en la model card.
- Requiere segmentar el estado `` y normalizar L2 a mano (el script `wemm_embed.py` lo hace); un uso incorrecto del pooling produce embeddings inconsistentes.
- Las entradas de imagen necesitan el marcador `LLAMA_MEDIA_MARKER='<__media__>'` y el proyector F16 cargado; sin ellos no funciona.
- Licencia Apache-2.0 sin restricciones comerciales conocidas; se recomienda revisar `NOTICE` del repositorio.
- No es un modelo generativo: no debe utilizarse como chat ni para tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (en el repo): ./BENCHMARKS.md
- accuracy.csv (en el repo): ./accuracy.csv
- Imagen de fidelidad coseno (en el repo): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/resolve/main/accuracy-cosine-dark.png
- Imagen de SciFact nDCG@10 (en el repo): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/resolve/main/accuracy-scifact-dark.png
