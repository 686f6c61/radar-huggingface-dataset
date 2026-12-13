# OpenVoiceOS-Model-Exports/precise-sheila-loom

## Resumen

Precise-sheila-loom es un modelo de deteccion de palabra de activacion (wake word) para el nombre "sheila", exportado desde el modelo Mycroft Precise-lite `sheila` del repositorio OpenVoiceOS/precise-lite-models al formato GGUF de grafos que consume el runtime `loom-py-rt`. No es un modelo de lenguaje generativo: es un clasificador binario de audio que decide, a partir de una ventana de muestras de audio, si se ha pronunciado la palabra de activacion. Lo desarrolla y publica la organizacion OpenVoiceOS-Model-Exports como material de integracion para el ecosistema de asistentes de voz de OpenVoiceOS.

El modelo resuelve un problema muy concreto: ofrecer deteccion de wake word en local, sin dependencia de onnxruntime, mediante grafos GGUF divididos en dos etapas (extractor de caracteristicas MFCC y clasificador). Con 269.713 parametros totales, es un modelo extremadamente pequeno, disenado para ejecutarse en tiempo real en hardware modesto, incluidos dispositivos embebidos y Raspberry Pi. Su relevancia actual es de nicho: sirve a desarrolladores que construyen asistentes de voz con OpenVoiceOS y necesitan un detector de palabra de activacion empaquetado en el formato nativo de loom.

La ficha se basa unicamente en la informacion disponible en el repositorio de Hugging Face y en la model card; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado datos de benchmarks, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera tipo Precise-lite (clasificador binario de audio con extraccion de MFCC); grafo GGUF para loom-py-rt |
| Parametros totales | 269.713 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1600 muestras por frame y clasificacion sobre los ultimos 29 frames (ventana completa de 24000 muestras, 1,5 s) |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | no disponible (deteccion de una palabra concreta, "sheila"; no es multilingue en sentido estricto) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia; hay que revisar sus terminos antes de usar) |
| Formato de pesos | GGUF (precise_frame.gguf, sheila_classifier.gguf, sheila_fullwindow.gguf); el original es ONNX |

## Arquitectura y entrenamiento

El modelo es una exportacion de Precise-lite, la variante ligera del sistema Mycroft Precise. La canalizacion se divide en tres grafos GGUF: `precise_frame.gguf` toma 1600 muestras de audio en coma flotante y produce 13 valores MFCC (campo `m.embed`); `sheila_classifier.gguf` toma los ultimos 29 frames de 13 coeficientes aplanados y devuelve la probabilidad [not-wake, wake] mediante `m.speech2class.infer`; y `sheila_fullwindow.gguf` toma directamente 24000 muestras (1,5 s) y devuelve la misma puntuacion en una sola llamada, con mayor coste por salto. El flujo recomendado genera un frame por cada 800 muestras nuevas a partir de las ultimas 1600 y puntua los ultimos 29 frames con el clasificador.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o muestras, ni sobre el uso de RLHF o DPO (no aplica a este tipo de modelo). La model card unicamente documenta la paridad del resultado: las puntuaciones coinciden con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, y `parity.json` recoge las diferencias medidas. El script de extraccion esta en la carpeta `export/`. No se detalla ninguna innovacion adicional mas alla del empaquetado en GGUF y la division en grafos para el runtime loom.

## Capacidades

- Deteccion de palabra de activacion: clasifica audio en [not-wake, wake] para la palabra "sheila".
- Extraccion de caracteristicas: calcula 13 coeficientes MFCC a partir de ventanas de 1600 muestras.
- Inferencia en streaming: genera un frame por cada 800 muestras nuevas, adecuado para procesamiento continuo de audio.
- Inferencia de ventana completa: el grafo `sheila_fullwindow.gguf` puntua 1,5 s de audio en una sola llamada.
- Integracion con OpenVoiceOS: el plugin `ovos-ww-plugin-loom` consume los grafos divididos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues; es exclusivamente un clasificador de audio.

## Casos de uso

- Asistente de voz local en OpenVoiceOS: detectar la palabra "sheila" antes de activar el reconocimiento de voz completo, reduciendo el consumo energetico al mantener el ASR apagado hasta la deteccion.
- Dispositivos embebidos y Raspberry Pi: con 269.713 parametros y grafos GGUF ligeros, el modelo cabe en hardware de bajos recursos y permite wake word en el dispositivo sin enviar audio a la nube.
- Privacidad por diseno: al ejecutarse en local, el audio no sale del dispositivo hasta que se detecta la palabra de activacion, lo que facilita el cumplimiento de requisitos de privacidad.
- Sustitucion de onnxruntime en pipelines existentes: equipos que ya usan Precise-lite pueden migrar a loom-py-rt manteniendo las puntuaciones, segun la paridad documentada frente al ONNX original.
- Prototipado de asistentes personalizados: desarrolladores que necesitan un detector de wake word concreto para un nombre propio pueden usar este modelo como referencia del flujo de exportacion (carpeta `export/`) y adaptarlo a otras palabras.
- Evaluacion de runtimes de inferencia: util como caso de prueba pequeno para medir latencia y throughput de loom-py-rt en distintos dispositivos, dado su tamano reducido y su salida binaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la paridad de puntuaciones frente a onnxruntime con el MFCC de sonopy, cuyas diferencias medidas se recogen en `parity.json`.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos (269.713 parametros); el modelo puede residir en RAM o en memoria unificada, sin necesidad de GPU dedicada.
- GPU recomendadas: no requiere GPU; cualquier GPU integrada o discreta sirve. Para despliegues de muchos flujos concurrentes podria usarse una RTX 4090 o similar, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente memoria; es adecuado para Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; el plugin `ovos-ww-plugin-loom` para OpenVoiceOS. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que el grafo de ventana completa tiene mayor coste por salto que los grafos divididos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-sheila-loom | 269.713 | Audio (1600 muestras por frame; ventana de 1,5 s) | GGUF para loom-py-rt | other (sin fichero de licencia en origen) | Hugging Face, 0 descargas |
| Precise-lite `sheila` (OpenVoiceOS/precise-lite-models) | no disponible | Audio | ONNX | no disponible (sin fichero de licencia) | Repositorio de origen |
| Mycroft Precise (modelos originales) | no disponible | Audio | TensorFlow/ONNX | no disponible | Repositorios de Mycroft |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo proposito: solo detecta la palabra "sheila"; no es un modelo de lenguaje ni sirve para otras tareas.
- Licencia incierta: la licencia figura como "other" y el repositorio de origen no incluye fichero de licencia; es imprescindible revisar los terminos antes de cualquier uso comercial.
- Sin datos de idiomas: la model card no documenta el idioma ni la variante de pronunciacion con la que se entreno la palabra de activacion.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier detector de wake word; no se han publicado tasas de error.
- Sin benchmarks publicados: no hay datos de precision, recall ni latencia que permitan evaluar el rendimiento en produccion.
- Dependencia del runtime: el uso previsto requiere loom-py-rt y, para la integracion completa, el plugin ovos-ww-plugin-loom.
- Repositorio sin adopcion: 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-13), lo que conviene verificar antes de tratarlo como un artefacto estable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-sheila-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Mycroft Precise: https://github.com/MycroftAI/mycroft-precise
- OpenVoiceOS: https://github.com/OpenVoiceOS
