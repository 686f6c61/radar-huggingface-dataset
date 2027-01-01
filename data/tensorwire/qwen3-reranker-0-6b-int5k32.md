# tensorwire/Qwen3-Reranker-0.6B-int5k32

## Resumen
Qwen3-Reranker-0.6B-int5k32 es una version cuantizada a 5 bits del modelo de reranking Qwen/Qwen3-Reranker-0.6B, realizada por Tensorwire. El modelo original, desarrollado por Alibaba/Qwen, es un cross-encoder especializado en reordenar documentos candidatos frente a una consulta, devolviendo una puntuacion de relevancia. Con 0.6B parametros, esta pensado para etapas de reranking en pipelines RAG y motores de busqueda.

La cuantizacion int5k32 reduce las capas lineales y la cabeza de salida a 5 bits por peso (5.5 bits efectivos incluyendo escalas y minimos), manteniendo embeddings y normalizaciones en FP16. El repositorio ocupa 0.98 GB y contiene 197 tensores en int5k32 y 114 en F16. Es relevante porque permite desplegar un reranker de calidad en hardware modesto, aunque con un caveat importante: los pesos solo son cargables por el motor propietario Tensorwire, no por transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (derivado de Qwen3-0.6B-Base), 28 capas |
| Parametros totales | 0.6B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5.5 bits/peso efectivos) en capas lineales y output head; FP16 en embeddings y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capas (L00000 a L00027, skeleton.safetensors), layout propio de Tensorwire |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen3-Reranker-0.6B es un reranker basado en la arquitectura Qwen3, con 28 capas transformer, disenado como juez binario que responde si un documento encaja con una consulta. La version int5k32 de Tensorwire aplica cuantizacion de bloques de 32 pesos con escala y minimo de 6 bits por bloque, y dos factores FP16 por grupo de 256 pesos, siguiendo la estructura de bloques de Q5_K de llama.cpp pero con un orden de bytes propio. Los embeddings y las normas se mantienen en FP16; la matriz compartida de embedding y output head del original se separa en dos tensores, con el output head cuantizado.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card indica que los cambios respecto al original son la cuantizacion, el truncado de BF16 a FP16 en tensores de baja precision y la reorganizacion en un fichero por capa.

## Capacidades
- Reranking de documentos: puntua la relevancia de un documento frente a una consulta en formato yes/no, segun el prompt que describe la model card original.
- Integracion en pipelines de recuperacion: pensado para la segunda etapa de sistemas RAG tras una recuperacion inicial.
- Compatibilidad con el motor Tensorwire: los ficheros estan disenados para ese runtime.
- No es un modelo conversacional ni de generacion libre; solo emite el juicio de relevancia.
- Prompt especifico requerido: la model card advierte que el chat template generico de Qwen3 en `tokenizer_config.json` produce un prompt incorrecto para este modelo.

## Casos de uso
- Reranking en sistemas RAG: tras recuperar 50-100 candidatos con un retriever bi-encoder, el modelo reordena y filtra los mas relevantes antes de pasar el contexto al LLM generador. La cuantizacion a 5 bits reduce coste de memoria y permite usarlo en produccion con hardware modesto.
- Busqueda documental empresarial: ordenar resultados de un motor de busqueda interno segun relevancia real frente a la consulta del usuario, mejorando la precision de la primera pagina.
- Filtrado de citas en asistentes con fuentes: seleccionar que fragmentos de una base de conocimiento merecen citarse en la respuesta final, descartando los que no responden a la pregunta.
- Evaluacion de calidad de recuperacion: usar el score del reranker como metrica automatica durante el desarrollo de un pipeline, comparando configuraciones de retriever.
- Deduplicacion semantica y organizacion de resultados: priorizar resultados redundantes por relevancia frente a una consulta concreta en herramientas de analisis de datos textuales.
- Despliegue en entornos con restricciones de memoria: al ocupar 0.98 GB, cabe en GPUs de gama baja y en nodos CPU con el motor adecuado, permitiendo reranking local donde un modelo en BF16 resultaria pesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente que los scores de la card original pertenecen a los pesos originales, no a esta version cuantizada.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 0.98 GB; con overhead de runtime y activaciones, se estima alrededor de 1.5-2 GB en el motor Tensorwire (estimacion no verificada en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) deberia poder cargarlo por su tamano, aunque no hay datos oficiales de latencia ni throughput.
- Cabe en consumer GPU: si, segun el tamano del repositorio, siempre que el motor Tensorwire este disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con vLLM, llama.cpp (no es GGUF), transformers ni Ollama en su formato actual. Para esos motores, la model card remite al repositorio original Qwen/Qwen3-Reranker-0.6B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad y formato |
|---|---|---|---|---|
| Qwen3-Reranker-0.6B-int5k32 | 0.6B | no disponible | Apache-2.0 | Solo motor Tensorwire, safetensors por capas |
| Qwen/Qwen3-Reranker-0.6B (original) | 0.6B | no disponible | Apache-2.0 | Compatible con transformers y vLLM |
| Otros rerankers de tamano similar (p. ej. cross-encoders de 0.3-0.6B) | 0.3-0.6B | no disponible | variable | No disponible en la informacion proporcionada |

La principal diferencia frente al original es el formato: la version cuantizada ocupa menos memoria pero pierde compatibilidad con los motores estandar y puede diferir en respuestas respecto a los pesos originales.

## Limitaciones y advertencias
- Los pesos de 5 bits son proximos a los originales pero no iguales; las respuestas pueden diferir.
- Los ficheros no cargan en transformers, vLLM ni llama.cpp; dependen del motor Tensorwire.
- Falta el `chat_template.jinja` original que define el prompt del juez; el template generico de Qwen3 en `tokenizer_config.json` da un prompt incorrecto. Es necesario construir el prompt como indica la card original.
- El truncado de BF16 a FP16 hace que valores muy pequenos pierdan bits.
- Es un juez binario de relevancia, no un modelo conversacional; no debe usarse para generacion de texto.
- Los benchmarks publicados en la card original no aplican a esta version cuantizada.
- La cuantizacion la realizo Tensorwire sin revision de Qwen; el repositorio declara Apache-2.0 pero no incluye fichero LICENSE propio, solo referencia al del modelo base (Apache-2.0 con copyright de Alibaba Cloud).
- Sesgos conocidos del modelo original: no disponibles en la informacion proporcionada; aplican los avisos de la card original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tensorwire/Qwen3-Reranker-0.6B-int5k32
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Licencia del base model: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/blob/e61197ed45024b0ed8a2d74b80b4d909f1255473/README.md
