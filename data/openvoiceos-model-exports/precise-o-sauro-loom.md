# OpenVoiceOS-Model-Exports/precise-o-sauro-loom

## Resumen

`precise-o-sauro-loom` es un modelo de deteccion de palabra de activacion (wake word) del modelo `o_sauro`, originalmente desarrollado en el marco de Mycroft Precise-lite y publicado por OpenVoiceOS. Este repositorio, mantenido por OpenVoiceOS-Model-Exports, no contiene un modelo de lenguaje sino los grafos GGUF del detector convertidos para su uso con el runtime `loom-py-rt`. El modelo resuelve el problema de detectar la frase de activacion "o sauro" en flujo de audio continuo, una tarea clasica en asistentes de voz locales.

La relevancia de este repositorio es practica: empaqueta un detector ya existente en un formato GGUF compatible con el plugin `ovos-ww-plugin-loom`, lo que permite ejecutar la deteccion de wake word dentro del ecosistema Loom sin depender de ONNX Runtime. El modelo es extremadamente pequeno (2264 parametros en los tensores safetensors del repositorio) porque no es una red neuronal profunda de gran tamano, sino un extractor de caracteristicas MFCC seguido de un clasificador ligero.

No debe confundirse con un LLM: no genera texto, no razona y no tiene ventana de contexto en el sentido habitual. Su funcion es puramente de clasificacion binaria (no-wake / wake) sobre ventanas de audio de 1,5 segundos a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extractor MFCC + clasificador ligero (Precise-lite), exportado como grafos GGUF para loom-py-rt |
| Parametros totales | 2264 (tensores safetensors del repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24000 muestras (1,5 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (grafos GGUF, sin detalle de cuantizacion en la model card) |
| Idiomas soportados | no disponible (deteccion de una frase concreta, "o sauro") |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (`precise_frame.gguf`, `o_sauro_classifier.gguf`, `o_sauro_fullwindow.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Mycroft Precise-lite: un front-end de extraccion de caracteristicas que calcula coeficientes MFCC (13 valores por trama) y un clasificador que puntua secuencias de tramas. En este repositorio la arquitectura se divide en tres grafos GGUF. `precise_frame.gguf` recibe 1600 muestras float y produce 13 valores MFCC (salida `m.embed`). `o_sauro_classifier.gguf` recibe las ultimas 29 tramas de 13 coeficientes en formato plano y devuelve la probabilidad binaria [not-wake, wake] mediante `m.speech2class.infer`. `o_sauro_fullwindow.gguf` realiza la misma clasificacion en una sola llamada a partir de 24000 muestras (1,5 s), con mayor coste por hop.

El flujo de inferencia recomendado consiste en generar una trama por cada 800 muestras nuevas a partir de las ultimas 1600 muestras, y puntuar las ultimas 29 tramas con el clasificador; el plugin `ovos-ww-plugin-loom` usa los grafos divididos. La model card indica que las puntuaciones coinciden con onnxruntime sobre el ONNX de origen usando MFCC de sonopy, y que `parity.json` recoge las diferencias medidas. No se detallan datos de entrenamiento (numero de horas de audio, composicion del dataset, augmentacion) ni si hubo ajuste fino adicional; esa informacion no esta disponible en el repositorio.

## Capacidades

- Deteccion de palabra de activacion binaria: clasifica ventanas de audio como "no-wake" o "wake" para la frase "o sauro".
- Extraccion de caracteristicas MFCC: el grafo `precise_frame` expone 13 coeficientes por trama, reutilizables por otros componentes.
- Inferencia en dos modos: por tramas (split) o por ventana completa de 1,5 s en una sola llamada.
- Integracion con el ecosistema OpenVoiceOS mediante `ovos-ww-plugin-loom`.
- Paridad verificada con onnxruntime sobre el modelo ONNX original.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Asistente de voz local: el modelo se usa como etapa de activacion en un asistente tipo OpenVoiceOS; al detectar "o sauro" dispara la captura de audio y el posterior reconocimiento de voz.
- Dispositivos embebidos con recursos limitados: al tener 2264 parametros y grafos GGUF ligeros, puede ejecutarse en Raspberry Pi o hardware similar sin GPU dedicada.
- Sustitucion de ONNX Runtime en pipelines existentes: equipos que ya usan Precise-lite pueden migrar al runtime Loom manteniendo las puntuaciones, segun la paridad declarada.
- Prototipado de wake words personalizadas: sirve como referencia para entender el flujo MFCC + clasificador antes de entrenar un detector propio.
- Investigacion en deteccion de voz: permite comparar el comportamiento de los grafos GGUF frente al ONNX de origen con `parity.json`.
- Aplicaciones de activacion por voz sin conexion: al no requerir servicios en la nube, encaja en escenarios de privacidad estricta, como domotica o asistentes de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad de puntuaciones frente a onnxruntime con MFCC de sonopy, cuantificada en `parity.json`, que no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del modelo (2264 parametros) la inferencia es viable en CPU.
- GPU recomendadas: no aplica; no se requiere GPU para este detector.
- Cabe en cualquier GPU consumer y en hardware embebido (Raspberry Pi, placas ARM) por su huella minima.
- Opciones de despliegue: runtime `loom-py-rt` y el plugin `ovos-ww-plugin-loom`; el modelo original puede ejecutarse con onnxruntime.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que el grafo de ventana completa tiene mayor coste por hop que los grafos divididos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-o-sauro-loom | 2264 | 24000 muestras (1,5 s) o tramas de 1600 muestras | GGUF (loom) | other | Hugging Face |
| Precise-lite `o_sauro` (OpenVoiceOS) | no disponible | audio 16 kHz | ONNX | sin fichero de licencia | OpenVoiceOS/precise-lite-models |
| Otros detectores Precise-lite de OpenVoiceOS | no disponible | audio 16 kHz | ONNX | variable | OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta la frase "o sauro"; no es un modelo de lenguaje ni un sistema de reconocimiento de voz general.
- La licencia figura como "other" y el repositorio de origen no incluye fichero de licencia: es imprescindible verificar los terminos antes de cualquier uso, especialmente comercial.
- No se documentan sesgos, pero al ser un detector entrenado sobre un conjunto de audio concreto puede tener tasas de falsos positivos o negativos variables segun acento, ruido de fondo y microfono.
- La ventana de audio es fija (1,5 s); no admite contextos mas largos ni streaming arbitrario sin el bucle de tramas descrito.
- No hay informacion sobre idiomas ni sobre el dataset de entrenamiento, lo que dificulta evaluar su robustez fuera del dominio previsto.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es de 0.0 GB: conviene verificar la integridad de los ficheros GGUF antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-o-sauro-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Mycroft Precise (proyecto original): https://github.com/MycroftAI/mycroft-precise
- Plugin de OpenVoiceOS: `ovos-ww-plugin-loom` (no se proporciona URL en la informacion disponible)
