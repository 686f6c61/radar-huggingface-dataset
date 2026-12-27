# Privoid-ai/Privoid-Action-1B

## Resumen

Privoid Action-1B es un adaptador LoRA sobre IBM Granite 4.0 1B publicado por Privoid-ai para extraer elementos de accion, decisiones y peticiones sin resolver de transcripciones de reuniones en ingles con hablantes etiquetados por turno, devolviendo un JSON con citas literales de evidencia. Se distribuye como repo PEFT de 0,1 GB, con la base `ibm-granite/granite-4.0-1b` (1,63 B parametros, bf16) fijada a una revision concreta, y esta pensado para inferencia local en GPU consumidora.

La propuesta de valor es el formato de salida estricto y verificable, no la precision: el propio autor lo etiqueta como preview experimental entrenado solo con reuniones sinteticas generadas por plantillas. En el test bloqueado sobre AMI real recupero aproximadamente 1 de cada 3 acciones enlazadas (10/28) y 1 de cada 6 decisiones enlazadas (12/72), y alrededor del 7% de decisiones en reuniones de estilo ICSI.

Es relevante para desarrolladores porque demuestra un patron interesante: un adaptador muy pequeno mas un validador deterministico como parte del sistema (`validate_output`), que repara citas desviadas y rechaza registros invalidos en lugar de rellenarlos con contenido inventado. La licencia es Apache 2.0 y el modelo soporta unicamente ingles, segmentos de hasta unos 1.536 tokens de transcripcion y uso asistido con revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer IBM Granite 4.0 1B |
| Parametros totales | 1,63 B en el modelo base; adaptador LoRA con r=16, alpha=32, dropout 0,05 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma oficial; probado con segmentos de hasta aproximadamente 1.536 tokens de transcripcion; el prompt de extraccion usa `max_prompt_tokens=2600` |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (base en bf16; el adaptador se puede cargar sobre el base cuantizado) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

Datos adicionales de distribucion: repo de 0,1 GB, 22 descargas, 0 likes, creado el 2026-10-27 y actualizado el 2026-12-23. Requiere `transformers` 5.5.0, `peft` 0.20.0 y `torch` 2.11.0 segun el autor.

## Arquitectura y entrenamiento

El sistema es un adaptador LoRA sobre `ibm-granite/granite-4.0-1b` en revision `6a7381ba1f54d684ff508d991aeb7dc580157103`, aplicado sobre las proyecciones q/k/v/o y las proyecciones de entrada y salida del MLP. No se modifican los pesos base; el repo solo contiene el adaptador y el codigo de inferencia y validacion, no el modelo completo.

El entrenamiento tuvo dos fases. La fase 1 uso 6.572 segmentos sinteticos generados a partir de plantillas (677 para desarrollo), cubriendo escenarios de producto, ingenieria, ventas, operaciones, personas y finanzas, con 2 epocas, lr 2e-4 coseno, batch efectivo 16 y 822 pasos; los ejemplos de mas de 4.096 tokens se excluyeron, nunca se truncaron. La fase 2 fue un top-up de 79 pasos adicionales sobre el mismo adaptador con lr 1e-4 y batch efectivo 8, usando 640 ejemplos: 340 compuestos largos creados uniendo varios segmentos sinteticos para aproximar la longitud de reuniones reales y 300 repeticiones de la fase 1. No se uso texto de reuniones reales en ninguna fase. El entrenamiento se realizo en una unica RTX 3060 de 12 GB.

La innovacion practica mas destacable no esta en el entrenamiento sino en el contrato de salida: el esquema v1.0 (`docs/SCHEMA.md`) exige citas literales y flags de revision en cada registro, y `privoid_action.contract.validate_output(..., ground=True)` e `inference.extract` actuan como validador parte del modelo. Una cita que solo difiere por muletillas, repeticiones o disfluencias se ajusta al texto exacto del transcript y se marca; una cita que aparece en otro turno se mueve a ese turno y se marca; una atribucion de propietario que no aparece en la evidencia se elimina; y cualquier registro que siga fallando la validacion se rechaza. Las fechas limite se convierten con codigo deterministico solo cuando no hay ambiguedad, y propietarios o plazos desconocidos se dejan vacios en vez de inventarse.

## Capacidades

- Extraccion estructurada de acciones: tarea, propietarios por ID de hablante y redaccion del propietario, estado de asignacion, redaccion del plazo, condiciones y estado activo o cancelado.
- Extraccion de decisiones con estado activo o revertido.
- Deteccion de peticiones sin resolver: sin respuesta, rechazadas, aplazadas o poco claras.
- Salida JSON con esquema v1.0 y citas exactas de evidencia por registro, mas flags de revision.
- Conversion determinista de plazos en lenguaje natural a fechas cuando no hay ambiguedad.
- Validacion integrada de citas, turnos y atribuciones con rechazo explicito de registros invalidos.
- Uso local: API FastAPI incluida, ligada a 127.0.0.1, que carga solo de ficheros locales y no registra ni almacena transcripciones.
- Procesamiento por segmentos: entrada de una transcripcion continua con IDs de turno y de hablante, nombres opcionales de hablantes, fecha y zona horaria de la reunion.
- Fuera de alcance segun el autor: audio, reconocimiento del habla, diarizacion e identificacion de hablantes; resumen de reunion completa en una sola pasada; chat y Q&A; ejecucion autonoma de tareas; idiomas distintos del ingles.

## Casos de uso

- Extraccion de action items en actas: el modelo recibe un segmento de transcript etiquetado por turnos y devuelve acciones con propietario y plazo en JSON, listo para volcar en un gestor de tareas tras revision humana. Es adecuado porque el esquema de salida es cerrado y las citas exactas permiten verificar cada item contra la transcripcion.
- Deteccion de decisiones para registro de gobierno: en reuniones tecnicas o de producto, extrae decisiones activas o revertidas y las vincula al turno que las origina, lo que permite generar un changelog de decisiones auditable.
- Control de peticiones sin cerrar: identifica peticiones sin respuesta, aplazadas o rechazadas, util en flujos de soporte interno o gestion de bloqueos donde importa saber que quedo pendiente.
- Preprocesado para una capa de resumen: como el modelo emite registros pequenos y validados, se puede usar como primera etapa de un pipeline que despues resume o enruta, reduciendo el contexto que debe procesar un modelo mayor.
- Demos y prototipos de privacidad: al ejecutarse en una GPU de 12 GB o inferior y con una API local que no almacena transcripciones, encaja en pruebas de concepto donde las reuniones no pueden salir de la red local.
- Evaluacion de pipelines de extraccion: la combinacion de adaptador y validador sirve como linea base reproducible para medir extraccion de acciones en amigo de conjuntos propios, separando la validez bruta de la salida de la validez tras validacion.
- Filtrado de segmentos en una herramienta de grabacion de reuniones: se pueden encadenar segmentos de hasta 1.536 tokens y revisar solo los registros marcados con flags de revision por el validador.

## Benchmarks y rendimiento

Resultados publicados en la model card (test bloqueado ejecutado una vez tras registrar los criterios de aceptacion el 2026-10-27T18:26:26; resultados completos en `results/final_test.json`):

| Sistema | Conjunto | n | Action F1 | Decision F1 | Request F1 | Owner acc. | Status acc. | Falsos positivos sin accion | Totalmente valido |
|---|---|---|---|---|---|---|---|---|---|
| Privoid Action-1B | plantillas familiares | 401 | 1,000 | 0,995 | 0,989 | 0,991 | 0,998 | 0,000 | 0,995 |
| Privoid Action-1B | plantillas no vistas | 391 | 0,986 | 0,981 | 0,946 | 0,962 | 0,977 | 0,043 | 0,972 |
| Rules baseline | plantillas familiares | 401 | 0,761 | 0,830 | 0,833 | 0,996 | 0,893 | 0,204 | 1,000 |
| Rules baseline | plantillas no vistas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El intervalo de confianza al 95% para el Action F1 en plantillas no vistas es 0,979-0,993 (bootstrap por clusters). Advertencia del autor: estos conjuntos sinteticos comparten distribucion con el entrenamiento y no miden precision en reuniones reales.

Resultados en reuniones reales (con el validador aplicado, igual que en la API incluida):

| Conjunto | Metrica | Resultado |
|---|---|---|
| AMI (test bloqueado) | acciones enlazadas recuperadas | 10/28 (aproximadamente 1 de cada 3) |
| AMI (test bloqueado) | decisiones enlazadas recuperadas | 12/72 (aproximadamente 1 de cada 6) |
| ICSI (reuniones de estilo distinto) | decisiones recuperadas | 7% |

No se han publicado benchmarks generales tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 1,63 B parametros en bf16, lo que supone aproximadamente 3,3 GB solo de pesos; con el adaptador y los buffers de inferencia se puede ejecutar holgadamente por debajo de 8 GB en precision completa y por debajo de 4-5 GB si se cuantiza la base.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas, como RTX 3060 12 GB (usada por el autor para entrenar), RTX 4070, RTX 4090. En entornos servidor, A100 o H100 funcionan sin problema pero resultan sobredimensionadas.
- Cabes en GPU consumer: si, en tarjetas de 8 GB en adelante con bf16; en 6 GB o menos conviene cuantizar el modelo base.
- Opciones de despliegue: `transformers` + `peft` con el codigo `privoid_action` (la unica ruta que aplica el validador), y la API FastAPI local incluida en `privoid_action_api/` que carga solo de ficheros locales y no registra transcripciones. El uso directo con `transformers` y `peft` omite el validador y produce citas y propietarios sin verificar. No se mencionan integraciones concretas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Uso en extraccion de acciones |
|---|---|---|---|---|---|
| Privoid Action-1B | 1,63 B (base) + LoRA r16 | Segmentos de hasta ~1.536 tokens probados | Extraccion JSON de acciones, decisiones y peticiones con citas exactas | Apache 2.0 | Especializado, con validador integrado; bajo recall en reuniones reales |
| IBM Granite 4.0 1B (base) | 1,63 B | No disponible | Generacion de texto general | Apache 2.0 | Sin especializacion; requiere prompt engineering y validacion propia |
| Rules baseline (del propio autor) | 0 (reglas) | No aplica | Extraccion por reglas | No disponible | Mayor precision en propietarios y validez total en sintetico; menor F1 de acciones |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Preview experimental, no producto terminado: el propio autor lo indica de forma explicita en la model card.
- Entrenado solo con datos sinteticos generados por plantillas; no se uso texto de reuniones reales. En AMI real recupero 10/28 acciones enlazadas y 12/72 decisiones enlazadas; en ICSI, el 7% de decisiones.
- Los scores casi perfectos en los conjuntos sinteticos miden el aprendizaje del formato y de la tarea sobre texto limpio, no la precision en reuniones reales.
- El uso directo con `transformers` y `peft` omite el validador y deja citas y propietarios sin verificar; el autor recomienda no usarlo asi.
- La salida es solo una sugerencia para revision humana: el modelo y el codigo nunca envian mensajes, crean tareas ni comprometen a nadie.
- Solo ingles; sin soporte de audio, ASR, diarizacion ni identificacion de hablantes.
- No apto para resumen completo de reunion en una pasada, chat, Q&A ni ejecucion autonoma de tareas.
- Las reuniones deben segmentarse: lo probado llega a unos 1.536 tokens de transcripcion por segmento.
- Riesgo de alucinacion mitigado por diseno (rechazo en lugar de reparacion con contenido inventado), pero el recall bajo implica falsos negativos en reuniones reales.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, segun las condiciones estandar de dicha licencia; no se indican restricciones adicionales en la informacion disponible.
- Requiere fijar la revision del base a `6a7381ba1f54d684ff508d991aeb7dc580157103` para reproducir el comportamiento descrito.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Action-1B
- Modelo base IBM Granite 4.0 1B: https://huggingface.co/ibm-granite/granite-4.0-1b (revision `6a7381ba1f54d684ff508d991aeb7dc580157103`)
- Documentacion incluida en el repo: `docs/SCHEMA.md`, `docs/API.md`, `results/final_test.json`, `examples/request_accepted_request.json`
- No se proporcionan otros enlaces externos (papers, blogs, demos) en la informacion disponible.
