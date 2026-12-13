# OpenVoiceOS-Model-Exports/microwakeword-okay-nabu-v1-loom

## Resumen

`microwakeword-okay-nabu-v1-loom` es un modelo de deteccion de palabra de activacion (wake word) para la frase "Okay Nabu", empaquetado en formato GGUF para el runtime `loom-py-rt`. Lo publica OpenVoiceOS-Model-Exports como exportacion del modelo original `okay_nabu_v1` de Kevin Ahrendt, procedente del repositorio esphome/micro-wake-word-models, bajo licencia Apache-2.0. No es un modelo de lenguaje: es un clasificador de audio binario que distingue entre "no wake" y "wake" sobre ventanas fijas de muestras a 16 kHz.

El modelo integra en un unico grafo GGUF el front end de extraccion de caracteristicas (una version en coma flotante del front end de TensorFlow Micro) y el clasificador con pesos desquantizados. Con 390.893 parametros totales, esta pensado para inferencia de baja latencia en dispositivos con recursos limitados, tipicamente asistentes de voz embebidos.

Su relevancia actual es practica: permite ejecutar un detector de wake word entrenado originalmente para TFLite int8 dentro del ecosistema loom, manteniendo una precision equivalente al modelo de referencia dentro del ruido de cuantizacion. El repositorio es de tamano practicamente nulo (0.0 GB reportados) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio con front end de caracteristicas tipo TF Micro y clasificador neuronal (detalle de capas no disponible) |
| Parametros totales | 390.893 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de muestras a 16 kHz (numero de muestras no disponible) |
| Tipos de cuantizacion | pesos desquantizados en el GGUF; modelo de referencia original en int8 TFLite |
| Idiomas soportados | no disponible; la frase de activacion es "Okay Nabu" |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`okay_nabu_v1.gguf`), con `source_meta.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo es un detector de palabra de activacion de tipo microWakeWord. El grafo GGUF combina dos componentes: un front end de extraccion de caracteristicas de audio, descrito como una version en coma flotante del front end de TensorFlow Micro, y un clasificador cuyos pesos se han desquantizado desde el modelo original. La entrada es una ventana fija de muestras de audio a 16 kHz en coma flotante; la salida es un vector de dos clases `[not-wake, wake]` a traves de la operacion `m.speech2class.infer`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el empaquetado: el modelo original de esphome/micro-wake-word-models se ha convertido a un grafo loom GGUF ejecutable con `loom-py-rt`, preservando el front end y el clasificador en un unico artefacto. El autor advierte que el front end arranca cada ventana con un estado de reduccion de ruido en frio, por lo que ventanas individuales pueden diferir del modelo TFLite en modo streaming.

## Capacidades

- Deteccion binaria de la palabra de activacion "Okay Nabu" sobre ventanas de audio a 16 kHz.
- Clasificacion en dos clases: `not-wake` y `wake`.
- Extraccion de caracteristicas de audio integrada en el propio grafo (front end incluido).
- Inferencia de baja latencia orientada a dispositivos embebidos.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la frase de activacion es fija.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Asistente de voz embebido: el modelo se ejecutaria en el dispositivo para detectar "Okay Nabu" y despertar el asistente, aprovechando su tamano de 390.893 parametros y su formato GGUF ligero.
- Domotica local con ESPHome: integracion en flujos de microcontrolador o dispositivos de bajo consumo que ya usan microWakeWord, sustituyendo el artefacto TFLite por el grafo loom.
- Ejecucion con `loom-py-rt`: despliegue en pipelines basados en el runtime loom que necesiten un detector de wake word como etapa previa a un modelo de reconocimiento de voz.
- Puerta de activacion en sistemas de transcripcion: usar la salida `wake` como filtro para decidir cuando enviar audio a un ASR mas costoso, reduciendo consumo y ancho de banda.
- Prototipado y validacion de paridad: emplear `parity.json` para comparar las puntuaciones del grafo loom con el modelo int8 TFLite de referencia antes de migrar un producto.
- Investigacion en deteccion de palabras clave: servir como referencia reproducible de un detector microWakeWord en formato abierto Apache-2.0 para experimentos de comparacion de front ends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantizacion, y que `parity.json` recoge las diferencias medias y maximas de puntuacion y el acuerdo de deteccion, sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; con 390.893 parametros el modelo es extremadamente pequeno y probablemente quepa en memoria de dispositivos embebidos, pero no se aportan cifras.
- GPU recomendadas: no disponibles; el modelo esta orientado a inferencia en dispositivos de bajo consumo, no a GPU de datacenter.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `loom-py-rt` con el grafo GGUF `okay_nabu_v1.gguf`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-okay-nabu-v1-loom | 390.893 | Ventana fija de audio 16 kHz | GGUF (loom) | Apache-2.0 | Hugging Face |
| microWakeWord `okay_nabu_v1` (original, esphome/micro-wake-word-models) | no disponible | Ventana fija de audio 16 kHz | TFLite int8 | Apache-2.0 | Repositorio esphome |
| Otros detectores microWakeWord de esphome | no disponible | Ventana fija de audio 16 kHz | TFLite | Apache-2.0 | Repositorio esphome |

La comparativa se limita al modelo de referencia del que deriva esta exportacion; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en la frase "Okay Nabu"; no reconoce otras palabras de activacion.
- El front end reinicia su estado de reduccion de ruido en cada ventana, por lo que las puntuaciones de ventanas individuales pueden diferir del modelo TFLite en streaming.
- La precision se describe como equivalente al modelo int8 TFLite "dentro del ruido de cuantizacion", sin cifras concretas publicadas.
- No hay informacion sobre sesgos, tasas de falsos positivos o robustez frente a ruido ambiental.
- Idiomas soportados no disponibles; la frase de activacion esta en ingles.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribucion correspondiente al modelo original de Kevin Ahrendt y a esphome/micro-wake-word-models.
- Repositorio sin descargas ni likes y con fecha de creacion futura en los metadatos; conviene verificar la integridad de los artefactos antes de usarlos en produccion.
- No apto para tareas de generacion de texto, razonamiento o vision.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-okay-nabu-v1-loom
- Modelo original microWakeWord `okay_nabu_v1`: https://github.com/esphome/micro-wake-word-models (repositorio citado en la model card)
- Runtime loom (`loom-py-rt`): no disponible en la informacion proporcionada
- Paper o blog de microWakeWord: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
