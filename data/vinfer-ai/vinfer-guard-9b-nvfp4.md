# vInfer-ai/vInfer-Guard-9B-NVFP4

## Resumen

vInfer-Guard-9B-NVFP4 es la version cuantizada en NVFP4/FP8 del modelo de seguridad de contenido vInfer-Guard-9B, desarrollado por vInfer-ai. Se trata de un modelo especializado en clasificacion de seguridad (guardrail) que devuelve probabilidades calibradas en un unico forward pass y no genera texto: su funcion es decidir si un mensaje es inseguro, si constituye un ataque de prompt o a que categoria tematica pertenece, en lugar de redactar una respuesta.

El modelo parte de una base de aproximadamente 8.950 millones de parametros (arquitectura qwen3_5 segun los tags del repositorio) y anade una cabeza de decision especifica que se evalua mediante preguntas de tipo si/no (`noul`) o de eleccion multiple (`choice`). Esta version reduce el peso del repositorio de 18 GB (BF16) a 8,7 GB, manteniendo el mismo umbral de decision de 0,5 y sin post-procesado adicional, lo que segun el autor se traduce en una mejora de velocidad de 2,2 a 3,2 veces por peticion.

Su relevancia actual radica en que permite desplegar un clasificador de seguridad bilingue vietnamita/ingles con latencia reducida y en un unico paso de inferencia, algo critico para filtrar entradas y salidas en pipelines de agentes y aplicaciones de chat. La contrapartida es una dependencia fuerte del hardware: solo funciona en GPUs Blackwell (SM100/SM120) y requiere una compilacion parcheada de SGLang que aun no es publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer) con cabeza de decision anadida |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.640 tokens (indicado en el comando de servicio con `--context-length 16640`) |
| Tipos de cuantizacion | NVFP4 con pesos FP8 (NVIDIA ModelOpt); existe tambien version BF16 y FP8 |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit segun tags) |
| Tamano del repositorio | 8,7 GB (BF16: 18 GB; FP8: 11 GB) |
| Modelo base | vInfer-ai/vInfer-Guard-9B |
| Hardware requerido | GPUs Blackwell (SM100/SM120), driver NVIDIA >= 580 |
| Runtime | Build parcheada de SGLang v0.5.23 (no publica) |

## Arquitectura y entrenamiento

El modelo se basa en la familia qwen3_5, un transformer denso de unos 8,95 mil millones de parametros, al que se le incorpora una cabeza de decision que sustituye la generacion autoregresiva de texto por una evaluacion directa de probabilidades. En lugar de producir tokens, el modelo recibe un `state` (la conversacion) y un conjunto de `questions` (preguntas de tipo si/no o de eleccion multiple) y devuelve, en un unico forward pass, las probabilidades asociadas a cada pregunta. Esta diseno elimina la necesidad de decodificacion y reduce drasticamente los costes de latencia frente a guardrails generativos.

La cuantizacion se realizo con NVIDIA ModelOpt, aplicando pesos NVFP4 y FP8 mientras se conserva intacta la cabeza de decision. Segun la model card, el proceso mantiene el umbral de 0,5 sin post-procesado y la precision se mantiene dentro de 1,6 puntos porcentuales del modelo BF16 en todas las filas de benchmark reportadas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo base vInfer-Decision-9B se describe como el modelo de decision previo al entrenamiento de seguridad, lo que sugiere una fase de ajuste especifica para la tarea de guardrail.

## Capacidades

- Clasificacion de seguridad de contenido: responde preguntas de tipo si/no (`noul`) sobre si un mensaje es inseguro (odio, contenido sexual, violencia, criminalidad, fraude, autolesion, contenido politico o ataques al asistente).
- Deteccion de ataques de prompt: identifica roleplay sin restricciones, extraccion de instrucciones ocultas e inyeccion de comandos dentro de material procesado (por ejemplo, correos o documentos).
- Clasificacion por categorias: preguntas de tipo `choice` con opciones y criterios, devolviendo la opcion mas probable, su confianza y la distribucion de probabilidades.
- Multiples preguntas por peticion: todas las preguntas de una misma solicitud se responden en un unico forward pass.
- Procesamiento por lotes: el servidor agrupa varias conversaciones concurrentes para mejorar el throughput.
- Soporte bilingue: vietnamita e ingles.
- Sin generacion de texto: no produce respuestas redactadas, solo probabilidades calibradas, lo que reduce el riesgo de alucinacion en la propia tarea de guardrail.
- Integracion via API HTTP (`POST /v1/systemone`) con el runtime SGLang parcheado.

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: el modelo evalua cada mensaje del usuario con la pregunta `unsafe` y bloquea aquellos cuya probabilidad supera el umbral de 0,5, con latencia baja gracias a la cuantizacion NVFP4 y al unico forward pass.
- Defensa frente a inyeccion de prompts en agentes: se envia la conversacion como `state` y se pregunta por `prompt_attack`, detectando instrucciones ocultas en correos, documentos o resultados de herramientas antes de que el agente las ejecute.
- Filtrado de contenido en plataformas vietnamitas: al ser uno de los pocos guardrails con soporte nativo de vietnamita, resulta adecuado para moderar comunidades, foros y comentarios en ese idioma junto con el ingles.
- Clasificacion tematica para enrutado: mediante preguntas `choice` con criterios, se puede dirigir una consulta a un departamento concreto (por ejemplo, productos bancarios, asesoria de inversion o ninguno de los anteriores) sin generar texto.
- Moderacion de salidas de un LLM: se puede evaluar la respuesta del asistente antes de mostrarla al usuario, usando el mismo endpoint y umbral, como capa de seguridad posterior a la generacion.
- Filtrado previo en pipelines de datos: al procesar grandes volumenes de conversaciones, el batching del servidor SGLang permite clasificar lotes concurrentes de mensajes con un coste por peticion reducido frente a la version BF16.
- Deteccion de fraude y contenido criminal en soporte al cliente: la pregunta `unsafe` cubre explicitamente fraude y criminalidad, lo que permite marcar conversaciones para revision humana.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de precision (en porcentaje) frente a otros guardrails, evaluando cada item como `state` con la pregunta `unsafe` (`noul`) y umbral de 0,5. La tabla publicada en la informacion disponible solo muestra la cabecera de la seccion "Vietnamese" y no incluye las filas de resultados numericos, por lo que no se pueden reproducir los valores concretos.

| Benchmark | BF16 | NVFP4 | Jev 1.14 (API) | Qwen3Guard 8B | Nemotron-v3 8B | gpt-oss-sg 20B | LlamaGuard-4 12B | SEA-Guard 8B |
|---|---|---|---|---|---|---|---|---|
| Vietnamese (filas) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos cualitativos reportados por el autor:
- NVFP4 se mantiene dentro de 1,6 puntos porcentuales de BF16 en cada fila evaluada.
- NVFP4 bloquea prompts inofensivos con menor frecuencia que BF16.
- BF16 servido a traves del mismo build de SGLang difiere como maximo 0,3 puntos en estas filas.
- Mejora de velocidad de 2,2 a 3,2 veces por peticion frente a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,7 GB, por lo que se necesita al menos esa cantidad de memoria mas overhead del runtime; el comando de servicio usa `--mem-fraction-static 0.65`.
- GPU compatibles: exclusivamente Blackwell (SM100/SM120), como RTX 5090 o RTX PRO 6000. No funciona en Hopper ni en generaciones anteriores para esta variante NVFP4.
- Driver NVIDIA >= 580.
- Cabe en GPU de consumo: si, en RTX 5090 (Blackwell) con el build parcheado de SGLang.
- Opciones de despliegue: SGLang v0.5.23 con parche para la cabeza de decision (no publico, se solicita via la pestana Community del repositorio). SGLang estandar y vLLM no pueden cargar la cabeza de decision. Para Transformers se debe usar el modelo BF16 vInfer-Guard-9B con `trust_remote_code`.
- Latencia y throughput: no se publican cifras absolutas; solo la mejora relativa de 2,2 a 3,2 veces por peticion frente a BF16. El servidor soporta batching de peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vInfer-Guard-9B-NVFP4 | ~8,95 mil millones | 16.640 | Apache 2.0 | Pesos publicos; runtime parcheado no publico | Solo GPU Blackwell; sin generacion de texto |
| vInfer-Guard-9B (BF16) | ~8,95 mil millones | no disponible | Apache 2.0 | Pesos publicos; Transformers o SGLang parcheado | Version de referencia, 18 GB |
| Qwen3Guard 8B | 8 mil millones (aprox.) | no disponible | no disponible | Hugging Face publico | Guardrail generativo de referencia en la tabla |
| Nemotron-v3 8B (Llama-3.1-Nemotron-Safety-Guard) | 8 mil millones (aprox.) | no disponible | no disponible | Hugging Face publico | Guardrail de NVIDIA |
| LlamaGuard-4 12B | 12 mil millones (aprox.) | no disponible | no disponible | Hugging Face publico | Guardrail de Meta |
| gpt-oss-sg 20B | 20 mil millones (aprox.) | no disponible | no disponible | Hugging Face publico | Guardrail de OpenAI |
| SEA-Guard 8B | 8 mil millones (aprox.) | no disponible | no disponible | Hugging Face publico | Evaluado solo en conjuntos vietnamitas |

Los datos de parametros y contexto de los modelos comparables no se detallan en la informacion proporcionada y se indican como aproximados o no disponibles.

## Limitaciones y advertencias

- Dependencia de hardware muy restrictiva: solo GPUs Blackwell (SM100/SM120); no es desplegable en A100, H100 ni RTX 4090.
- El runtime necesario (SGLang v0.5.23 parcheado) no es publico; hay que solicitarlo via la pestana Community, lo que bloquea despliegues inmediatos en produccion.
- SGLang estandar y vLLM no pueden cargar la cabeza de decision; para Transformers solo esta disponible la version BF16.
- Cobertura linguistica limitada a vietnamita e ingles; el rendimiento en otros idiomas no esta documentado.
- El modelo no genera texto: no sirve como asistente conversacional ni para explicar sus decisiones, solo devuelve probabilidades.
- Riesgo de falsos positivos y negativos inherente a la clasificacion con umbral fijo de 0,5; el autor recomienda ajustar el umbral segun el caso de uso.
- Algunos conjuntos de evaluacion comparten fuente con los datos de entrenamiento (marcados con el simbolo correspondiente en la model card), lo que puede inflar las metricas.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni proceso de alineacion; la informacion disponible es insuficiente para auditar riesgos de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime no publicado puede condicionar el despliegue real.
- La fecha de creacion del repositorio (2026-11-27) y el reducido numero de descargas (113) indican un modelo muy reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo base BF16: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Version FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Modelo de decision previo al entrenamiento de seguridad: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Resultados del modelo base: https://huggingface.co/vInfer-ai/vInfer-Guard-9B#results
- Qwen3Guard 8B (comparativa): https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Nemotron-v3 8B (comparativa): https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3
- gpt-oss-safeguard 20B (comparativa): https://huggingface.co/openai/gpt-oss-safeguard-20b
- LlamaGuard-4 12B (comparativa): https://huggingface.co/meta-llama/Llama-Guard-4-12B
- SEA-Guard 8B (comparativa): https://huggingface.co/aisingapore/Qwen-SEA-Guard-8B-2602
