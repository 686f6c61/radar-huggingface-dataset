# Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un MoE de aproximadamente 34.150 millones de parametros totales y unos 3.000 millones activos (segun el sufijo A3B), disenado para extraer embeddings de texto e imagen en un espacio vectorial comun, con soporte de Matryoshka Representation Learning (MRL) para truncar la dimension de salida entre 64 y 4096.

La relevancia de esta publicacion radica en que traslada un modelo de embeddings omnimodal de gran tamano a un formato ejecutable en llama.cpp, con cuantizaciones Q4_K_M-XL, IQ4_XS y Q3_K_M, manteniendo una similitud coseno media de 0,997 frente a BF16 en la cuantizacion Q4_K_M-XL. Se incluye un proyector de vision en F16 (0,90 GB) para entradas de imagen; el audio no esta cubierto en esta conversion y requiere el runtime original de WeMM-Embedding.

El modelo esta orientado a recuperacion multimodal (texto-texto, texto-imagen, imagen-imagen) y usa la etiqueta de token `` (ID 248077) como punto de extraccion del estado oculto. La ficha del autor reporta metricas de recuperacion en SciFact, lo que lo hace evaluable en tareas de busqueda semantica de documentos cientificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (según nombre A3B del modelo base); detalles internos no disponibles |
| Parametros totales | 34.151.555.712 (34,15 B) |
| Parametros activos | Aproximadamente 3 B (inferido del sufijo A3B; no detallado en la card) |
| Longitud de contexto | 8192 tokens (valor usado en el quickstart con `-c 8192`); máximo oficial no disponible |
| Tipos de cuantizacion | Q4_K_M-XL, IQ4_XS, Q3_K_M (todos en GGUF); proyector de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj F16 para vision) |

## Arquitectura y entrenamiento

El modelo base es tencent/WeMM-Embedding-Omni-35B-A3B, un modelo de embeddings multimodal de tipo Mixture of Experts con 34,15 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La conversion publicada por Xylolabs conserva los pesos del modelo base en formato GGUF y anade un proyector de vision en F16 (`WeMM-Embedding-Omni-35B-A3B-mmproj-F16.gguf`, 0,90 GB), necesario para codificar imagenes en el mismo espacio de embedding que el texto. El proyector se mantiene en F16 porque, segun el autor, la cuantizacion Q8_0 introduce deriva en las activaciones visuales por token que degrada la recuperacion cross-modal.

La extraccion de embeddings en llama.cpp se realiza leyendo el estado oculto del token final `` (ID 248077), aplicando el truncado Matryoshka a la dimension deseada (entre 64 y 4096), convirtiendo a BF16 y normalizando L2 en BF16. Esto permite obtener vectores de distintas dimensiones desde el mismo modelo, util para indexacion con presupuesto de memoria variable. No se detallan en la informacion disponible los datos de entrenamiento, numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto con dimension configurable entre 64 y 4096 (Matryoshka Representation Learning).
- Embeddings de imagen mediante el proyector multimodal F16, alineados con el espacio de embeddings de texto.
- Recuperacion multimodal texto-texto, texto-imagen e imagen-imagen en un unico espacio vectorial.
- Extraccion de features para pipelines de busqueda semantica y clustering.
- Compatibilidad con llama.cpp (`llama-server` con `--embeddings --pooling last`) y con el script auxiliar `wemm_embed.py` para pooling BF16 con truncado MRL.
- Ejecutable en cuantizaciones de 3 a 4,5 bits por peso para entornos con memoria limitada.
- No soporta audio en esta distribucion: el audio requiere el runtime WeMM-Embedding original.
- Soporte de tool calling, agentes y generacion de texto: no aplica (pipeline `feature-extraction`, no es un modelo generativo en esta configuracion).

## Casos de uso

- Busqueda semantica de documentos cientificos: el modelo reporta nDCG@10 de 0,8402 y Recall@10 de 0,9567 en SciFact (Q4_K_M-XL), lo que lo hace adecuado para recuperacion de evidencia en corpus de literatura biomedica con consultas en lenguaje natural.
- Busqueda inversa de imagenes ("Which recording contains people talking?" en el quickstart): permite indexar imagenes y recuperarlas con consultas textuales usando un unico espacio de embeddings, con el proyector F16 anadiendo la modalidad visual.
- Sistemas de recomendacion por similitud: los embeddings truncables a 64, 256 o 2048 dimensiones permiten ajustar el coste de almacenamiento y la latencia de busqueda aproximada segun el presupuesto del indice.
- Deduplicacion de contenido multimodal: comparando embeddings de imagenes y textos en un mismo espacio se pueden detectar duplicados o near-duplicates en repositorios de assets.
- RAG multimodal sobre documentacion tecnica: combinando extraccion de texto e imagenes (diagramas, capturas) en un indice vectorial para alimentar un LLM generativo aguas abajo.
- Clasificacion y clustering no supervisado de imagenes y textos: los vectores normalizados L2 sirven como entrada a k-means, HNSW o clasificadores lineales ligeros sin reentrenar el modelo.
- Moderacion o etiquetado semantico offline: ejecutable en llama.cpp con cuantizacion Q3_K_M o IQ4_XS para equipos con VRAM limitada, sirviendo como extractor de features en pipelines batch.

## Benchmarks y rendimiento

Metricas reportadas por el autor de la conversion (similitud coseno media frente a BF16 en 2.170 textos y nDCG@10/Recall@10 en SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Cos 2048 | Cos 256 | Cos 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-XL | 22.662.696.864 | 0,99723 | 0,99787 | 0,99851 | 0,8402 | 0,9567 |
| Xylolabs IQ4_XS | 18.458.193.824 | 0,99109 | 0,99295 | 0,99518 | 0,8339 | 0,9500 |
| Xylolabs Q3_K_M | 16.545.830.816 | 0,97760 | 0,98294 | 0,98804 | 0,8363 | 0,9533 |

No se han publicado resultados de benchmarks del modelo base frente a otros modelos de embeddings en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22,7 GB para Q4_K_M-XL, 18,5 GB para IQ4_XS y 16,5 GB para Q3_K_M (tamanos de los ficheros GGUF); suma adicional de 0,90 GB si se carga el proyector de vision F16.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB); en consumer, RTX 4090 (24 GB) puede alojar Q4_K_M-XL con margen ajustado y IQ4_XS/Q3_K_M con holgura; GPUs de 16 GB (RTX 4080/5070 Ti) solo admiten Q3_K_M con margen reducido.
- Despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), Ollama si se empaqueta como modificador GGUF compatible, y cualquier runtime que soporte GGUF con pooling; el script `wemm_embed.py` del autor gestiona la extraccion BF16 con truncado MRL.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la GPU, el contexto y la dimension de salida elegida.
- Tamano total del repositorio: 59,0 GB (incluye todas las cuantizaciones y archivos auxiliares).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-GGUF (esta ficha) | 34,15 B totales (~3 B activos) | 8192 (usado en quickstart) | 64-4096 (MRL) | Apache-2.0 | GGUF en HF |
| tencent/WeMM-Embedding-Omni-35B-A3B | 34,15 B totales | No disponible | 64-4096 (MRL) | Apache-2.0 | Pesos originales en HF |
| Alternativas de embeddings multimodales de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de comparativas cuantitativas con otros modelos de embeddings multimodales; las unicas metricas publicadas son las de fidelidad frente a BF16 y SciFact reportadas por el autor de la cuantizacion.

## Limitaciones y advertencias

- No cubre audio: aunque el modelo base es "Omni", esta conversion solo soporta texto e imagen; el audio requiere el runtime upstream de WeMM-Embedding.
- Requiere usar la etiqueta `` (ID 248077) como punto de extraccion y pooling `last`; si se configura otro pooling o token, los embeddings no seran comparables con los de referencia.
- El truncado MRL a dimensiones bajas (64) degrada ligeramente la similitud coseno frente a BF16, aunque en los datos del autor la caida es pequena (coseno 0,98804 con Q3_K_M a 64 dimensiones).
- El proyector de vision en Q8_0 introduce deriva de activaciones visuales; el autor recomienda mantenerlo en F16, lo que anade 0,90 GB de VRAM.
- La cuantizacion Q3_K_M (16,5 GB) esta orientada a entornos con memoria limitada; para produccion con requisitos de recuperacion alta, Q4_K_M-XL ofrece mejor fidelidad (coseno 0,99723).
- La longitud de contexto maxima oficial no esta documentada; el quickstart usa 8192 tokens, pero no se garantiza mas.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion (no aplica al ser extractor de features, pero si el riesgo de recuperar contenido irrelevante en consultas ambiguas).
- No se detallan datos de entrenamiento del modelo base en la informacion proporcionada; para evaluar sesgos y cobertura linguistica habria que consultar la model card de tencent/WeMM-Embedding-Omni-35B-A3B.
- Licencia Apache-2.0 permisiva para uso comercial, con obligaciones de incluir LICENSE y NOTICE.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets y tooling): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/accuracy.csv
