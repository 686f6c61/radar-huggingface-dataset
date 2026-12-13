# OpenVoiceOS-Model-Exports/precise-hey-mycroft-loom

## Resumen

Precise `hey_mycroft` para loom es un modelo de deteccion de palabra de activacion (wake word) exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Se trata de la conversion del modelo Precise-lite `hey_mycroft` original, publicado por OpenVoiceOS en el repositorio `precise-lite-models`, cuya funcion es detectar la frase de activacion "hey Mycroft" en un flujo de audio continuo. El modelo no es un modelo de lenguaje generativo: es un clasificador binario de audio que emite una puntuacion de activacion o no activacion.

La exportacion la firma OpenVoiceOS-Model-Exports, un espacio de publicacion de artefactos derivados del ecosistema OpenVoiceOS para el runtime loom. El modelo original Precise-lite es una red neuronal ligera disenada por Mycroft AI para ejecutarse en dispositivos de bajos recursos, y esta version mantiene ese espiritu: el clasificador procesa ventanas de audio muy cortas y el conjunto de pesos es de apenas unos miles de parametros.

Su relevancia es practica: permite integrar la deteccion de la palabra de activacion "hey Mycroft" en cualquier aplicacion que use loom, sin depender de ONNX Runtime, y con paridad de puntuaciones verificada frente al ONNX original. Es un componente de infraestructura para asistentes de voz, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera (Precise-lite) exportada como grafos GGUF para loom |
| Parametros totales | 2264 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana de audio: 1600 muestras por frame, 29 frames para el clasificador; 24000 muestras para el grafo de ventana completa) |
| Tipos de cuantizacion | no disponible (los artefactos son GGUF, pero la model card no detalla cuantizaciones) |
| Idiomas soportados | no disponible (deteccion de una frase concreta en ingles: "hey Mycroft") |
| Licencia | other (el repositorio fuente no incluye fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Precise-lite de Mycroft AI: una red neuronal compacta que opera sobre caracteristicas MFCC del audio. La exportacion a loom se divide en tres grafos GGUF. El primero, `precise_frame.gguf`, recibe 1600 muestras de audio en coma flotante y produce 13 valores MFCC (salida `m.embed`). El segundo, `hey_mycroft_classifier.gguf`, recibe los ultimos 29 frames aplanados (29 x 13) y emite una clasificacion binaria [no activacion, activacion] mediante `m.speech2class.infer`. El tercero, `hey_mycroft_fullwindow.gguf`, recibe directamente 24000 muestras (1,5 segundos) y devuelve la misma clasificacion en una sola llamada, con mayor coste por paso.

El flujo de inferencia recomendado consiste en generar un frame por cada 800 muestras nuevas a partir de las ultimas 1600 muestras, y puntuar los ultimos 29 frames con el clasificador. El plugin `ovos-ww-plugin-loom` emplea los grafos divididos. La model card indica que las puntuaciones coinciden con onnxruntime sobre el ONNX original usando MFCC de sonopy, y que el fichero `parity.json` recoge las diferencias medidas. No se detallan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de la palabra de activacion "hey Mycroft" en audio continuo.
- Extraccion de caracteristicas MFCC (13 coeficientes) a partir de ventanas de 1600 muestras.
- Clasificacion binaria de activacion sobre secuencias de 29 frames.
- Modo de ventana completa (1,5 segundos, 24000 muestras) en una sola llamada.
- Integracion con el runtime loom mediante `loom-py-rt`.
- Compatibilidad funcional verificada con el ONNX original (paridad de puntuaciones).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Asistentes de voz con activacion por palabra clave: el modelo detecta "hey Mycroft" y despierta el asistente sin enviar audio a la nube, al ejecutarse localmente con loom.
- Dispositivos embebidos de bajos recursos: con 2264 parametros y ventanas de 1600 muestras, cabe en microcontroladores y SBC donde un modelo mayor no seria viable.
- Sustitucion de ONNX Runtime por loom: equipos que ya usan loom para otros modelos pueden reutilizar el mismo runtime para la deteccion de wake word, reduciendo dependencias.
- Pipelines de OpenVoiceOS: el plugin `ovos-ww-plugin-loom` consume directamente estos grafos para integrar la activacion en el ecosistema OVOS.
- Prototipado de interfaces de voz: permite montar un detector de activacion funcional en minutos con los tres GGUF y el script de extraccion incluido en `export/`.
- Validacion de paridad en migraciones: el fichero `parity.json` y el script de extraccion permiten comprobar que una migracion de ONNX a loom no altera las puntuaciones.
- Deteccion en dispositivos sin GPU: al no requerir aceleracion, puede ejecutarse en CPU en tiempo real con un coste por paso muy bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad de puntuaciones con onnxruntime sobre el ONNX original, cuantificada en `parity.json`, sin valores numericos en la model card.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo cabe en memoria de sistema (pesos de 2264 parametros).
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de SBC y microcontroladores.
- Opciones de despliegue: runtime loom (`loom-py-rt`) con los grafos GGUF; el plugin `ovos-ww-plugin-loom` para OpenVoiceOS.
- Latencia y throughput: no disponibles numericamente; la model card solo indica que el grafo de ventana completa tiene mayor coste por paso que los grafos divididos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-hey-mycroft-loom | 2264 | Audio (1600 muestras/frame) | GGUF (loom) | other | Hugging Face |
| Precise-lite `hey_mycroft` (ONNX) | no disponible | Audio | ONNX | sin fichero de licencia en el repo fuente | OpenVoiceOS/precise-lite-models |
| Otros wake words Precise-lite | no disponible | Audio | ONNX | segun repositorio fuente | OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la paridad de puntuaciones declarada frente al ONNX original.

## Limitaciones y advertencias

- Solo detecta la frase "hey Mycroft"; no es un modelo de lenguaje ni sirve para otras tareas.
- La licencia es "other" y el repositorio fuente no incluye fichero de licencia: es imprescindible revisar los terminos antes de cualquier uso, especialmente comercial.
- No se detallan sesgos, pero al ser un detector de una frase concreta en ingles, su utilidad queda limitada a ese idioma y esa frase.
- Riesgo de falsos positivos y negativos inherente a cualquier detector de wake word; la model card no reporta tasas de error.
- La paridad con ONNX depende del uso de MFCC de sonopy; otras implementaciones de MFCC pueden alterar las puntuaciones.
- El repo tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB: conviene verificar la integridad de los artefactos antes de desplegar en produccion.
- No hay informacion sobre cuantizaciones disponibles ni sobre el proceso de entrenamiento del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-mycroft-loom
- Repositorio fuente de los modelos Precise-lite: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Runtime loom: no disponible en la informacion proporcionada
- Plugin `ovos-ww-plugin-loom`: no disponible en la informacion proporcionada
