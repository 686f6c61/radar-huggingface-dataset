# Xylolabs/WeMM-Embedding-2B-GGUF

## Resumen

WeMM-Embedding-2B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-2B, publicado por Xylolabs para su uso con llama.cpp. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) que genera representaciones vectoriales tanto de texto como de imagen, con soporte para Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones variables entre 64 y 4096 sin reentrenar. El modelo base tiene 1.881.329.472 parametros (aproximadamente 2B) y una ventana de contexto configurable de hasta 8192 tokens en la configuracion de ejemplo.

La relevancia de esta publicacion radica en que lleva un modelo de embeddings multimodal de 2B a entornos donde llama.cpp es el runtime de referencia: CPU, GPU consumer y servidores sin acceso a frameworks de Python pesados. Incluye un proyector de vision separado (`WeMM-Embedding-2B-mmproj-F16.gguf`, 0.67 GB) para entradas de imagen y un script (`wemm_embed.py`) que implementa el pooling de prefijos Matryoshka en BF16. El repo ocupa 9.4 GB y acumula 2287 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con Matryoshka Representation Learning; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 1.881.329.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens (segun ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q2_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto) + GGUF mmproj F16 (vision) |

## Arquitectura y entrenamiento

El modelo base es tencent/WeMM-Embedding-2B, un encoder de embeddings multimodales que produce vectores para texto e imagen en un espacio compartido. La version GGUF mantiene la arquitectura del base y anade un proyector de vision (`mmproj-F16.gguf`) que se mantiene en F16 deliberadamente: segun la model card, cuantizar el proyector a Q8_0 introduce deriva en las activaciones visuales por token que degrada la recuperacion cross-modal. El pooling se realiza leyendo el estado oculto crudo del token `` final (ID 248077), truncando a la dimension deseada (64-4096), convirtiendo a BF16 y normalizando L2 en BF16.

La cuantizacion se ha realizado con imatrix (matriz de importancia) y se ofrecen cinco variantes con distintos niveles de compresion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El soporte MRL (Matryoshka) es la innovacion tecnica principal: permite obtener embeddings de 64, 256, 2048 o 4096 dimensiones del mismo modelo con perdida minima de calidad.

## Capacidades

- Generacion de embeddings de texto con dimensiones truncables (64 a 4096) mediante MRL.
- Generacion de embeddings de imagen en el mismo espacio vectorial que el texto (recuperacion cross-modal I2C y C2I).
- Busqueda semantica y recuperacion de informacion (evaluado en SciFact con nDCG@10 y Recall@10).
- Soporte de imagenes mediante el proyector `mmproj-F16.gguf` y el marcador `LLAMA_MEDIA_MARKER='<__media__>'`.
- Compatible con llama.cpp (`llama-server --embeddings --pooling last`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su salida son vectores normalizados.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda semantica de documentos: indexar corpus con embeddings de 256 o 64 dimensiones (MRL) para reducir el coste de almacenamiento y acelerar la busqueda por similitud coseno, manteniendo una fidelidad de 0.999 respecto a BF16 en Q8_0.
- Recuperacion cross-modal imagen-texto: usar el proyector F16 para consultar un catalogo de imagenes con descripciones en lenguaje natural (I2C R@1 del 94.0% en Flickr30k con Q8_0 + mmproj-F16).
- RAG en entornos con recursos limitados: desplegar el modelo en CPU o GPU consumer via llama.cpp para generar embeddings de fragmentos de documentos sin depender de APIs externas.
- Clasificacion y clustering de contenido: generar embeddings de 64-256 dimensiones y aplicar k-NN o clustering para agrupar textos o imagenes por similitud semantica.
- Filtrado de duplicados y near-duplicates: comparar embeddings normalizados con umbral de coseno para detectar contenido repetido en pipelines de datos.
- Recuperacion cientifica: usar el modelo en tareas de recuperacion de evidencia (SciFact, nDCG@10 ~0.65) para sistemas de soporte a la investigacion.
- Deduplicacion multimodal en datasets de entrenamiento: combinar embeddings de texto e imagen para detectar pares redundantes en corpus mixtos.

## Benchmarks y rendimiento

Metricas publicadas en la model card: similitud coseno media frente a BF16 sobre 2.170 textos (dimensiones 4096, 256 y 64) y SciFact (300 consultas).

| Cuantizacion | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 2.732.171.424 | 0.99988 | 0.99992 | 0.99994 | 0.6504 | 0.7998 |
| Xylolabs Q8_0 | 2.011.480.224 | 0.99965 | 0.99977 | 0.99986 | 0.6476 | 0.7898 |
| Xylolabs Q6_K | 1.555.978.816 | 0.99878 | 0.99919 | 0.99953 | 0.6609 | 0.8051 |
| Xylolabs Q5_K_M | 1.410.709.056 | 0.99730 | 0.99823 | 0.99892 | 0.6536 | 0.7964 |
| Xylolabs Q2_K | 968.130.112 | 0.90717 | 0.93687 | 0.96059 | 0.6454 | 0.7974 |

En 300 imagenes de Flickr30k con Q8_0 + mmproj-F16, la similitud coseno media frente a BF16 es 0.99805, con I2C R@1 del 94.0% y C2I R@1 del 93.7%. La model card advierte que Q2_K (por debajo de 4.5 bpw) esta pensado para entornos con memoria muy limitada y muestra una caida notable en similitud coseno (0.907 en 2048 dims).

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0.97 GB (Q2_K) y ~2.73 GB (Q8_0-XL) para los pesos de texto; anadir ~0.67 GB del proyector de vision en F16 si se procesan imagenes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0 con vision; A100, H100 o RTX 4090 para mayor throughput y lotes grandes.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB de VRAM (GTX 1660, RTX 3060, RTX 4060) usando Q5_K_M o Q6_K; Q8_0-XL requiere ~3 GB solo para pesos.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling last -ngl 99 -c 8192`), con `wemm_embed.py` para el pooling MRL; compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-2B-GGUF | 1.88B | 8192 | Si (texto + imagen) | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-2B (base) | 1.88B | no disponible | Si | Apache-2.0 | safetensors (no confirmado) |
| Modelos de embeddings de ~2B en GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente de extraccion de caracteristicas: no genera texto ni responde instrucciones.
- La cuantizacion Q2_K degrada la similitud coseno a 0.907 en 2048 dimensiones; no se recomienda para produccion con requisitos de calidad altos.
- El proyector de vision debe mantenerse en F16; cuantizarlo a Q8_0 degrada la recuperacion cross-modal.
- Los idiomas soportados no estan documentados en la informacion disponible.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios fuera de los evaluados (SciFact, Flickr30k).
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE`.
- El script `wemm_embed.py` es necesario para aplicar correctamente el pooling MRL; usar `llama-server --embeddings` sin el script puede no reproducir las dimensiones truncadas esperadas.
- La fecha de creacion del repo (2026-12-10) es posterior a la fecha actual; verificar la procedencia del artefacto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/MANIFEST
