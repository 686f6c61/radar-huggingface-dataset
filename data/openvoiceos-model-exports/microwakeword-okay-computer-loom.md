# OpenVoiceOS-Model-Exports/microwakeword-okay-computer-loom

## Resumen

El modelo `microwakeword-okay-computer-loom` es una exportación del detector de palabra de activación (wake word) `okay_computer` de microWakeWord, originalmente desarrollado por Michael Hansen y distribuido en el repositorio esphome/micro-wake-word-models. Esta versión concreta la publica OpenVoiceOS-Model-Exports como un grafo GGUF compatible con el runtime `loom-py-rt`, empaquetando tanto el front end de extracción de características como el clasificador en un único fichero.

No se trata de un modelo de lenguaje: es un clasificador binario de audio que recibe una ventana fija de muestras a 16 kHz en coma flotante y devuelve dos puntuaciones, `not-wake` y `wake`, mediante la operación `m.speech2class.infer`. Su relevancia radica en que permite ejecutar detección de wake word en el ecosistema loom sin depender de TensorFlow Lite Micro, manteniendo la fidelidad respecto al modelo int8 original.

El modelo es extremadamente pequeño (343.791 parámetros según los safetensors del repo, con un tamaño de repositorio de 0,0 GB) y se publica bajo licencia Apache-2.0, lo que facilita su integración en asistentes de voz locales y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio wake word (front end de características tipo TF micro + clasificador) exportado como grafo GGUF para loom |
| Parametros totales | 343.791 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de muestras a 16 kHz (tamaño exacto no disponible) |
| Tipos de cuantizacion | Pesos del clasificador dequantizados a coma flotante en el GGUF; el modelo de referencia es int8 TFLite |
| Idiomas soportados | no disponible (depende de la frase de activación en inglés "okay computer") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`okay_computer.gguf`), más `source_meta.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de microWakeWord: un front end que transforma la señal de audio en características (una versión en coma flotante del front end de TensorFlow Micro) seguido de un clasificador ligero que produce la decisión binaria wake/no-wake. En esta exportación ambos componentes se integran en un único grafo GGUF ejecutable por `loom-py-rt`, con los pesos del clasificador dequantizados a float.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre el uso de técnicas de ajuste como RLHF o DPO, ya que la model card no los detalla. La innovación destacable es el empaquetado del pipeline completo (front end más clasificador) en un grafo portable, con un fichero `parity.json` que documenta las diferencias de puntuación frente al modelo TFLite int8 original.

## Capacidades

- Detección de la frase de activación "okay computer" en audio de 16 kHz.
- Salida de dos clases (`not-wake`, `wake`) mediante `m.speech2class.infer`.
- Inclusión del front end de características en el propio grafo, sin dependencias externas de preprocesado.
- Ejecución en el runtime loom (`loom-py-rt`) como grafo GGUF.
- Fidelidad verificada frente al modelo int8 TFLite dentro del ruido de cuantización.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en un pipeline de captura de audio que alimenta ventanas de 16 kHz y activa el asistente al detectar "okay computer", sin enviar audio a la nube.
- Domótica y dispositivos embebidos: al ser un clasificador de muy pocos parámetros, puede ejecutarse en hardware de bajos recursos para activar rutinas del hogar.
- Sustitución de TFLite Micro en proyectos loom: equipos que ya usan `loom-py-rt` pueden incorporar detección de wake word sin añadir una dependencia de TensorFlow Lite.
- Kioscos y terminales de atención: activación por voz de una interfaz sin necesidad de pulsar botones, con procesamiento íntegramente local.
- Evaluación y comparación de runtimes: el fichero `parity.json` permite medir la fidelidad de loom frente al modelo int8 de referencia en tareas de detección.
- Prototipado de pipelines de voz: sirve como bloque de activación en experimentos de reconocimiento de voz y agentes conversacionales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantización, y que `parity.json` recoge las diferencias medias y máximas de puntuación y el acuerdo de detección, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: mínima, dado el tamaño de 343.791 parámetros y un repositorio de 0,0 GB; cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en todas; también en hardware embebido de bajos recursos.
- Opciones de despliegue: runtime loom (`loom-py-rt`) con el fichero GGUF; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de wake word.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-okay-computer-loom | 343.791 | Ventana fija de audio 16 kHz | Wake word "okay computer" | Apache-2.0 | Hugging Face (loom GGUF) |
| microWakeWord `okay_computer` (TFLite int8) | no disponible | Ventana fija de audio 16 kHz | Wake word "okay computer" | Apache-2.0 | esphome/micro-wake-word-models |
| Otros modelos microWakeWord (p. ej. frases alternativas) | no disponible | Ventana fija de audio 16 kHz | Wake word específica | Apache-2.0 | esphome/micro-wake-word-models |

La comparación se limita a variantes del mismo modelo y familia, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta la frase "okay computer"; no es un modelo de propósito general ni admite otras tareas.
- El front end arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming.
- Las diferencias frente al modelo int8 quedan dentro del ruido de cuantización, pero no se garantiza paridad exacta.
- No se dispone de información sobre sesgos, robustez ante acentos o ruido ambiental, ni sobre el dataset de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo fuente original en esphome/micro-wake-word-models.
- El modelo está pensado para el runtime loom; su uso fuera de `loom-py-rt` requeriría herramientas compatibles con GGUF y la operación `m.speech2class.infer`.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-okay-computer-loom
- Modelo fuente microWakeWord: https://github.com/esphome/micro-wake-word-models
- Runtime loom: no disponible en la información proporcionada
