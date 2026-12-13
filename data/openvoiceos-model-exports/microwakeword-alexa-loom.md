# OpenVoiceOS-Model-Exports/microwakeword-alexa-loom

## Resumen

`microwakeword-alexa-loom` es una exportación del modelo de detección de palabra de activación (wake word) `alexa` de microWakeWord, originalmente creado por Kevin Ahrendt y distribuido en el repositorio esphome/micro-wake-word-models. Esta versión concreta la publica OpenVoiceOS-Model-Exports como un grafo GGUF empaquetado para `loom-py-rt`, el runtime de inferencia del ecosistema loom. El modelo resuelve una tarea muy acotada: clasificar ventanas fijas de audio a 16 kHz en dos clases, no-palabra-de-activación y palabra-de-activación, para detectar la palabra "Alexa".

No es un modelo de lenguaje ni un transformer generativo. Es un clasificador de audio de muy baja huella, con 304.911 parámetros totales según los safetensors del repositorio, pensado para ejecutarse en dispositivos con recursos limitados (asistentes de voz embebidos, Raspberry Pi, microcontroladores con capacidad suficiente). Su relevancia radica en que permite integrar detección de wake word en pipelines de voz open source sin depender de servicios en la nube, con licencia Apache-2.0 y pesos de origen también Apache-2.0.

El repositorio es de tamaño prácticamente nulo (0.0 GB reportados) y no registra descargas ni interacciones, lo que sugiere una exportación reciente o de nicho. La información pública disponible es escasa: la model card se limita a describir el formato de los ficheros y la paridad con el modelo TFLite int8 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio tipo microWakeWord (front end de features tipo TF micro + clasificador), exportado como grafo GGUF para loom |
| Parametros totales | 304.911 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de ventana fija de muestras a 16 kHz (tamaño exacto de ventana no disponible) |
| Tipos de cuantizacion | Pesos dequantizados en el grafo GGUF; el original es int8 TFLite. Otras cuantizaciones no disponibles |
| Idiomas soportados | No aplica (modelo de audio, no de texto); la palabra objetivo es "Alexa" |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`alexa.gguf`) para loom; manifiesto original en `source_meta.json` |

## Arquitectura y entrenamiento

El modelo sigue el diseño de microWakeWord: un front end de extracción de características de audio (versión float del front end de TensorFlow Micro) seguido de un clasificador compacto que produce dos logits, no-wake y wake, accesibles mediante `m.speech2class.infer`. La exportación a loom incluye tanto el front end como el clasificador con los pesos dequantizados, de modo que el grafo es autocontenido y no requiere pasos externos de preprocesado.

No se dispone de información sobre el dataset de entrenamiento, el número de horas de audio, la composición de muestras positivas y negativas ni si hubo aumentación de datos o ajuste fino. La model card indica únicamente que el clasificador coincide con el modelo TFLite int8 dentro del ruido de cuantización, y que el front end arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming. El fichero `parity.json` recoge las diferencias medias y máximas de puntuación y el acuerdo de detección.

## Capacidades

- Detección de palabra de activación: clasifica ventanas fijas de audio a 16 kHz en las clases no-wake y wake para la palabra "Alexa".
- Front end integrado: incluye la extracción de características de audio dentro del propio grafo, sin dependencias externas de preprocesado.
- Inferencia de baja latencia: al ser un clasificador de 304.911 parámetros, el coste computacional por ventana es mínimo.
- Integración con loom: pensado para ejecutarse con `loom-py-rt`, el runtime del ecosistema OpenVoiceOS.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni visión.
- Capacidades multilingües: no disponibles; el modelo detecta una palabra concreta en inglés.

## Casos de uso

- Asistente de voz local en Raspberry Pi: el modelo se ejecuta sobre `loom-py-rt` para detectar "Alexa" antes de activar el reconocimiento de voz completo, reduciendo el consumo al mantener el ASR apagado hasta la detección.
- Automatización del hogar con Home Assistant: integración como disparador de rutinas locales sin enviar audio a la nube, aprovechando la licencia Apache-2.0 y el tamaño reducido del grafo.
- Dispositivos embebidos con ESP32 o similares: el origen microWakeWord está diseñado para hardware de muy bajos recursos; esta exportación permite reutilizar el mismo clasificador en el runtime loom cuando el dispositivo lo soporte.
- Sustitución de TFLite en pipelines loom: equipos que ya usan loom para otros modelos pueden incorporar la detección de wake word sin añadir un runtime adicional de TensorFlow.
- Evaluación y comparación de front ends: el fichero `parity.json` permite medir la divergencia entre la implementación loom y el TFLite int8 original en tareas de verificación.
- Prototipado de interfaces de voz en investigación: útil para experimentos de interacción voz-texto donde se necesita un detector de activación ligero y reproducible con pesos abiertos.
- Filtrado previo en grabaciones: procesar audio archivado para marcar segmentos que contienen la palabra "Alexa" antes de un análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una comparación de paridad con el modelo TFLite int8 original (diferencias medias y máximas de puntuación y acuerdo de detección en `parity.json`), sin cifras concretas en el texto.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos (304.911 parámetros en precisión float), más el estado del front end; cabe holgadamente en cualquier GPU consumer e incluso en memoria unificada de SoC.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para esta tarea.
- Cabe en GPU consumer: sí, en todas; también en CPU y en dispositivos embebidos compatibles con `loom-py-rt`.
- Opciones de despliegue: `loom-py-rt` es el runtime previsto. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio de este tipo.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño de ventana, que no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|
| microwakeword-alexa-loom (este) | 304.911 | Wake word "Alexa" | Ventana fija a 16 kHz | Apache-2.0 | GGUF para loom |
| microWakeWord `alexa` original (esphome) | No disponible en la informacion | Wake word "Alexa" | Ventana fija a 16 kHz | Apache-2.0 | TFLite int8 |
| Otros modelos microWakeWord (p. ej. hey_jarvis) | No disponible en la informacion | Otras wake words | Ventana fija a 16 kHz | Apache-2.0 | TFLite int8 |

La comparación relevante es con el modelo TFLite original del que deriva: misma arquitectura y mismos pesos, distinto formato y runtime. No se dispone de datos de rendimiento comparativo más allá de la paridad declarada.

## Limitaciones y advertencias

- Modelo de nicho: detecta únicamente la palabra "Alexa"; no es un modelo de propósito general ni un LLM.
- Sin datos de entrenamiento publicados: no se puede evaluar la composición del dataset ni posibles sesgos acústicos (acentos, ruido de fondo, micrófonos).
- Riesgo de falsos positivos y negativos inherente a cualquier detector de wake word; no se aportan tasas de error en la información disponible.
- Divergencia con el original: el front end arranca con estado de reducción de ruido en frío en cada ventana, por lo que la inferencia ventana a ventana puede diferir del TFLite en streaming.
- Dependencia de runtime: el GGUF está empaquetado para `loom-py-rt`; no es directamente utilizable en otros runtimes sin conversión.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución del autor original (Kevin Ahrendt, esphome/micro-wake-word-models).
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de uso en producción ni de mantenimiento continuo.
- Idiomas: no se documenta comportamiento en otros idiomas; la palabra objetivo es inglesa.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-alexa-loom
- Repositorio de modelos originales microWakeWord: https://github.com/esphome/micro-wake-word-models
- Proyecto microWakeWord de Kevin Ahrendt: https://github.com/kahrendt/microWakeWord
- OpenVoiceOS: https://github.com/OpenVoiceOS
- Runtime loom (loom-py-rt): no disponible en la informacion proporcionada
