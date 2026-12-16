# suraj-ranganath/sys1-extract-9b-mix

## Resumen

System One 9B (sys1-extract-9b-mix) es un ajuste fino de Qwen3.5-9B desarrollado por suraj-ranganath para extraccion de informacion estructurada a partir de documentos no estructurados. El modelo recibe una pregunta junto con el texto de un documento (hilo de correo, texto OCR, transcripcion con hablantes etiquetados) y devuelve un unico objeto JSON que cumple un esquema proporcionado por el usuario. Es el checkpoint de mayor puntuacion del autor en el Interfaze System One Extraction Challenge, celebrado en Bengaluru el 13 de diciembre de 2026.

El modelo tiene 9.409.813.744 parametros en pesos completos y se publica en formato FP8 para inferencia con vLLM. La tarea objetivo es exigente: el modelo debe interpretar correctamente valores ausentes, cancelaciones parciales y cambios de linea dentro de un mismo documento, devolviendo `null` o un recuento segun corresponda al campo del esquema. En la evaluacion oculta del reto obtuvo 74,82 event points, 75,63 % de calidad de benchmark y 65,0 % de precision en valores.

Su relevancia practica radica en que combina precision de extraccion con latencia baja: 1,90 segundos de media por peticion en 98 documentos de desarrollo, con validez de esquema en 98 de 98 casos. El autor lo compara con su propio checkpoint de 4B, que es mas rapido (1,24 s) pero 4,2 puntos porcentuales peor en precision de valores oculta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ha post-entrenado mediante ajuste fino supervisado para la tarea de extraccion estructurada con salida JSON restringida por esquema. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si describe el proceso: el autor genero un mix sintetico amplio en una primera fase y aplico una segunda fase final mixta que fue la que produjo el checkpoint publicado. El entrenamiento se realizo en el marco de un reto de post-entrenamiento con restriccion de tamano de 9B o menos y evaluacion a traves de una API de chat completions con vLLM sobre NVIDIA RTX PRO 6000.

La innovacion principal no es arquitectonica sino de datos y de objetivo: aproximadamente el 69 % de la mejora en precision de campo sobre la entrada previa de 9B del autor provino de acertar con los valores ausentes. El modelo aprende a distinguir, por ejemplo, entre un campo que pide una orden cancelada (debe ser `null`) y un campo que pide el numero de lineas canceladas (debe ser `1`), a partir de la misma frase del documento. La decodificacion se realiza con restricciones de esquema activas, temperatura cero, sin modo de razonamiento y sin cache de prefijo, con un limite de 2.048 tokens de salida.

## Capacidades

- Extraccion de informacion estructurada: devuelve un unico objeto JSON conforme a un esquema JSON proporcionado.
- Comprension de documentos: procesa hilos de correo, texto OCR de facturas, extractos bancarios, nominas y transcripciones con hablantes etiquetados.
- Razonamiento sobre valores ausentes y parciales: maneja cancelaciones, cambios de cantidad y campos que deben quedar a `null`.
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Salida con validez de esquema: 98 de 98 respuestas validas en el conjunto de desarrollo medido por el autor.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue con vLLM.
- No se documentan capacidades de tool calling, agentes multi-paso, vision real ni audio: aunque el reto agrupaba facturas y transcripciones bajo etiquetas de imagen y audio, el modelo consume las representaciones en texto de esas fuentes.

## Casos de uso

- Extraccion de datos de facturas y nominas: el modelo recibe el texto OCR de una factura o nomina junto con un esquema JSON de los campos a extraer y devuelve un objeto valido con importes, fechas y lineas. Es adecuado porque el ajuste fino se ha optimizado especificamente para documentos con ruido de OCR y valores parcialmente ausentes.
- Procesamiento de hilos de correo comercial: a partir de un hilo de correo con pedidos, cancelaciones y modificaciones, el modelo rellena campos como orden cancelada, numero de lineas canceladas o cantidad final. La precision oculta del 85,9 % en correo electronico respalda este uso.
- Analisis de transcripciones de llamadas y reuniones: el modelo extrae campos estructurados de transcripciones con hablantes etiquetados, un caso en el que el autor reporta 35,3 % de precision en valores, por lo que es adecuado para tareas de extraccion sencilla pero no para campos criticos sin revision humana.
- Enriquecimiento de registros en un pipeline ETL: el modelo se integra como paso de extraccion en un flujo que ya tiene el texto normalizado y un esquema por tipo de documento, aprovechando su validez de esquema del 100 % en el conjunto de desarrollo.
- Clasificacion y normalizacion de documentos financieros: extractos bancarios y facturas se convierten en JSON tipado que alimenta bases de datos o sistemas contables, con latencia media de 1,90 s por peticion en una RTX PRO 6000.
- Atencion al cliente con extraccion de intencion y entidades: el modelo puede convertir una conversacion multi-turno en un objeto estructurado con la intencion, los articulos afectados y las cantidades, siempre que el texto de la conversacion se pase completo en la peticion.
- Validacion de formularios y reclamaciones: dado un texto libre y el esquema del formulario, el modelo genera el JSON relleno y marca como `null` los campos no presentes, reduciendo el trabajo manual de revision.

## Benchmarks y rendimiento

Resultados en la evaluacion oculta del Interfaze System One Extraction Challenge (cifras del organizador):

| Envio | Modelo y cambio | Calidad | Precision de valores | Event points |
|---|---|---:|---:|---:|
| 13:01 | 4B, entrenamiento aritmetico inicial | 72,30 % | 55,4 % | 72,04 |
| 14:05 | 9B, mix sintetico amplio, FP8 | 75,20 % | 63,2 % | 74,49 |
| 14:45 | 4B, segunda fase dirigida, FP8 | 73,99 % | 60,8 % | 74,30 |
| 15:28 | 9B, fase final mixta, FP8 (este checkpoint) | 75,63 % | 65,0 % | 74,82 |

Precision de valores en el conjunto oculto por tipo de documento:

| Modelo | Correo | Documentos OCR | Transcripciones |
|---|---:|---:|---:|
| Primer 4B | 74,3 % | 57,0 % | 31,4 % |
| Primer 9B | 81,4 % | 66,0 % | 35,1 % |
| 4B mas rapido | 81,7 % | 63,1 % | 32,2 % |
| Este 9B | 85,9 % | 67,5 % | 35,3 % |

Latencia medida por el autor en 98 documentos de desarrollo (RTX PRO 6000, vLLM 0.29.0, una peticion a la vez, temperatura cero, sin modo de razonamiento, limite de 2.048 tokens de salida):

| Ejecucion | Media | Mediana | p95 | Esquema valido |
|---|---:|---:|---:|---:|
| Primer 4B | 1,75 s | 1,35 s | 4,01 s | 98/98 |
| Primer 9B | 1,95 s | 1,53 s | 4,27 s | 98/98 |
| 4B mas rapido | 1,24 s | 0,99 s | 2,68 s | 98/98 |
| Este 9B | 1,90 s | 1,51 s | 4,27 s | 98/98 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 11,9 GB en FP8, por lo que se necesita aproximadamente 12 GB de VRAM para los pesos mas el espacio de activaciones y cache KV. Con cuantizaciones de menor precision no documentadas, el requisito podria bajar, pero no hay datos publicados.
- GPU recomendadas: el autor evaluo con NVIDIA RTX PRO 6000 y vLLM 0.29.0. Por tamano, tambien deberia caber en A100 40 GB, H100 y L40S.
- GPU de consumo: con 12 GB de pesos en FP8, el modelo no cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060). Si cabria en RTX 4080, RTX 4090 y RTX 3090 de 24 GB, aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: vLLM es la opcion documentada y la usada en el reto. No hay instrucciones publicadas para llama.cpp, Ollama ni TGI, y el formato FP8 limita las alternativas de inferencia.
- Latencia y throughput: 1,90 s de media, 1,51 s de mediana y 4,27 s de p95 por peticion en RTX PRO 6000 con una peticion concurrente. No se publica throughput agregado con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de valores (oculta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-9b-mix (este) | 9,41 B | No disponible | 65,0 % | Apache 2.0 | Hugging Face |
| sys1-extract-4b-v3 | 4 B (aprox.) | No disponible | 60,8 % | No disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos de extraccion estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es con el checkpoint de 4B del mismo autor: el 9B gana 4,2 puntos porcentuales de precision de valores y 0,52 event points, a cambio de 0,66 s adicionales de latencia media. Frente al modelo base Qwen3.5-9B no hay datos publicados de rendimiento en la tarea de extraccion.

## Limitaciones y advertencias

- Prevalencia de valores ausentes: el propio autor senala que gran parte de la mejora proviene de acertar con valores ausentes; un modelo entrenado para devolver `null` con frecuencia puede infraextraer campos presentes si el esquema o el documento se alejan de la distribucion de entrenamiento.
- Precision baja en transcripciones: 35,3 % de precision de valores en transcripciones frente a 85,9 % en correo. No es adecuado para extraccion automatica sin revision en audio.
- Documentos OCR: 67,5 % de precision de valores, insuficiente para flujos sin validacion humana en campos economicos o legales.
- Riesgo de alucinacion: aunque la salida esta restringida por esquema, el contenido de los valores puede ser incorrecto; la validez de esquema no garantiza veracidad.
- Idioma: solo se declara ingles. El rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se publica, por lo que no se puede garantizar el procesamiento de documentos muy largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que conviene verificar antes de produccion.
- Formato FP8: el checkpoint publicado esta en FP8, lo que puede limitar la precision numerica y las opciones de despliegue en hardware sin soporte nativo de FP8.
- Madurez: el modelo se publico el 13 de diciembre de 2026, tiene 52 descargas y 0 likes; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Posicion en el reto: el autor reporta puesto 24 tras el cierre de envios, por lo que no es el estado del arte de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suraj-ranganath/sys1-extract-9b-mix
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Checkpoint de 4B del autor: https://huggingface.co/suraj-ranganath/sys1-extract-4b-v3
- Codigo fuente: https://github.com/suraj-ranganath/sys-1-extraction
- Worker de Modal para evaluacion: https://github.com/suraj-ranganath/sys-1-extraction/blob/main/modal_eval.py
- Tiempos agregados de latencia: https://github.com/suraj-ranganath/sys-1-extraction/blob/main/experiments/latency.json
- Reto System One Extraction Challenge: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Leaderboard del reto: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026#leaderboard
- Structured Output Benchmark: https://interfaze.ai/leaderboards/structured-output-benchmark
- Codigo de scoring del benchmark: https://github.com/InterfazeAI/sob/tree/276353b15b2a8641cfd3829beb758897b7c2489f
- Datos de practica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Pesos enviados al reto: https://huggingface.co/suraj-ranganath/sys1-extract-9b-mix/tree/6905fbae058ae0b70169989fdf9bbd882610a052
