# OpenVoiceOS-Model-Exports/precise-hey-k9-loom

## Resumen

Precise `hey_k9` para loom es un modelo de deteccion de palabra de activacion (wake word) exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Se trata de una reexportacion del modelo Mycroft Precise-lite `hey_k9`, originalmente publicado en el repositorio OpenVoiceOS/precise-lite-models, que detecta la frase de activacion "hey k9". El modelo no es un modelo de lenguaje generativo: es un clasificador binario de audio que distingue entre la presencia o ausencia de la wake word en una ventana de audio.

El modelo lo publica la organizacion OpenVoiceOS-Model-Exports con el objetivo de ofrecer los grafos en formato loom GGUF para el plugin `ovos-ww-plugin-loom`. La exportacion separa el pipeline en tres grafos: un extractor de caracteristicas MFCC por trama, un clasificador sobre la secuencia de tramas y un grafo de ventana completa que realiza la puntuacion en una sola llamada.

Por su naturaleza, el modelo tiene un tamano muy reducido (2264 parametros declarados en safetensors) y no dispone de ventana de contexto en el sentido de los modelos de lenguaje, sino de una ventana de audio de 1,5 segundos (24000 muestras a 16 kHz). Es relevante para desarrolladores que integran asistentes de voz con OpenVoiceOS y necesitan un detector de wake word ligero, ejecutable en CPU y con paridad verificada frente a la implementacion ONNX original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de deteccion de wake word (Precise-lite) con extraccion de MFCC y clasificador binario |
| Parametros totales | 2264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24000 muestras (1,5 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (los grafos se distribuyen en GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | no disponible (la wake word es la frase "hey k9") |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Mycroft Precise-lite: un pipeline en dos etapas. La primera extrae caracteristicas MFCC del audio (13 valores por trama), calculadas sobre ventanas de 1600 muestras y generando una trama nueva cada 800 muestras. La segunda etapa es un clasificador que toma las ultimas 29 tramas (29 x 13 valores en formato plano) y produce una salida de dos clases: `not-wake` y `wake`. La exportacion a loom divide este pipeline en tres grafos GGUF independientes: `precise_frame.gguf` (extractor MFCC), `hey_k9_classifier.gguf` (clasificador sobre 29 tramas) y `hey_k9_fullwindow.gguf` (puntuacion directa desde 24000 muestras de audio).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de ejemplos, la composicion de datos ni si se aplicaron tecnicas de aumento de datos o ajuste fino. La model card unicamente documenta la exportacion y la paridad: los resultados del modelo coinciden con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, y el fichero `parity.json` recoge las diferencias medidas. El script de extraccion se incluye en la carpeta `export/`.

## Capacidades

- Deteccion de la wake word "hey k9" en audio en tiempo real.
- Extraccion de caracteristicas MFCC (13 valores por trama) mediante el grafo `precise_frame.gguf`.
- Clasificacion binaria (wake / not-wake) sobre secuencias de 29 tramas.
- Puntuacion de ventana completa de 1,5 segundos en una sola llamada con `hey_k9_fullwindow.gguf`.
- Integracion con el plugin `ovos-ww-plugin-loom` de OpenVoiceOS.
- Ejecucion en CPU con coste computacional muy bajo.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- **Activacion por voz en asistentes OpenVoiceOS**: el plugin `ovos-ww-plugin-loom` usa los grafos divididos para detectar "hey k9" en flujo continuo, generando una trama cada 800 muestras y puntuando las ultimas 29, lo que permite activacion de baja latencia en dispositivos de borde.
- **Dispositivos embebidos sin GPU**: con 2264 parametros y un pipeline MFCC ligero, el modelo puede ejecutarse en Raspberry Pi o microcontroladores con CPU, sin necesidad de acelerador.
- **Sistemas de domotica con activacion por voz**: integracion en altavoces o paneles de control que necesitan una wake word personalizada y un consumo de recursos minimo.
- **Prototipado de pipelines de audio con loom**: los tres grafos GGUF permiten experimentar con la extraccion de caracteristicas y el clasificador por separado, util para investigar mejoras en la deteccion.
- **Sustitucion de ONNX por GGUF en produccion**: equipos que ya usan Precise-lite pueden migrar a loom manteniendo la paridad de puntuaciones verificada frente a onnxruntime.
- **Evaluacion de wake words en entornos de investigacion**: el grafo de ventana completa facilita la puntuacion por lotes de fragmentos de audio de 1,5 segundos para analisis offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la paridad de puntuaciones con onnxruntime sobre el ONNX de origen usando sonopy MFCC, con las diferencias recogidas en `parity.json`.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, aunque no se requiere GPU.
- Opciones de despliegue: runtime `loom-py-rt` con el plugin `ovos-ww-plugin-loom`; tambien puede usarse el grafo de ventana completa de forma aislada.
- Latencia y throughput: no disponibles; el coste por trama es bajo y la puntuacion de ventana completa tiene un coste mayor por salto, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-hey-k9-loom | 2264 | 1,5 s (24000 muestras) | GGUF (loom) | other | Hugging Face |
| Mycroft Precise-lite `hey_k9` (origen) | no disponible | no disponible | ONNX | sin fichero de licencia | OpenVoiceOS/precise-lite-models |
| Otras wake words Precise-lite | no disponible | no disponible | ONNX | sin fichero de licencia | OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y el repositorio de origen no incluye fichero de licencia; es necesario revisar los terminos antes de cualquier uso, especialmente comercial.
- El modelo solo detecta la frase "hey k9"; no es un modelo de lenguaje ni un sistema de reconocimiento de voz general.
- No hay informacion sobre sesgos, tasa de falsos positivos o robustez frente a ruido, acentos o idiomas distintos del entrenamiento.
- La ventana de audio es fija (1,5 s), lo que limita la deteccion a emisiones de la wake word dentro de esa duracion.
- La paridad verificada es con onnxruntime y sonopy MFCC; cambios en la implementacion del MFCC pueden alterar las puntuaciones.
- No se documentan cuantizaciones alternativas ni requisitos de version del runtime loom.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-k9-loom
- Repositorio de origen de los modelos Precise-lite: https://github.com/OpenVoiceOS/precise-lite-models (referenciado en la model card)
- Plugin de OpenVoiceOS: `ovos-ww-plugin-loom` (referenciado en la model card)
