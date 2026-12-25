# Xylolabs/WeMM-Embedding-9B-GGUF

## Resumen

WeMM-Embedding-9B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-9B, preparada por Xylolabs para su uso con llama.cpp. El modelo convierte texto e imagenes en vectores densos normalizados y admite dimensiones de salida variables mediante Matryoshka Representation Learning (MRL), desde 64 hasta 4096 dimensiones. Con 7.935.693.312 parametros, esta pensado para tareas de recuperacion y busqueda semantica, tanto texto-texto como texto-imagen e imagen-texto.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de embeddings multimodal de 9B en entornos locales o sin GPU de gama alta, algo que la version original de Tencent dificulta al no estar en formato llama.cpp. Xylolabs publica una bateria completa de cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M y Q2_K) con mediciones de degradacion frente a BF16, ademas de un proyector visual independiente en F16 para conservar la calidad en recuperacion entre modalidades.

El repositorio ocupa 50.2 GB y ha acumulado 6058 descargas desde su creacion el 10 de diciembre de 2026. Se publica bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la informacion proporcionada) |
| Parametros totales | 7.935.693.312 (aproximadamente 7.9B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K (etiqueta `imatrix` en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye proyector visual WeMM-Embedding-9B-mmproj-F16.gguf de 0.92 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base tencent/WeMM-Embedding-9B (si es transformer puro, hibrido o multimodal con encoder dedicado) ni sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos o si se aplicaron tecnicas de RLHF/DPO. La informacion proporcionada tampoco detalla el proceso de cuantizacion mas alla de indicar el uso de la etiqueta `imatrix` y de la mencion a versiones Xylolabs con sufijos propios (Q8_0-XL).

Lo que si se documenta es el procedimiento de extraccion de embeddings: `wemm_embed.py` lee el estado oculto crudo del token final `` (ID 248077), recorta a la dimension solicitada con `--dimension` (rango de 64 a 4096, compatible con MRL), convierte a BF16 y aplica normalizacion L2 en BF16. El proyector visual se mantiene en F16 porque, segun el autor, la cuantizacion Q8_0 del proyector introduce deriva en las activaciones visuales por token que perjudica la recuperacion entre modalidades.

## Capacidades

- Generacion de embeddings densos para texto, con dimension configurable entre 64 y 4096 gracias a MRL.
- Embeddings de imagenes mediante proyector visual dedicado (`WeMM-Embedding-9B-mmproj-F16.gguf`).
- Recuperacion entre modalidades: texto a imagen, imagen a texto y texto a texto.
- Soporte de extraccion de features en llama.cpp con `llama-server --embeddings --pooling last`.
- Capacidad de ejecucion local en CPU o GPU mediante llama.cpp.
- No se documenta soporte de tool calling, agentes, ni generacion de texto libre (el pipeline es `feature-extraction`).

## Casos de uso

- Busqueda semantica de documentos: indexar corpus textuales con embeddings de 256 o 512 dimensiones (MRL) para reducir memoria en el indice vectorial manteniendo la similitud coseno por encima de 0.999 respecto a BF16 en cuantizaciones Q5_K_M o superiores.
- Recuperacion multimodal texto-imagen: procesar fotos con el proyector F16 y consultar el indice con texto natural, aprovechando la tasa Recall@1 de 96.3% en C2I y 94.3% en I2C medida sobre Flickr30k con Q8_0.
- Deteccion de duplicados y agrupamiento de imagenes: generar embeddings de un catalogo de imagenes y aplicar clustering para deduplicacion, con Q4_K_M como compromiso entre tamano (5.49 GB) y fidelidad.
- RAG local en equipos sin GPU dedicada: desplegar llama-server con Q4_K_M en una workstation y servir embeddings para un sistema de recuperacion aumentada sin depender de APIs externas.
- Búsqueda dentro de bibliotecas cientificas: la evaluacion con SciFact (nDCG@10 de 0.6171 con Q4_K_M) indica viabilidad en dominios especializados, aunque con margen de mejora frente a modelos de recuperacion dedicados.
- Filtrado de contenido visual en pipelines de moderacion: comparar embeddings de imagenes entrantes contra prototipos almacenados para clasificacion aproximada por similitud coseno.
- Recomendacion de contenido: construir representaciones conjuntas de texto y portadas/miniaturas para sistemas de recomendacion por similitud.

## Benchmarks y rendimiento

La model card publica una evaluacion de similitud coseno frente a BF16 sobre 2.170 textos (dimensiones 4096, 256 y 64) y un test de recuperacion SciFact con 300 consultas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 11.345.722.176 | 0.99980 | 0.99985 | 0.99991 | 0.6188 | 0.7731 |
| Q8_0 | 8.445.754.176 | 0.99948 | 0.99961 | 0.99977 | 0.6209 | 0.7698 |
| Q6_K | 6.524.085.696 | 0.99879 | 0.99909 | 0.99948 | 0.6174 | 0.7764 |
| Q5_K_M | 5.767.882.176 | 0.99764 | 0.99820 | 0.99895 | 0.6240 | 0.7848 |
| Q4_K_M | 5.485.995.456 | 0.99553 | 0.99663 | 0.99803 | 0.6171 | 0.7764 |
| Q3_K_M | 4.185.662.912 | 0.97315 | 0.97968 | 0.98750 | 0.6451 | 0.7820 |
| IQ3_M | 3.977.520.576 | 0.97208 | 0.97925 | 0.98772 | 0.6212 | 0.7742 |
| Q2_K | 3.492.701.632 | 0.93622 | 0.95184 | 0.97145 | 0.6452 | 0.8178 |

Las cuantizaciones por debajo de 4.5 bpw (Q3_K_M, IQ3_M, Q2_K) estan marcadas como destinadas a entornos con memoria limitada. Sobre 300 imagenes de Flickr30k con Q8_0 y proyector F16, la similitud coseno media frente a BF16 es 0.99575, con Recuperacion I2C R@1 del 94.3% y C2I R@1 del 96.3%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8.4 GB en Q8_0, 5.8 GB en Q5_K_M, 5.5 GB en Q4_K_M y 3.5 GB en Q2_K, segun los tamanos de archivo publicados; hay que anadir memoria para activaciones y el proyector visual (0.92 GB en F16).
- Cabe en GPU de consumo: si, una RTX 4090 (24 GB) ejecuta Q8_0 sin problema; una RTX 3090, 4080 o similar de 16 GB ejecuta Q6_K o Q5_K_M; tarjetas de 12 GB pueden usar Q4_K_M con margen.
- GPU recomendadas: A100, H100 o L40S en entornos de produccion con alto volumen; RTX 4090 o A6000 para desarrollo y pruebas.
- Opciones de despliegue: llama.cpp, llama-server con `--embeddings --pooling last -ngl 99`; el ejemplo de la model card usa `-c 8192`. Tambien es compatible con el ecosistema GGUF de Ollama y cualquier frontend que consuma llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos de embeddings multimodales de tamano similar en la informacion proporcionada. Como referencia del propio modelo base, el repositorio indica que las cuantizaciones GGUF preservan la similitud coseno frente a BF16 por encima de 0.995 en Q4_K_M o superiores, lo que permite usar esta version como sustituto practico del checkpoint original.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| WeMM-Embedding-9B-GGUF (este) | 7.94B | no disponible | GGUF | Apache-2.0 |
| tencent/WeMM-Embedding-9B (base) | 7.94B | no disponible | safetensors (inferido) | Apache-2.0 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El proyector visual debe mantenerse en F16: usar Q8_0 en el proyector provoca deriva en activaciones visuales por token y empeora la recuperacion entre modalidades.
- Las cuantizaciones Q3_K_M, IQ3_M y Q2_K presentan caidas notables de similitud coseno frente a BF16 (por debajo de 0.98) y solo se recomiendan en escenarios con poca memoria.
- No se documentan los idiomas soportados: el rendimiento multilingue no esta garantizado.
- No se proporcionan datos sobre sesgos, alucinacion (aunque en modelos de embedding el riesgo es indirecto) ni evaluaciones estandar como MTEB.
- El modelo es de extraccion de features, no un LLM generativo: no sirve para generar texto, codigo ni dialogos.
- El parametro `--pooling last` y el marcador `<__media__>` son requisitos especificos del flujo de llama-server documentado; configuraciones distintas pueden producir embeddings incorrectos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por si contiene atribuciones adicionales.
- El repositorio es grande (50.2 GB) al incluir todas las cuantizaciones; descargar solo el archivo necesario reduce el impacto de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-9B
- Guia de despliegue de Xylolabs: https://modelzoo.xylolabs.com/m/wemm-embedding-9b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
