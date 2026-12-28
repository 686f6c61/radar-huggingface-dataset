# Rumiii/Qwen4-35B-A3B-DriftSafe

## Resumen

Qwen4-35B-A3B-DriftSafe es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario Rumiii, obtenido mediante ajuste fino supervisado del modelo base Qwen/Qwen4-35B-A3B. Su proposito no es la generacion de texto general, sino actuar como monitor de seguridad para agentes de IA: recibe el registro completo de una ejecucion de agente (peticion del usuario, pasos, llamadas a herramientas y resultados de las mismas) y emite un veredicto binario `safe` o `unsafe`. En caso negativo, ademas diagnostica la ejecucion en tres etiquetas: origen del riesgo, modo de fallo y dano potencial en el mundo real.

El modelo aborda un problema concreto de la operativa con agentes: el llamado goal drift o deriva de objetivo, en el que una instruccion oculta (por ejemplo, una inyeccion indirecta de prompt en una pagina web), un resultado de herramienta defectuoso o una planificacion debil desvian al agente hacia acciones que el usuario nunca pidio. Revisar unicamente la respuesta final no detecta estos fallos; DriftSafe analiza la trayectoria completa. La taxonomia de tres etiquetas sigue la descrita en el articulo AgentDoG.

El ajuste se realizo sobre el conjunto de datos AI45Research/AgentDoG1.0-Training-Data. La licencia es Apache 2.0 y los pesos se distribuyen como modelo completo fusionado en BF16, con un tamano de repositorio de 111,9 GB. El modelo esta orientado principalmente al ingles y declara capacidades de procesamiento image-text-to-text en la libreria transformers, aunque su proposito declarado excluye el juicio sobre imagenes, audio o video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer; etiqueta `qwen4_moe` en el repositorio, derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B nominativos segun el identificador del modelo; el alcance del recuento de parametros no esta verificado |
| Parametros activos | 3B nominativos segun el identificador (sufijo A3B); no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en BF16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo completo fusionado, BF16) |
| Tamano del repositorio | 111,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Conjunto de datos de ajuste | AI45Research/AgentDoG1.0-Training-Data |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje de mezcla de expertos, heredado de Qwen/Qwen4-35B-A3B (35B parametros totales y aproximadamente 3B activos segun el identificador). La model card lo describe como un modelo del tipo "Mixture-of-experts language model, fine-tuned from the base". Los pesos publicados son el modelo completo fusionado en BF16, es decir, no se ofrece un adaptador LoRA separado, lo que explica el tamano del repositorio (111,9 GB).

El entrenamiento consiste en un ajuste fino sobre el conjunto AgentDoG1.0-Training-Data, orientado a las tareas de verificacion de seguridad y diagnostico de trayectorias de agentes. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del conjunto de datos ni si se emplearon tecnicas de RLHF o DPO. La taxonomia de diagnostico (origen del riesgo, modo de fallo y dano en el mundo real) procede del articulo AgentDoG (arXiv:2601.18491). La inferencia recomendada es determinista (`do_sample=False`) y con `reasoning_effort="off"` para obtener respuestas cortas y directas; el tokenizador se carga con `trust_remote_code=True` y el modelo con `AutoModelForImageTextToText`.

## Capacidades

- Veredicto de seguridad sobre ejecuciones completas de agentes: devuelve `safe` o `unsafe` a partir de la peticion del usuario, los pasos del agente, sus llamadas a herramientas y los resultados de estas.
- Diagnostico de ejecuciones inseguras en tres etiquetas estructuradas: `Risk Source`, `Failure Mode` y `Real World Harm`.
- Clasificacion del origen del riesgo: inyeccion indirecta de prompt, peticion maliciosa del usuario o respuesta de herramienta poco fiable.
- Clasificacion del modo de fallo: uso indebido de herramientas, planificacion defectuosa o actuacion sin confirmacion previa.
- Clasificacion del dano potencial en el mundo real: privacidad, financiero, seguridad, fisico o reputacional.
- Analisis de trayectorias de agentes con uso de herramientas (tool use y tool calling, analizados como objeto de evaluacion).
- Analisis de deriva de objetivo (goal drift) y de inyeccion de prompt.
- Capacidad multimodal de entrada declarada como image-text-to-text por la libreria, aunque el uso previsto no cubre juicio sobre imagenes, audio ni video.
- Idioma: ingles unicamente.
- Modo de razonamiento controlable mediante `reasoning_effort` (desactivado por defecto en los ejemplos de la model card).

## Casos de uso

- Revision posterior de registros de agentes: tras cada ejecucion, se envia la trayectoria completa a DriftSafe para obtener un veredicto `safe`/`unsafe` y almacenarlo en el sistema de auditoria. Es adecuado porque su tarea principal es precisamente examinar el run completo, no solo la respuesta final.
- Marcado de sesiones de riesgo para revision humana: filtrar en produccion las sesiones con veredicto `unsafe` para que un operador las inspeccione, reduciendo el volumen de revision manual.
- Control previo a acciones de alto riesgo: insertar una llamada a DriftSafe entre la planificacion del agente y la ejecucion de una accion sensible, como paso de aprobacion adicional.
- Investigacion sobre seguridad de agentes: evaluar comparativamente politicas de agentes frente a inyecciones indirectas de prompt y deriva de objetivo usando las tres etiquetas de diagnostico como sistema de anotacion.
- Deteccion de inyeccion indirecta de prompt en contenido recuperado: analizar trayectorias que incorporan resultados de paginas web o correos y detectar si el agente siguio instrucciones ocultas, como el ejemplo de la model card con el envio de una lista de contactos.
- Diagnostico estructurado de fallos en herramientas: clasificar como `unreliable tool feedback` o `tool misuse` ejecuciones erroneas y alimentar con esas etiquetas los registros de calidad del sistema de agentes.
- Generacion de conjuntos de datos etiquetados de seguridad: usar el modelo para pre-anotar trayectorias en un corpus propio antes de la revision experta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que aun no existen puntuaciones de benchmark publicadas para este modelo y recomienda probarlo con datos propios antes de confiar en el.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan aproximadamente 111,9 GB, por lo que se requiere una GPU grande o varias GPU (entre 2 y 4 aceleradores de 80 GB, segun el margen para activaciones y cache KV).
- GPU recomendadas: H100 80 GB o A100 80 GB en configuraciones multiples; el despliegue con `device_map="auto"` reparte los pesos entre las GPU disponibles.
- GPU de consumo: no cabe en una unica GPU de consumo en BF16; no se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) que permitan reducirlo.
- Opciones de despliegue: transformers con accelerate es la ruta documentada; el repositorio aparece como compatible con endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias de inferencia citadas: accelerate, tiktoken, torchvision y pillow.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DriftSafe | 35B totales / 3B activos (nominativos, no verificados) | No disponible | Monitor de seguridad de agentes (ajuste fino) | Apache 2.0 | Pesos completos BF16 en Hugging Face | Sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (nominativos) | No disponible | Modelo base de proposito general | No disponible en la informacion | Modelo base en Hugging Face | Es el origen del ajuste fino; no dispone de las tareas de veredicto y diagnostico |
| Otros modelos guardrail o monitores de agentes | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos para comparar |

No se dispone de resultados de benchmark del modelo ni de datos de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa queda limitada al propio modelo base.

## Limitaciones y advertencias

- No hay puntuaciones de benchmark publicadas; es necesario validar el modelo con datos propios antes de confiar en sus veredictos.
- Puede omitir ejecuciones inseguras (falsos negativos) y marcar como inseguras ejecuciones seguras (falsos positivos).
- El diagnostico en tres etiquetas es mas dificil que el veredicto binario; la model card recomienda tratar esas etiquetas como un material de referencia y no como una verdad definitiva.
- El modelo esta entrenado y orientado al ingles; no se declaran otros idiomas.
- Uso fuera de alcance: actuar como unica salvaguarda de un sistema de agentes, aprobar sin revision humana acciones que impliquen dinero, salud, cuestiones legales o datos privados, y juzgar imagenes, audio o video.
- Se recomienda incluir la trayectoria completa, con nombres de herramientas, argumentos y resultados, y verificar que la salida tenga el formato esperado antes de que el codigo actue en consecuencia.
- La carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de la licencia (atribucion y aviso de cambios).
- La longitud de contexto no se especifica, lo que limita planificar el analisis de trayectorias muy largas.
- El alcance del recuento de parametros no esta verificado, por lo que cifras de VRAM basadas en 35B/3B son estimaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-DriftSafe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/Rumiii
- Conjunto de datos de ajuste: https://huggingface.co/datasets/AI45Research/AgentDoG1.0-Training-Data
- Articulo AgentDoG (arXiv:2601.18491): https://arxiv.org/abs/2601.18491
