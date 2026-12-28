# ragrawal36/relay-lm

## Resumen
ReLay-LM es un checkpoint de inferencia conjunta para el proyecto Retrieval Layers, desarrollado por ragrawal36, que acopla un lector basado en Qwen/Qwen3-4B con un codificador de documentos basado en Qwen/Qwen3-Embedding-0.6B. Su objetivo es resolver tareas de generación aumentada por recuperación (RAG) integrando la recuperación dentro de la propia red: el lector incorpora una capa de retrieval en el índice 34, de modo que la selección de evidencia y la generación de la respuesta se entrenan de forma conjunta en lugar de depender de un recuperador externo.

El modelo se ha entrenado durante 100.000 pasos de SFT y 300 pasos de RL, utilizando datasets propios de ScienceQA, QA diverso, miscelánea de QA y QA sintético multi-salto. Este enfoque es relevante para desarrolladores e investigadores que quieren evaluar arquitecturas de RAG entrenadas de extremo a extremo y compararlas con pipelines clásicos de recuperador más generador.

El despliegue no es autónomo: requiere el repositorio Retrieval Layers, los ficheros `encoder.safetensors` y `meta.json` en la raíz del repo, y un plugin de vLLM específico del proyecto. El tamaño del repositorio es de 9,3 GB, con 0 descargas y 0 likes en el momento de la consulta, y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de retrieval integrada en el índice 34 del lector; lector Qwen/Qwen3-4B y codificador de documentos Qwen/Qwen3-Embedding-0.6B |
| Parametros totales | No disponible de forma explícita; el lector deriva de Qwen3-4B y el codificador de Qwen3-Embedding-0.6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (lector en `model/`, codificador en `encoder.safetensors` y metadatos en `meta.json`) |

## Arquitectura y entrenamiento
ReLay-LM es un modelo de retrieval integrado en un transformer generativo. El lector parte de Qwen/Qwen3-4B y añade una capa de retrieval en la posición 34 de la pila de capas, lo que permite combinar representaciones de los documentos recuperados con el estado interno del generador durante la decodificación. El codificador de documentos se basa en Qwen/Qwen3-Embedding-0.6B, y ambos componentes incluyen adaptadores RL fusionados en el checkpoint final.

El entrenamiento consta de dos fases: 100.000 pasos de SFT sobre datasets propios (ragrawal36/relay-lm-sft-scienceqa, ragrawal36/relay-lm-sft-diverseqa, ragrawal36/relay-lm-sft-misc-qa y ragrawal36/relay-lm-sft-synthetic-multihop), seguidos de 300 pasos de RL (dataset ragrawal36/relay-lm-rl). No se han detallado en la model card el número de tokens, la composición exacta del dataset, ni los algoritmos de RLHF/DPO empleados. Para continuar el entrenamiento RL se indica el checkpoint SFT nativo (ragrawal36/relay-lm-sft).

## Capacidades
- Generación de texto con recuperación de evidencia integrada mediante una capa de retrieval en el lector.
- Respuestas a preguntas de tipo QA, incluyendo preguntas multi-salto, según los datasets de entrenamiento (ScienceQA, QA diverso, miscelánea y QA sintético multi-salto).
- Codificación de documentos mediante Qwen/Qwen3-Embedding-0.6B para representar el corpus de contexto.
- Conversación continua a través del harness del proyecto (`relay_harness`).
- Ejecución en una o dos GPUs CUDA con soporte para tensor paralelismo (`--tp 2`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Preguntas sobre corpus documentales cerrados: el modelo recibe un fichero `documents.jsonl` y una pregunta, como en el ejemplo del repositorio ("Where is the River Archive located?"), y devuelve la respuesta apoyándose en la capa de retrieval integrada.
- Evaluación de RAG extremo a extremo en investigación: permite comparar el rendimiento de una recuperación entrenada conjuntamente con el generador frente a pipelines con recuperador externo (BM25, embeddings independientes).
- Asistencia sobre documentación técnica interna: el codificador de documentos introduce fragmentos de manuales y el lector responde con evidencia, reduciendo la división en dos servicios separados de búsqueda y generación.
- QA multi-salto sobre informes o artículos: los datos de entrenamiento incluyen QA sintético multi-salto, lo que permite encadenar hechos distribuidos en varios documentos.
- Entrenamiento y ajuste ulterior: a partir del checkpoint SFT nativo (ragrawal36/relay-lm-sft) se pueden reproducir fases de RL o adaptar la capa de retrieval a dominios propios.
- Demostraciones interactivas con conversación multi-turno: el harness `relay_harness` facilita sesiones de preguntas y respuestas sucesivas sobre el corpus cargado.
- Investigación sobre arquitecturas de recuperación integrada: útil para estudiar cómo la capa de retrieval en el índice 34 del lector interactúa con las capas de atención.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no se proporcionan cifras en la model card. Como referencia orientativa, un lector Qwen3-4B combinado con un codificador Qwen3-Embedding-0.6B más los estados intermedios de la capa de retrieval y los documentos recuperados requiere varias decenas de GB en función de la longitud del contexto y del batch; estos valores son estimaciones no confirmadas por el autor.
- GPUs recomendadas: CUDA GPU; la documentación indica ejecución en una GPU por defecto y soporte para dos GPUs con `--tp 2`. No se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: no disponible; sin cuantizaciones publicadas no se puede afirmar.
- Opciones de despliegue: vLLM con el plugin específico del proyecto Retrieval Layers, además de los scripts `uv run python -m inference` y `uv run python -m relay_harness` del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion integrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReLay-LM (este modelo) | Lector derivado de Qwen3-4B + codificador Qwen3-Embedding-0.6B | No disponible | Sí (capa de retrieval en índice 34) | No disponible | Hugging Face, requiere plugin de vLLM y repositorio propio |
| Qwen3-4B | 4B (aprox.) | No especificado en la informacion disponible | No | No especificada en la informacion disponible | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6B (aprox.) | No especificado en la informacion disponible | No (solo codificador) | No especificada en la informacion disponible | Hugging Face |

## Limitaciones y advertencias
- Licencia no especificada: no se puede confirmar si permite uso comercial; conviene consultar al autor antes de integrarlo en producción.
- Idiomas soportados no declarados: el rendimiento fuera del inglés no está garantizado.
- Longitud de contexto no documentada: no hay datos sobre la ventana máxima soportada, lo que dificulta dimensionar corpus largos.
- Dependencia fuerte del ecosistema del proyecto: el checkpoint no funciona como un modelo estándar de Hugging Face sin los ficheros `encoder.safetensors` y `meta.json` y sin el plugin de vLLM de Retrieval Layers.
- Con 0 descargas y 0 likes, no existe todavía validación externa del rendimiento en producción.
- No se han publicado benchmarks, por lo que el rendimiento real frente a pipelines de RAG clásicos es desconocido.
- Riesgo de alucinación inherente a los modelos generativos de 4B, sin datos específicos sobre mitigaciones en esta versión.
- El entrenamiento finaliza con 300 pasos de RL, una cantidad reducida; no se documenta cómo afecta a la estabilidad del modelo.
- No se documentan mecanismos de safety, moderación ni tool calling.

## Enlaces
- Hugging Face: https://huggingface.co/ragrawal36/relay-lm
- Repositorio Retrieval Layers: https://github.com/rohunagrawal/retrieval-layers/tree/refactor/retrieval-layers-layout
- Checkpoint SFT nativo: https://huggingface.co/ragrawal36/relay-lm-sft
- Colección Retrieval Layers: https://huggingface.co/collections/ragrawal36/retrieval-layers-6b31f5552edbba71149e3e41
- Dataset ScienceQA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-scienceqa
- Dataset DiverseQA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-diverseqa
- Dataset Misc QA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-misc-qa
- Dataset Multi-hop sintético: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-synthetic-multihop
- Dataset RL: https://huggingface.co/datasets/ragrawal36/relay-lm-rl
- Modelo base lector: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base codificador: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
