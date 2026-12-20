# Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es la distribucion en formato GGUF del modelo de embeddings multimodales WeMM-Embedding-Omni-0.9B de Tencent, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un codificador de caracteristicas (feature-extraction) que genera embeddings de texto e imagen en un espacio vectorial compartido, con soporte de Matryoshka Representation Learning (MRL) para truncar la dimension del vector entre 64 y 4096 sin reentrenar.

La relevancia de esta publicacion radica en que habilita la inferencia local de un modelo de embeddings multimodales de 0,9B parametros (752.145.216 pesos en los metadatos del Hub) sin necesidad de GPU de datacenter, mediante cuantizaciones GGUF optimizadas con imatrix. Xylolabs publica siete variantes de cuantizacion con metricas de fidelidad frente a BF16 (similitud coseno por encima de 0,999 en Q8_0 y Q6_K) y evaluacion de recuperacion en SciFact (nDCG@10 de 0,7727 en Q8_0-XXL).

El repositorio incluye tambien un proyector de vision en F16 (`WeMM-Embedding-Omni-0.9B-mmproj-F16.gguf`, 0,20 GB) y un script `wemm_embed.py` que implementa el pooling de prefijo Matryoshka en BF16. El modelo esta bajo licencia Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 752.145.216 (metadatos del Hub; el nombre comercial indica 0.9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XXL, Q8_0-XL, Q6_K-XL, Q4_K_M-XL, Q8_0, Q5_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con proyector mmproj en F16) |

## Arquitectura y entrenamiento

El modelo base `tencent/WeMM-Embedding-Omni-0.9B` produce embeddings multimodales de texto e imagen en un espacio comun, con soporte de Matryoshka Representation Learning (MRL): el vector de salida puede truncarse a dimensiones de 64 a 4096. El script `wemm_embed.py` lee el estado oculto crudo del token final `` (ID 248077), recorta a la dimension solicitada, convierte a BF16 y normaliza L2 en BF16.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de Xylolabs se han generado con imatrix (calibracion con matriz de importancia) y se evaluaron frente a BF16 en 2.170 textos (dimensiones 4096, 256 y 64) y en SciFact (300 consultas). El proyector de vision se mantiene en F16 porque la cuantizacion Q8_0 introduce deriva en las activaciones visuales por token que perjudica la recuperacion cross-modal.

## Capacidades

- Generacion de embeddings de texto en un espacio vectorial normalizado L2.
- Generacion de embeddings de imagen en el mismo espacio compartido (cross-modal retrieval texto-imagen e imagen-texto).
- Dimension de embedding configurable entre 64 y 4096 mediante truncado Matryoshka (MRL).
- Recuperacion semantica y busqueda por similitud coseno.
- Evaluacion de recuperacion de documentos cientificos (SciFact) como referencia de calidad.
- No soporta audio en esta distribucion GGUF (requiere el runtime upstream de WeMM-Embedding).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica local de documentos: indexar corpus de texto con embeddings de 256 o 1024 dimensiones y recuperar por similitud coseno en un servidor llama.cpp sin GPU de datacenter.
- Recuperacion multimodal texto-imagen: indexar un catalogo de imagenes con el proyector F16 y consultar con texto (o viceversa) para buscadores de productos o archivos fotograficos.
- RAG en entornos con recursos limitados: usar la variante Q5_K_M (577 MB) o Q4_K_M-XL (848 MB) para generar embeddings de chunks en pipelines de generacion aumentada por recuperacion que corren en CPU o en GPUs consumer.
- Deduplicacion y clustering de contenido: agrupar noticias, tickets o descripciones de producto por similitud vectorial usando dimensiones reducidas (64-256) para ahorrar memoria en el indice.
- Filtrado de contenido y moderacion: comparar embeddings de entradas de usuario contra un conjunto de referencia de contenido no deseado en tiempo real.
- Recomendacion basada en contenido: construir perfiles de usuario como media de embeddings de articulos consumidos y recomendar items cercanos en el espacio vectorial.
- Recuperacion cientifica: el rendimiento medido en SciFact (nDCG@10 de 0,7727 en Q8_0-XXL) lo hace adecuado para busqueda de literatura cientifica con consultas en lenguaje natural.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 (similitud coseno media en 2.170 textos y recuperacion en SciFact con 300 consultas), segun la model card:

| Cuantizacion | Tamano (bytes) | Coseno 1024 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XXL | 1.112.937.728 | 0,99987 | 0,99989 | 0,99992 | 0,7727 | 0,9020 |
| Q8_0-XL | 1.030.362.368 | 0,99982 | 0,99985 | 0,99990 | 0,7710 | 0,9003 |
| Q6_K-XL | 904.843.328 | 0,99934 | 0,99947 | 0,99966 | 0,7670 | 0,8930 |
| Q4_K_M-XL | 848.072.768 | 0,99461 | 0,99579 | 0,99734 | 0,7706 | 0,9003 |
| Q8_0 | 811.574.528 | 0,99958 | 0,99967 | 0,99979 | 0,7694 | 0,8997 |
| Q5_K_M | 577.790.016 | 0,99622 | 0,99709 | 0,99822 | 0,7682 | 0,8936 |
| Q2_K | 422.118.464 | 0,88301 | 0,90772 | 0,94098 | 0,6887 | 0,8172 |

La Q2_K (por debajo de 4,5 bits por peso) muestra una caida notable de fidelidad (coseno 0,883 en 1024 dimensiones) y esta indicada para entornos con memoria muy limitada. No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: entre 0,42 GB (Q2_K) y 1,11 GB (Q8_0-XXL) para los pesos; anadir 0,20 GB del proyector de vision en F16 si se procesan imagenes.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp.
- GPUs de datacenter (A100, H100) no son necesarias; el modelo es de 0,9B parametros y puede ejecutarse en paralelo con alta concurrencia.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--embeddings --pooling last -ngl 99 -c 8192`; el repositorio indica compatibilidad con endpoints y con el ecosistema GGUF.
- Para imagenes: pasar `--mmproj WeMM-Embedding-Omni-0.9B-mmproj-F16.gguf` y definir `LLAMA_MEDIA_MARKER='<__media__>'` al enviar imagenes a `llama-server`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---:|---:|---|---|---|
| WeMM-Embedding-Omni-0.9B-GGUF (este) | 752 M | 8192 | Texto + imagen | Apache-2.0 | GGUF |
| WeMM-Embedding-Omni-0.9B (upstream Tencent) | 0,9B | no disponible | Texto + imagen + audio | Apache-2.0 | safetensors |
| Otros modelos de embeddings de ~0,5-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar esta distribucion GGUF con su modelo base upstream; no se dispone de datos de modelos competidores comparables en la busqueda realizada.

## Limitaciones y advertencias

- No soporta audio en esta distribucion GGUF; solo texto e imagen. Para audio hay que usar el runtime upstream de WeMM-Embedding.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings.
- Riesgo de deriva en recuperacion cross-modal si se cuantiza el proyector de vision; el autor recomienda mantenerlo en F16.
- La cuantizacion Q2_K degrada la fidelidad de forma significativa (coseno 0,883 en 1024 dimensiones frente a 0,99987 en Q8_0-XXL) y no deberia usarse en produccion con requisitos de precision.
- No se dispone de informacion sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento.
- Requiere el script `wemm_embed.py` para el pooling Matryoshka correcto; el pooling por defecto de llama.cpp no reproduce el comportamiento del modelo upstream.
- La dimension de embedding debe elegirse antes de construir el indice vectorial; cambiar de dimension exige reindexar.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` y `LICENSE` del repositorio para obligaciones de atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF
- Modelo base upstream: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-0.9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md, accuracy.csv y MANIFEST: en el propio repositorio de Hugging Face
