# Xylolabs/WeMM-Embedding-2B-GGUF

## Resumen

WeMM-Embedding-2B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-2B, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) que genera representaciones vectoriales tanto de texto como de imagenes, con soporte para Matryoshka Representation Learning (MRL), lo que permite truncar el vector de embedding a dimensiones reducidas (64, 256, 2048 o 4096) sin reentrenar.

El modelo base cuenta con aproximadamente 1.881 millones de parametros (1,88 B) y esta orientado a tareas de recuperacion y busqueda semantica multimodal. La version GGUF incluye un proyector multimodal separado (mmproj-F16, 0,67 GB) que habilita la entrada de imagenes. Su relevancia actual radica en que permite desplegar un modelo de embeddings multimodal de 2 B en hardware modesto mediante cuantizacion, con perdidas de fidelidad muy bajas respecto al BF16 original en las cuantizaciones Q5_K_M y superiores.

La licencia Apache-2.0 y la compatibilidad con llama.cpp lo convierten en una opcion practica para pipelines de RAG multimodal, busqueda de imagenes y sistemas de recomendacion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/WeMM-Embedding-2B; detalles internos no disponibles) |
| Parametros totales | 1.881.329.472 (aprox. 1,88 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server con `-c 8192`; maximo oficial no disponible) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q2_K (GGUF); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base es tencent/WeMM-Embedding-2B, un modelo de embeddings multimodales de aproximadamente 1,88 B de parametros. La informacion disponible no detalla la arquitectura interna del transformer, el numero de tokens de entrenamiento ni la composicion del dataset. Se sabe que soporta Matryoshka Representation Learning (MRL), tecnica que entrena el modelo para que los prefijos truncados del vector de embedding mantengan calidad semantica, permitiendo dimensiones de 64 a 4096.

La version GGUF ha sido cuantizada por Xylolabs con tecnicas de imatrix (etiqueta `imatrix` en el repo) y publica metricas de fidelidad frente al BF16 original: similitud coseno media sobre 2.170 textos en dimensiones 2048, 256 y 64, y evaluacion de recuperacion en SciFact (300 consultas). Para imagen, se evaluo sobre 300 imagenes de Flickr30k con Q8_0 + mmproj-F16, obteniendo similitud coseno media de 0,99805 frente a BF16, con I2C R@1 del 94,0 % y C2I R@1 del 93,7 %. El script `wemm_embed.py` implementa el pooling MRL leyendo el estado oculto del token final `` (ID 248077), recortando a la dimension deseada, convirtiendo a BF16 y normalizando L2 en BF16.

## Capacidades

- Generacion de embeddings de texto con dimensiones configurables de 64 a 4096 mediante MRL.
- Generacion de embeddings de imagen mediante el proyector multimodal `WeMM-Embedding-2B-mmproj-F16.gguf`.
- Recuperacion multimodal texto-imagen e imagen-texto (I2C y C2I evaluados en Flickr30k).
- Busqueda semantica y recuperacion de documentos (evaluado en SciFact con nDCG@10 y Recall@10).
- Compatibilidad con llama.cpp y `llama-server` en modo embeddings (`--embeddings --pooling last`).
- Soporte de marcador de medios (`LLAMA_MEDIA_MARKER='<__media__>'`) para pasar imagenes a llama-server.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- RAG multimodal en produccion: indexar documentos de texto e imagenes en una misma base vectorial usando embeddings de 256 o 512 dimensiones (MRL), reduciendo el coste de almacenamiento y acelerando la busqueda con perdidas minimas de calidad respecto a 2048 dimensiones.
- Busqueda de imagenes por texto: desplegar llama-server con el proyector mmproj-F16 y generar embeddings de imagen y consulta para recuperar imagenes relevantes (I2C R@1 del 94,0 % en Flickr30k con Q8_0).
- Atencion al cliente con base de conocimiento: usar el modelo para recuperar fragmentos de documentacion o FAQs en un chatbot, aprovechando la ventana de 8192 tokens para indexar pasajes largos.
- Sistemas de recomendacion de contenido: calcular similitud coseno entre embeddings de items (texto o imagen) para sugerir productos, articulos o medios relacionados.
- Deduplicacion y clustering de imagenes: generar embeddings de imagen con el proyector F16 y agrupar o detectar duplicados en catalogos grandes, con la opcion Q5_K_M o Q6_K para reducir VRAM.
- Clasificacion zero-shot de textos: usar los embeddings como caracteristicas de entrada para clasificadores ligeros en tareas de moderacion o etiquetado, aprovechando la dimension truncada de 64 para modelos downstream pequenos.
- Verificacion de hechos y recuperacion cientifica: emplear el modelo en pipelines de fact-checking sobre corpus tipo SciFact, donde se han publicado metricas de recuperacion (nDCG@10 de 0,6476 con Q8_0).

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs en la model card (similitud coseno media frente a BF16 en 2.170 textos; SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 2.732.171.424 | 0,99988 | 0,99992 | 0,99994 | 0,6504 | 0,7998 |
| Q8_0 | 2.011.480.224 | 0,99965 | 0,99977 | 0,99986 | 0,6476 | 0,7898 |
| Q6_K | 1.555.978.816 | 0,99878 | 0,99919 | 0,99953 | 0,6609 | 0,8051 |
| Q5_K_M | 1.410.709.056 | 0,99730 | 0,99823 | 0,99892 | 0,6536 | 0,7964 |
| Q2_K | 968.130.112 | 0,90717 | 0,93687 | 0,96059 | 0,6454 | 0,7974 |

Nota: Q2_K esta por debajo de 4,5 bits por peso y esta pensada para entornos con memoria muy limitada; la caida de fidelidad es notable (coseno 0,907 en 2048 dimensiones). En imagen (300 imagenes de Flickr30k, Q8_0 + mmproj-F16): similitud coseno media 0,99805 frente a BF16, I2C R@1 94,0 % y C2I R@1 93,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB (Q2_K), 1,4 GB (Q5_K_M), 1,6 GB (Q6_K), 2,0 GB (Q8_0) y 2,7 GB (Q8_0-XL) para los pesos; anadir unos 0,67 GB si se usa el proyector multimodal mmproj-F16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para Q8_0 con proyector; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. En entornos de servidor, A100 o H100 no son necesarias para este tamano, pero permiten mayor throughput por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` en modo `--embeddings --pooling last`), compatible con el ecosistema llama.cpp; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-2B-GGUF (Xylolabs) | 1,88 B | 8192 (uso en ejemplo; max. no disponible) | Si (texto + imagen) | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-2B (base) | 1,88 B | no disponible | Si (texto + imagen) | Apache-2.0 | safetensors (no confirmado) |
| no disponible | - | - | - | - | - |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada; la unica referencia clara es el modelo base tencent/WeMM-Embedding-2B, del que esta version GGUF es una cuantizacion.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para extraccion de embeddings; no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantizacion Q2_K degrada la fidelidad de forma significativa (coseno 0,907 frente a BF16 en 2048 dimensiones); no se recomienda para produccion salvo en entornos con memoria muy limitada.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede garantizar el rendimiento multilingue.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento en dominios fuera de los evaluados (SciFact y Flickr30k).
- El uso de imagenes requiere pasar el marcador `LLAMA_MEDIA_MARKER='<__media__>'` a llama-server y cargar el proyector mmproj-F16; sin el proyector, solo funciona con texto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio por si incluye atribuciones adicionales.
- La longitud maxima de contexto oficial no esta documentada; el valor de 8192 aparece unicamente en el ejemplo de uso.
- El repositorio tiene 0 likes y 1.484 descargas en el momento de la consulta; es una publicacion reciente (creada el 10 de diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/MANIFEST
- Repositorio Xylolabs (referencia de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
