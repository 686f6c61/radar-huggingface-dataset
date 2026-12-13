# OpenVoiceOS-Model-Exports/precise-athena-en-0-3-0-20190801-eltocino-loom

## Resumen

`precise-athena-en-0-3-0-20190801-eltocino-loom` es un modelo de deteccion de palabra de activacion (wake word) exportado a formato GGUF para su uso con el runtime `loom-py-rt` del proyecto OpenVoiceOS. No se trata de un modelo de lenguaje generativo, sino de un clasificador binario de audio que distingue entre la palabra de activacion "athena" y el resto de senal de voz, derivado del modelo original `athena-en-0.3.0-20190801-eltocino` del repositorio `OpenVoiceOS/precise-lite-models`.

El modelo procede de la familia Precise-lite de Mycroft, un diseno ligero pensado para ejecutarse en dispositivos de borde (Raspberry Pi, asistentes de voz embebidos) con un coste computacional minimo. La exportacion a GGUF permite integrarlo en el ecosistema loom, que proporciona grafos optimizados para inferencia local. Con solo 2264 parametros, el modelo es extremadamente pequeno y su funcion es puramente discriminativa: clasificar ventanas de audio como activacion o no activacion.

Su relevancia es practica para desarrolladores que construyen asistentes de voz con OpenVoiceOS y necesitan un detector de wake word local, sin dependencias de servicios en la nube. La model card advierte que el repositorio de origen no incluye fichero de licencia, por lo que es necesario verificar los terminos antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera tipo Precise-lite (clasificador de audio sobre caracteristicas MFCC) |
| Parametros totales | 2264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana de audio de 1,5 s, 24000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (los grafos GGUF se distribuyen tal cual) |
| Idiomas soportados | ingles (wake word "athena") |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) |
| Entrada | 1600 muestras float (frame) / 24000 muestras float (ventana completa) |
| Salida | vector [not-wake, wake] |
| Frecuencia de muestreo | 16 kHz (implicita en los 1600/24000 muestras) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario que opera sobre caracteristicas MFCC extraidas del audio. La exportacion a loom divide el pipeline en tres grafos GGUF: un extractor de caracteristicas (`precise_frame.gguf`) que toma 1600 muestras float y produce 13 valores MFCC en `m.embed`; un clasificador (`athena-en-0.3.0-20190801-eltocino_classifier.gguf`) que recibe las ultimas 29 tramas de 13 coeficientes aplanadas y emite la puntuacion [not-wake, wake] en `m.speech2class.infer`; y un grafo de ventana completa (`athena-en-0.3.0-20190801-eltocino_fullwindow.gguf`) que procesa 24000 muestras (1,5 s) en una sola llamada.

El flujo de inferencia recomendado consiste en generar una trama por cada 800 muestras nuevas a partir de las ultimas 1600 muestras, y puntuar las ultimas 29 tramas con el clasificador. El grafo de ventana completa ofrece la misma puntuacion en una unica llamada, con mayor coste por salto. La model card indica paridad de puntuaciones con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, con diferencias medidas documentadas en `parity.json`. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de ajuste.

## Capacidades

- Deteccion de palabra de activacion binaria para la palabra "athena" en audio en ingles.
- Extraccion de caracteristicas MFCC (13 coeficientes) a partir de audio PCM float.
- Clasificacion por tramas con agregacion sobre ventanas de 29 tramas.
- Clasificacion de ventana completa de 1,5 s en una sola llamada.
- Integracion con el plugin `ovos-ww-plugin-loom` para asistentes OpenVoiceOS.
- Ejecucion local en dispositivos de borde gracias a su tamano minimo (2264 parametros).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Asistentes de voz embebidos: detectar la palabra "athena" en tiempo real en dispositivos como Raspberry Pi, usando los grafos divididos para minimizar el coste por trama.
- Activacion local sin nube: sustituir servicios de wake word en linea por inferencia local con GGUF y el runtime loom, reduciendo latencia y dependencias externas.
- Integracion en OpenVoiceOS: conectar el modelo mediante `ovos-ww-plugin-loom` para habilitar la activacion por voz en instalaciones existentes del asistente.
- Sistemas de domotica por voz: activar rutinas del hogar al pronunciar la palabra clave, con un consumo de recursos despreciable en hardware de bajo coste.
- Prototipado de pipelines de audio: usar los grafos de extraccion MFCC y clasificacion como bloques reutilizables en experimentos de procesamiento de voz.
- Evaluacion de paridad de runtimes: comparar las puntuaciones del modelo en loom frente a onnxruntime usando `parity.json` como referencia para validar exportaciones.
- Deteccion en dispositivos con restricciones de memoria: el modelo completo ocupa practicamente nada, adecuado para MCUs o SBCs con RAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta paridad de puntuaciones con onnxruntime sobre el ONNX de origen usando el MFCC de sonopy, con las diferencias medidas en `parity.json`, pero no ofrece metricas de precision, recall ni tasa de falsos positivos.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo tiene 2264 parametros y el repo ocupa 0,0 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Despliegue mediante el runtime `loom-py-rt` y los grafos GGUF incluidos.
- Alternativa de referencia: onnxruntime con el ONNX de origen y MFCC de sonopy.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que el grafo de ventana completa tiene mayor coste por salto que los grafos divididos.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-athena-en-0-3-0-20190801-eltocino-loom | 2264 | Clasificador wake word | GGUF (loom) | other | Hugging Face |
| athena-en-0.3.0-20190801-eltocino (original) | no disponible | Clasificador wake word | ONNX | sin fichero de licencia | OpenVoiceOS/precise-lite-models |
| Otros modelos Precise-lite | no disponible | Clasificador wake word | varios | no disponible | OpenVoiceOS |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico para la palabra "athena" en ingles; no detecta otras palabras ni otros idiomas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- La licencia figura como "other" y el repositorio de origen no incluye fichero de licencia; es imprescindible verificar los terminos antes de un uso comercial.
- Riesgo de falsos positivos y negativos inherente a cualquier detector de wake word; no se han publicado metricas de precision o recall.
- Depende del runtime loom (`loom-py-rt`) y de los grafos GGUF; no es directamente portable a otros frameworks sin conversion.
- La frecuencia de muestreo y el formato de entrada (float, 16 kHz) deben respetarse para obtener puntuaciones validas.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni condiciones acusticas de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-athena-en-0-3-0-20190801-eltocino-loom
- Repositorio de modelos de origen: OpenVoiceOS/precise-lite-models (referenciado en la model card)
- Plugin de integracion: `ovos-ww-plugin-loom` (referenciado en la model card)
- Runtime: `loom-py-rt` (referenciado en la model card)
- Proyecto Precise de Mycroft: no disponible en la informacion proporcionada
