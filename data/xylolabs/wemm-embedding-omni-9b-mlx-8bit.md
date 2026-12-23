# Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo de embeddings tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a generar representaciones vectoriales de texto, con soporte de MRL (Matryoshka Representation Learning), lo que permite truncar el vector de salida a dimensiones de 64 a 4096 sin reentrenar.

La arquitectura declarada en las etiquetas es qwen3_5, y la cuantizacion es afin de 8 bits con group_size=64, generando un repositorio de 8,5 GB. Su relevancia practica radica en que ofrece pesos de embeddings de 9B en formato MLX listos para ejecutarse en el ecosistema de Apple Silicon (mlx-lm), con una perdida de fidelidad muy baja frente al modelo BF16 original segun las mediciones del autor.

El modelo esta pensado para tareas de recuperacion y busqueda semantica: el autor reporta resultados de SciFact (nDCG@10 de 0,8005 y Recall@10 de 0,9277) y similitud coseno superior a 0,999 frente a BF16 en 2.170 textos. Para entradas de imagen, el autor remite a una build GGUF distinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas del repo) |
| Parametros totales | 9B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin, group_size=64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Las etiquetas indican la familia qwen3_5 y la tarea feature-extraction. El pooling se realiza sobre el token final `` (ID 248077), seguido de un recorte a la dimension deseada (de 64 a 4096), conversion a BF16 y normalizacion L2 en BF16.

La innovacion destacable es el soporte de MRL (Matryoshka Representation Learning), que permite usar el mismo modelo con vectores de distinta dimension segun el compromiso entre coste de almacenamiento y calidad de recuperacion. La cuantizacion afin de 8 bits con group_size=64 reduce el peso del repositorio a 8,5 GB manteniendo una similitud coseno de 0,99971 a 4096 dimensiones, 0,99980 a 256 y 0,99988 a 64 frente a BF16.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda.
- Soporte de MRL: truncado del vector de salida a dimensiones de 64 a 4096.
- Pooling sobre el token `` con normalizacion L2 en BF16.
- Ejecucion en el ecosistema MLX (ml-explore/mlx-lm).
- Capacidades de vision: la model card indica que, para entradas de imagen, debe usarse la build GGUF hermana, no esta build MLX.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en corpus documentales: indexar documentos con embeddings de 4096 dimensiones y consultar por similitud coseno; el soporte MRL permite bajar a 256 o 64 dimensiones para reducir memoria del indice.
- Recuperacion aumentada (RAG): generar embeddings de chunks y consultas en pipelines de LLM, aprovechando la alta fidelidad frente a BF16 (coseno > 0,999) para no degradar la recuperacion.
- Deduplicacion y clustering de textos: usar vectores truncados a 64 dimensiones para agrupar documentos similares a bajo coste.
- Busqueda cientifica: el autor reporta nDCG@10 de 0,8005 y Recall@10 de 0,9277 en SciFact, adecuado para recuperacion de evidencia en dominios cientificos.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con descripciones de clases para etiquetado sin entrenamiento supervisado.
- Sistemas de recomendacion por contenido: representar items textuales y calcular similitud para sugerir contenido relacionado.
- Despliegue local en Apple Silicon: ejecutar el modelo en Mac con MLX sin depender de GPU NVIDIA, para prototipado y entornos de desarrollo.

## Benchmarks y rendimiento

Mediciones reportadas por el autor con MLX CUDA en NVIDIA H200 frente a BF16, sobre 2.170 textos (coseno a 4096, 256 y 64 dimensiones MRL) y SciFact (300 consultas):

| Build | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.432.776.252 | 0,99971 | 0,99980 | 0,99988 | 0,8005 | 0,9277 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de embeddings.

## Requisitos de hardware

- Tamano del repositorio: 8,5 GB (8.432.776.252 bytes), lo que da una cota inferior aproximada de memoria para cargar los pesos.
- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, los pesos en 8 bits ocupan unos 8,4 GB, a lo que hay que sumar activaciones y overhead del runtime.
- GPU recomendadas: el autor midio con NVIDIA H200 bajo MLX CUDA; no se especifican requisitos minimos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos, encaja en GPUs con 12-16 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: MLX (mlx, mlx-lm) y tokenizers; el autor enlaza una guia de Model Zoo y ml-explore/mlx-lm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit | 9B (segun nombre) | no disponible | MLX safetensors 8-bit | Apache-2.0 | Build cuantizada para MLX, solo texto |
| tencent/WeMM-Embedding-Omni-9B | 9B (segun nombre) | no disponible | no disponible | Apache-2.0 | Modelo base BF16 |
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit | 9B (segun nombre) | no disponible | MLX 6-bit | Apache-2.0 | Build hermana de menor precision |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B (segun nombre) | no disponible | GGUF | Apache-2.0 | Build hermana con soporte de imagen |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Esta build MLX 8-bit es solo para texto; para entradas de imagen hay que usar la build GGUF hermana.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan idiomas soportados; el comportamiento multilingue no esta garantizado.
- No se especifica la longitud de contexto del modelo.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un modelo de embeddings, los riesgos se trasladan a la calidad de la recuperacion.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse LICENSE y NOTICE.
- La evaluacion reportada por el autor se realizo en H200 con MLX CUDA; el rendimiento en Apple Silicon no esta cuantificado en la informacion disponible.
- El modelo tiene muy poca traccion (98 descargas, 0 likes) y fue creado en diciembre de 2026; conviene validar su calidad en el caso de uso concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Build GGUF hermana: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Build MLX 6-bit hermana: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
