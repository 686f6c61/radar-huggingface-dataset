# OpenVoiceOS-Model-Exports/precise-computer-loom

## Resumen

Precise `computer` para loom es un modelo de deteccion de palabra de activacion (wake-word) exportado por OpenVoiceOS-Model-Exports. Se trata de la conversion a formato GGUF para el runtime `loom-py-rt` del modelo Precise-lite `computer`, originalmente publicado en el repositorio OpenVoiceOS/precise-lite-models. No es un modelo de lenguaje: es un clasificador acustico binario que decide si en una ventana de audio se ha pronunciado la palabra "computer".

El modelo se compone de tres grafos GGUF que reproducen el pipeline clasico de Precise: extraccion de caracteristicas MFCC, clasificacion por ventana de frames y una variante de ventana completa. Con 2.264 parametros en total, es un modelo extremadamente pequeno disenado para ejecutarse en tiempo real en hardware modesto, incluidos dispositivos de borde y Raspberry Pi.

Su relevancia es de nicho: sirve a la comunidad OpenVoiceOS para sustituir la dependencia de onnxruntime por el runtime propio `loom-py-rt` en el plugin `ovos-ww-plugin-loom`, manteniendo paridad numerica con el modelo ONNX original. No dispone de benchmarks publicados ni de uso fuera del ecosistema de asistentes de voz de OpenVoiceOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de wake-word Precise-lite (extraccion MFCC + clasificador) |
| Parametros totales | 2.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana de audio de 1,5 s / 24.000 muestras) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en GGUF; no se detallan variantes) |
| Idiomas soportados | no disponible (deteccion de la palabra "computer" en audio) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (`precise_frame.gguf`, `computer_classifier.gguf`, `computer_fullwindow.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Precise-lite de Mycroft: un extractor de caracteristicas que calcula 13 coeficientes MFCC a partir de ventanas de 1.600 muestras de audio, seguido de un clasificador que toma los ultimos 29 frames (29 x 13 valores aplanados) y produce dos logits correspondientes a las clases not-wake y wake. La variante de ventana completa procesa directamente 24.000 muestras (1,5 segundos) y devuelve la misma puntuacion en una sola llamada, con mayor coste por paso.

La exportacion a loom GGUF divide el pipeline en tres grafos independientes para permitir un flujo incremental: se genera un frame por cada 800 muestras nuevas a partir de las ultimas 1.600, y se puntuan los ultimos 29 frames con el clasificador. El autor declara paridad de puntuaciones con onnxruntime sobre el fichero ONNX original usando el MFCC de sonopy, con las diferencias medidas documentadas en `parity.json`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio ni si hubo ajuste fino o data augmentation.

## Capacidades

- Deteccion de palabra de activacion: clasifica audio en las clases not-wake y wake para la palabra "computer".
- Extraccion de caracteristicas MFCC: el grafo `precise_frame.gguf` expone 13 valores MFCC por frame.
- Clasificacion incremental: permite puntuar de forma continua alimentando frames sucesivos al clasificador.
- Clasificacion de ventana completa: `computer_fullwindow.gguf` evalua 1,5 s de audio en una sola llamada.
- Integracion con OpenVoiceOS: consumible desde el plugin `ovos-ww-plugin-loom`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Activacion por voz en asistentes domoticos: el modelo detecta la palabra "computer" en flujos de audio continuo y despierta al asistente, con un coste computacional minimo gracias a sus 2.264 parametros.
- Sustitucion de onnxruntime en OpenVoiceOS: el plugin `ovos-ww-plugin-loom` puede usar estos grafos GGUF en lugar del modelo ONNX, manteniendo las puntuaciones equivalentes segun la paridad declarada.
- Despliegue en dispositivos de borde: por su tamano, cabe en Raspberry Pi y microcontroladores con capacidad de inferencia GGUF, sin necesidad de GPU.
- Procesamiento incremental de audio en streaming: el flujo de un frame cada 800 muestras permite evaluar el audio con baja latencia por paso.
- Evaluacion puntual de clips de audio: la variante de ventana completa permite clasificar un clip de 1,5 s en una sola llamada, util para pruebas y validacion.
- Prototipado de pipelines de wake-word personalizados: sirve como referencia para exportar otros modelos Precise-lite a loom GGUF mediante el script de la carpeta `export/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente declara paridad de puntuaciones con onnxruntime sobre el modelo ONNX original, con diferencias medidas recogidas en `parity.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del modelo (2.264 parametros) la huella es de kilobytes y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: si, aunque no es necesario; tambien en Raspberry Pi y dispositivos de borde.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; integracion mediante `ovos-ww-plugin-loom`.
- Latencia y throughput: no disponibles; el diseno incremental (un frame por cada 800 muestras) esta pensado para baja latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Precise `computer` (loom GGUF) | 2.264 | Audio (1.600 / 24.000 muestras) | GGUF | other | Hugging Face (OpenVoiceOS-Model-Exports) |
| Precise-lite `computer` (ONNX) | no disponible | Audio | ONNX | sin fichero de licencia en origen | OpenVoiceOS/precise-lite-models |
| Otros wake-words Precise-lite | no disponible | Audio | ONNX | sin fichero de licencia en origen | OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la paridad declarada con onnxruntime.

## Limitaciones y advertencias

- Ambito muy restringido: solo detecta la palabra "computer"; no es un modelo de lenguaje ni un ASR general.
- Licencia incierta: el repositorio de origen no incluye fichero de licencia y la model card advierte de revisar sus terminos antes de cualquier uso, incluido el comercial.
- Paridad condicionada: la equivalencia con onnxruntime se declara usando el MFCC de sonopy; otras implementaciones de MFCC pueden producir puntuaciones distintas.
- Sin datos de entrenamiento ni evaluacion publicados: no hay informacion sobre sesgos acusticos, idiomas, acentos ni tasas de falsos positivos y negativos.
- Sin benchmarks: no es posible comparar su precision con otros detectores de wake-word a partir de la informacion disponible.
- Dependencia del runtime loom: requiere `loom-py-rt` o el plugin de OpenVoiceOS; no es directamente usable en frameworks como PyTorch o Transformers.
- Repositorio sin descargas ni likes: ecosistema de mantenimiento muy reducido, con riesgo de falta de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-computer-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Proyecto OpenVoiceOS: https://github.com/OpenVoiceOS
- Plugin de wake-word loom: https://github.com/OpenVoiceOS/ovos-ww-plugin-loom
