# WhitehatD/Ministral-3B-Cortex-GGUF

## Resumen

Ministral-3B-Cortex-GGUF es la distribucion cuantizada a 4 bits del modelo Ministral-3B-Cortex, un derivado afinado de Ministral 3B desarrollado por WhitehatD como "lector de memoria" para la herramienta crag. El modelo resuelve el problema de recuperar y razonar sobre memoria a largo plazo en agentes conversacionales: se entrena para localizar fechas y hechos relevantes dentro de historiales extensos y responder preguntas de memoria de largo plazo (LongMemEval). Esta version GGUF esta pensada para ejecutarse en un portatil, sin GPU de datacenter.

El modelo base parte de Ministral 3B (arquitectura transformer densa de Mistral AI) y se afina con Halo en dos fases, SFT y despues DPO. La version cuantizada Q4_K_M ocupa 2,0 GB y se genero con llama.cpp b12972 usando una importance matrix calculada sobre conversaciones de entrenamiento, no sobre los benchmarks, para preservar la precision en el dominio objetivo.

Su relevancia actual es doble: por un lado demuestra que un modelo de 3.400 millones de parametros puede alcanzar un 80,8% en LongMemEval-500 tras cuantizacion a 4 bits, sin perdida medible frente al modelo completo; por otro, ejemplifica el patron de despliegue on-device para agentes con memoria persistente. La ficha se basa en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Ministral 3B, Mistral AI); no se detalla mas en la informacion disponible |
| Parametros totales | 3.429.006.336 (3,4 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de despliegue (`-c 32768`); la evaluacion usa hasta 16.384 tokens |
| Tipos de cuantizacion | GGUF 4-bit, Q4_K_M (con importance matrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,3 GB; el archivo Q4_K_M pesa 2,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 3.400 millones de parametros derivado de Ministral 3B de Mistral AI. Sobre esa base, WhitehatD aplico un afinado con Halo en dos etapas: primero SFT (supervised fine-tuning) y despues DPO (direct preference optimization). El objetivo del entrenamiento es convertir el modelo en el "lector de memoria" de crag, es decir, un componente que consulta y sintetiza informacion de historiales conversacionales largos. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica mas destacable del despliegue es el uso de una importance matrix (`imatrix.dat`) calculada sobre conversaciones con el formato de chat del propio modelo, excluyendo los benchmarks. Esto permite que la cuantizacion Q4_K_M preserve la precision en la tarea objetivo: el autor reporta que la version de 4 bits obtiene 404/500 en LongMemEval-500, identico al mejor resultado del modelo completo (404, 395 y 393 en tres ejecuciones). El modelo incorpora ademas una herramienta de fecha (date tool) que se invoca mediante etiquetas `date` y requiere continuar la respuesta del asistente tras cada llamada, algo que el autor resuelve renderizando el prompt con `/apply-template` y continuandolo con `/completion`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Recuperacion y razonamiento sobre memoria a largo plazo: localizacion de fechas y hechos en historiales extensos (tarea LongMemEval).
- Uso de herramientas: invocacion de una date tool mediante etiquetas `date` para recuperar la fecha actual.
- Soporte de agentes y razonamiento multi-paso: el modelo encadena llamadas a la herramienta de fecha con un limite de parada (repite o alcanza la octava llamada).
- Integracion con llama.cpp: plantilla de chat compatible con `--jinja` y endpoints compatibles.
- Ejecucion on-device en portatil gracias a la cuantizacion a 4 bits.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Memoria a largo plazo en asistentes conversacionales: el modelo actua como lector de memoria de crag, recuperando hechos y fechas de historiales de conversacion de hasta 16.384 tokens y respondiendo preguntas sobre ellos; es su proposito principal y el escenario para el que fue afinado.
- Agentes personales en local: desplegado con llama-server en un portatil, gestiona la memoria persistente de un asistente sin enviar datos a la nube, gracias a sus 2,0 GB en Q4_K_M y a la licencia Apache 2.0.
- Recuperacion de informacion con conciencia temporal: la date tool permite resolver preguntas del tipo "que paso la semana pasada" en registros de conversacion, un caso frecuente en asistentes de productividad.
- Chat de soporte con historial largo: con contexto de hasta 32.768 tokens en llama-server, puede mantener conversaciones multi-turno extensas y consultar turnos anteriores sin perder el hilo.
- Prototipado de pipelines de agentes con memoria: al ser un GGUF compatible con llama.cpp y endpoints compatibles, sirve para validar arquitecturas de memoria (recuperacion, sintesis, citas) antes de escalar a modelos mayores.
- Evaluacion y benchmarking de memoria: util como modelo de referencia ligero para medir tecnicas de recuperacion con LongMemEval u otros conjuntos de memoria de largo plazo, con un coste de inferencia bajo.
- Despliegue en entornos con recursos limitados: cualquier aplicacion que requiera un lector de memoria en CPU o en una GPU consumer modesta, sin depender de APIs externas.

## Benchmarks y rendimiento

| Benchmark | Ministral-3B-Cortex-GGUF (Q4_K_M) | Ministral-3B-Cortex (completo) |
|---|---|---|
| LongMemEval-500 (protocolo date-recovery-v4, temperatura 0, juez gpt-oss-120b a esfuerzo medio) | 404/500 (80,8%), una ejecucion | 404, 395 y 393 en tres ejecuciones |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0 GB solo para los pesos en Q4_K_M; con contexto de 32.768 tokens y cache KV hay que sumar varios GB adicionales, por lo que conviene reservar entre 4 y 6 GB en total (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090); en el ejemplo de la model card se usa `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-server, con `--jinja -fa on --temp 0`), y por extension cualquier runtime compatible con GGUF; el autor no documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en memoria | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral-3B-Cortex-GGUF | 3,4 B | 32.768 tokens (ejemplo de despliegue) | 80,8% en LongMemEval-500 | Apache 2.0 | GGUF Q4_K_M |
| Ministral-3B-Cortex (completo) | 3,4 B | no disponible | 78,6%-80,8% en LongMemEval-500 (tres ejecuciones) | Apache 2.0 | safetensors (base) |
| Ministral 3B (base de Mistral AI) | 3,4 B | no disponible en esta ficha | no evaluado en LongMemEval en la informacion disponible | no disponible en esta ficha | no disponible |

No se dispone de datos de otros modelos comparables de memoria a largo plazo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un modelo especializado en lectura de memoria: su rendimiento en tareas generales de razonamiento, codigo o matematicas no esta documentado y probablemente sea inferior al de modelos de proposito general del mismo tamano.
- Riesgo de alucinacion: al responder sobre historiales, puede inventar hechos o fechas no presentes en el contexto; no se han publicado evaluaciones de fidelidad mas alla de LongMemEval.
- El uso de la date tool requiere un flujo de continuacion de la respuesta del asistente que llama-server no soporta de forma nativa; hay que implementar el renderizado con `/apply-template` y la continuacion con `/completion`, lo que anade complejidad de integracion.
- El resultado de 80,8% procede de una unica ejecucion a temperatura 0; la varianza entre ejecuciones del modelo completo (393-404) sugiere que conviene repetir la evaluacion en produccion.
- La cuantizacion Q4_K_M puede degradar tareas fuera del dominio de entrenamiento, aunque el autor no observa perdida en LongMemEval.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Ministral 3B de Mistral AI, ya que la informacion disponible no detalla la licencia original de ese modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhitehatD/Ministral-3B-Cortex-GGUF
- Modelo base (completo): https://huggingface.co/WhitehatD/Ministral-3B-Cortex
- Proyecto crag: https://crag.sh
- Competicion White Circle Halo: no disponible (no se proporciona URL)
- Paper o blog tecnico: no disponible en la informacion proporcionada
