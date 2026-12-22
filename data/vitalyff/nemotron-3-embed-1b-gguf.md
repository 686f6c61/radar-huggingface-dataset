# vitalyff/Nemotron-3-Embed-1B-GGUF

## Resumen

Nemotron-3-Embed-1B-GGUF es la conversion a formato GGUF (cuantizacion f16) del modelo de embeddings nvidia/Nemotron-3-Embed-1B-BF16, realizada por el usuario vitalyff con el script `convert_hf_to_gguf.py` de llama.cpp (build b12359). El modelo original lo desarrolla NVIDIA y esta disenado para la extraccion de caracteristicas (feature-extraction), es decir, para generar representaciones vectoriales densas de textos que se usan en busqueda semantica, recuperacion aumentada (RAG), clustering y sistemas de recomendacion.

La relevancia de esta version reside en que permite ejecutar el modelo de embeddings de 1.140.918.272 parametros directamente con llama.cpp y su servidor (`llama-server --embedding`), sin necesidad de PyTorch ni de infraestructura GPU compleja. El modelo produce vectores de 2048 dimensiones con pooling por media (mean pooling) y atencion no causal, y sigue el esquema de prefijos `query: ` y `passage: ` habitual en modelos de recuperacion.

Ademas, segun la model card, los primeros 1024 (o incluso 512) componentes del vector, renormalizados, pueden representar el vector completo, lo que permite reducir el coste de almacenamiento y de calculo en tablas de busqueda vectorial como las de lustre-scout (`lscout`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (transformer, atencion no causal, pooling por media) |
| Parametros totales | 1.140.918.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF f16 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |
| Dimension del embedding | 2048 |
| Modelo base | nvidia/Nemotron-3-Embed-1B-BF16 (a su vez derivado de mistralai/Ministral-3-3B-Instruct-2512) |
| Tamano del repo | 2.3 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo `mistral3` con atencion no causal, lo que lo convierte en un encoder bidireccional adecuado para tareas de representacion de texto. El pooling es por media (mean pooling), integrado en el propio archivo GGUF, de modo que `llama-server --embedding` devuelve directamente el vector agregado sin post-procesado adicional. La dimension de salida es de 2048 componentes.

El modelo original es nvidia/Nemotron-3-Embed-1B-BF16, del que esta version es una conversion directa a f16 en GGUF. La model card indica que la conversion se verifico contra el original en transformers con una similitud coseno de 1.000000, lo que confirma la fidelidad numerica de la cuantizacion f16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El modelo base de la familia es mistralai/Ministral-3-3B-Instruct-2512, segun la propia model card.

## Capacidades

- Generacion de embeddings densos de 2048 dimensiones para textos (pipeline feature-extraction).
- Recuperacion semantica y busqueda vectorial mediante prefijos `query: ` para consultas y `passage: ` para documentos.
- Pooling por media integrado en el archivo GGUF, listo para usar con `llama-server --embedding`.
- Reduccion de dimensionalidad: los primeros 1024 o 512 componentes, renormalizados, pueden sustituir al vector completo.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Uso en tablas de busqueda vectorial como lustre-scout (`lscout`), que conserva los primeros `[model] dims` componentes.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar pasajes con el prefijo `passage: ` y consultar con `query: `, usando los vectores de 2048 dimensiones para recuperar los fragmentos mas relevantes por similitud coseno.
- RAG sobre bases de conocimiento internas: generar embeddings de chunks de documentos y almacenarlos en una base vectorial para alimentar a un LLM generador con contexto recuperado.
- Deduplicacion y clustering de textos: agrupar articulos, tickets o registros similares calculando distancias entre embeddings normalizados.
- Motor de busqueda local en equipos sin GPU: al estar en formato GGUF f16 y pesar 2.3 GB, puede ejecutarse con llama.cpp en CPU o en GPU de consumo.
- Sistemas de recomendacion basados en contenido: representar items y perfiles de usuario como vectores y recuperar los mas proximos.
- Clasificacion zero-shot por similitud: comparar el embedding de un texto con embeddings de etiquetas o prototipos y asignar la clase mas cercana.
- Reduccion de costes de almacenamiento vectorial: truncar a 512 o 1024 dimensiones renormalizadas en tablas de busqueda como lustre-scout para acelerar la recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la similitud coseno de 1.000000 entre esta conversion GGUF f16 y el modelo original en transformers, que valida la fidelidad de la conversion pero no el rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.3 GB para los pesos f16, mas el overhead de contexto y de llama.cpp (del orden de 0.5-1 GB adicionales segun la longitud de las secuencias).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server --embedding`), Ollama y cualquier runtime compatible con GGUF; no se documenta soporte para vLLM o TGI en esta version.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|
| vitalyff/Nemotron-3-Embed-1B-GGUF | 1.140.918.272 | no disponible | 2048 | OpenMDW-1.1 | GGUF f16 |
| nvidia/Nemotron-3-Embed-1B-BF16 | 1.140.918.272 | no disponible | 2048 | OpenMDW-1.1 | safetensors (BF16) |
| mistralai/Ministral-3-3B-Instruct-2512 | no disponible | no disponible | no aplica (modelo generativo) | no disponible | no disponible |

La comparativa se limita a las dos variantes del mismo modelo (GGUF f16 frente a BF16 original) y al modelo base de la familia citado en la model card. No se dispone de datos de benchmarks ni de otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto ni responde preguntas, solo produce vectores.
- No se documentan los idiomas soportados; la model card no ofrece informacion al respecto.
- No se documenta la longitud de contexto maxima del modelo.
- La licencia OpenMDW-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; no se detallan restricciones concretas en la informacion disponible.
- Al ser una conversion de terceros (vitalyff), no cuenta con el respaldo oficial de NVIDIA; conviene validar la calidad en el caso de uso concreto.
- La cuantizacion disponible es solo f16; no hay variantes Q4, Q8 u otras que reduzcan aun mas el peso.
- Riesgo de alucinacion no aplica directamente al ser un modelo de representacion, pero la calidad de la recuperacion depende de la similitud coseno y del preprocesado correcto de prefijos (`query: ` / `passage: `) y de la normalizacion de vectores.
- El truncado a 512 o 1024 dimensiones, aunque documentado como viable, puede degradar la precision de la recuperacion; debe evaluarse en cada caso.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/vitalyff/Nemotron-3-Embed-1B-GGUF
- Modelo original: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo base de la familia: mistralai/Ministral-3-3B-Instruct-2512 (referenciado en la model card)
