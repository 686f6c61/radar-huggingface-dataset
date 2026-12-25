# Xylolabs/WeMM-Embedding-2B-GGUF

## Resumen

WeMM-Embedding-2B-GGUF es la conversion a formato GGUF del modelo multimodal de embeddings tencent/WeMM-Embedding-2B, publicada por Xylolabs para su uso con llama.cpp. El modelo genera representaciones vectoriales densas a partir de texto e imagenes, y soporta Matryoshka Representation Learning (MRL), lo que permite truncar el vector resultante a dimensiones como 64, 256, 1024 o 4096 sin reentrenar.

Xylolabs distribuye varias cuantizaciones (Q2_K, Q5_K_M, Q6_K, Q8_0 y Q8_0-XL) generadas con imatrix, junto con un proyector de vision separado en F16 (WeMM-Embedding-2B-mmproj-F16.gguf, 0,67 GB) para entradas de imagen. La model card reporta que Q8_0 mantiene una similitud coseno media de 0,99965 frente al modelo BF16 original en textos, y de 0,99805 en imagenes de Flickr30k.

El modelo es relevante para quienes necesitan un endpoint de embeddings multimodal autoalojado, ligero y con licencia Apache 2.0, que se puede servir directamente con llama-server usando la bandera --embeddings y el modo de pooling last. El repositorio ocupa 9,4 GB en total y acumula 2.608 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings (texto + vision), con MRL y pooling de prefijos; proyector de vision separado |
| Parametros totales | 1.881.329.472 (~2 B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens segun el ejemplo de llama-server (-c 8192) |
| Tipos de cuantizacion | Q2_K, Q5_K_M, Q6_K, Q8_0, Q8_0-XL; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); proyector de vision GGUF F16 |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura interna del modelo base tencent/WeMM-Embedding-2B; se limita a indicar que se trata de un modelo de embeddings multimodal con Matryoshka Representation Learning. El mecanismo de extraccion empleado por el script wemm_embed.py consiste en leer el estado oculto crudo del token final de embedding (ID 248077), recortarlo a la dimension deseada (de 64 a 4096), convertirlo a BF16 y aplicar normalizacion L2 en BF16. Para entradas de imagen se utiliza el proyector de vision mmproj, que los scripts conectan mediante la variable LLAMA_MEDIA_MARKER con el valor "<__media__>".

No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO u otras innovaciones del entrenamiento en la informacion disponible. La cuantizacion se realizo con imatrix (matrices de importancia) y la model card justifica mantener el proyector de vision en F16 porque la cuantizacion Q8_0 del mismo introduce deriva en las activaciones visuales por token que afecta a la recuperacion cross-modal.

## Capacidades

- Generacion de embeddings de texto de alta calidad, con dimensiones truncables de 64 a 4096 gracias a MRL.
- Embeddings multimodales de imagen para tareas de recuperacion cross-modal (texto-imagen e imagen-texto).
- Recuperacion semantica y busqueda de similitud, evaluada en SciFact (recuperacion documental cientifica).
- Emite representaciones normalizadas L2 en BF16 listas para busqueda por producto escalar o similitud coseno.
- Compatible con llama-server en modo embeddings (--embeddings --pooling last) y con la bandera --mmproj para imagenes.
- Extraccion mediante script dedicado wemm_embed.py que soporta --text y --image, ademas de --dimension.
- No dispone de capacidades de generacion de texto, razonamiento, tool calling ni agentes, al ser exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar fragmentos de texto en una base vectorial con vectores de 256 o 1024 dimensiones y recuperarlos por similitud coseno, aprovechando que MRL permite reducir dimension sin reentrenar.
- Recuperacion cross-modal en catalogos de producto: generar embeddings con wemm_embed.py --image y --text sobre el mismo espacio vectorial para permitir busquedas de imagenes mediante texto, con I2C R@1 del 94,0% segun la model card.
- Motores de respuesta aumentada (RAG): servir el modelo con llama-server --embeddings y consumirlo via endpoints compatibles para vectorizar consultas y pasajes en pipelines de RAG.
- Recuperacion cientifica: indexar articulos y abstracts para busqueda por similitud, con SciFact nDCG@10 de 0,6504 en Q8_0-XL como referencia de rendimiento.
- Clasificacion y deduplicacion semantica: calcular embeddings de documentos y agruparlos por similitud coseno para detectar duplicados o realizar clustering.
- Despliegue en entornos con RAM limitada: usar la variante Q2_K (968 MB) en equipos modestos cuando la precision reducida es aceptable, frente a Q8_0 (2,0 GB) en servidores.
- Filtrado moderado de imagenes por contenido: comparar embeddings de imagenes entrantes contra vectores de referencia para bloquear o priorizar contenido.

## Benchmarks y rendimiento

La model card reporta similitud coseno media frente al modelo BF16 original y metricas en SciFact, sin comparativas con modelos externos:

| Cuantizacion | Tamano (bytes) | Coseno 2048 dim | Coseno 256 dim | Coseno 64 dim | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 2.732.171.424 | 0,99988 | 0,99992 | 0,99994 | 0,6504 | 0,7998 |
| Xylolabs Q8_0 | 2.011.480.224 | 0,99965 | 0,99977 | 0,99986 | 0,6476 | 0,7898 |
| Xylolabs Q6_K | 1.555.978.816 | 0,99878 | 0,99919 | 0,99953 | 0,6609 | 0,8051 |
| Xylolabs Q5_K_M | 1.410.709.056 | 0,99730 | 0,99823 | 0,99892 | 0,6536 | 0,7964 |
| Xylolabs Q2_K | 968.130.112 | 0,90717 | 0,93687 | 0,96059 | 0,6454 | 0,7974 |

Ademas, en 300 imagenes de Flickr30k con Q8_0 + mmproj-F16, la similitud coseno media respecto a BF16 es de 0,99805, con I2C R@1 del 94,0% y C2I R@1 del 93,7%. La model card advierte que Q2_K (por debajo de 4,5 bpw) esta pensado para configuraciones con poca memoria y presenta una caida notable de fidelidad coseno (0,90717 en 2048 dim).

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,97 GB (Q2_K) y ~2,73 GB (Q8_0-XL) para los pesos, mas 0,67 GB del proyector de vision F16 si se procesan imagenes y el espacio de activaciones para contexto de 8192 tokens.
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM libre para Q8_0 mas proyector; modelos como RTX 3090, RTX 4090, A100 o H100 sobran ampliamente. El modelo cabe en GPUs consumer como RTX 3060 (12 GB) o incluso GTX 1660/T4 de 8 GB en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (llama-server con --embeddings --pooling last --mmproj), exclusion de inferencia via script wemm_embed.py, y aprovechamiento de endpoints compatibles indicados por el tag endpoints_compatible.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput en la informacion disponible; el uso de --ngl 99 en el ejemplo sugiere descarga completa en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de embeddings en la informacion disponible. Como referencia del mismo espacio de trabajo puede citarse el modelo base tencent/WeMM-Embedding-2B en BF16, respecto al cual la model card mide la fidelidad de cada cuantizacion; no hay enlaces ni tablas que comparen este modelo con alternativas como BGE-M3 o similares.

| Modelo | Parametros | Contexto | MRL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-2B-GGUF | ~1,88 B | 8192 | Si (64-4096) | Apache-2.0 | GGUF para llama.cpp |
| tencent/WeMM-Embedding-2B (base) | ~1,88 B | no disponible | Si | Apache-2.0 | Pesos originales BF16 |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto ni ejecuta razonamiento, y no debe usarse como LLM.
- La model card no documenta sesgos del modelo base ni de sus datos de entrenamiento; no se puede evaluar la cobertura idiomatica porque el campo de idiomas no esta disponible.
- La cuantizacion Q2_K degrada de forma acusada la similitud coseno (0,90717 en 2048 dim frente a 0,99965 de Q8_0) y esta destinada a configuraciones con poca memoria.
- El proyector de vision debe mantenerse en F16: cuantizarlo a Q8_0, segun la model card, introduce deriva en las activaciones visuales y perjudica la recuperacion cross-modal.
- La combinacion de imagen y llama-server requiere fijar la variable LLAMA_MEDIA_MARKER al valor "<__media__>"; olvidarlo puede impedir el procesamiento correcto de imagenes.
- El ejemplo de llama-server usa -c 8192; no se especifica si el contexto maximo efectivo es mayor, por lo que conviene verificar el limite real del modelo base antes de uso en produccion.
- La licencia Apache-2.0 (con archivos LICENSE y NOTICE incluidos) permite uso comercial, pero no se detallan clasificadores de uso aceptable adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/wemm-embedding-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/MANIFEST
