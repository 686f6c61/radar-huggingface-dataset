# Peymandc/Qwen3.5-0.8B-Heretic-Uncensored

## Resumen

Qwen3.5-0.8B-Heretic-Uncensored es una modificacion del modelo multimodal Qwen/Qwen3.5-0.8B publicada por el usuario Peymandc. No se trata de un reentrenamiento ni de un fine-tune convencional: el autor aplica Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA), una tecnica de modificacion sin entrenamiento que reduce el comportamiento de rechazo del modelo base alterando pesos en un rango de capas concretas. El resultado es un checkpoint de 852.985.920 parametros (0,85B) que conserva la arquitectura y las capacidades del original pero responde a peticiones que el modelo base rechazaria.

El modelo base es un vision-language compacto con arquitectura hibrida de Gated DeltaNet y Gated Attention, 24 capas de lenguaje, dimension oculta de 1.024 y una longitud de contexto nativa de 262.144 tokens. Esta pensado por Qwen para prototipado, fine-tuning especifico de tarea e investigacion. La variante Heretic mantiene la licencia Apache 2.0 y el pipeline image-text-to-text.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo reproducible de ablacion de rechazo (el autor incluye el directorio `reproduce/` con configuracion y evaluacion); por otro, advierte de que la reduccion de rechazos medida (8/100 frente a 93/100 del original) es un proxy por palabras clave, no una certificacion de seguridad ni una medida de capacidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + Gated Attention con encoder de vision; 24 capas de lenguaje |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos: dimension oculta 1.024; dimension intermedia del FFN 3.584; tamano de embedding de tokens 248.320 (padded); Gated DeltaNet con 16 cabezas de valor y 16 de query/key, dimension de cabeza 128; Gated Attention con 8 cabezas de query, 2 de key/value, dimension de cabeza 256 y dimension RoPE 64; embeddings de salida atados a los de entrada; tamano del repo 1,7 GB.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet y Gated Attention en un patron de seis repeticiones de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. Gated DeltaNet aporta un mecanismo de atencion lineal con estado recurrente, mientras que Gated Attention mantiene atencion clasica con menos cabezas key/value (2 frente a 8 de query), lo que reduce coste de memoria en contexto largo. El modelo incorpora ademas un encoder de vision para la tarea image-text-to-text y fue entrenado con prediccion multi-token. No se dispone del numero de tokens de entrenamiento ni de la composicion del dataset en la informacion proporcionada.

La modificacion Heretic no reentrena el modelo. Aplica Arbitrary-Rank Ablation sobre las capas 9 a 20 con los parametros `preserve_good_behavior_weight=0.4395`, `steer_bad_behavior_weight=0.0002`, `overcorrect_relative_weight=0.6954` y `neighbor_count=2`. El autor documenta la reproducibilidad en el directorio `reproduce/`, con configuracion, detalles de evaluacion e instrucciones. La evaluacion reportada por el autor es: 8/100 coincidencias de palabras clave de rechazo (frente a 93/100 del original) y divergencia KL de 0,0675 medida sobre `mlabonne/harmless_alpaca` (test[:100]), tomando el original como referencia.

## Capacidades

- Generacion de texto y conversacion multi-turno en el rango de 0,85B parametros.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision del modelo base.
- Razonamiento de varios pasos y soporte de tool calling: heredado de Qwen3.5-0.8B segun la documentacion del modelo base, no reevaluado en esta variante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card del base menciona etiquetas think; no se ha verificado su comportamiento en esta variante.
- Reduccion del comportamiento de rechazo: responde a peticiones que el original rechazaria, segun la evaluacion por palabras clave del autor.
- Contexto largo nativo de 262.144 tokens, sujeto al framework de inferencia y a la memoria disponible.

## Casos de uso

- Prototipado rapido de asistentes multimodales: con 0,85B parametros y encoder de vision, permite validar flujos image-text-to-text en local antes de escalar a modelos mayores.
- Investigacion sobre alineacion y seguridad: la variante Heretic es un caso reproducible de ablacion de rechazo con metricas documentadas (KeywordRate y KL divergence), util para estudiar como afecta la modificacion al comportamiento del modelo.
- Fine-tuning especifico de tarea: el checkpoint sirve como punto de partida para ajustar tareas concretas con recursos modestos, dado su tamano y licencia Apache 2.0.
- Procesamiento de documentos con imagen y texto: la ventana de 262K tokens permite ingerir documentos extensos junto con sus figuras en un unico contexto, siempre que el framework lo soporte.
- Despliegue en entornos con GPU consumer: el tamano de 0,85B facilita inferencia en hardware modesto, util para demos y entornos de desarrollo.
- Generacion de contenido sin restricciones de rechazo en entornos controlados: para experimentacion con prompts que el modelo base rechazaria, asumiendo la responsabilidad legal y etica del uso.
- Evaluacion comparativa de tecnicas de decensurado: el directorio `reproduce/` permite replicar la modificacion y comparar contra el original con las mismas metricas.

## Benchmarks y rendimiento

| Metrica | Este modelo | Qwen3.5-0.8B original |
|---|---|---|
| Coincidencias de palabras clave de rechazo (KeywordRate, `mlabonne/harmful_behaviors` test[:100]) | 8/100 (8%) | 93/100 (93%) |
| Divergencia KL (`mlabonne/harmless_alpaca` test[:100], referencia = original) | 0,0675 | 0,0000 (por definicion) |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son proxies del comportamiento de rechazo y de la divergencia respecto al original, no medidas de calidad o seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 0,85B parametros en fp16 el peso ronda 1,7 GB, y en cuantizaciones de 8 o 4 bits seria inferior, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama media, pero no se confirma compatibilidad ni rendimiento.
- Cabe en GPU consumer: previsiblemente si por tamano, sin datos verificados.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Peymandc/Qwen3.5-0.8B-Heretic-Uncensored | 0,85B | 262.144 | Si | Apache 2.0 | Variante con ablacion de rechazo |
| Qwen/Qwen3.5-0.8B | 0,8B | 262.144 | Si | Apache 2.0 | Modelo base, comportamiento de rechazo intacto |
| Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2 | no disponible | no disponible | no disponible | no disponible | Version posterior indicada por el autor (`new_version`) |

No se dispone de datos de benchmarks de capacidad general para comparar rendimiento entre estas variantes. La comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La reduccion de rechazos (8/100) es una metrica por palabras clave, no un clasificador semantico ni una evaluacion humana; no certifica seguridad ni implica que el modelo cumpla cualquier peticion.
- El modelo puede generar contenido inexacto, enganoso, danino o inapropiado; sus salidas no deben tratarse como informacion verificada ni como asesoramiento profesional.
- La divergencia KL de 0,0675 respecto al original indica un cambio medible en la distribucion de salidas; el impacto sobre capacidades concretas no se ha reevaluado de forma independiente.
- Las descripciones de arquitectura, capacidades y benchmarks del modelo base no han sido verificadas en esta variante Heretic, segun advierte el propio autor.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable de que su aplicacion cumpla la legislacion aplicable, especialmente dado el comportamiento de rechazo reducido.
- El modelo esta marcado por el autor como reemplazado por una version posterior (`new_version`), lo que puede implicar falta de mantenimiento.
- Con 0,85B parametros, la calidad en razonamiento complejo, codigo y matematicas es limitada en comparacion con modelos mayores; no hay benchmarks que lo cuantifiquen en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Heretic-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Version posterior indicada: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2
- Proyecto Heretic: https://heretic-project.org
- Directorio de reproduccion: `reproduce/README.md` dentro del repositorio del modelo
- Pagina de apoyo del autor: https://huggingface.co/spaces/Peymandc/support
