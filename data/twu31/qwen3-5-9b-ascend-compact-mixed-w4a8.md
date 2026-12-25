# Twu31/Qwen3.5-9B-Ascend-Compact-Mixed-W4A8

## Resumen

Qwen3.5-9B-Ascend-Compact-Mixed-W4A8 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario Twu31, orientada especificamente al runtime vLLM-Ascend sobre aceleradores Huawei Ascend 910B2. El checkpoint combina pesos de 4 bits en las 24 proyecciones down de las capas feed-forward internas con pesos de 8 bits en el resto de proyecciones cuantizadas (gate, up y demas proyecciones del bloque de lenguaje), mientras que el codificador de vision y los parametros restantes permanecen en coma flotante. El resultado es un unico dispositivo con tensores de 11,37 GiB, frente a los 17,98 GiB del modelo base en BF16.

La relevancia de esta ficha radica en que documenta una receta de cuantizacion mixta W4A8 calibrada con 16 prompts independientes, con mediciones de latencia, memoria pico y fidelidad frente al modelo BF16 en tareas cortas. Es un ejemplo practico de despliegue de un modelo de 9B con vision sobre hardware Ascend, un ecosistema con menos recetas publicas que el de GPUs NVIDIA.

El modelo conserva el pipeline image-text-to-text, el codificador de vision original y la plantilla de chat del modelo base, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.5-9B; no se detallan capas ni atencion en la informacion disponible |
| Parametros totales | No disponible (el ID indica 9B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta W4A8: pesos de 4 bits en las 24 proyecciones down internas del feed-forward; pesos de 8 bits en gate, up y el resto de proyecciones cuantizadas del bloque de lenguaje; parametros restantes y codificador de vision en coma flotante |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 12,2 GB; tensores de pesos: 11,37 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada del modelo base Qwen3.5-9B, no un entrenamiento nuevo. La receta aplica cuantizacion mixta: las 24 proyecciones down internas del feed-forward usan pesos de 4 bits, las proyecciones gate y up mantienen 8 bits, y el resto de proyecciones cuantizadas del bloque de lenguaje usan W8A8. El codificador de vision y los parametros en coma flotante restantes no se cuantizan.

La calibracion se realizo con un conjunto de 16 prompts independientes. Con sus activaciones de referencia se reescalaron canales emparejados y se ajustaron escalas por fila antes de empaquetar los pesos. No se dispone de informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni uso de RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo original mas alla de lo que implica el pipeline image-text-to-text.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat del modelo base.
- Procesamiento de imagenes: el pipeline es image-text-to-text y se conserva el codificador de vision original.
- Lectura de texto en imagenes, con rendimiento dependiente de la resolucion de entrada (ver limitaciones).
- Razonamiento de un solo turno y respuestas cortas; la model card solo documenta evaluaciones de respuestas breves.
- Capacidad de desactivar el modo de razonamiento: el ejemplo de arranque construye el prompt con thinking deshabilitado (etiquetas think).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones de chat con plantilla nativa y respuestas breves; en las pruebas internas del autor, 74 de 120 respuestas naturales cortas nuevas fueron correctas, lo que sirve como referencia de fiabilidad en respuestas de una o pocas frases.
- Lectura de tablas e imagenes tecnicas: con entradas ampliadas a 960 x 720, el modelo respondio 24 de 24 tareas de imagen del conjunto mixto anterior; es adecuado para extraer valores de tablas si se controla la resolucion de entrada.
- Despliegue en infraestructura Huawei Ascend: es el caso de uso principal, ya que la receta esta pensada para vLLM-Ascend en una Ascend 910B2 de 64 GB, con 18,11 GiB de memoria pico muestreada y 198,13 ms de latencia media en peticiones cortas.
- Servicios de inferencia con restricciones de memoria: los tensores de 11,37 GiB permiten ejecutar un modelo multimodal de 9B en una sola tarjeta con margen amplio frente a los 17,98 GiB del BF16, util en entornos donde la VRAM o la memoria NPU es el cuello de botella.
- Clasificacion y respuesta a preguntas de opcion multiple: el autor reporta 456 de 608 aciertos en un test de desarrollo de respuesta de un solo token, lo que permite usarlo como evaluador o clasificador de opciones cerradas.
- Prototipado de asistentes con vision en entornos de investigacion: al ser Apache 2.0 y conservar el codificador de vision y la plantilla de chat, sirve para experimentar con entrada de imagen y texto sin reentrenar.
- Generacion de respuestas de longitud fija en pipelines de baja latencia: en la prueba de 16 tokens fijos sobre 26 prompts, el tiempo fue de 359,90 ms frente a 408,39 ms del BF16, un 1,70% de ventaja en ese regimen.

## Benchmarks y rendimiento

Los datos disponibles son diagnosticos internos del autor sobre tareas cortas, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la advertencia de que cubren un conjunto estrecho de tareas.

| Checkpoint | Cargas | Tensores (GiB) | Pico (GiB) | MC /608 | Coincidencia BF16 /608 | Anteriores /192 | Reservados /120 | Respuesta (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mixed W4A8 (este) | 2 | 11,37 | 18,11 | 456 | 539 | 118 | 74 | 198,13 |
| Eco-Tech/Qwen3.5-9B-W8A8-310P | 2 | 12,86 | 19,63 | 460 | 545 | 125 | 71 | 210,83 |
| Qwen BF16 | 1 | 17,98 | 24,52 | 469 | 608 | 129 | 77 | 198,17 |
| Dynamic W8A8 | 1 | 11,93 | 18,49 | 449 | 526 | 127 | 71 | 193,54 |
| Earlier mixed W4A8 | 1 | 10,25 | 16,94 | 431 | 513 | 113 | 72 | 208,83 |

| Checkpoint | TTFT (ms) | Respuesta P95 (ms) | Tokens de salida | 16 fijos (ms) | Texto | Imagen |
|---|---:|---:|---:|---:|---:|---:|
| Mixed W4A8 (este) | 175,49 | 263,26 | 2,93 | 359,90 | 73/96 | 1/24 |
| Eco-Tech/Qwen3.5-9B-W8A8-310P | 186,59 | 277,33 | 3,03 | 366,13 | 70/96 | 1/24 |
| Qwen BF16 | 168,68 | 263,01 | 2,94 | 408,39 | 76/96 | 1/24 |
| Dynamic W8A8 | 171,55 | 254,16 | 2,95 | 337,57 | 69/96 | 2/24 |
| Earlier mixed W4A8 | 183,65 | 273,04 | 3,13 | 371,93 | 71/96 | 1/24 |

| Checkpoint | 26 naturales anteriores | 72 texto anteriores | 120 mixtos anteriores | 16 fijos |
|---|---:|---:|---:|---:|
| Mixed W4A8 (este) | 292,14 | 211,43 | 209,63 | 359,90 |
| Eco-Tech/Qwen3.5-9B-W8A8-310P | 283,00 | 218,68 | 224,33 | 366,13 |
| Qwen BF16 | 259,36 | 215,84 | 214,28 | 408,39 |
| Dynamic W8A8 | 291,08 | 205,99 | 209,99 | 337,57 |
| Earlier mixed W4A8 | 289,27 | 214,55 | 216,91 | 371,93 |

| Referencia | Primera ejecucion | Invertida | Global | Intervalo emparejado 95% |
|---|---:|---:|---:|---:|
| Eco-Tech | +8,00% | +4,00% | +6,02% | [+5,31%, +7,04%] |

Respecto al checkpoint Eco-Tech W8A8-310P, este modelo reduce el tamano de tensores un 11,55%, la memoria NPU pico muestreada un 7,75% y la latencia media de respuestas cortas un 6,02%, segun las mediciones del autor en la misma 910B2. Frente al BF16 pierde 13 aciertos en el test de opcion multiple de 608 y 69 coincidencias de primer token, y responde correctamente 5 respuestas cortas menos de las 192 anteriores.

## Requisitos de hardware

- VRAM / memoria NPU para inferencia: 11,37 GiB de tensores de pesos; el autor reporta un pico muestreado de 18,11 GiB en una Ascend 910B2 de 64 GB.
- GPU recomendadas: el checkpoint esta preparado para Ascend 910B2; no hay datos para GPUs NVIDIA ni para otras tarjetas Ascend.
- Cabida en GPU de consumo: no disponible; el runtime objetivo es vLLM-Ascend, no hay confirmacion de ejecucion en GPU de consumo.
- Opciones de despliegue: vLLM-Ascend (objetivo documentado). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 198,13 ms en peticiones cortas; TTFT de 175,49 ms; P95 de 263,26 ms; 2,93 tokens de salida de media; 359,90 ms en la prueba de 16 tokens fijos. No se publican metricas de throughput en tokens por segundo.
- Ejecucion: `python recipe/run_example.py --model . --prompt "..."` para texto y `--image table.png --table --table-width 960` para imagen, desde la raiz del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (diagnostico corto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Ascend-Compact-Mixed-W4A8 (este) | 9B (no verificado) | No disponible | MC 456/608; respuestas nuevas 74/120; 198,13 ms | Apache 2.0 | Hugging Face |
| Eco-Tech/Qwen3.5-9B-W8A8-310P | 9B (no verificado) | No disponible | MC 460/608; respuestas nuevas 71/120; 210,83 ms | No disponible en la informacion | ModelScope |
| Qwen/Qwen3.5-9B (BF16) | 9B (no verificado) | No disponible | MC 469/608; respuestas nuevas 77/120; 198,17 ms | Apache 2.0 | Hugging Face |
| Dynamic W8A8 (variante interna) | 9B (no verificado) | No disponible | MC 449/608; respuestas nuevas 71/120; 193,54 ms | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base porque no se han proporcionado datos de modelos de otras familias.

## Limitaciones y advertencias

- Fidelidad reducida frente al BF16: 539 de 608 coincidencias de primer token y 13 aciertos menos en el test de opcion multiple; en respuestas cortas nuevas, 74/120 frente a 77/120.
- Rendimiento en imagenes muy dependiente de la resolucion: 1 de 24 aciertos en tareas de imagen a 640 x 480, que suben a 24 de 24 al reescalar a 960 x 720. Si no se puede redimensionar la entrada, la utilidad en vision es muy limitada.
- El diagnostico de tablas numericas (9/48 a 640 x 480 frente a 48/48 a 768 x 576) se realizo con el baseline Dynamic W8A8, no con este checkpoint; no debe extrapolarse.
- Metricas procedentes de diagnosticos internos sobre un conjunto estrecho de tareas cortas, con 16 prompts de calibracion y 120 prompts nuevos; no sustituyen a benchmarks estandar.
- El test de opcion multiple de un solo token y la coincidencia de primer token pueden variar de forma independiente; no son intercambiables.
- Las pruebas se realizaron con dos cargas del modelo en la misma NPU; los intervalos de confianza no incluyen variacion entre servidores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales del modelo base ni de los datos de calibracion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de alucinacion en la informacion disponible.
- Idiomas y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingue o ventanas largas.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir del mismo.
- Dependencia de runtime: requiere vLLM-Ascend; no hay confirmacion de compatibilidad con otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen3.5-9B-Ascend-Compact-Mixed-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint de comparacion en ModelScope: https://modelscope.cn/models/Eco-Tech/Qwen3.5-9B-W8A8-310P
