# Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-6bit

## Resumen

WeMM-Embedding-Omni-35B-A3B-MLX-6bit es una cuantización en 6 bits para MLX del modelo de embeddings multimodal tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs. El modelo base es un transformer MoE de tipo qwen3_5_moe con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a la extracción de representaciones vectoriales (pipeline feature-extraction) con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a 64, 128, 256, 512, 1.024 o 2.048 dimensiones sin reentrenar.

Esta build concreta contiene únicamente el backbone de texto: no procesa imagen, audio ni vídeo, para lo cual debe usarse el modelo original de Tencent. La cuantización reduce el repositorio a 27,8 GB (27.755.311.248 bytes) y está pensada para ejecutarse en Apple Silicon con la librería mlx, aunque la propia model card indica que la medición de precisión se realizó en una NVIDIA H200 con MLX CUDA sobre Linux.

Es relevante porque permite desplegar un modelo de embeddings de 35B en hardware de consumo con una pérdida de fidelidad muy baja frente a BF16: la similitud coseno media frente al modelo en BF16 es de 0,99684 en 2.048 dimensiones y de 0,99850 en 64 dimensiones, medido sobre 12.509 embeddings de texto y cuatro conjuntos de recuperación NanoBEIR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con token dedicado de embedding y MRL |
| Parametros totales | 35B (35B-A3B, segun el identificador del modelo base) |
| Parametros activos | 3B (A3B, segun el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (build MLX); existen builds hermanas de 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16 shards), libreria mlx |
| Dimensiones de embedding | 64, 128, 256, 512, 1.024 y 2.048 (MRL) |
| Tamano del repositorio | 27,8 GB (27.755.311.248 bytes) |
| Pipeline | feature-extraction |
| Modalidad en esta build | solo texto |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) de la familia qwen3_5_moe, con 35.000 millones de parámetros totales de los que 3.000 millones se activan por token. La representación de cada entrada se obtiene a partir del estado oculto de la última capa, normalizado en L2, correspondiente a un token dedicado ``. El modelo incorpora Matryoshka Representation Learning (MRL), de modo que un mismo vector puede truncarse a 64, 128, 256, 512, 1.024 o 2.048 dimensiones manteniendo coherencia semántica; la model card exige usar la misma anchura para consultas y documentos.

La build de Xylolabs aplica una cuantización de 6 bits con su pipeline tensix-bfp-gptq y conserva únicamente el backbone de texto del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La evaluación de fidelidad se hizo comparando contra BF16 con 12.509 embeddings de texto y cuatro conjuntos NanoBEIR de recuperación, ejecutando los 16 shards con MLX CUDA sobre una NVIDIA H200.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación (retrieval), con vectores L2-normalizados.
- Embeddings de dimensión configurable mediante MRL: 64, 128, 256, 512, 1.024 o 2.048, lo que permite ajustar almacenamiento y latencia.
- Formateo con plantilla de chat (`<|im_start|>user` ... `<|im_end|>`) y token final de embedding (ID 248077) para construir la entrada.
- Truncado de entradas a 512 tokens en el ejemplo de referencia del autor.
- Inferencia en Apple Silicon mediante mlx y mlx-lm; también ejecutable con MLX CUDA en Linux.
- No soporta imagen, audio ni vídeo en esta build: esas modalidades requieren el modelo original tencent/WeMM-Embedding-Omni-35B-A3B.
- No dispone de tool calling, modo de razonamiento ni capacidades de agente: es un modelo de extracción de características, no de generación.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar artículos y fragmentos de código con embeddings de 256 o 512 dimensiones y recuperar por similitud coseno, aprovechando el truncado MRL para reducir el tamaño del índice a una fracción del de 2.048 dimensiones.
- RAG sobre corpus empresarial: usar la build de 6 bits en un Mac con Apple Silicon para generar embeddings de consultas y pasajes en local, sin enviar datos a servicios externos, con la misma anchura en ambos lados.
- Deduplicación y agrupación de documentos: calcular embeddings de 64 dimensiones (los de mayor fidelidad relativa, 0,99850 de coseno frente a BF16) para clustering rápido de grandes volúmenes de texto antes de un análisis más fino.
- Filtrado de candidatos en pipelines de recuperación en dos fases: recuperar con vectores de 128 o 256 dimensiones y reordenar los mejores resultados con vectores de 2.048 dimensiones, equilibrando coste y precisión (nDCG@10 de 0,60026 en 2.048 dimensiones sobre NanoBEIR).
- Moderación y clasificación semántica por similitud: comparar embeddings de mensajes contra prototipos de categorías precalculados, sin necesidad de un modelo generativo y con latencia de una sola pasada.
- Investigación en recuperación de información: reproducir experimentos de NanoBEIR en local con una build cuantizada fiel al BF16, usando la métrica de similitud coseno como control de calidad de la cuantización.
- Prototipado en estaciones de trabajo Apple: validar pipelines de embeddings antes de migrar a GPUs de datacenter, ya que el mismo código MLX funciona en Apple Silicon y en MLX CUDA.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización frente al modelo en BF16, medidos en NVIDIA H200 con 12.509 embeddings de texto y cuatro conjuntos NanoBEIR:

| Build | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | nDCG@10 (2048) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 27.755.311.248 | 0,99684 | 0,99775 | 0,99850 | 0,60026 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) ni comparativas directas con otros modelos de embeddings. El archivo BENCHMARKS.md del repositorio contiene, segun la model card, resultados de recuperación e intervalos de confianza no incluidos aquí.

## Requisitos de hardware

- Tamano en disco: 27,8 GB para los 16 shards en safetensors; se requiere ese espacio libre más margen para la carga en memoria.
- Memoria unificada en Apple Silicon: al cargar todos los shards, se necesita un Mac con al menos 32 GB de memoria unificada; 64 GB o más deja margen para el tokenizador y los lotes de inferencia.
- GPU en Linux: la medición del autor se ejecutó en una NVIDIA H200 con MLX CUDA; no se han publicado requisitos mínimos de VRAM para GPUs de menor capacidad.
- Cabe en GPU de consumo: no hay datos publicados de ejecución en RTX 4090 u otras GPUs de consumo; el tamaño de 27,8 GB supera la VRAM de 24 GB de una RTX 4090, por lo que no cabría completa en una sola unidad sin offloading.
- Opciones de despliegue: mlx y mlx-lm (requisitos del ejemplo: `pip install mlx mlx-lm tokenizers`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build, y el formato MLX no es GGUF.
- Latencia y throughput: no disponibles. La model card solo indica que la ejecución de referencia cargó los 16 shards y codificó texto, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones de embedding | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Xylolabs WeMM-Embedding-Omni-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | 64 a 2.048 (MRL) | Apache-2.0 | safetensors, MLX 6 bits |
| Xylolabs WeMM-Embedding-Omni-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | 64 a 2.048 (MRL) | Apache-2.0 | safetensors, MLX 4 bits (menor tamano, mayor perdida de fidelidad) |
| Xylolabs WeMM-Embedding-Omni-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | 64 a 2.048 (MRL) | Apache-2.0 | safetensors, MLX 8 bits (mayor tamano, mayor fidelidad) |
| tencent/WeMM-Embedding-Omni-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | modelo original, incluye imagen, audio y vídeo |

Las builds de 4 y 8 bits son del mismo autor y del mismo modelo base; la model card no incluye sus cifras de fidelidad, solo enlaza a ellas. Frente al modelo original, la diferencia clave es la pérdida de las modalidades no textuales.

## Limitaciones y advertencias

- Esta build solo procesa texto: para imagen, audio o vídeo hay que usar tencent/WeMM-Embedding-Omni-35B-A3B.
- Los embeddings deben generarse con la misma dimensión para consultas y documentos; mezclar anchuras invalida la comparación por similitud coseno.
- La cuantización introduce una pérdida medible: coseno de 0,99684 en 2.048 dimensiones frente a BF16, con un nDCG@10 de 0,60026 en los cuatro conjuntos NanoBEIR evaluados. No se publican intervalos en esta ficha.
- El truncado a 512 tokens aparece en el ejemplo de la model card; la longitud máxima real de contexto no está documentada, por lo que entradas más largas podrían degradar la representación.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base; conviene validar el comportamiento en el dominio y el idioma de destino antes de producción.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de recuperación errónea: los resultados de nDCG@10 (0,60026) indican que la ordenación no es perfecta y debe combinarse con reranking en sistemas críticos.
- El recuento de parámetros no está verificado en el repositorio; el tamano de 27,8 GB corresponde a los pesos cuantizados en disco.
- Licencia Apache-2.0, con avisos de atribución a Tencent y terceros que deben conservarse (LICENSE y NOTICE del repositorio).
- La librería MLX limita el despliegue a Apple Silicon y a MLX CUDA en Linux; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Revisión del modelo base citada: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B/tree/acb01f5be808e924703c025b564910293c3ad233
- Model card del modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B/blob/acb01f5be808e924703c025b564910293c3ad233/README.md
- Build hermana de 4 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-4bit
- Build hermana de 8 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-8bit
- Repositorio del pipeline de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados de recuperacion detallados: BENCHMARKS.md dentro del repositorio de la build
