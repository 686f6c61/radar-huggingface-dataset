# Xylolabs/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-5B, realizada por Xylolabs. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) que genera representaciones vectoriales de textos e imagenes, pensado para su uso con llama.cpp y llama-server. El modelo base cuenta con aproximadamente 4.205 millones de parametros y una dimension de embedding maxima de 4096.

La relevancia de esta conversion radica en que permite ejecutar un modelo de embeddings multimodal de 5B en hardware de consumo mediante cuantizacion GGUF, algo que con los pesos originales en BF16 seria inviable en GPUs domesticas. Ademas, incorpora soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el vector de embedding a dimensiones de 64, 256, 2560 o 4096 sin reentrenar, y proporciona un script auxiliar (`wemm_embed.py`) para el pooling por prefijo en BF16.

El modelo esta publicado bajo licencia Apache-2.0, igual que el modelo original de Tencent, y el repositorio incluye tanto los pesos cuantizados como el proyector multimodal (`mmproj`) en F16 para entradas de imagen. No se incluye soporte de audio en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (embedding model) con MRL; detalles internos no disponibles |
| Parametros totales | 4.205.131.776 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `-c 8192` |
| Tipos de cuantizacion | Q8_0-XL, Q4_K_M-XL, Q8_0, Q6_K, Q5_K_M, Q3_K_M (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj en F16 |

## Arquitectura y entrenamiento

La model card de esta conversion no detalla la arquitectura interna del modelo base ni los datos de entrenamiento. Por los metadatos disponibles se sabe que es un modelo de embeddings multimodal (texto e imagen) con dimension de embedding configurable entre 64 y 4096 gracias a Matryoshka Representation Learning. El modelo base es tencent/WeMM-Embedding-Omni-5B, y esta version GGUF se ha generado con cuantizacion imatrix para llama.cpp.

Un detalle tecnico relevante de la conversion es el mecanismo de pooling: `wemm_embed.py` lee el estado oculto crudo del token `` final (ID 248077), recorta a la dimension solicitada, convierte a BF16 y normaliza L2 en BF16. Para imagenes se usa el proyector multimodal `WeMM-Embedding-Omni-5B-mmproj-F16.gguf` (0,67 GB) y la variable de entorno `LLAMA_MEDIA_MARKER='<__media__>'` al pasar imagenes a llama-server. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto con dimensiones truncables (64 a 4096) mediante MRL.
- Generacion de embeddings de imagen a traves del proyector multimodal incluido (mmproj F16).
- Extraccion de caracteristicas para tareas de recuperacion, similitud semantica y busqueda vectorial.
- Soporte de pooling por ultimo token con el script `wemm_embed.py`.
- Compatible con llama.cpp y llama-server (endpoints compatibles).
- Soporte de audio: no incluido en esta conversion (requiere el runtime upstream de WeMM-Embedding).
- Tool calling, agentes y razonamiento multi-paso: no aplicable, es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica de documentos: el modelo genera embeddings de 256 o 4096 dimensiones que se indexan en una base vectorial; la dimension truncable permite equilibrar calidad y coste de almacenamiento segun el corpus.
- Recuperacion aumentada (RAG) en produccion: al ser un modelo GGUF ejecutable en llama.cpp, puede desplegarse junto al LLM generativo en la misma infraestructura sin depender de APIs externas.
- Busqueda multimodal texto-imagen: con el mmproj F16 se pueden indexar imagenes y consultarlas mediante texto (o viceversa) en un espacio vectorial comun, util para catalogos de productos o archivos fotograficos.
- Filtrado y deduplicacion de datasets: los embeddings permiten detectar documentos o imagenes casi duplicados a gran escala antes de entrenar otros modelos.
- Clasificacion y clustering no supervisado: agrupar tickets de soporte, resenas o imagenes por similitud semantica sin entrenar un clasificador especifico.
- Verificacion de hechos y recuperacion cientifica: la model card reporta evaluacion en SciFact (nDCG@10 en torno a 0,82 y Recall@10 en torno a 0,93), lo que lo hace adecuado para recuperacion de evidencia en dominios cientificos.
- Sistemas de recomendacion basados en contenido: representar items (texto e imagen) como vectores y calcular similitud para sugerencias.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16 (similitud coseno media sobre 2.170 textos en dimensiones 4096, 256 y 64, y SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 5.704.395.232 | 0,99984 | 0,99985 | 0,99985 | 0,8190 | 0,9260 |
| Xylolabs Q4_K_M-XL | 4.515.445.952 | 0,99699 | 0,99768 | 0,99832 | 0,8164 | 0,9293 |
| Xylolabs Q8_0 | 4.481.739.232 | 0,99969 | 0,99974 | 0,99978 | 0,8191 | 0,9249 |
| Xylolabs Q6_K | 3.463.541.952 | 0,99918 | 0,99940 | 0,99955 | 0,8209 | 0,9327 |
| Xylolabs Q5_K_M | 3.074.473.152 | 0,99815 | 0,99864 | 0,99901 | 0,8184 | 0,9293 |
| Xylolabs Q3_K_M | 2.261.550.272 | 0,97806 | 0,98391 | 0,98894 | 0,8124 | 0,9249 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos de embeddings (MMLU, MTEB u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 2,3 GB (Q3_K_M) y 5,7 GB (Q8_0-XL) para los pesos, mas el proyector multimodal F16 de 0,67 GB si se procesan imagenes, y el overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas puede ejecutar las cuantizaciones Q4_K_M-XL o Q8_0; para Q8_0-XL se recomienda al menos 8 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, entre otras, usando las cuantizaciones Q4_K_M-XL o inferiores.
- Opciones de despliegue: llama.cpp y llama-server (con `--embeddings --pooling last -ngl 99`), con soporte de endpoints compatibles; el script `wemm_embed.py` gestiona el pooling MRL en BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos de embeddings multimodales en la informacion proporcionada. Como referencia estructural, el modelo base tencent/WeMM-Embedding-Omni-5B tiene 4,2B parametros y dimension de embedding hasta 4096, pero no se han facilitado cifras de rendimiento de alternativas como CLIP, SigLIP o modelos de embeddings de texto como BGE o E5.

## Limitaciones y advertencias

- La conversion no incluye soporte de audio; para entradas de audio es necesario el runtime upstream de WeMM-Embedding.
- La cuantizacion Q3_K_M presenta una caida notable de fidelidad (coseno 0,978 en 2560 dimensiones frente a 0,9998 en Q8_0-XL); la propia model card la marca como destinada a entornos con memoria limitada.
- No hay informacion sobre sesgos, idiomas soportados ni cobertura linguistica en la model card; se desconoce el comportamiento fuera del ingles.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinacion no aplicable en sentido estricto, pero la calidad de recuperacion depende de la cuantizacion elegida y de la dimension de embedding seleccionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.
- El script `wemm_embed.py` y el pooling por token `` (ID 248077) son especificos de esta conversion; cambios en el tokenizador o en llama.cpp podrian requerir ajustes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados y checksums: BENCHMARKS.md, accuracy.csv y MANIFEST dentro del repositorio de Hugging Face.
