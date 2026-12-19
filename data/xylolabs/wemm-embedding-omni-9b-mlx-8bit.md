# Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo de embeddings tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. El modelo original es un encoder multimodal (texto, imagen y audio) orientado a la extraccion de representaciones vectoriales, con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el vector de salida a dimensiones reducidas (64, 256, 4096) sin reentrenar.

Esta build concreta conserva unicamente las torres de texto y omite las torres de vision y audio, por lo que su uso se limita a embeddings de texto. La cuantizacion emplea cuantizacion afina con `group_size=64` y reduce el peso del repositorio a 8,5 GB, pensada para ejecucion en Apple Silicon mediante la libreria MLX. Es relevante para desarrolladores que necesitan un encoder de texto de alta calidad (9B parametros) con salida MRL y licencia Apache-2.0, ejecutable en hardware de consumo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun tag `qwen3_5`) |
| Parametros totales | 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, afina, `group_size=64` (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 8,5 GB |

## Arquitectura y entrenamiento

El modelo base tencent/WeMM-Embedding-Omni-9B es un encoder multimodal de 9B parametros con arquitectura transformer, etiquetado en el repositorio con la familia `qwen3_5`. Incorpora MRL (Matryoshka Representation Learning), tecnica que entrena la representacion para que los primeros `d` componentes del vector mantengan calidad util, permitiendo dimensiones de salida de 64 a 4096. El pooling se realiza sobre el token final `` (ID 248077), seguido de casteo a BF16 y normalizacion L2 en BF16.

La variante publicada por Xylolabs aplica cuantizacion de 8 bits en MLX con `group_size=64` sobre los pesos de texto, omitiendo las torres de vision y audio del modelo original. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. La verificacion de fidelidad frente a BF16 se realizo con MLX CUDA sobre NVIDIA H200, midiendo similitud coseno en 2.170 textos y evaluacion de recuperacion en SciFact (300 consultas).

## Capacidades

- Generacion de embeddings de texto de alta dimension (hasta 4096) con truncado MRL a 256 y 64 dimensiones.
- Extraccion de caracteristicas para tareas de recuperacion, similitud semantica y clustering (`pipeline: feature-extraction`).
- Pooling determinista sobre el token especial `` con normalizacion L2.
- Compatibilidad con el ecosistema MLX (`mlx`, `mlx-lm`, `tokenizers`).
- No incluye capacidades de vision ni audio en esta build (torres omitidas explicitamente).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, al tratarse de un modelo de embeddings y no de generacion.

## Casos de uso

- Busqueda semantica en corpus tecnicos: indexar documentos con embeddings de 4096 dimensiones y recuperar por similitud coseno; la fidelidad medida (coseno 0,99971 frente a BF16) garantiza resultados equivalentes al modelo sin cuantizar.
- Recuperacion de informacion cientifica: el modelo mantiene nDCG@10 de 0,8005 y Recall@10 de 0,9277 en SciFact, adecuado para sistemas de preguntas y respuestas sobre literatura.
- Sistemas RAG en produccion: usar la dimension MRL de 256 para reducir el coste de almacenamiento y latencia del indice vectorial sin reentrenar el encoder.
- Clasificacion y deduplicacion de textos: generar embeddings y aplicar clustering o comparacion por umbral de coseno para agrupar documentos similares.
- Motores de recomendacion de contenido: representar articulos o consultas de usuario en el mismo espacio vectorial para recuperacion por vecino mas cercano.
- Ejecucion local en Apple Silicon: desplegar el encoder en un Mac con memoria unificada suficiente (repositorio de 8,5 GB) para pipelines de embeddings sin depender de GPUs en la nube.
- Filtrado previo en pipelines multimodales: cuando solo se necesita la parte textual, esta build evita cargar las torres de vision y audio del modelo completo.

## Benchmarks y rendimiento

Evaluacion publicada por el autor de la cuantizacion frente a BF16, medida con MLX CUDA en NVIDIA H200 sobre 2.170 textos y SciFact (300 consultas):

| Build | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8.452.801.942 | 0,99971 | 0,99980 | 0,99988 | 0,8005 | 0,9277 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas con otros encoders.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 8,5 GB en 8 bits; se requiere memoria unificada o VRAM suficiente para cargar los pesos mas el overhead de inferencia (estimacion practica: 10-12 GB).
- GPU recomendadas: el autor verifico ejecucion en NVIDIA H200 mediante MLX CUDA; en el ecosistema MLX el objetivo natural es Apple Silicon (M-series con memoria unificada de 16 GB o superior).
- GPU de consumo: cabe en Mac con 16 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es el formato nativo (MLX), por lo que se recomienda la build GGUF del mismo autor.
- Opciones de despliegue: libreria MLX (`mlx`, `mlx-lm`), con script `wemm_mlx` incluido en el repositorio; para entornos no Apple, la variante GGUF de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones de salida | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-MLX-8bit | 9B (no verificado) | no disponible | 64-4096 (MRL) | Apache-2.0 | MLX safetensors 8-bit |
| tencent/WeMM-Embedding-Omni-9B | 9B | no disponible | 64-4096 (MRL) | Apache-2.0 | BF16, multimodal completo |
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit | 9B | no disponible | 64-4096 (MRL) | Apache-2.0 | MLX 6-bit |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B | no disponible | 64-4096 (MRL) | Apache-2.0 | GGUF (incluye vision) |

No se dispone de datos de rendimiento comparativo frente a encoders de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Esta build omite las torres de vision y audio: no puede generar embeddings de imagenes ni de audio; para imagenes debe usarse la variante GGUF del mismo autor.
- Solo texto: cualquier caso de uso multimodal requiere el modelo base completo.
- La cuantizacion a 8 bits introduce una perdida minima pero medible (coseno 0,99971 en 4096 dimensiones); en aplicaciones sensibles a la precision conviene validar frente a BF16.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; debe validarse el comportamiento multilingue antes de produccion.
- Riesgo de alucinacion no aplica directamente (modelo de embeddings), pero la calidad de recuperacion depende del dominio: los benchmarks publicados se limitan a SciFact.
- Licencia Apache-2.0 permite uso comercial con atribucion; revisar `NOTICE` del repositorio.
- El recuento de parametros de 9B no esta verificado por el repositorio; no inferir VRAM solo del nombre.
- Requiere MLX; en entornos CUDA o Linux con GPU NVIDIA no es el formato nativo y conviene usar la build GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Build MLX 6-bit: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit
- Build GGUF (con vision): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
