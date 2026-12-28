# Xylolabs/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es la cuantizacion en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-3B, publicada por Xylolabs para su ejecucion en llama.cpp. Convierte textos e imagenes en vectores densos normalizados, orientados a tareas de recuperacion (retrieval), busqueda semantica y clasificacion, y anade soporte de Matryoshka Representation Learning (MRL) mediante el cual el cliente puede truncar la salida a dimensiones menores (2048, 256, 64, etc.) sin reentrenar.

El modelo base pertenece a la familia WeMM de Tencent y pesa aproximadamente 1.880 millones de parametros segun los metadatos del Hub (el nombre comercial indica 3B, pero los pesos registrados en el Hub son 1.881.329.472 parametros). La variante GGUF se distribuye con varios niveles de cuantizacion (de Q2_K a Q8_0-XXL) y con un proyector multimodal F16 separado (0,67 GB, `WeMM-Embedding-Omni-3B-mmproj-F16.gguf`) para permitir entradas de imagen.

La relevancia actual radica en que ofrece embeddings multimodales con ventana de contexto de 32K ejecutables en GPU de consumo de 8 GB en cuantizacion Q8_0, con perdidas minimas de fidelidad respecto a BF16 (coseno medio 0,99988 en 2.170 textos). El repositorio acumula 7.387 descargas y se publica bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de busqueda o RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para embeddings (base: tencent/WeMM-Embedding-Omni-3B); pesos en formato GGUF para llama.cpp |
| Parametros totales | 1.881.329.472 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (el ejemplo de referencia usa `-c 8192`; la model card indica que Q8_0 cabe en GPU de 8 GB con contexto 32K) |
| Tipos de cuantizacion | Q2_K, Q4_K_M-XL, Q5_K_M, Q6_K, Q8_0, Q8_0-XL, Q8_0-XXL; proyector multimodal F16 (`mmproj-F16.gguf`, 0,67 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

Tamano del repo: 13,7 GB. Modelo base: `tencent/WeMM-Embedding-Omni-3B` (commit `436b9ecf636d`). Pipeline: `feature-extraction`.

## Arquitectura y entrenamiento

La model card de la variante GGUF no describe la arquitectura interna del modelo base ni los datos de entrenamiento (tokens, composicion del corpus, uso de RLHF/DPO u otras tecnicas de alineacion). Lo que si documenta es el esquema de inferencia: los pesos GGUF se cargan en llama.cpp con `--embeddings --pooling last` y el cliente (`wemm_embed.py`) realiza un pooling de prefijo BF16 sobre el token `` final, normalizando el vector resultante a la dimension solicitada. Este diseno habilita Matryoshka Representation Learning: la salida puede truncarse a 2048, 256 o 64 dimensiones manteniendo alta similitud coseno respecto a BF16.

La innovacion tecnica destacable en esta distribucion es la generacion de cuantizaciones calibradas con imatrix (etiqueta `imatrix` en el repositorio), disponibles en varias configuraciones (Q2_K, Q4_K_M-XL, Q5_K_M, Q6_K, Q8_0, Q8_0-XL, Q8_0-XXL). El soporte de imagen se resuelve mediante el proyector F16 separado; la model card especifica que solo se cubren embeddings de texto e imagen y que el audio requiere el runtime upstream de WeMM-Embedding.

## Capacidades

- Generacion de embeddings de texto en multiples dimensiones via MRL (2048, 256, 64 y valores intermedios mediante truncado).
- Generacion de embeddings de imagen con el proyector multimodal F16 (`mmproj`).
- Recuperacion multimodal (texto-imagen, imagen-imagen, texto-texto) con pooling del ultimo token y normalizacion.
- Soporte de contexto largo (hasta 32K, con 8192 en el ejemplo de referencia).
- Inferencia compatible con llama.cpp y con el servidor `llama-server` en modo `--embeddings --pooling last`.
- Compatibilidad con endpoints compatibles (etiqueta `endpoints_compatible`).
- Capacidad de texto e imagen como entrada, orientada a extraccion de caracteristicas (pipeline `feature-extraction`).
- No incluye embeddings de audio (explicitamente fuera de alcance en esta distribucion GGUF).

## Casos de uso

- Busqueda semantica multimoda en un catalogo de productos: indexar imagenes y fichas de texto con el mismo espacio vectorial usando el proyector F16 y consultar con texto o imagen; las dimensiones MRL permiten reducir el coste de almacenamiento a 64 o 256 dimensiones sin reentrenar.
- Recuperacion de documentos cientificos (SciFact-like): el modelo obtiene nDCG@10 de 0,7976 y Recall@10 de 0,9103 en SciFact (Q8_0-XXL), lo que lo hace adecuado para sistemas de QA sobre literature evaluados con esas metricas.
- RAG sobre corpus empresarial: el contexto de 32K permite embeber fragmentos grandes (paginas, secciones de manuales) sin trocear agresivamente; los embeddings pueden almacenarse a 256 dimensiones para ahorrar espacio en un indice vectorial.
- Moderacion y clasificacion de imagenes y texto: generar embeddings de publicaciones mixtas y entrenar un clasificador ligero sobre ellos (clustering o regresion logistica) para detectar contenido no adecuado.
- Deduplicacion de contenido casi identico en texto e imagen: comparar embeddings normalizados con similitud coseno para consolidar duplicados en archivos editoriales o bibliotecas de assets.
- Recomendacion de contenido visual: representar usuarios (historial textual) y elementos (imagenes) en el mismo espacio vectorial y resolver recomendaciones por vecino mas cercano.
- Despliegue en edge o entornos con GPU de consumo: la variante Q8_0 (2,01 GB) cabe en una GPU de 8 GB con 32K de contexto, lo que permite ejecutar un indice de recuperacion local junto al servidor de embeddings en la misma maquina.

## Benchmarks y rendimiento

La model card reporta similitud coseno media frente a BF16 sobre 2.170 textos (dimensiones 2048, 256 y 64) y metricas de recuperacion en SciFact (300 consultas).

| Cuantizacion | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XXL | 2.732.171.392 | 0,99988 | 0,99991 | 0,99994 | 0,7976 | 0,9103 |
| Q8_0-XL | 2.449.055.872 | 0,99982 | 0,99987 | 0,99991 | 0,7987 | 0,9110 |
| Q8_0 | 2.011.480.192 | 0,99964 | 0,99973 | 0,99983 | 0,7974 | 0,9110 |
| Q4_K_M-XL | 1.911.952.928 | 0,99611 | 0,99697 | 0,99803 | 0,7974 | 0,9077 |
| Q6_K | 1.555.978.784 | 0,99882 | 0,99914 | 0,99945 | 0,7942 | 0,9097 |
| Q5_K_M | 1.410.709.024 | 0,99732 | 0,99803 | 0,99875 | 0,7988 | 0,9097 |
| Q2_K | 968.130.080 | 0,91915 | 0,93684 | 0,95775 | 0,7591 | 0,8819 |

Q2_K esta por debajo de 4,5 bpw y se orienta a entornos con memoria limitada. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks de generacion, dado que el modelo es de embeddings y no de generacion.

## Requisitos de hardware

- VRAM estimada: Q8_0 (2,01 GB) cabe en una GPU de 8 GB con contexto de 32K segun la model card; Q2_K ocupa 0,97 GB y Q8_0-XXL 2,73 GB.
- Proyector multimodal adicional: `WeMM-Embedding-Omni-3B-mmproj-F16.gguf` de 0,67 GB (sumar a la VRAM si se procesan imagenes).
- GPU recomendadas (estimacion): RTX 3070/4060/4070 de 8 GB o superiores para Q8_0 con contexto amplio; A100/H100 solo si se requiere multiples instancias concurrentes o mayor contexto; el ejemplo de la model card usa `-ngl 99` para descargar todas las capas a GPU.
- Cabe en GPU de consumo: si, con Q8_0 en 8 GB; cuantizaciones Q5_K_M y Q6_K ocupan 1,41 GB y 1,56 GB respectivamente y deberian caber en GPUs de 6 GB en adelante.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--embeddings --pooling last`), integrable en pipelines compatibles con endpoints; no se documentan en la informacion disponible despliegues con vLLM, TGI u Ollama para este modelo.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de embeddings multimodales (por ejemplo, CLIP, SigLIP o modelos con MRL). Unicamente se compara consigo mismo entre cuantizaciones, segun la tabla de benchmarks.

| Aspecto | Q8_0-XXL | Q8_0 | Q2_K |
|---|---:|---:|---:|
| Tamano | 2,73 GB | 2,01 GB | 0,97 GB |
| Coseno 2048 | 0,99988 | 0,99964 | 0,91915 |
| SciFact nDCG@10 | 0,7976 | 0,7974 | 0,7591 |
| SciFact Recall@10 | 0,9103 | 0,9110 | 0,8819 |

Modelos comparables externos: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no de generacion: no produce texto, codigo ni razonamiento; su uso esta restringido a representacion vectorial.
- No incluye embeddings de audio en esta distribucion GGUF: la model card indica que el audio requiere el runtime upstream de WeMM-Embedding.
- Los idiomas soportados no estan documentados en la informacion disponible, por lo que la cobertura multilingue no puede garantizarse sin evaluacion propia.
- Riesgo de alucinacion en el sentido generativo no aplica, pero los embeddings pueden verse afectados por sesgos del corpus de entrenamiento del modelo base, no documentado en la model card.
- Q2_K (0,919 de coseno medio en 2048 dimensiones y nDCG@10 0,7591 en SciFact) degrada notablemente la calidad: solo debe usarse en entornos con memoria limitada y no como configuracion de produccion si los requisitos de memoria lo permiten.
- Requiere pooling especifico (`--pooling last` y pooling de prefijo BF16 en el cliente `wemm_embed.py`); otros esquemas de pooling produciran resultados distintos y probablemente degradados.
- Licencia Apache-2.0 con `LICENSE` y `NOTICE` incluidos; no se identifican restricciones de uso comercial adicionales, pero el `NOTICE` debe revisarse antes de redistribuir.
- La etiqueta `mrl` implica que truncar dimensiones altera la calidad de forma controlada; las dimensiones truncadas inferiores a 64 no estan documentadas.
- El repositorio ocupa 13,7 GB: descargar la totalidad no es necesario si solo se necesita una cuantizacion seleccionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/accuracy.csv
- Imagen de sintonia de similitud coseno: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/resolve/main/accuracy-cosine-dark.png
