# OpenVoiceOS-Model-Exports/microwakeword-hey-mycroft-loom

## Resumen

microwakeword-hey-mycroft-loom es un modelo de deteccion de palabra de activacion (wake word) para el sintagma "Hey Mycroft", empaquetado en formato GGUF para su uso con el runtime loom-py-rt. Lo publica OpenVoiceOS-Model-Exports, un repositorio de exportacion de modelos de la comunidad OpenVoiceOS, y deriva del modelo original microWakeWord `hey_mycroft` de Kevin Ahrendt, distribuido en el repositorio esphome/micro-wake-word-models bajo licencia Apache-2.0.

No se trata de un modelo de lenguaje generativo, sino de un clasificador binario de audio muy compacto: recibe una ventana fija de muestras de audio a 16 kHz en coma flotante y devuelve dos puntuaciones (no activacion / activacion) mediante la operacion `m.speech2class.infer`. Con 325.231 parametros totales, su proposito es embeberse en dispositivos con recursos limitados para activar asistentes de voz de forma local y de baja latencia.

El interes actual de esta exportacion reside en que integra en un unico grafo GGUF tanto el frontend de extraccion de caracteristicas (una version en coma flotante del frontend de TensorFlow Micro) como el clasificador con pesos desquantizados, lo que simplifica el despliegue en el ecosistema loom sin depender de TFLite. Es un artefacto de nicho, orientado a integradores de asistentes de voz, no a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio microWakeWord (frontend de caracteristicas + clasificador) exportado como grafo GGUF para loom |
| Parametros totales | 325.231 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana fija de muestras de audio a 16 kHz) |
| Tipos de cuantizacion | pesos desquantizados en el grafo; el modelo original de referencia es int8 TFLite |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`hey_mycroft.gguf`) |

## Arquitectura y entrenamiento

El modelo es un detector de palabra clave del proyecto microWakeWord, disenado para ejecutarse en microcontroladores y dispositivos de borde. La arquitectura combina un frontend de extraccion de caracteristicas de audio, que en esta exportacion es una version en coma flotante del frontend de TensorFlow Micro, con un clasificador ligero que produce una decision binaria de activacion. El grafo GGUF contiene ambos componentes y los pesos del clasificador ya desquantizados.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de muestras, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino especificas. El autor original del modelo es Kevin Ahrendt y la fuente es el repositorio esphome/micro-wake-word-models. La innovacion tecnica de esta exportacion es el empaquetado del pipeline completo (frontend mas clasificador) en un unico grafo GGUF compatible con loom-py-rt, con el objetivo de igualar el comportamiento del modelo int8 TFLite de referencia dentro del ruido de cuantizacion.

## Capacidades

- Deteccion de la palabra de activacion "Hey Mycroft" en audio a 16 kHz.
- Clasificacion binaria por ventana: salida [not-wake, wake] mediante `m.speech2class.infer`.
- Frontend de caracteristicas integrado en el propio grafo GGUF.
- Ejecucion local en dispositivos de borde gracias a su tamano reducido.
- No realiza reconocimiento de voz general, transcripcion ni comprension del lenguaje.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de modo de razonamiento.

## Casos de uso

- Activacion de un asistente de voz local: el modelo escucha de forma continua y activa el pipeline de reconocimiento de voz solo cuando detecta "Hey Mycroft", reduciendo el consumo energetico y las llamadas a servicios externos.
- Integracion en dispositivos domoticos con microcontroladores: al estar pensado para entornos de borde, puede ejecutarse en hardware limitado para despertar routines de hogar conectado sin conexion a la nube.
- Despliegue con loom-py-rt: los integradores que ya usan el runtime loom pueden cargar el GGUF directamente y evitar la dependencia de TFLite en su cadena de herramientas.
- Prototipado de interfaces de voz en placas tipo ESP32 o Raspberry Pi: su tamano de 325.231 parametros permite incluirlo en imagenes de firmware pequenas.
- Sustitucion del modelo int8 TFLite en pipelines existentes: la paridad declarada con el modelo original facilita migrar sin reentrenar el resto del sistema.
- Investigacion sobre deteccion de palabras clave: sirve como referencia compacta para comparar frontends y estrategias de cuantizacion en tareas de wake word.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantizacion, y que el fichero `parity.json` recoge las diferencias medias y maximas de puntuacion y el acuerdo de deteccion, sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del modelo (325.231 parametros) es adecuado para ejecucion en CPU y en microcontroladores.
- GPU recomendadas: no requiere GPU; el modelo esta orientado a inferencia en CPU y dispositivos de borde.
- Cabe en GPU de consumo: si, aunque no es su escenario de despliegue previsto.
- Opciones de despliegue: runtime loom-py-rt, que carga el grafo GGUF; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| microwakeword-hey-mycroft-loom | 325.231 | ventana fija de audio 16 kHz | GGUF (loom) | Apache-2.0 | Exportacion para loom-py-rt |
| microWakeWord hey_mycroft (int8 TFLite) | no disponible | ventana fija de audio 16 kHz | TFLite | Apache-2.0 | Modelo original de referencia |
| Otros detectores de wake word de microWakeWord | no disponible | no disponible | TFLite | Apache-2.0 | Misma familia, distintas palabras de activacion |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo detecta la frase "Hey Mycroft"; no sirve para otras palabras de activacion sin reentrenamiento o sustitucion.
- El frontend reinicia su estado de reduccion de ruido en cada ventana, por lo que ventanas individuales pueden diferir del modelo TFLite en modo streaming.
- No hay informacion sobre sesgos, robustez frente a acentos, ruido ambiental o idiomas; debe validarse en el dominio de despliegue.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador binario de audio; requiere umbrales de decision ajustados en produccion.
- Dependencia del runtime loom-py-rt; no se documenta compatibilidad con otras herramientas de inferencia.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribucion del modelo original de Kevin Ahrendt y de esphome/micro-wake-word-models.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-hey-mycroft-loom
- Repositorio de modelos originales: https://github.com/esphome/micro-wake-word-models
- Proyecto microWakeWord (Kevin Ahrendt): no disponible en la informacion proporcionada
- Runtime loom-py-rt: no disponible en la informacion proporcionada
- OpenVoiceOS: no disponible en la informacion proporcionada
