# OpenVoiceOS-Model-Exports/precise-hey-mycroft-mk1-loom

## Resumen

`precise-hey-mycroft-mk1-loom` es un modelo de deteccion de palabra de activacion (wake word) para la frase "hey Mycroft", exportado en formato GGUF para su uso con el runtime `loom-py-rt`. Lo publica la organizacion OpenVoiceOS-Model-Exports y deriva del modelo original `hey_mycroft_mk1` de tipo Precise-lite, alojado en el repositorio OpenVoiceOS/precise-lite-models. No se trata de un modelo de lenguaje generativo, sino de un clasificador binario de audio que decide si una ventana de senal contiene la frase de activacion.

El paquete incluye tres grafos GGUF complementarios: un extractor de caracteristicas MFCC que convierte 1600 muestras de audio en 13 coeficientes, un clasificador que evalua las ultimas 29 tramas (29 x 13 valores) y produce la probabilidad de activacion, y un grafo de ventana completa que clasifica directamente 24000 muestras (1,5 segundos) en una sola llamada. Esta modularidad permite integrarlo en asistentes de voz locales como los del ecosistema OpenVoiceOS.

Su relevancia es practica: ofrece inferencia de wake word ligera y offline, con paridad numerica verificada frente a onnxruntime sobre el ONNX original. El modelo es extremadamente pequeno (2264 parametros en safetensors), lo que lo hace apto para dispositivos de bajos recursos. La licencia figura como "other" y el repositorio de origen no incluye fichero de licencia, por lo que es necesario revisar sus terminos antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera Precise-lite, exportada como grafos GGUF (extractor MFCC + clasificador) |
| Parametros totales | 2264 (safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24000 muestras (1,5 s) en el grafo completo |
| Tipos de cuantizacion | no disponible (GGUF, sin variantes de cuantizacion documentadas) |
| Idiomas soportados | no disponible (deteccion de frase fija "hey Mycroft") |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) y safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseno Precise-lite de Mycroft: un pipeline de dos etapas en el que primero se extraen caracteristicas acusticas (13 valores MFCC por trama) y despues un clasificador pequeno evalua una secuencia de tramas para emitir una decision binaria entre "no wake" y "wake". La exportacion a loom separa ambas etapas en grafos independientes (`precise_frame.gguf` para el extractor y `hey_mycroft_mk1_classifier.gguf` para el clasificador), ademas de ofrecer un grafo de ventana completa (`hey_mycroft_mk1_fullwindow.gguf`) que realiza todo el proceso en una unica llamada.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de muestras, la composicion de datos positivos y negativos ni si se aplicaron tecnicas de aumento de datos o ajuste fino. La model card unicamente documenta el proceso de exportacion y la verificacion de paridad: las puntuaciones coinciden con onnxruntime sobre el ONNX original usando el extractor MFCC de sonopy, y el fichero `parity.json` recoge las diferencias medidas.

## Capacidades

- Deteccion de la palabra de activacion "hey Mycroft" en flujo de audio continuo.
- Extraccion de caracteristicas MFCC (13 coeficientes) a partir de ventanas de 1600 muestras.
- Clasificacion por tramas: evalua las ultimas 29 tramas (29 x 13 valores) para emitir la puntuacion de activacion.
- Clasificacion de ventana completa: procesa 24000 muestras (1,5 s) en una sola llamada, con mayor coste por salto.
- Inferencia local y offline mediante el runtime `loom-py-rt`.
- Integracion con el plugin `ovos-ww-plugin-loom` del ecosistema OpenVoiceOS.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente un clasificador de audio.

## Casos de uso

- Asistente de voz local: el plugin `ovos-ww-plugin-loom` usa los grafos divididos para detectar "hey Mycroft" en un asistente OpenVoiceOS desplegado en el propio dispositivo, sin enviar audio a la nube.
- Dispositivos embebidos de bajos recursos: con 2264 parametros y grafos GGUF ligeros, el modelo puede ejecutarse en Raspberry Pi u otros SoC modestos para activacion por voz.
- Activacion en sistemas de domotica: un asistente de hogar puede usar la deteccion para despertar y procesar comandos de voz solo cuando se pronuncia la frase, reduciendo consumo y falsos positivos.
- Sustitucion de onnxruntime en pipelines existentes: equipos que ya usaban el ONNX original pueden migrar a loom manteniendo puntuaciones equivalentes, segun la paridad documentada.
- Prototipado de interfaces de voz: desarrolladores que evaluan el runtime loom pueden usar este paquete como referencia funcional de un clasificador de audio real.
- Evaluacion de privacidad: al ejecutarse completamente en local, permite construir asistentes que no transmiten audio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la paridad numerica con onnxruntime sobre el ONNX original (diferencias recogidas en `parity.json`), sin metricas de precision, recall o tasa de falsos positivos.

## Requisitos de hardware

- VRAM estimada: minima, dado el tamano de 2264 parametros; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para esta tarea.
- Cabe en GPU consumer: si, en todas; tambien en CPU y dispositivos embebidos.
- Opciones de despliegue: runtime `loom-py-rt` (formato nativo GGUF de loom) y el plugin `ovos-ww-plugin-loom`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-hey-mycroft-mk1-loom | 2264 | Wake word (Precise-lite) | GGUF (loom) | other | Hugging Face |
| hey_mycroft_mk1 (ONNX original) | no disponible | Wake word (Precise-lite) | ONNX | sin fichero de licencia en el repo de origen | OpenVoiceOS/precise-lite-models |
| Otros modelos Precise-lite de OpenVoiceOS | no disponible | Wake word | varios | no disponible | OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta la frase fija "hey Mycroft"; no es un modelo general y no admite otras palabras de activacion sin reentrenamiento.
- No hay informacion sobre sesgos acusticos, idiomas o variedades de habla cubiertas; la deteccion puede degradarse con acentos o ruido no representados en el entrenamiento original.
- Riesgo de falsos positivos y falsos negativos inherente a los clasificadores de wake word; no se han publicado tasas de error.
- La licencia es "other" y el repositorio de origen no incluye fichero de licencia: es imprescindible revisar los terminos antes de un uso comercial o en produccion.
- Depende del runtime `loom-py-rt`; no es directamente utilizable con vLLM, llama.cpp, Ollama o TGI, orientados a modelos de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB; conviene verificar la integridad de los ficheros antes de desplegarlo.
- No apto para tareas de generacion, razonamiento o comprension del lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-mycroft-mk1-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Plugin de OpenVoiceOS: `ovos-ww-plugin-loom` (referenciado en la model card; no se proporciona URL directa)
- Runtime loom: `loom-py-rt` (referenciado en la model card; no se proporciona URL directa)
