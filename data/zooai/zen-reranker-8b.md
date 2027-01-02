# zooai/zen-reranker-8B

## Resumen

Zen Reranker 8B es un modelo de reranking basado en cross-encoder publicado bajo la familia Zen LM, desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation. Su funcion principal es puntuar la relevancia entre una consulta y un conjunto de documentos candidatos, tarea clave en pipelines de recuperacion aumentada por generacion (RAG) y busqueda semantica de alta precision.

El modelo cuenta con 8.188.548.096 parametros y se distribuye en formato safetensors bajo licencia Apache-2.0. Deriva mediante ajuste fino (finetune) del checkpoint canonico `zenlm/zen-reranker-8B` y se publica en esta edicion Zoo Labs Foundation orientada a investigacion abierta y evolucion federada.

Es relevante ahora porque los cross-encoders de 8B permiten elevar la precision de los resultados de recuperacion frente a enfoques bi-encoder mas ligeros, manteniendo una licencia permisiva para uso comercial e investigacion. La model card disponible es escasa en detalles tecnicos de entrenamiento y no incluye resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basada en transformers (derivada de la familia Qwen3 segun tags) |
| Parametros totales | 8.188.548.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Biblioteca | transformers |
| Tamano del repo | 16.4 GB |
| Modelo base | zenlm/zen-reranker-8B (finetune) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card describe el modelo como un cross-encoder de reranking para scoring de alta precision en pipelines de recuperacion y RAG. Los tags del repositorio indican que la arquitectura base pertenece a la familia Qwen3, lo que sugiere un transformer decoder estandar con 8.188.548.096 parametros totales en el checkpoint publicado.

No se han proporcionado en la informacion disponible detalles sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas (longitud de contexto, decodificacion especulativa, atencion lineal, etc.). Tampoco se documenta la funcion de perdida ni el formato de entrada/salida del reranker (por ejemplo, si puntua via token de clasificacion o via logits del modelo generativo).

## Capacidades

- Reranking de documentos: puntua pares consulta-documento para reordenar resultados de recuperacion.
- Integracion en pipelines RAG: actua como etapa de reordenamiento tras un bi-encoder o buscador inicial.
- Clasificacion de texto: el pipeline declarado es `text-classification`, lo que indica un uso orientado a scoring de relevancia.
- Multilingue limitado: soporte declarado para ingles (en) y chino (zh).
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles (segun tags del Hub).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no declaradas en la model card.
- Thinking mode, vision o audio: no disponibles segun la informacion.

## Casos de uso

- Motores de busqueda interna: reordenar los documentos recuperados por un indice vectorial o BM25 para mejorar la precision en las primeras posiciones, aprovechando la naturaleza cross-encoder (score directo consulta-documento).
- Pipelines RAG en produccion: insertar el modelo como etapa final de reranking tras el retriever para alimentar al LLM generador con los fragmentos mas relevantes.
- Atencion al cliente con base de conocimiento: puntuar articulos y respuestas candidatas antes de construir la respuesta, reduciendo fragmentos irrelevantes en el contexto.
- Busqueda academica o tecnica: priorizar articulos y parrafos relevantes frente a consultas largas en entornos de investigacion (zoo.network, uso DeSci).
- Filtrado de contenido para datasets de entrenamiento: usar el reranker para seleccionar pares de alta relevancia al construir corpus en ingles y chino.
- Sistemas de recomendacion documental: ordenar candidatos recuperados por afinidad con la consulta o intent del usuario antes de mostrarselos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 16-17 GB solo para pesos (8.19B parametros x 2 bytes), mas overhead de activaciones y KV cache.
- En cuantizacion de 8 bits: entorno a 8-9 GB de VRAM; en 4 bits, entorno a 5-6 GB (estimaciones tecnicas orientativas, no aportadas por el autor).
- GPU recomendadas para precision completa: A100 40GB/80GB, H100, L40S o similares con 24 GB o mas.
- Compatibilidad con GPU de consumo: posible en RTX 4090 (24 GB) en fp16, y en GPUs de 8-16 GB si se cuantiza.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (el propio repositorio incluye el tag), y, segun los tags, endpoints compatibles. No se documenta soporte explicito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No dispongo de datos de benchmarks ni de fichas verificadas de modelos comparables en la informacion proporcionada; se indica "no disponible" para evitar datos no contrastados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zooai/zen-reranker-8B | 8.188.548.096 | no disponible | Apache-2.0 | Hugging Face (checkpoint) |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Al ser un cross-encoder, el coste computacional por par consulta-documento es elevado frente a bi-encoders; conviene usarlo como etapa de reranking sobre un top-k manejable.
- No se documentan sesgos conocidos, pero al no haber informacion de entrenamiento no se pueden descartar sesgos de los datos base.
- El modelo de 8B puede alucinar o sobrevalorar documentos con solapamiento lexical alto; la calibracion de la puntuacion no se documenta.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio.
- Edicion Zoo Labs orientada a investigacion abierta; el numero de descargas y likes es 0 en el momento de la consulta, lo que indica escasa validacion comunitaria.
- Los detalles de la longitud de contexto y del formato de entrada no estan disponibles en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zooai/zen-reranker-8B
- Modelo base canonico: https://huggingface.co/zenlm/zen-reranker-8B
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
