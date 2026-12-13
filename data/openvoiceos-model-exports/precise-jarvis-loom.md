# OpenVoiceOS-Model-Exports/precise-jarvis-loom

## Resumen

Precise `jarvis` para loom es un modelo de deteccion de palabra de activacion (wake word) exportado por OpenVoiceOS-Model-Exports a formato GGUF para su uso con el runtime `loom-py-rt`. Se trata de la conversion del modelo Mycroft Precise-lite `jarvis`, originalmente distribuido por OpenVoiceOS en su repositorio `precise-lite-models`, a grafos GGUF que pueden ejecutarse en el motor loom. No es un modelo de lenguaje generativo, sino un clasificador binario de audio que decide si una ventana de muestras contiene la palabra "jarvis".

El modelo es extremadamente pequeno: 2264 parametros en total, lo que lo situa en la categoria de clasificadores ligeros disenados para ejecutarse en dispositivos de bajos recursos, como asistentes de voz embebidos o sistemas domoticos. Su funcion es la deteccion local y de baja latencia de la palabra de activacion, sin necesidad de enviar audio a la nube. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de esta ficha radica en que documenta un componente de infraestructura para asistentes de voz open source, no un modelo de proposito general. La licencia es "other" y el repositorio fuente no incluye fichero de licencia, por lo que su uso comercial requiere verificacion previa de los terminos del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio Precise-lite (red neuronal ligera para wake word) |
| Parametros totales | 2264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (ventana de audio de 1.5 s, 24000 muestras a 16 kHz) |
| Tipos de cuantizacion | No disponible (grafos GGUF; no se especifican variantes de cuantizacion) |
| Idiomas soportados | No disponible (deteccion de una palabra concreta, independiente del idioma) |
| Licencia | other (el repositorio fuente no incluye fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Precise-lite de Mycroft, un diseno de red neuronal convolucional ligera pensada para deteccion de wake word en tiempo real. La exportacion a loom se divide en tres grafos GGUF: `precise_frame.gguf`, que toma 1600 muestras float y produce 13 valores MFCC (etiqueta `m.embed`); `jarvis_classifier.gguf`, que recibe los ultimos 29 frames de 13 coeficientes en formato plano y devuelve las probabilidades [not-wake, wake] mediante `m.speech2class.infer`; y `jarvis_fullwindow.gguf`, que procesa directamente 24000 muestras (1.5 s) y devuelve la misma puntuacion en una sola llamada, con mayor coste por hop.

El flujo de inferencia recomendado consiste en generar un frame por cada 800 muestras nuevas a partir de las ultimas 1600 muestras, y puntuar los ultimos 29 frames con el clasificador. El plugin `ovos-ww-plugin-loom` utiliza los grafos divididos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que no es un modelo de lenguaje. La model card indica que las puntuaciones coinciden con onnxruntime sobre el fichero ONNX original usando el MFCC de sonopy, y que `parity.json` recoge las diferencias medidas; la carpeta `export/` contiene el script del extractor.

## Capacidades

- Deteccion de la palabra de activacion "jarvis" en flujo de audio continuo.
- Clasificacion binaria [not-wake, wake] a partir de coeficientes MFCC.
- Extraccion de 13 valores MFCC por frame de 1600 muestras.
- Procesamiento de ventana completa de 1.5 s (24000 muestras) en una sola llamada.
- Integracion con el plugin `ovos-ww-plugin-loom` para asistentes de voz OpenVoiceOS.
- Ejecucion local de baja latencia en dispositivos embebidos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de vision o audio generativo.

## Casos de uso

- Activacion de asistente de voz domestico: el modelo escucha continuamente el flujo de audio y activa el asistente al detectar "jarvis", usando los grafos divididos para minimizar el coste por hop en dispositivos como Raspberry Pi.
- Integracion en OpenVoiceOS: el plugin `ovos-ww-plugin-loom` consume los grafos GGUF para proporcionar deteccion de wake word nativa dentro del ecosistema OVOS, sin dependencias de onnxruntime.
- Sistemas de domotica con activacion por voz: al ser un clasificador de 2264 parametros, puede ejecutarse en microcontroladores o SBCs junto al resto de la pila de audio, reduciendo el consumo energetico frente a modelos mayores.
- Prototipado de asistentes personalizados: sirve como referencia para exportar otras wake words del repositorio `precise-lite-models` a loom y comparar su paridad con ONNX.
- Evaluacion de motores de inferencia alternativos: permite comparar el rendimiento de loom-py-rt frente a onnxruntime en una tarea de clasificacion de audio concreta, usando `parity.json` como base de validacion.
- Aplicaciones de privacidad: al ejecutarse enteramente en local, el audio no sale del dispositivo, lo que lo hace adecuado para entornos donde la nube no es aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona la paridad de puntuaciones con onnxruntime sobre el ONNX original usando el MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`, pero no se proporcionan cifras concretas de precision, recall ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (2264 parametros), mas el buffer de audio y los frames MFCC; practicamente despreciable.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de placas SBC (Raspberry Pi, ESP32 con capacidad suficiente para el runtime loom).
- Opciones de despliegue: `loom-py-rt` con los grafos GGUF; el plugin `ovos-ww-plugin-loom` para OpenVoiceOS.
- Latencia y throughput estimados: no disponibles; la model card indica que el grafo de ventana completa tiene mayor coste por hop que los grafos divididos, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| precise-jarvis-loom | 2264 | 1.5 s (24000 muestras) | other | GGUF (loom) | Hugging Face |
| Mycroft Precise-lite `jarvis` (original) | No disponible | No disponible | Sin fichero de licencia | ONNX | OpenVoiceOS/precise-lite-models |
| Otras wake words de precise-lite-models | No disponible | No disponible | Sin fichero de licencia | ONNX | OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio fuente no incluye fichero de licencia; la licencia "other" obliga a verificar los terminos antes de cualquier uso, especialmente comercial.
- Es un clasificador binario de una unica palabra ("jarvis"); no detecta otras palabras ni frases.
- No se han publicado metricas de precision, recall ni tasas de falsos positivos, por lo que no se puede evaluar su robustez en entornos ruidosos.
- La ventana de audio es fija de 1.5 s y el flujo de frames esta acoplado a la tasa de 800 muestras por frame; desviaciones en el preprocesado pueden degradar la paridad con ONNX.
- No hay informacion sobre sesgos acusticos, idiomas ni acentos soportados.
- El modelo no genera texto ni razona; cualquier expectativa de uso como LLM es incorrecta.
- El repositorio no registra descargas ni likes, lo que sugiere un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-jarvis-loom
- Repositorio fuente de modelos Precise-lite: https://github.com/OpenVoiceOS/precise-lite-models
- Proyecto Mycroft Precise: https://github.com/MycroftAI/mycroft-precise
- Plugin OpenVoiceOS loom: https://github.com/OpenVoiceOS/ovos-ww-plugin-loom
- Runtime loom-py-rt: no disponible en la informacion proporcionada.
