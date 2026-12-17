# Xylolabs/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por Tencent, genera representaciones vectoriales (embeddings) conjuntas de texto e imagen, con soporte de Matryoshka Representation Learning (MRL) que permite truncar el vector de salida a dimensiones de 64, 256 o 4096 sin reentrenar.

La relevancia de esta publicacion radica en que habilita la inferencia local de un modelo de embeddings de ~7.935 millones de parametros en hardware de consumo mediante cuantizacion GGUF, incluyendo un proyector multimodal (mmproj) en F16 de 0,92 GB para entradas de imagen. El repositorio ocupa 50,2 GB e incluye multiples niveles de cuantizacion (desde Q2_K hasta Q8_0-XL) con tablas de precision frente al modelo BF16 original.

El modelo esta orientado a tareas de feature-extraction (recuperacion, busqueda semantica, clasificacion por similitud) y no a generacion de texto. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de embeddings; detalles en la model card de tencent/WeMM-Embedding-Omni-9B) |
| Parametros totales | 7.935.693.312 (~7,94 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj F16 para imagen) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/WeMM-Embedding-Omni-9B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplico RLHF/DPO. Lo que si se documenta es que se trata de un modelo multimodal de embeddings con capacidad de procesar texto e imagen, y que emplea Matryoshka Representation Learning (MRL), una tecnica que entrena los embeddings para que los prefijos de menor dimension mantengan calidad semantica.

La publicacion de Xylolabs anade un script `wemm_embed.py` que lee el estado oculto crudo del token final `` (ID 248077), recorta a la dimension solicitada (de 64 a 4096), convierte a BF16 y normaliza L2 en BF16. La cuantizacion se realizo con imatrix (segun los tags del repositorio), y se incluye un proyector multimodal `WeMM-Embedding-Omni-9B-mmproj-F16.gguf` de 0,92 GB para entradas de imagen. El audio no esta incluido y requiere el runtime upstream de WeMM-Embedding.

## Capacidades

- Generacion de embeddings de texto con dimensiones configurables de 64 a 4096 (MRL).
- Generacion de embeddings de imagen mediante el proyector multimodal mmproj en F16.
- Recuperacion y busqueda semantica texto-texto e imagen-texto (I2C y C2I).
- Soporte de similitud coseno para clasificacion, deduplicacion y clustering.
- Inferencia local via llama.cpp con pooling `last` y modo `--embeddings`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso (es un modelo de feature-extraction).
- Audio no soportado en esta distribucion GGUF.

## Casos de uso

- Busqueda semantica en bases documentales: indexar documentos como embeddings de 256 o 4096 dimensiones y recuperar por similitud coseno; el recorte MRL permite equilibrar tamano de indice y precision.
- Recuperacion multimodal imagen-texto: usar el mmproj F16 para generar embeddings de imagenes y consultas textuales, habilitando busqueda de imagenes por descripcion (I2C R@1 del 98,0% en Flickr30k con Q8_0).
- Deduplicacion y clustering de corpus: generar embeddings de 64 dimensiones para agrupar documentos o imagenes por similitud con bajo coste de almacenamiento.
- Sistemas RAG locales: desplegar llama-server con `--embeddings --pooling last` en una GPU de consumo para alimentar un pipeline de recuperacion sin depender de APIs externas.
- Clasificacion zero-shot por prototipos: comparar embeddings de entradas contra embeddings de etiquetas para clasificar texto o imagen sin entrenamiento adicional.
- Filtrado de contenido y moderacion: calcular similitud frente a embeddings de referencia de contenido prohibido para marcar casos sospechosos.
- Verificacion de afirmaciones (SciFact): usar el modelo para recuperar evidencia cientifica relevante; en SciFact obtiene nDCG@10 de 0,8020-0,8334 segun cuantizacion.

## Benchmarks y rendimiento

Datos publicados por Xylolabs: similitud coseno media frente a BF16 en 2.170 textos (dimensiones 4096, 256 y 64) y SciFact (300 consultas).

| Cuantizacion | Tamano (bytes) | Cosine 4096 | Cosine 256 | Cosine 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 11.345.722.176 | 0,99986 | 0,99990 | 0,99994 | 0,8053 | 0,9310 |
| Q8_0 | 8.445.754.176 | 0,99963 | 0,99975 | 0,99985 | 0,8040 | 0,9277 |
| Q6_K | 6.524.085.696 | 0,99915 | 0,99942 | 0,99966 | 0,8062 | 0,9310 |
| Q5_K_M | 5.767.882.176 | 0,99833 | 0,99888 | 0,99937 | 0,8056 | 0,9260 |
| Q4_K_M | 5.485.995.456 | 0,99702 | 0,99793 | 0,99879 | 0,8020 | 0,9277 |
| Q3_K_M | 4.185.662.912 | 0,97987 | 0,98607 | 0,99159 | 0,8031 | 0,9320 |
| IQ3_M | 3.977.520.576 | 0,97970 | 0,98641 | 0,99222 | 0,8001 | 0,9327 |
| Q2_K | 3.492.701.632 | 0,95193 | 0,96739 | 0,98119 | 0,8334 | 0,9367 |

En 300 imagenes de Flickr30k (Q8_0 + mmproj-F16), la similitud coseno media frente a BF16 es 0,99774, con I2C R@1 del 98,0% y C2I R@1 del 99,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,5 GB (Q2_K) hasta ~11,3 GB (Q8_0-XL), mas ~0,92 GB del mmproj F16 si se procesan imagenes.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0-XL con mmproj; RTX 3080/4070 (10-12 GB) para Q4_K_M o Q5_K_M; GPUs con 6-8 GB para Q3_K_M o Q2_K.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4_K_M o inferiores; Q8_0-XL requiere ~12 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), y el script `wemm_embed.py` para generacion de embeddings con recorte MRL.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota: el audio no esta soportado en esta distribucion; requiere el runtime upstream.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia documentado es el propio modelo base tencent/WeMM-Embedding-Omni-9B en BF16, frente al cual se miden las similitudes coseno de la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo genera embeddings, no texto: no debe usarse para generacion, chat, tool calling ni agentes.
- El audio no esta incluido en esta distribucion GGUF; solo texto e imagen.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, Q2_K) degradan notablemente la similitud coseno frente a BF16 (0,95-0,98 en 4096 dims) y estan pensadas para entornos con memoria limitada.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.
- No se especifican idiomas soportados; el rendimiento multilingue no esta verificado.
- La longitud de contexto de 8192 tokens es el valor usado en el ejemplo; no se confirma como maximo oficial.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio.
- El script `wemm_embed.py` depende del token `` (ID 248077) y del pooling `last`; cambios en el tokenizador o en la configuracion de llama-server pueden romper la generacion de embeddings.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/MANIFEST
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
