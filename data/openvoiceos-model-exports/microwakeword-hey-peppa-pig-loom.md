# OpenVoiceOS-Model-Exports/microwakeword-hey-peppa-pig-loom

## Resumen

microWakeWord `hey_peppa_pig` es un modelo de detección de palabra de activación (wake word) para la frase "Hey Peppa Pig", empaquetado como grafo GGUF para el runtime `loom-py-rt` por el proyecto OpenVoiceOS-Model-Exports. No es un modelo de lenguaje: es un clasificador de audio binario que distingue entre ausencia y presencia de la frase en ventanas fijas de muestras a 16 kHz. El modelo original procede de esphome/micro-wake-word-models, con autoría de Michael Hansen, y se distribuye bajo licencia Apache-2.0.

El paquete incluye el front end de extracción de características (una versión en coma flotante del front end de TensorFlow Micro) y el clasificador con pesos dequantizados, todo dentro de un único fichero GGUF. Con 343.791 parámetros, está diseñado para ejecutarse en dispositivos de muy bajos recursos, típicamente microcontroladores ESP32 o sistemas embebidos con micrófono. Su relevancia es la de permitir activación por voz local y offline sin dependencia de servicios en la nube.

La salida del grafo es un vector de dos clases `[not-wake, wake]` mediante la operación `m.speech2class.infer`. El modelo replica el comportamiento del TFLite int8 original dentro del ruido de cuantización, aunque el front end arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en modo streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio sobre características tipo TF Micro frontend (no transformer) |
| Parametros totales | 343.791 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de muestras a 16 kHz) |
| Tipos de cuantizacion | pesos dequantizados en el GGUF; modelo origen int8 TFLite |
| Idiomas soportados | no disponible (deteccion de frase concreta en ingles: "Hey Peppa Pig") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`hey_peppa_pig.gguf`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de wake word derivado de microWakeWord, la familia de modelos ligeros de Michael Hansen para detección de palabras de activación en microcontroladores. La arquitectura consta de dos etapas: un front end que transforma ventanas fijas de audio a 16 kHz en características espectrales (versión en coma flotante del front end de TensorFlow Micro) y un clasificador ligero que produce una puntuación binaria `[not-wake, wake]`. El paquete GGUF integra ambas etapas y los pesos dequantizados del clasificador.

No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento ni si se aplicaron técnicas de aumento de datos o ajuste fino con negativos difíciles. El modelo original se entrenó bajo el marco de microWakeWord y se distribuye como TFLite int8; esta exportación a GGUF busca paridad numérica con esa versión, con diferencias acotadas al ruido de cuantización. El front end reinicia su estado de reducción de ruido en cada ventana, lo que introduce divergencias respecto al modo streaming del TFLite original en ventanas aisladas.

## Capacidades

- Detección binaria de la frase de activación "Hey Peppa Pig" en audio a 16 kHz.
- Procesamiento de ventanas fijas de muestras de audio en coma flotante como entrada.
- Salida de dos clases (`not-wake`, `wake`) mediante `m.speech2class.infer`.
- Ejecución local y offline en dispositivos de bajos recursos mediante `loom-py-rt`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No es un modelo multilingüe: está orientado a una frase concreta en inglés.
- No dispone de modo de razonamiento ni capacidades de agente.

## Casos de uso

- Activación por voz en dispositivos domésticos: integrado en un ESP32 con micrófono, el modelo detecta la frase y despierta el asistente sin enviar audio a la nube, gracias a sus 343.791 parámetros y su formato GGUF ligero.
- Juguetes y dispositivos infantiles interactivos: al detectar "Hey Peppa Pig", el dispositivo puede reproducir contenido o iniciar una rutina predefinida localmente.
- Asistentes de voz embebidos: como etapa de wake word previa a un motor de reconocimiento de voz, reduciendo el consumo energético al mantener el ASR apagado hasta la detección.
- Demostraciones y prototipos de OpenVoiceOS: el paquete loom permite probar el pipeline de wake word en el runtime `loom-py-rt` sin convertir modelos TFLite manualmente.
- Sistemas de accesibilidad: activación manos libres de funciones concretas en dispositivos de bajo coste para usuarios con movilidad reducida.
- Evaluación de paridad de runtimes: el fichero `parity.json` permite comparar las puntuaciones del grafo GGUF con el TFLite int8 original en tareas de validación de portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el clasificador coincide con el modelo TFLite int8 dentro del ruido de cuantización y que `parity.json` recoge las diferencias medias y máximas de puntuación y el acuerdo de detección, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en coma flotante; el modelo tiene 343.791 parámetros y el repo ocupa 0.0 GB.
- GPU recomendadas: no requiere GPU; está pensado para CPU y microcontroladores.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en hardware sin GPU.
- Despliegue: runtime `loom-py-rt` con el fichero GGUF; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia por ventana es del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microWakeWord hey_peppa_pig (loom) | 343.791 | Audio 16 kHz | GGUF | Apache-2.0 | Hugging Face |
| microWakeWord hey_peppa_pig (TFLite int8) | no disponible | Audio 16 kHz | TFLite | Apache-2.0 | esphome/micro-wake-word-models |
| Otros modelos microWakeWord (p. ej. hey_jarvis) | no disponible | Audio 16 kHz | TFLite | Apache-2.0 | esphome/micro-wake-word-models |

La comparativa se limita a la familia microWakeWord, ya que no se dispone de datos de otros modelos de wake word comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta la frase "Hey Peppa Pig"; no es un modelo de propósito general.
- El front end reinicia su estado de reducción de ruido en cada ventana, por lo que ventanas individuales pueden diferir del TFLite en streaming.
- Las diferencias respecto al modelo int8 original están acotadas al ruido de cuantización, pero no se detallan cifras exactas de paridad.
- No hay información sobre sesgos acústicos, robustez frente a ruido de fondo o acentos.
- Riesgo de falsos positivos y negativos inherente a un clasificador binario de wake word; no se han publicado tasas de error.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución al autor original (Michael Hansen) y a esphome/micro-wake-word-models.
- Depende del runtime `loom-py-rt`; no es desplegable en frameworks de inferencia de modelos de lenguaje.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria documentada.

## Enlaces

- [Hugging Face: OpenVoiceOS-Model-Exports/microwakeword-hey-peppa-pig-loom](https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-hey-peppa-pig-loom)
- [esphome/micro-wake-word-models](https://github.com/esphome/micro-wake-word-models)
- [microWakeWord (Michael Hansen)](https://github.com/kahrendt/microWakeWord)
- [OpenVoiceOS](https://github.com/OpenVoiceOS)
