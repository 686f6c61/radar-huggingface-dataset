# OpenVoiceOS-Model-Exports/precise-hey-robin-loom

## Resumen

Precise `hey_robin` para loom es un modelo de deteccion de palabra de activacion (wake word) exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Se trata de una conversion del modelo Precise-lite `hey_robin`, originalmente publicado en el repositorio OpenVoiceOS/precise-lite-models, y empaquetado por OpenVoiceOS-Model-Exports para su consumo dentro del ecosistema de voz de OpenVoiceOS. No es un modelo de lenguaje generativo, sino un clasificador binario de audio que decide si una ventana de audio contiene la frase "hey robin".

El modelo es extremadamente pequeno: los pesos suman 2264 parametros en total, lo que lo situa en la categoria de detectores de wake word embebidos y de bajisimo coste computacional. La exportacion separa el pipeline en dos grafos GGUF: un extractor de caracteristicas MFCC (`precise_frame.gguf`) que convierte 1600 muestras de audio en 13 coeficientes, y un clasificador (`hey_robin_classifier.gguf`) que puntua las ultimas 29 tramas. Ademas se ofrece un grafo de ventana completa (`hey_robin_fullwindow.gguf`) que procesa 1,5 segundos de audio (24000 muestras) en una sola llamada.

Su relevancia es practica y de nicho: permite ejecutar deteccion de wake word "hey robin" dentro de loom sin depender de ONNX Runtime, manteniendo paridad numerica con la implementacion original en ONNX. Esta pensado para asistentes de voz locales, domotica y dispositivos con recursos limitados donde el consumo de CPU y memoria es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal Precise-lite (clasificador de audio) exportada como grafos GGUF |
| Parametros totales | 2264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1,5 s (24000 muestras) en el grafo de ventana completa |
| Tipos de cuantizacion | no disponible (exportacion GGUF; cuantizaciones concretas no indicadas) |
| Idiomas soportados | no disponible (depende de la frase de activacion "hey robin", en ingles) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (loom) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Precise-lite, una red neuronal compacta disenada especificamente para deteccion de palabras clave en audio de baja latencia. El pipeline se compone de dos etapas: primero se calculan caracteristicas MFCC (13 coeficientes) a partir de ventanas de 1600 muestras, y despues un clasificador evalua las ultimas 29 tramas de esas caracteristicas para producir una puntuacion binaria entre "no wake" y "wake". El grafo de ventana completa integra ambas etapas en una sola pasada sobre 24000 muestras (1,5 segundos a 16 kHz).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, la composicion de muestras positivas y negativas ni si se aplicaron tecnicas de aumento de datos. La model card unicamente documenta el proceso de exportacion: la conversion desde el fichero ONNX original a grafos GGUF para `loom-py-rt`, con verificacion de paridad numerica frente a onnxruntime usando el extractor MFCC de sonopy. El script de extraccion se incluye en la carpeta `export/` del repositorio.

## Capacidades

- Deteccion de palabra de activacion: clasifica audio como "hey robin" o "no hey robin".
- Extraccion de caracteristicas MFCC: el grafo `precise_frame.gguf` genera 13 coeficientes MFCC por trama a partir de 1600 muestras de audio.
- Clasificacion por tramas: el grafo `hey_robin_classifier.gguf` puntua las ultimas 29 tramas (29 x 13 valores planos).
- Clasificacion de ventana completa: el grafo `hey_robin_fullwindow.gguf` devuelve la puntuacion en una sola llamada sobre 1,5 s de audio.
- Integracion con OpenVoiceOS: disenado para el plugin `ovos-ww-plugin-loom`, que usa los grafos separados.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No dispone de capacidades multilingues declaradas; la frase de activacion es fija en ingles.

## Casos de uso

- Asistente de voz local en OpenVoiceOS: el modelo se integra mediante `ovos-ww-plugin-loom` para activar el asistente con la frase "hey robin", manteniendo todo el procesamiento en el dispositivo sin enviar audio a la nube.
- Domotica con activacion por voz: en dispositivos como Raspberry Pi o microcontroladores con recursos limitados, los 2264 parametros permiten ejecutar la deteccion en CPU de forma continua con consumo minimo de memoria.
- Sustitucion de ONNX Runtime por loom: proyectos que ya usan el runtime loom pueden incorporar deteccion de wake word sin anadir una dependencia adicional de ONNX, gracias a la paridad numerica verificada.
- Procesamiento por tramas de bajo coste: el flujo de grafos separados (una trama por cada 800 muestras nuevas) permite una evaluacion incremental cada 50 ms, adecuada para sistemas con presupuesto computacional ajustado por ciclo.
- Prototipado de pipelines de voz embebidos: el grafo de ventana completa simplifica la integracion en prototipos donde prima la simplicidad de una unica llamada sobre 1,5 s de audio, aunque con mayor coste por salto.
- Investigacion en deteccion de palabras clave: sirve como referencia reproducible para comparar implementaciones de Precise-lite y validar exportaciones GGUF frente a ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que las puntuaciones coinciden con onnxruntime sobre el fichero ONNX original usando el MFCC de sonopy, y que `parity.json` recoge las diferencias medidas, pero no se proporcionan cifras de precision, recall o falsos positivos.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo tiene 2264 parametros y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque es innecesario; el coste de transferencia superaria al de computo.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; integracion mediante `ovos-ww-plugin-loom`.
- Latencia y throughput: no disponibles como cifras medidas; el diseno evalua una trama por cada 800 muestras nuevas (50 ms a 16 kHz) y el grafo de ventana completa procesa 1,5 s por llamada con mayor coste por salto.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Precise `hey_robin` para loom | 2264 | Clasificador wake word | GGUF (loom) | other | Hugging Face (OpenVoiceOS-Model-Exports) |
| Precise-lite `hey_robin` original | no disponible | Clasificador wake word | ONNX | sin fichero de licencia en origen | OpenVoiceOS/precise-lite-models |
| Porcupine (Picovoice) | no disponible | Detector de wake word | SDK propietario | comercial | Picovoice |
| openWakeWord | no disponible | Detector de wake word | ONNX/tflite | Apache 2.0 (segun proyecto) | GitHub |

La comparativa con alternativas comerciales o de otros proyectos no puede completarse con datos verificados en la informacion proporcionada; los datos de Porcupine y openWakeWord no estan confirmados en esta ficha.

## Limitaciones y advertencias

- La licencia es "other" y el repositorio de origen no incluye fichero de licencia; es imprescindible revisar los terminos antes de cualquier uso, incluido el comercial.
- Solo detecta la frase concreta "hey robin"; no es un modelo general y no puede reutilizarse para otras palabras sin reentrenamiento.
- No hay informacion sobre sesgos, tasas de falsos positivos o robustez frente a ruido, acentos o idiomas distintos del ingles.
- Al ser un clasificador binario, no genera texto ni razona; cualquier expectativa de capacidades generativas es erronea.
- La paridad numerica se ha verificado frente a onnxruntime con el MFCC de sonopy; diferencias en el extractor de caracteristicas pueden alterar las puntuaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El grafo de ventana completa tiene mayor coste por salto que el flujo de grafos separados; en produccion conviene usar los grafos divididos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-robin-loom
- Repositorio de origen de los modelos Precise-lite: OpenVoiceOS/precise-lite-models (referenciado en la model card; URL exacta no disponible)
- Plugin de integracion: `ovos-ww-plugin-loom` (referenciado en la model card; URL exacta no disponible)
- Runtime loom: `loom-py-rt` (referenciado en la model card; URL exacta no disponible)
