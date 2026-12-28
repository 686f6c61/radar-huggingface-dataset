# Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B-GGUF es la cuantizacion en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs el 10 de diciembre de 2026. Se trata de un modelo de extraccion de caracteristicas (pipeline feature-extraction) que genera embeddings de texto e imagen destinados a tareas de recuperacion, busqueda semantica y clustering.

El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales y 3B activos, con 34.151.555.712 parametros de pesos completos segun los metadatos del Hub. La version GGUF permite ejecutarlo con llama.cpp y llama-server, e incluye un proyector multimodal independiente (WeMM-Embedding-Omni-35B-A3B-mmproj-F16.gguf, 0.90 GB) para entradas de imagen, asi como el script wemm_embed.py para el pooling de prefijos Matryoshka (MRL) en BF16.

Su relevancia radica en que ofrece embeddings multimodales de alta dimension (hasta 2048, con truncamiento MRL a 256 y 64) en un formato ejecutable localmente con llama.cpp, con cuantizaciones optimizadas (Q4_K_M-XL, IQ4_XS, Q3_K_M) que caben en GPUs de 24 GB con contextos de hasta 128K, y en 32 GB o mas con contextos de hasta 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, inferida de la nomenclatura 35B-A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 34.151.555.712 (segun metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 128K con IQ4_XS (24 GB) y hasta 256K con Q4_K_M-XL (32 GB o mas) |
| Tipos de cuantizacion | Q4_K_M-XL (22,7 GB), IQ4_XS (18,5 GB), Q3_K_M (16,5 GB); proyector mmproj en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF F16 |

## Arquitectura y entrenamiento

El modelo base tencent/WeMM-Embedding-Omni-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos por token. Esta ficha corresponde a la conversion a GGUF realizada por Xylolabs, que no documenta cambios en la arquitectura sino en la representacion de los pesos: cuantizaciones Q4_K_M-XL, IQ4_XS y Q3_K_M generadas con imatrix, segun las etiquetas del repositorio.

La model card no proporciona detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la integracion con llama.cpp mediante un estado de embedding final (ID 248077) que el cliente wemm_embed.py extrae y normaliza en BF16, ademas del soporte de Matryoshka Representation Learning (MRL) para truncar embeddings a 2048, 256 o 64 dimensiones sin reentrenar. El proyector de imagen se distribuye como archivo GGUF F16 separado de 0.90 GB y se activa mediante el marcador LLAMA_MEDIA_MARKER.

## Capacidades

- Generacion de embeddings de texto con dimensiones configurables (2048, 256, 64) mediante MRL.
- Generacion de embeddings de imagen mediante el proyector multimodal F16 incluido.
- Extraccion de caracteristicas para tareas de recuperacion y busqueda semantica (pipeline feature-extraction).
- Soporte de contextos largos: hasta 128K tokens con IQ4_XS y hasta 256K con Q4_K_M-XL.
- Compatibilidad con llama.cpp y llama-server en modo --embeddings con pooling last.
- Capacidad multimodal limitada: texto e imagen; el audio requiere el runtime upstream de WeMM-Embedding, no incluido en esta version GGUF.
- No se documentan capacidades de generacion de texto, razonamiento, tool calling, function calling ni agentes, al ser un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica de documentos: indexar corpus de cientos de miles de textos con embeddings de 256 o 64 dimensiones (via MRL) para reducir el coste de almacenamiento y acelerar la recuperacion, manteniendo alta fidelidad respecto a BF16 (coseno 0.99787 en Q4_K_M-XL a 256 dimensiones).
- Recuperacion aumentada de generacion (RAG): usar el modelo como encoder de consultas y fragmentos con contexto de hasta 128K-256K tokens para indexar documentos extensos sin troceado agresivo.
- Busqueda de imagenes por texto: emplear el proyector F16 para indexar imagenes y consultas textuales en un mismo espacio vectorial, habilitando busqueda multimodal en catalogos de productos o archivos de medios.
- Filtrado y deduplicacion de datasets: calcular embeddings de 64 dimensiones para agrupar o eliminar duplicados en corpus masivos antes de entrenar otros modelos, con coste reducido.
- Clusterizacion tematica de noticias o tickets de soporte: generar embeddings de 256 dimensiones en local con llama.cpp y aplicar clustering para clasificar automaticamente grandes volumenes de texto.
- Sistemas de recomendacion basados en contenido: representar items textuales y visuales en un espacio comun para calcular similitudes y generar recomendaciones.
- Recuperacion cientifica: la model card reporta resultados en SciFact (nDCG@10 de 0.8402 y Recall@10 de 0.9567 con Q4_K_M-XL), lo que lo hace adecuado para busqueda de evidencia en literatura cientifica.

## Benchmarks y rendimiento

La model card incluye metricas de similitud coseno media frente a BF16 sobre 2.170 textos (dimensiones 2048, 256 y 64) y sobre SciFact (300 consultas). No se reportan MMLU, HumanEval ni GSM8K por tratarse de un modelo de embeddings.

| Cuantizacion | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M-XL | 22.662.696.864 | 0.99723 | 0.99787 | 0.99851 | 0.8402 | 0.9567 |
| IQ4_XS | 18.458.193.824 | 0.99109 | 0.99295 | 0.99518 | 0.8339 | 0.9500 |
| Q3_K_M | 16.545.830.816 | 0.97760 | 0.98294 | 0.98804 | 0.8363 | 0.9533 |

Las cuantizaciones IQ4_XS y Q3_K_M estan marcadas con asterisco por estar por debajo de 4,5 bpw y destinarse a entornos con memoria limitada. No hay comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para IQ4_XS (18,5 GB de pesos) con contexto de 128K; 32 GB o mas para Q4_K_M-XL (22,7 GB de pesos) con contexto de 256K. Cada archivo se dimensiona para incluir KV cache, proyector de imagen y 1 GB de buffers.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 4090 24GB (compatible con IQ4_XS a contexto 128K) y GPUs de 32 GB o mas para Q4_K_M-XL.
- Cabe en consumer GPU: si, en RTX 4090 24GB con IQ4_XS; en GPUs de 32 GB o mas (por ejemplo, RTX 5090) con Q4_K_M-XL.
- Opciones de despliegue: llama.cpp y llama-server (comando documentado con --embeddings --pooling last -ngl 99 -c 8192 --port 8080), con descarga via hf download.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Otros requisitos: archivo wemm_embed.py para el cliente y la variable de entorno LLAMA_MEDIA_MARKER='<__media__>' para entradas de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-GGUF | 34,15B totales (3B activos) | Hasta 256K segun cuantizacion | GGUF | Apache-2.0 | Hugging Face, 7.122 descargas |
| tencent/WeMM-Embedding-Omni-35B-A3B (upstream) | 34,15B totales (3B activos) | No disponible | Pesos originales (no especificado) | Apache-2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar la version GGUF con su modelo base upstream; no se han proporcionado datos de otros modelos de embeddings multimodales de tamano similar.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, razonamiento ni respuestas; usarlo como chat o generador no es adecuado.
- No soporta audio en esta version GGUF: la model card indica explicitamente que el audio requiere el runtime upstream de WeMM-Embedding.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue, lo que supone un riesgo en despliegues en castellano u otros idiomas.
- Las cuantizaciones IQ4_XS y Q3_K_M estan por debajo de 4,5 bpw y pierden fidelidad respecto a BF16 (coseno 0.99109 y 0.97760 a 2048 dimensiones frente a 0.99723 de Q4_K_M-XL), por lo que se recomiendan solo en entornos con memoria limitada.
- No hay informacion sobre sesgos, tasa de alucinacion ni comportamiento en dominios fuera de los evaluados (textos generales y SciFact).
- Requiere el script wemm_embed.py y el manejo manual del estado de embedding final (ID 248077) con normalizacion L2 en BF16; no es un uso estandar de llama.cpp sin ese cliente.
- La licencia Apache-2.0 permite uso comercial, pero al derivar del modelo base de Tencent conviene revisar el NOTICE del repositorio upstream.
- El repositorio ocupa 59,0 GB en total al incluir todas las cuantizaciones y el proyector; el despliegue debe descargarse archivo a archivo.
- No se han publicado datos de latencia ni throughput, lo que impide estimar costes de servicio en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-35b-a3b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/accuracy.csv
- Graficas de precision: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/resolve/main/accuracy-cosine-dark.png y https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/resolve/main/accuracy-scifact-dark.png
