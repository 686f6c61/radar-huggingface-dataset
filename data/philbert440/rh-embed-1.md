# philbert440/rh-embed-1

## Resumen

`rh-embed-1` es un modelo de embeddings de 0,6 mil millones de parámetros desarrollado por RivetHub (cuenta de Hugging Face `philbert440`), afinado a partir de `Qwen/Qwen3-Embedding-0.6B`. Está diseñado específicamente para recuperación de código, memoria de agentes y búsqueda general, y se entrena mediante destilación por hard-negatives homogéneos desde el modelo profesor `Qwen/Qwen3-Embedding-8B` sobre datos exclusivamente públicos y sintéticos (clean-room).

El modelo resuelve dos problemas prácticos del despliegue de embeddings en producción: la necesidad de prefijos de instrucción en las consultas y el coste de almacenamiento vectorial. Gracias a Matryoshka Representation Learning, ofrece dimensiones de 1024, 512 y 256 con degradación mínima, y su modo `raw` (sin instrucción) rinde igual o mejor que el modo `inst`, lo que simplifica la integración en bases de datos vectoriales existentes.

Es relevante ahora porque compite con `Qwen3-Embedding-0.6B` y con modelos más grandes en benchmarks externos de recuperación (BEIR, CoIR), manteniendo un tamaño que cabe en GPU de consumo y ofreciendo pesos en safetensors y GGUF, además de un servidor compatible con la API OpenAI `/v1/embeddings`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de Qwen3-Embedding-0.6B), embeddings con Matryoshka Representation Learning |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (safetensors), F16 GGUF, Q8_0 GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-Embedding-0.6B`, un encoder transformer de 595,8M de parámetros, y se afina mediante destilación de conocimiento desde `Qwen/Qwen3-Embedding-8B` (4096 dimensiones) usando hard-negatives homogéneos. El entrenamiento se realizó íntegramente sobre datos públicos y sintéticos (clean-room), sin reutilizar los conjuntos de evaluación externos, que se mantuvieron estrictamente excluidos: `SciFact`, `NFCorpus`, `ArguAna`, `APPS` y `Synthetic-Text2SQL`.

La innovación principal es la incorporación de Matryoshka Representation Learning con dimensiones de 1024, 512 y 256, que permite truncar los vectores y renormalizarlos sin reentrenar. Además, el modelo mantiene paridad entre consultas con prefijo de instrucción (`inst`) y sin él (`raw`), eliminando la caída de rendimiento que sufren otros embedders instruction-tuned cuando se usan con consultas directas. El repositorio incluye un servidor con CUDA Graphs (`serve_rh_embed_v100.py`) y pesos GGUF para `llama-server`.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (feature-extraction).
- Recuperación de código (`code-retrieval`) y de documentación técnica.
- Memoria de agentes (`agent-memory`): almacenamiento y recuperación de sesiones y registros wiki de desarrollo.
- Búsqueda híbrida (dense + needle) con recuperación de alta precisión en ventanas cortas.
- Soporte de Matryoshka: vectores de 1024, 512 y 256 dimensiones con truncado y renormalización.
- Funcionamiento con y sin prefijo de instrucción en la consulta (paridad `raw`/`inst`).
- Compatibilidad con `sentence-transformers`, `llama.cpp` (`llama-server`), `text-embeddings-inference` y endpoints compatibles con la API OpenAI.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Memoria a largo plazo de agentes de código: el modelo indexa sesiones de desarrollo y registros wiki y recupera contexto relevante en cero-shot, con 0,8750 nDCG@10 en un benchmark interno de 130 consultas y 385 registros, lo que lo hace adecuado para asistentes que necesitan recordar decisiones técnicas previas.
- Recuperación de código en repositorios: con 0,7333 de media en el suite Code-2 (APPS y Text2SQL), sirve para buscar fragmentos de código y consultas SQL a partir de lenguaje natural en herramientas de búsqueda interna.
- Búsqueda semántica en documentación técnica: sus resultados en NFCorpus (0,376) y SciFact (0,708) permiten construir índices de documentación y artículos científicos con buena precisión.
- Deduplicación y clustering de textos: los embeddings normalizados y la truncatura a 512d reducen el almacenamiento a la mitad manteniendo calidad superior a `Qwen3-Embedding-0.6B` completo, útil para agrupar tickets o issues similares.
- Servicio de embeddings de baja latencia: el servidor con CUDA Graphs alcanza 5,35 ms p50 y 484,9 docs/s en una V100 con 1,34 GB de VRAM, adecuado para pipelines de ingesta masiva.
- Despliegue en CPU o entornos sin GPU: el GGUF Q8_0 de 610 MB funciona con `llama-server` y permite montar un endpoint `/v1/embeddings` en una sola máquina.
- RAG sobre bases de datos vectoriales existentes: al no requerir prefijo de instrucción, se puede conectar directamente a índices ya construidos sin recalcular las consultas.

## Benchmarks y rendimiento

Resultados de los cinco suites externos no vistos (nDCG@10), según la model card:

| Modelo | Parametros | BEIR-3 Avg | Code-2 Avg | Ext-5 Avg | Ext-5 @512d | SciFact | NFCorpus | ArguAna | APPS | Text2SQL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | 0,57B | 0,4522 | 0,4459 | 0,4497 | 0,4317 | 0,641 | 0,318 | 0,397 | 0,124 | 0,768 |
| UCSC-VLAA/OpenEmbed-0.8B | 0,80B | 0,4879 | 0,5526 | 0,5138 | 0,5021 | 0,699 | 0,350 | 0,415 | 0,185 | 0,920 |
| Qwen3-Embedding-0.6B (raw) | 0,60B | 0,4841 | 0,6942 | 0,5682 | 0,5557 | 0,683 | 0,302 | 0,467 | 0,451 | 0,937 |
| Qwen3-Embedding-0.6B (inst) | 0,60B | 0,5014 | 0,7046 | 0,5827 | 0,5740 | 0,691 | 0,349 | 0,465 | 0,456 | 0,953 |
| rh-embed-1 (inst) | 0,60B | 0,5141 | 0,7187 | 0,5959 | 0,5821 | 0,708 | 0,376 | 0,458 | 0,486 | 0,952 |
| rh-embed-1 (raw) | 0,60B | 0,5060 | 0,7333 | 0,5969 | 0,5870 | 0,708 | 0,358 | 0,452 | 0,512 | 0,955 |
| Qwen3-Embedding-4B (referencia, 7x mayor) | 4,0B | 0,5597 | 0,8384 | 0,6712 | 0,6493 | 0,775 | 0,404 | 0,501 | 0,715 | 0,962 |

En el benchmark interno de memoria de desarrollo (130 consultas, 385 registros, cero-shot), `rh-embed-1` obtiene 0,8750 nDCG@10 (93,1% Recall@10, 100% hybrid Needle@3), frente a 0,8586 (inst) y 0,6062 (raw) de `Qwen3-Embedding-0.6B` y 0,8540 de `Qwen3-Embedding-4B`.

Paridad de coseno frente a la referencia PyTorch FP32: 0,999998 en FP16 SDPA, 1,000000 en GGUF F16 y 0,999714 en GGUF Q8_0.

## Requisitos de hardware

- VRAM estimada: 1,34 GB con el servidor CUDA Graphs en FP16; 1,44 GB con PyTorch FP16 SDPA; 2,68 GB con `llama-server` Q8_0; 4,81 GB con `llama-server` F16.
- GPU recomendadas: NVIDIA Tesla V100-SXM2-32GB para las cifras medidas; cualquier GPU con soporte CUDA y al menos 2 GB de VRAM para FP16.
- Cabe en GPU de consumo: el GGUF Q8_0 (610 MB) y el F16 (1,2 GB) permiten inferencia en GPUs consumer con 4 GB o más.
- Opciones de despliegue: `sentence-transformers`, `serve_rh_embed_v100.py` (CUDA Graphs, API OpenAI `/v1/embeddings`), `llama-server` con `--embeddings --pooling last`, y `text-embeddings-inference` según los tags.
- Latencia y throughput medidos en V100: servidor CUDA Graphs con 5,35 ms p50 y 5,77 ms p95, 484,9 docs/s en ingesta por lotes; `llama-server` Q8_0 con 5,30 ms p50, 540,3 QPS con 8 clientes y 63,3 docs/s; PyTorch eager con 35,96 ms p50 y 279,3 docs/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ext-5 Avg (raw/inst) | Licencia | Formatos |
|---|---:|---|---|---|---|
| rh-embed-1 | 0,60B | no disponible | 0,5969 / 0,5959 | apache-2.0 | safetensors, GGUF |
| Qwen3-Embedding-0.6B | 0,60B | no disponible | 0,5682 / 0,5827 | apache-2.0 | safetensors |
| BAAI/bge-m3 | 0,57B | no disponible | no disponible (0,4497 Ext-5 Avg) | MIT (según modelo original) | safetensors |
| UCSC-VLAA/OpenEmbed-0.8B | 0,80B | no disponible | 0,5138 Ext-5 Avg | no disponible | safetensors |

`rh-embed-1` supera a su modelo base en todos los suites externos, iguala o mejora a `bge-m3` y `OpenEmbed-0.8B` con menos parámetros, y se acerca a `Qwen3-Embedding-4B` (7 veces mayor) en el benchmark de memoria de agentes.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar la ingesta de documentos largos.
- Riesgo de alucinación no aplicable directamente al ser un modelo de embeddings, pero la recuperación puede devolver pasajes irrelevantes si el corpus difiere de la distribución de entrenamiento.
- Los benchmarks externos son cinco suites y el benchmark de memoria es interno del autor; conviene validar en el dominio propio antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la adopción comunitaria es aún nula.
- La licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento clean-room deben verificarse de forma independiente si se requiere cumplimiento estricto.
- El servidor `serve_rh_embed_v100.py` está optimizado para V100; en otras GPUs el rendimiento puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/rh-embed-1
- Web y benchmarks: https://rivethub.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- LLM companion de memoria: https://huggingface.co/philbert440/rivet-1
- Dataset clean-room de memoria: https://huggingface.co/datasets/philbert440/rh-embed-memory-pairs
