# OpenVoiceOS-Model-Exports/microwakeword-vad-loom

## Resumen

`microwakeword-vad-loom` es un modelo de deteccion de voz (VAD, *voice activity detection*) empaquetado como grafo GGUF para el runtime `loom-py-rt`. No es un modelo de lenguaje: se trata de la exportacion del modelo `vad` de microWakeWord (obra de Kevin Ahrendt, publicado originalmente en `esphome/micro-wake-word-models`) al formato de grafo de loom. El repositorio lo mantiene la organizacion OpenVoiceOS-Model-Exports y su funcion es clasificar ventanas de audio en dos clases: `not-wake` y `wake`.

El modelo es extremadamente pequeno: 261.077 parametros totales segun los metadatos de safetensors, con un tamano de repositorio practicamente nulo (0.0 GB). Esto lo situa en la categoria de modelos de activacion por voz (wake-word) disenados para ejecutarse en microcontroladores y dispositivos de borde, no en servidores. La arquitectura subyacente es la de microWakeWord: un front end de caracteristicas (version en coma flotante del front end de TensorFlow Micro) seguido de un clasificador ligero, todo empaquetado en un unico grafo GGUF.

Su relevancia es de nicho pero concreta: permite ejecutar deteccion de activacion por voz dentro del ecosistema loom sin depender de TFLite, manteniendo una paridad de precision con el modelo int8 original dentro del ruido de cuantizacion. La licencia Apache-2.0 facilita su integracion en productos comerciales de domotica y asistentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | microWakeWord (front end de caracteristicas + clasificador ligero), exportado como grafo GGUF para loom |
| Parametros totales | 261.077 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana fija de muestras a 16 kHz) |
| Tipos de cuantizacion | pesos del clasificador dequantizados en el grafo; modelo de referencia int8 TFLite para comparacion |
| Idiomas soportados | no disponible (deteccion de voz independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`vad.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de microWakeWord: un front end que transforma ventanas fijas de audio muestreado a 16 kHz en caracteristicas (una version en coma flotante del front end de TensorFlow Micro) y un clasificador que produce dos puntuaciones, `not-wake` y `wake`. En esta exportacion, el grafo GGUF incluye tanto el front end como el clasificador con los pesos dequantizados, de modo que `loom-py-rt` puede ejecutar la inferencia completa sin dependencias externas de TFLite.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o muestras, ni sobre el uso de tecnicas de ajuste fino o RLHF en la informacion proporcionada. El autor original es Kevin Ahrendt y el modelo procede del repositorio `esphome/micro-wake-word-models`. La innovacion tecnica destacable es el empaquetado del pipeline completo (front end incluido) en un unico grafo GGUF, con una nota de fidelidad: el front end reinicia su estado de reduccion de ruido en frio al inicio de cada ventana, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming; el archivo `parity.json` documenta la media y el maximo de las diferencias de puntuacion y la concordancia de deteccion.

## Capacidades

- Deteccion de actividad de voz / activacion por palabra clave sobre ventanas fijas de audio a 16 kHz.
- Clasificacion binaria: salida `not-wake` frente a `wake` mediante `m.speech2class.infer`.
- Front end de caracteristicas integrado en el propio grafo (no requiere preprocesado externo de TFLite).
- Ejecucion en dispositivos de borde gracias a su tamano minimo (261.077 parametros).
- Independiente del idioma en la medida en que la deteccion de voz no depende del lexico (no se documentan idiomas especificos).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni generacion de texto: es un clasificador de audio, no un modelo de lenguaje.

## Casos de uso

- Activacion por voz en dispositivos de domotica: el modelo clasifica ventanas de 16 kHz para decidir si hay habla o una palabra de activacion, con un coste computacional minimo apto para microcontroladores.
- Asistentes de voz embebidos: integrado en `loom-py-rt`, permite sustituir el pipeline TFLite de microWakeWord manteniendo la precision dentro del ruido de cuantizacion.
- Ahorro energetico en dispositivos siempre encendidos: al ser un clasificador de 261.077 parametros, puede ejecutarse de forma continua en hardware de bajo consumo y despertar al modelo principal solo cuando detecta `wake`.
- Filtrado de audio en pipelines de transcripcion: como VAD previo, descarta segmentos sin habla antes de enviarlos a un modelo de reconocimiento de voz, reduciendo coste y latencia.
- Prototipado con OpenVoiceOS: al estar exportado por OpenVoiceOS-Model-Exports, encaja en flujos de evaluacion del ecosistema loom para comparar el comportamiento frente al modelo int8 original mediante `parity.json`.
- Investigacion en deteccion de palabra clave: su tamano reducido y su licencia Apache-2.0 lo hacen util como linea base reproducible para experimentos de wake-word en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantizacion, y que `parity.json` recoge la media y el maximo de las diferencias de puntuacion y la concordancia de deteccion, sin cifras explicitas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable; con 261.077 parametros el modelo ocupa del orden de kilobytes en coma flotante y menos aun cuantizado.
- GPU recomendadas: no requiere GPU; esta pensado para CPU y microcontroladores.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en hardware embebido sin GPU.
- Opciones de despliegue: runtime `loom-py-rt` con el grafo `vad.gguf`; el modelo original de referencia se ejecuta en TFLite (int8) dentro de microWakeWord.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia esperada es de orden de milisegundos por ventana en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-vad-loom (este) | 261.077 | ventana fija 16 kHz | GGUF (loom) | Apache-2.0 | Hugging Face |
| microWakeWord `vad` original (esphome/micro-wake-word-models) | no disponible | ventana fija 16 kHz | TFLite int8 | Apache-2.0 | Repositorio esphome |
| Otros modelos de wake-word de microWakeWord | no disponible | ventana fija 16 kHz | TFLite | Apache-2.0 | Repositorio esphome |

La comparacion se limita al modelo original del que deriva esta exportacion; no se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El front end reinicia su estado de reduccion de ruido en frio en cada ventana, por lo que los resultados en ventanas individuales pueden diferir del modelo TFLite en streaming; la concordancia global se documenta en `parity.json`.
- Posibles diferencias de puntuacion respecto al modelo int8 original dentro del ruido de cuantizacion.
- No se documentan sesgos, idiomas soportados ni condiciones acusticas de entrenamiento en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del modelo fuente de microWakeWord.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa.
- Depende del runtime `loom-py-rt`; no es directamente utilizable en otros frameworks sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-vad-loom
- Modelo fuente microWakeWord (esphome/micro-wake-word-models): no disponible en la informacion proporcionada
- Paper o blog de microWakeWord: no disponible en la informacion proporcionada
- Runtime loom-py-rt: no disponible en la informacion proporcionada
