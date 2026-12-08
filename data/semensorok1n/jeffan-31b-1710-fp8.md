# SemenSorok1n/Jeffan-31b-1710-FP8

## Resumen

Jeffan-31b-1710 FP8 es una copia cuantizada en FP8 del modelo Jeffan-31b-1710, un ajuste fino de google/gemma-4-31B-it orientado a la toma de decisiones estructurada. El modelo recibe un estado (un documento, una conversacion o una lista de herramientas) junto con una o varias preguntas de opcion multiple y devuelve, en un unico forward pass, una distribucion de probabilidad sobre los codigos de las opciones (A, B, C...). No genera texto libre: su salida es la distribucion del siguiente token restringida a los codigos de opcion.

La version FP8, publicada por SemenSorok1n en formato compressed-tensors con esquema FP8_DYNAMIC, mantiene en bf16 los embeddings (con lm_head atado), las capas de normalizacion y la torre de vision, mientras que todas las capas lineales del modelo de lenguaje pasan a FP8 E4M3 con una escala por canal de salida y activaciones FP8 con escala dinamica por token. Esto reduce el peso del repositorio a 33,3 GB para 31.273.088.876 parametros.

El modelo base Jeffan-31b-1710 se presenta como el numero 1 del ranking Jev Decision Index (puntuacion completa 69,8 sobre 220 modelos en la version v0.4.1 del leaderboard de texto, con fecha de 21 de octubre de 2026). Es relevante para pipelines de enrutamiento, clasificacion y decision automatizada donde se necesita una probabilidad calibrada por opcion en lugar de una respuesta generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-4-31B-it), con torre de vision; capas lineales cuantizadas en FP8 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens para las entradas segun la model card del modelo original; el ejemplo de vLLM usa max_model_len 98312 |
| Tipos de cuantizacion | FP8_DYNAMIC (compressed-tensors): pesos FP8 E4M3 con una escala por canal de salida, activaciones FP8 con escala dinamica por token; embeddings, lm_head atado, norms y torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer decoder-only de 31.273 millones de parametros con capacidad multimodal imagen-texto (la model card del original menciona torre de vision, aunque la inferencia recomendada desactiva imagen y video con limit-mm-per-prompt). El ajuste fino convierte el modelo generativo en un motor de decision: en lugar de producir texto, se lee la distribucion del siguiente token restringida a los codigos de opcion (hasta 26, A-Z) en un unico forward pass, sin generacion autoregresiva.

La cuantizacion FP8 afecta a todas las capas lineales del modelo de lenguaje con esquema FP8_DYNAMIC. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste fino original. La model card original indica que el modelo es una primera release y no detalla el proceso de entrenamiento.

## Capacidades

- Decision estructurada: devuelve una probabilidad por opcion para preguntas de opcion multiple sobre un estado dado, en un solo forward pass.
- Clasificacion y enrutamiento: asignacion de tickets, categorizacion de documentos, seleccion de herramientas.
- Entrada multimodal en el modelo base (imagen-texto), aunque la configuracion de inferencia recomendada desactiva imagen y video.
- Soporte de contexto de hasta 8.192 tokens en las entradas segun la model card original.
- No genera texto libre: la salida es la distribucion sobre codigos de opcion.
- No se documenta soporte de tool calling, agentes multi-paso ni modo thinking; el ejemplo de inferencia usa enable_thinking=False.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket como estado y una pregunta sobre el equipo responsable, el modelo devuelve la probabilidad de cada equipo (Billing, Shipping damage claims, Technical support) en un unico forward pass, como muestra el ejemplo de la model card.
- Clasificacion de documentos: uso del modelo para asignar categorias a contratos, correos o informes, aprovechando la salida probabilistica para umbrales de confianza y revision humana.
- Seleccion de herramientas en pipelines de agentes: dado un listado de herramientas disponibles y el contexto de la tarea, el modelo puntua cada herramienta como opcion, permitiendo elegir la mas probable antes de invocar un LLM generativo.
- Moderacion y triaje de contenido: clasificacion de contenido en categorias de riesgo con probabilidades calibradas por categoria.
- Decisiones sobre conversaciones: analisis de un historial de conversacion como estado para decidir el siguiente paso (escalar a humano, cerrar, pedir informacion), con contexto de hasta 8.192 tokens.
- Evaluacion A/B y encuestas: puntuacion de opciones en cuestionarios estructurados donde se necesita una distribucion de probabilidad en lugar de una respuesta generada.
- Despliegue de alta concurrencia: al no generar texto y requerir solo un token de salida, el coste por consulta es bajo, lo que permite servir muchas decisiones por GPU con vLLM y prefix caching.

## Benchmarks y rendimiento

La model card original declara el primer puesto en el Jev Decision Index con una puntuacion completa de 69,8 sobre 220 modelos en el leaderboard de texto (v0.4.1, 21 de octubre de 2026). No se proporcionan resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Jev Decision Index (texto, v0.4.1) | 69,8 (posicion 1 de 220) | Segun la model card del modelo original |
| Consistencia de inferencia (400 preguntas del suite publico) | 304 de 304 coincidencias con la ejecucion enviada; 399 de 400 entre ejemplo Python y servidor | Verificado en una NVIDIA B200 con vLLM 0.29.0 en bf16 |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 33,3 GB en FP8; la inferencia en vLLM con max_num_batched_tokens=4096 cabe en una GPU de 96 GB (verificado en una B200 limitada a la memoria de una tarjeta de 96 GB).
- GPU recomendadas: NVIDIA B200 (verificada), GPU de 96 GB o superior para la configuracion documentada; H100 de 80 GB requeriria ajustar max_num_batched_tokens y gpu_memory_utilization.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el tamano del modelo y la cache de atencion lo hacen inviable en 24 GB.
- Despliegue: vLLM >= 0.29 (recomendado, sin flag --quantization porque lee el formato de config.json), con --enable-prefix-caching, --max-logprobs 2, --logprobs-mode processed_logprobs y --limit-mm-per-prompt '{"image": 0, "video": 0}'. Tambien compatible con transformers (AutoModelForCausalLM).
- Latencia y throughput: no disponibles de forma numerica; al usar max_tokens=1 y no generar texto, el coste por consulta es de un unico forward pass.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeffan-31b-1710 FP8 (esta ficha) | 31,3 B | 8.192 tokens | Decision estructurada, salida probabilistica | apache-2.0 | Hugging Face |
| google/gemma-4-31B-it | 31 B (aproximado, no confirmado) | no disponible | Generacion multimodal imagen-texto | apache-2.0 | Hugging Face |
| tattrongvu/Jeffan-31b-1710 (original bf16) | 31,3 B | 8.192 tokens | Decision estructurada, pesos bf16 | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos con otras alternativas de decision estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve la distribucion sobre codigos de opcion; no es adecuado para tareas generativas.
- Los resultados dependen del formato de prompt exacto (linea de sistema fija, State:, Question:, Options: con codigos A-Z y linea de cierre); otros formatos pueden degradar la calidad.
- Limite de 26 opciones por pregunta (codigos A-Z).
- Contexto de entrada de 8.192 tokens segun la model card original; el ejemplo de vLLM configura 98.312 pero no hay confirmacion de que el modelo entrene con esa longitud.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones de robustez; al ser una primera release y un modelo de investigacion, conviene validar en el dominio de produccion antes de desplegar.
- La cuantizacion FP8 puede introducir diferencias numericas frente al modelo bf16 original; la model card reporta alta consistencia en el suite de evaluacion, pero no se detallan metricas de degradacion.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base google/gemma-4-31B-it y de los datos de ajuste fino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SemenSorok1n/Jeffan-31b-1710-FP8
- Modelo original: https://huggingface.co/tattrongvu/Jeffan-31b-1710
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Leaderboard Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
