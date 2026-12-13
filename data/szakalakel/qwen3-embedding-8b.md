# Szakalakel/Qwen3-Embedding-8B

## Resumen

Qwen3-Embedding-8B es un modelo de embeddings de texto de la familia Qwen3, desarrollado originalmente por el equipo Qwen de Alibaba y publicado como pesos abiertos bajo licencia Apache 2.0. Esta ficha concreta corresponde al repositorio `Szakalakel/Qwen3-Embedding-8B`, una réplica del modelo oficial que conserva la arquitectura, los pesos y la licencia del original. El modelo está diseñado específicamente para tareas de recuperación de información, ranking y similitud semántica, no para generación de texto libre, aunque hereda la base densa de Qwen3-8B-Base.

El modelo resuelve el problema de generar representaciones vectoriales densas de alta calidad para búsqueda semántica, clasificación, agrupamiento y minería de bitextos, con soporte multilingüe de más de 100 idiomas y una ventana de contexto de 32 000 tokens. Su relevancia radica en que el modelo oficial de 8B alcanzó el primer puesto en la clasificación MTEB multilingüe (puntuación 70,58 a fecha de junio de 2025), lo que lo sitúa como referencia para pipelines de RAG y recuperación multilingüe.

Con 7 567 295 488 parámetros reales según los safetensors, una dimensión de embedding de hasta 4096 y soporte de dimensiones personalizadas mediante MRL (Matryoshka Representation Learning), el modelo se posiciona en el segmento alto de los modelos de embeddings open source, compitiendo directamente con alternativas propietarias y con otros modelos abiertos de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B-Base), adaptado a embeddings |
| Parametros totales | 7 567 295 488 (7,57B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; se puede cuantizar a FP16, BF16, INT8 e INT4 con herramientas estandar) |
| Idiomas soportados | Mas de 100 idiomas, incluidos lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | Hasta 4096, con soporte MRL de 32 a 4096 |
| Capas | 36 |
| Libreria | sentence-transformers (tambien transformers, text-embeddings-inference) |
| Tamano del repositorio | 15,1 GB |
| Modelo base | Qwen/Qwen3-8B-Base |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 36 capas construido sobre Qwen3-8B-Base, adaptado mediante fine-tuning para producir embeddings de texto en lugar de tokens generados. La cabeza de salida se sustituye por una proyección que genera un vector de hasta 4096 dimensiones, con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar la dimensionalidad de salida a cualquier valor entre 32 y 4096 sin reentrenar. Esta característica es especialmente util para equilibrar coste de almacenamiento y calidad de recuperación en indices vectoriales a gran escala.

El modelo es instruction-aware: acepta instrucciones en lenguaje natural que modifican el comportamiento del embedding para adaptarlo a la tarea (recuperación, clasificación, agrupamiento, etc.). Segun la model card, el uso de instrucciones aporta mejoras tipicas de entre 1 % y 5 % en tareas downstream, y se recomienda redactarlas en ingles porque la mayoria de las instrucciones vistas durante el entrenamiento estaban en ese idioma. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la ficha del repositorio consultado.

## Capacidades

- Generacion de embeddings de texto densos para similitud semantica y recuperacion de informacion.
- Recuperacion multilingue y cross-lingual en mas de 100 idiomas.
- Recuperacion de codigo (code retrieval) gracias a la herencia de Qwen3 y su soporte de lenguajes de programacion.
- Clasificacion de texto y agrupamiento (clustering) mediante representaciones vectoriales.
- Mineria de bitextos (bitext mining) para alineacion de corpus paralelos.
- Soporte de instrucciones por tarea (instruction-aware) para adaptar el embedding al escenario.
- Dimension de salida configurable de 32 a 4096 mediante MRL.
- Manejo de documentos largos de hasta 32 000 tokens.
- No es un modelo generativo: no produce texto, solo vectores. Las etiquetas think de Qwen3 no aplican a este uso.
- Compatible con text-embeddings-inference para despliegue como servidor de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos de hasta 32 000 tokens por fragmento y recuperar pasajes relevantes mediante similitud coseno, aprovechando la ventana larga para no trocear en exceso.
- Pipelines RAG multilingues: generar embeddings de consultas y documentos en distintos idiomas dentro del mismo espacio vectorial, lo que permite recuperar respuestas en castellano a partir de fuentes en ingles o aleman sin traduccion intermedia.
- Recuperacion de codigo en asistentes de desarrollo: indexar repositorios y buscar funciones o fragmentos por descripcion en lenguaje natural, gracias al soporte de lenguajes de programacion heredado de Qwen3.
- Clasificacion y enrutamiento de tickets de soporte: calcular embeddings de cada ticket y asignarlo a la cola o categoria correspondiente mediante similitud con prototipos, con dimensiones reducidas (por ejemplo, 512) para abaratar el almacenamiento.
- Deduplicacion y agrupamiento de corpus: agrupar noticias o articulos similares en un pipeline de curacion de datos, usando MRL para elegir la dimension que mejor equilibre coste y separacion de clusters.
- Mineria de bitextos para entrenamiento de traduccion: alinear oraciones de corpus paralelos en mas de 100 idiomas, una tarea para la que el modelo oficial reporta buen rendimiento.
- Re-ranking en dos fases: usar el embedding de 8B como primera etapa de recuperacion y combinarlo con Qwen3-Reranker-8B para refinar los resultados antes de pasarlos a un LLM generador.

## Benchmarks y rendimiento

La model card indica que el modelo oficial Qwen3-Embedding-8B alcanzo el puesto numero 1 en la clasificacion MTEB multilingue con una puntuacion de 70,58 a fecha de 5 de junio de 2025. No se proporcionan en la informacion disponible las puntuaciones desglosadas por tarea ni comparaciones numericas con otros modelos.

| Benchmark | Resultado |
|---|---|
| MTEB multilingue (modelo oficial) | 70,58 (No.1 a 5 de junio de 2025) |
| Desglose por tarea (retrieval, classification, clustering, etc.) | No disponible |
| Comparacion numerica con otros modelos | No disponible |

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 15-16 GB solo para los pesos, mas overhead de activaciones y cache KV para secuencias largas; en la practica se recomiendan 24 GB o mas para contexto de 32 000 tokens.
- VRAM estimada en INT8: aproximadamente 8 GB de pesos; en INT4: aproximadamente 4-5 GB, aunque la cuantizacion de modelos de embeddings puede degradar la calidad de recuperacion.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion con contexto largo; RTX 4090 (24 GB) es viable en BF16 para lotes moderados.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en BF16; en GPUs de 16 GB o menos es necesario cuantizar o reducir el tamano de lote y el contexto.
- Opciones de despliegue: sentence-transformers, transformers, text-embeddings-inference (TEI), vLLM con soporte de embeddings y servidores compatibles con la API de Hugging Face endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, la longitud de secuencia y el tamano de lote.
- Se recomienda activar flash_attention_2 y padding_side="left" para acelerar y ahorrar memoria, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-8B (esta ficha) | 7,57B | 32k | hasta 4096 (MRL) | Apache 2.0 | No.1 en MTEB multilingue a junio de 2025 |
| Qwen3-Embedding-4B | 4B | 32k | hasta 2560 (MRL) | Apache 2.0 | Misma familia, menor coste |
| Qwen3-Embedding-0.6B | 0,6B | 32k | 1024 | Apache 2.0 | Opcion ligera para despliegue en CPU |
| Qwen3-Reranker-8B | 8B | 32k | no aplica (reranker) | Apache 2.0 | Complementario para re-ranking |

No se dispone en la informacion proporcionada de datos numericos comparativos con modelos de otros fabricantes (por ejemplo, de la familia BGE, E5 o GTE); esos datos no estan disponibles.

## Limitaciones y advertencias

- El modelo no genera texto: es exclusivamente un extractor de embeddings; no debe usarse como LLM generativo.
- Riesgo de sesgos heredados de Qwen3-8B-Base y de los corpus de entrenamiento; no se detallan en la informacion disponible las evaluaciones de sesgo.
- El uso de instrucciones en idiomas distintos del ingles puede reducir la ganancia esperada, ya que la mayoria de las instrucciones de entrenamiento estaban en ingles.
- La cuantizacion agresiva (INT4) puede degradar la calidad de recuperacion; conviene validar con el conjunto de evaluacion propio antes de desplegar.
- El repositorio consultado es una replica del modelo oficial (`Szakalakel/Qwen3-Embedding-8B`) con 0 descargas y 0 likes en el momento de la consulta; para produccion se recomienda usar el repositorio oficial `Qwen/Qwen3-Embedding-8B` para garantizar integridad y soporte.
- Requiere transformers >= 4.51.0 y sentence-transformers >= 2.7.0; versiones anteriores fallan con `KeyError: 'qwen3'`.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B-Base por si hubiera terminos adicionales.
- No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre posibles limitaciones especificas de dominio.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Szakalakel/Qwen3-Embedding-8B
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Blog oficial: https://qwenlm.github.io/blog/qwen3-embedding/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3-Embedding
- Paper citado en los tags: https://arxiv.org/abs/2506.05176
- Modelos relacionados: https://huggingface.co/Qwen/Qwen3-Embedding-4B, https://huggingface.co/Qwen/Qwen3-Embedding-0.6B, https://huggingface.co/Qwen/Qwen3-Reranker-8B
