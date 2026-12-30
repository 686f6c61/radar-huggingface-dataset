# Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-4bit

## Resumen

WeMM-Embedding-Omni-35B-A3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo de embeddings tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo original es un modelo de extracción de características (feature-extraction) con arquitectura MoE de tipo qwen3_5_moe, destinado a generar embeddings de texto y, en su versión completa, de imagen, audio y vídeo. Esta build concreta contiene únicamente el backbone de texto.

La relevancia de esta release radica en que permite ejecutar un modelo de embeddings de gran tamaño con cuantización de 4 bits sobre hardware Apple, manteniendo una fidelidad alta frente a BF16: la propia model card reporta una similitud coseno media de 0,96968 en dimensión 2048 y 0,97791 en dimensión 256, medidas sobre 12.509 embeddings de texto y cuatro conjuntos NanoBEIR. El modelo soporta Matryoshka Representation Learning (MRL), de modo que el usuario puede elegir dimensiones de 64, 128, 256, 512, 1.024 o 2.048 sin reentrenar.

Se distribuye bajo licencia Apache-2.0, con 19,2 GB de tamaño de repositorio y pesos en safetensors en 16 shards. El recuento de parámetros de Hugging Face no está verificado, por lo que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE, según tags del repositorio) |
| Parámetros totales | no disponible (recuento de parámetros sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX); existen builds hermanas de 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 16 shards) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) identificada en los tags como qwen3_5_moe, orientada a extracción de características y no a generación autoregresiva de texto. Según la model card upstream, cada embedding de entrada se deriva del estado oculto de la última capa, normalizado en L2, correspondiente a un token específico de embedding (etiqueta literal en la card: token ``). La build de Xylolabs conserva el backbone de texto y aplica cuantización a 4 bits en MLX; la model card indica explícitamente que para entradas de imagen, audio y vídeo hay que usar el modelo original.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta release es la cuantización MLX a 4 bits con soporte de MRL: el usuario elige la dimensión de salida entre 64, 128, 256, 512, 1.024 y 2.048, usando la misma anchura para consultas y documentos. La evaluación de fidelidad se midió contra BF16 en una NVIDIA H200 sobre 12.509 embeddings de texto y cuatro conjuntos NanoBEIR.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación (retrieval) y búsqueda semántica.
- Dimensiones MRL configurables: 64, 128, 256, 512, 1.024 y 2.048, para equilibrar coste de almacenamiento y precisión.
- Extracción de características (pipeline feature-extraction).
- Ejecución en Apple Silicon mediante MLX.
- En la build completa (no en esta cuantizada), soporte de entradas de imagen, audio y vídeo.
- No consta soporte de tool calling, agentes multi-paso, modo de razonamiento ni capacidades multilingües declaradas.

## Casos de uso

- Búsqueda semántica en bases de documentos: usar el modelo para indexar documentos y consultas en una dimensión reducida (por ejemplo, 256) y recuperar pasajes relevantes por similitud coseno, aprovechando la fidelidad alta reportada en esa dimensión.
- RAG (retrieval-augmented generation) en producción: generar embeddings de consultas y fragmentos de documentos con la misma anchura MRL, integrándolo en un pipeline que alimente a un LLM generador.
- Clasificación y agrupamiento de textos: obtener representaciones densas para clustering o clasificación por vecino más cercano sobre corpus internos.
- Deduplicación y detección de similitud documental: comparar embeddings a 2048 dimensiones para localizar documentos casi duplicados en repositorios grandes.
- Búsqueda de código o documentación técnica: indexar fragmentos de documentación y localizar respuestas por similitud semántica.
- Prototipado local en Apple Silicon: ejecutar un modelo de embeddings grande en un Mac con MLX sin depender de GPUs de centro de datos, útil para desarrollo y validación de pipelines antes de desplegar en la nube.
- Motores de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores para recuperación por similitud.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente a BF16 medidas en NVIDIA H200 sobre 12.509 embeddings de texto y cuatro conjuntos NanoBEIR:

| Build | Tamaño (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | nDCG@10, 2048 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 19.222.954.544 | 0,96968 | 0,97791 | 0,98209 | 0,60054 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a BENCHMARKS.md para resultados de recuperación e intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el recuento de parámetros no está verificado y no debe inferirse a partir de él. El tamaño del repositorio es de 19,2 GB en safetensors de 4 bits.
- GPU recomendadas: no disponible. La build está orientada a ejecución en Apple Silicon mediante MLX; la medición de fidelidad se realizó en NVIDIA H200 usando MLX CUDA sobre Linux, según la model card.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: librería MLX (mlx, mlx-lm, tokenizers) con el módulo wemm_mlx incluido en el snapshot local. No consta soporte de vLLM, llama.cpp, Ollama o TGI para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Dimensiones de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-4bit | MLX safetensors 4 bits | 19,2 GB | 64–2.048 (MRL) | Apache-2.0 | Hugging Face |
| Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-6bit | MLX safetensors 6 bits | no disponible | 64–2.048 (MRL) | Apache-2.0 | Hugging Face |
| Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-8bit | MLX safetensors 8 bits | no disponible | 64–2.048 (MRL) | Apache-2.0 | Hugging Face |
| tencent/WeMM-Embedding-Omni-35B-A3B | pesos originales (BF16) | no disponible | 64–2.048 (MRL) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre las builds de 4, 6 y 8 bits ni frente a otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- Esta build contiene solo el backbone de texto; para entradas de imagen, audio o vídeo hay que utilizar el modelo original tencent/WeMM-Embedding-Omni-35B-A3B según la model card.
- El recuento de parámetros de Hugging Face no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible.
- No consta longitud de contexto; la model card del ejemplo trunca la consulta a 512 tokens (`tokens(query)[:512]`), lo que sugiere un límite práctico en ese rango para el ejemplo, sin que el máximo esté documentado.
- Requiere usar la misma dimensión MRL para consultas y documentos.
- La licencia Apache-2.0 se mantiene con la licencia de Tencent y atribuciones de terceros en el archivo LICENSE; el archivo NOTICE describe los cambios de MLX.
- Es una cuantización a 4 bits: aunque la fidelidad coseno frente a BF16 es alta, existe degradación respecto al original (0,96968 en 2048 dimensiones).
- La model card no documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse en producción.
- El modelo es de extracción de características, no de generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Revisión del modelo base citada: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B/tree/acb01f5be808e924703c025b564910293c3ad233
- Model card del modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B/blob/acb01f5be808e924703c025b564910293c3ad233/README.md
- Build de 6 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-6bit
- Build de 8 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-8bit
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referencia interna del repositorio, sin URL externa en la información disponible.
