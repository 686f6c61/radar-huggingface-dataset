# rasheq/functiongemma-270m-phone-assistant-ios

## Resumen

FunctionGemma 270M Phone Assistant (iOS) es un ajuste fino completo de `google/functiongemma-270m-it`, publicado por el usuario `rasheq`, orientado a la conversion de frases cotidianas en acciones de telefono mediante function calling. El modelo reconoce 27 herramientas distintas (alarmas, recordatorios, eventos de calendario, mensajes, llamadas, ajustes del dispositivo, busqueda web y atajos de iOS) y puede invocar dos o tres herramientas en una misma frase. Cuando ninguna herramienta encaja, responde en lenguaje natural; cuando faltan datos, formula una pregunta.

El modelo parte de la arquitectura Gemma 3 text con 268.098.176 parametros (~270M) y esta disenado para ejecucion completamente offline en iPhone mediante llama.cpp, con una cuantizacion Q8_0 de 292 MB. Su relevancia radica en que demuestra que un modelo de menos de 300M de parametros, ajustado especificamente para function calling con un esquema de prompt fijo, puede superar ampliamente a su base en tareas de seleccion de herramienta y extraccion de argumentos: pasa de 32,9% a 82,8% de acierto completo en un conjunto de prueba de 1.010 casos.

El autor lo publica como modelo derivado con licencia Gemma y lo distribuye en safetensors (formato Transformers) y GGUF (formato llama.cpp), con plantilla de prompt y definiciones de herramientas incluidas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer decoder-only) |
| Parametros totales | 268.098.176 (~270M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens recomendados en la app iOS; el prompt completo ocupa 1.763 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF de 292 MB); pesos completos en bf16/fp32 para Transformers |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma (terminos en https://gemma.ai/resources/terms/) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 3 text del modelo base `google/functiongemma-270m-it`, un transformer decoder-only de 270M de parametros. El ajuste es completo (todos los pesos), no LoRA ni adaptadores parciales, y se realizo con pesos en fp32 y autocast a bf16.

El conjunto de entrenamiento consta de aproximadamente 24.500 filas de entrenamiento y 600 de validacion, generadas a partir de plantillas de codigo que cubren cuatro categorias: una herramienta, dos o tres herramientas en una misma frase, conversacion sin herramienta y peticiones con detalles faltantes que requieren preguntar. La perdida se calcula unicamente sobre los tokens de respuesta. El optimizador fue AdamW con learning rate 5e-5, batch de 32, 2 epocas (1.530 pasos), warmup del 3% seguido de decaimiento coseno y clipping de gradiente de 1.0. El mejor checkpoint se selecciono por validacion.

El formato de salida sigue las convenciones de FunctionGemma: llamadas con etiquetas de funcion, argumentos ordenados alfabeticamente y numeros sin comillas. Las fechas se normalizan a expresiones como `today`, `tomorrow`, un dia de la semana o `14 March`, y las horas en formato `HH:MM`. El modelo se entreno con las 27 herramientas declaradas en el prompt en un orden concreto, por lo que reproducir esa lista es necesario para obtener los resultados publicados.

## Capacidades

- Function calling con 27 herramientas de iOS: alarmas, temporizadores, notificaciones programadas, eventos de calendario (crear, listar, borrar), recordatorios (crear, listar, completar), contactos (anadir, buscar), portapapeles, llamadas, FaceTime, SMS, email, WhatsApp, compartir texto, mapas, busqueda web y atajos.
- Invocacion multiple: puede llamar a dos o tres herramientas en una misma frase.
- Respuesta conversacional cuando ninguna herramienta encaja.
- Peticion de aclaracion cuando faltan argumentos obligatorios.
- Enrutado de ajustes no accesibles directamente en iOS (Wi-Fi, Bluetooth, modo oscuro, No molestar, bajo consumo, volumen) mediante `run_shortcut` con nombres fijos.
- Normalizacion de fechas y horas relativas a partir de la fecha inyectada en el prompt del desarrollador.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de voz offline en iPhone: integrado en una app nativa que transcribe la voz y pasa el texto al modelo, el cual devuelve la llamada a herramienta y la app la ejecuta con los frameworks del sistema. La cuantizacion Q8_0 de 292 MB permite ejecucion local sin red.
- Control de dispositivo por lenguaje natural: el modelo mapea "pon el movil en silencio" o "activa el modo oscuro" a `run_shortcut` con nombres predefinidos, cubriendo ajustes que las apps no pueden modificar directamente.
- Gestion de recordatorios y calendario: crea, lista y completa recordatorios, y crea, lista y borra eventos, con resolucion de fechas relativas a partir de la fecha del prompt.
- Automatizacion de comunicaciones: envia SMS, email, WhatsApp, inicia llamadas y FaceTime, con extraccion del destinatario de contactos existentes mediante `find_contact`.
- Busqueda y apertura de recursos: ejecuta `web_search` y `show_map` desde comandos como "busca farmacias cerca" o "muestra la ruta a casa".
- Agente telefonico multi-paso en aplicaciones de accesibilidad: la capacidad de encadenar dos o tres herramientas en una frase permite flujos como "pon una alarma a las 7 y recuerdame llamar al banco", reduciendo turnos de conversacion.
- Evaluacion de modelos pequenos para function calling: el repositorio incluye plantilla de prompt, `tools.json` y conjunto de prueba descrito, lo que facilita reproducir la evaluacion y comparar con la base.

## Benchmarks y rendimiento

Resultados sobre un conjunto de prueba fijo de 1.010 casos (frases, nombres y lugares no vistos en entrenamiento). "Fully right" exige herramienta correcta y todos los argumentos correctos; "Right tool" solo la eleccion de herramienta.

| Metrica | Base model | Este modelo |
|---|---|---|
| Fully right | 32,9% | 82,8% |
| Right tool | 48,1% | 92,3% |

| Tipo de caso | Casos | Base | Este modelo |
|---|---|---|---|
| Una herramienta | 810 | 28,5% | 81,9% |
| Dos o tres herramientas en una frase | 40 | 15,0% | 67,5% |
| Sin herramienta necesaria (chat, no soportado) | 80 | 83,8% | 88,8% |
| Faltan detalles, debe preguntar | 80 | 35,0% | 93,8% |

| Herramienta (30 casos cada una) | Base | Este modelo |
|---|---|---|
| create_reminder | 0,0% | 100,0% |
| vibrate | 3,3% | 100,0% |
| list_events | 6,7% | 100,0% |
| set_alarm | 10,0% | 100,0% |
| list_reminders | 33,3% | 100,0% |
| get_device_info | 43,3% | 100,0% |
| get_battery | 83,3% | 100,0% |
| keep_screen_on | 0,0% | 93,3% |
| run_shortcut | 40,0% | 93,3% |
| web_search | 43,3% | 86,7% |
| create_event | 3,3% | 83,3% |
| send_whatsapp | 33,3% | 83,3% |
| set_timer | 0,0% | 80,0% |
| send_sms | 13,3% | 80,0% |
| start_facetime | 56,7% | 80,0% |
| add_contact | 16,7% | 76,7% |
| delete_event | 0,0% | 70,0% |
| share_text | 46,7% | 70,0% |
| find_contact | 53,3% | 70,0% |
| schedule_notification | 0,0% | 66,7% |
| send_email | 0,0% | 66,7% |
| copy_text | 43,3% | 66,7% |
| call_number | 0,0% | 63,3% |
| complete_reminder | 0,0% | 53,3% |
| set_flashlight | 100,0% | 96,7% |
| show_map | 73,3% | 70,0% |
| set_brightness | 66,7% | 60,0% |

El autor advierte que dos ejecuciones de entrenamiento con los mismos datos y ajustes produjeron diferencias notables por herramienta, por lo que las diferencias pequenas entre herramientas deben considerarse ruido.

## Requisitos de hardware

- Inferencia en iPhone: el GGUF Q8_0 ocupa 292 MB y se ejecuta offline con llama.cpp; el autor lo probo en iPhone con contexto de 4.096 tokens.
- VRAM estimada en GPU: para los pesos completos en bf16, alrededor de 0,54 GB de pesos mas memoria de activaciones y cache KV; con Q8_0, alrededor de 300 MB.
- GPU recomendadas: cabe en cualquier GPU consumer con 1-2 GB de VRAM libre, incluidas RTX 4090, RTX 3060 o incluso GPUs integradas; en datacenter cabe sobradamente en A100, H100 o L4.
- Despliegue: Transformers (`AutoModelForCausalLM`, `dtype="bfloat16"`), llama.cpp con GGUF, y Text Generation Inference segun los tags del repositorio (`text-generation-inference`, `endpoints_compatible`).
- Latencia y throughput: no disponibles. Se recomienda decodificacion greedy y `max_new_tokens` de 128 para llamadas a herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FunctionGemma 270M Phone Assistant (iOS) | 268M | 4.096 recomendado | Gemma | Fine-tune especifico para 27 herramientas de iOS, 82,8% fully right en su conjunto de prueba |
| google/functiongemma-270m-it (base) | ~268M | no disponible | Gemma | 32,9% fully right en el mismo conjunto; soporte generico de function calling |
| Otros modelos de function calling en desarrollo | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que el autor no publica comparaciones con otras alternativas del mismo tamano o categoria.

## Limitaciones y advertencias

- Idiomas: entrenado y evaluado solo en ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Especializacion excesiva: esta ajustado para las 27 herramientas de iOS con un prompt y orden concretos; cambiar la lista, el orden o el esquema de declaracion puede degradar el rendimiento de forma significativa.
- Alucinacion de llamadas: el 17,2% de los casos del conjunto de prueba no obtiene el resultado completamente correcto, y herramientas como `complete_reminder` (53,3%) o `set_brightness` (60,0%) tienen tasas de acierto bajas.
- Frases con varias herramientas: el acierto completo cae al 67,5% cuando la frase requiere dos o tres herramientas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Gemma, que imponen condiciones de uso aceptable y obligaciones de redistribucion; no es una licencia permisiva tipo Apache 2.0.
- Es un fine-tune derivado de un modelo base de Google y publicado por un tercero; la estabilidad y el soporte dependen del autor, sin garantia de mantenimiento.
- El autor advierte variabilidad entre ejecuciones de entrenamiento con los mismos hiperparametros, por lo que los resultados por herramienta pueden no reproducirse exactamente.
- No dispone de vision, audio ni razonamiento extendido; tareas que requieran comprension de imagenes o audio deben resolverse en otra capa de la aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/rasheq/functiongemma-270m-phone-assistant-ios
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de licencia Gemma: https://gemma.ai/resources/terms/
- Definiciones de herramientas (`tools.json`): https://huggingface.co/rasheq/functiongemma-270m-phone-assistant-ios/blob/main/tools.json
- Plantilla de prompt (`prompt_template.txt`): https://huggingface.co/rasheq/functiongemma-270m-phone-assistant-ios/blob/main/prompt_template.txt
