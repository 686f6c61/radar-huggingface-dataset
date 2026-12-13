# OpenVoiceOS-Model-Exports/precise-eyordenador-es-0-2-0-20190815-eltocino-loom

## Resumen

El modelo `precise-eyordenador-es-0-2-0-20190815-eltocino-loom` es una exportación al formato GGUF del detector de palabra de activación (wake word) Mycroft Precise-lite `eyordenador-es-0.2.0-20190815-eltocino`, originalmente publicado en el repositorio OpenVoiceOS/precise-lite-models. No se trata de un modelo de lenguaje generativo, sino de un clasificador binario de audio que distingue entre la frase de activación "ey ordenador" y cualquier otro sonido. La exportación la mantiene el proyecto OpenVoiceOS-Model-Exports para su uso con el runtime `loom-py-rt` y el plugin `ovos-ww-plugin-loom`.

El modelo es extremadamente pequeño: 2264 parámetros en total, según los datos de safetensors del repositorio. Está diseñado para ejecutarse en entornos con recursos muy limitados, como asistentes de voz embebidos, Raspberry Pi o dispositivos IoT. Su función es la detección local y de baja latencia de la frase de activación, sin depender de servicios en la nube.

La relevancia de esta ficha es acotada: se trata de un artefacto de infraestructura para asistentes de voz de código abierto, no de un modelo de propósito general. La información disponible es escasa y proviene casi exclusivamente de la model card del autor, por lo que muchos campos de especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera Precise-lite (clasificador de audio); grafo GGUF para loom |
| Parametros totales | 2264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1,5 s (24000 muestras) para el grafo fullwindow, 29 frames x 13 coeficientes MFCC para el clasificador |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la frase de activación es en castellano: "ey ordenador") |
| Licencia | other (el repositorio de origen no tiene fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio Precise-lite, una arquitectura ligera de detección de palabras de activación desarrollada en el ecosistema Mycroft. La exportación a loom se divide en tres grafos GGUF: un extractor de características (`precise_frame.gguf`) que toma 1600 muestras float y produce 13 valores MFCC; un clasificador (`..._classifier.gguf`) que toma los últimos 29 frames de 13 coeficientes MFCC en formato plano y devuelve las puntuaciones [not-wake, wake]; y un grafo de ventana completa (`..._fullwindow.gguf`) que toma 24000 muestras (1,5 s) y devuelve directamente las puntuaciones.

El flujo de inferencia recomendado consiste en generar un frame por cada 800 muestras nuevas a partir de las últimas 1600 muestras, y puntuar los últimos 29 frames con el clasificador. El grafo de ventana completa ofrece la misma puntuación en una sola llamada, con mayor coste por salto. El plugin `ovos-ww-plugin-loom` utiliza los grafos divididos.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre si hubo ajuste fino con RLHF o DPO. La model card indica que las puntuaciones coinciden con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, y que `parity.json` recoge las diferencias medidas. La carpeta `export/` contiene el script de extracción.

## Capacidades

- Detección de palabra de activación: clasifica audio en dos clases, [not-wake, wake], para la frase "ey ordenador".
- Extracción de características MFCC: el grafo `precise_frame.gguf` calcula 13 coeficientes MFCC a partir de 1600 muestras float.
- Inferencia en dos modos: por frames (clasificador sobre 29 frames) o ventana completa (24000 muestras en una sola llamada).
- Integración con el ecosistema OpenVoiceOS: funciona con `loom-py-rt` y el plugin `ovos-ww-plugin-loom`.
- Ejecución local de baja latencia: pensado para dispositivos con recursos limitados.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Asistentes de voz embebidos: el modelo detecta la frase "ey ordenador" en tiempo real sobre audio continuo, con un coste computacional mínimo gracias a sus 2264 parámetros, lo que permite ejecutarlo en dispositivos como Raspberry Pi.
- Activación por voz en domótica: integrado en un asistente local, permite activar rutinas del hogar sin enviar audio a la nube, reduciendo la latencia y preservando la privacidad.
- Sustitución de motores de wake word propietarios: al estar exportado a GGUF y ser compatible con `loom-py-rt`, se puede desplegar en pipelines de OpenVoiceOS que ya usan el runtime loom.
- Prototipado de interfaces de voz: su tamaño reducido y su formato GGUF facilitan la experimentación en entornos de desarrollo con recursos escasos.
- Detección de frase en aplicaciones de accesibilidad: permite activar funciones de un dispositivo mediante voz para usuarios con movilidad reducida, con procesamiento totalmente local.
- Evaluación de paridad de exportaciones: el repositorio incluye `parity.json` y el script de extracción, lo que lo hace útil como referencia para validar exportaciones GGUF frente al ONNX original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que las puntuaciones coinciden con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del modelo (2264 parámetros) es previsible que quepa en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible; no se han publicado requisitos oficiales.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño ínfimo del modelo, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: runtime `loom-py-rt` y plugin `ovos-ww-plugin-loom`; el formato GGUF sugiere compatibilidad con herramientas del ecosistema GGUF, aunque no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-eyordenador-es-0-2-0-20190815-eltocino-loom | 2264 | ventana de 1,5 s de audio | wake word | other | Hugging Face |
| Mycroft Precise-lite (modelo original) | no disponible | no disponible | wake word | no disponible | OpenVoiceOS/precise-lite-models |
| Otros detectores de wake word (p. ej. Porcupine, Snowboy) | no disponible | no disponible | wake word | propietaria o comunitaria | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": el repositorio de origen no incluye fichero de licencia, por lo que deben verificarse los términos antes de cualquier uso, especialmente comercial.
- Sesgos conocidos: no disponibles; al ser un clasificador de audio, puede verse afectado por acentos, ruido ambiental y variaciones de pronunciación de la frase de activación.
- Riesgo de falsos positivos y falsos negativos: inherente a cualquier detector de wake word; no se han publicado tasas de error.
- Limitación de idioma: la frase de activación es en castellano ("ey ordenador"); no se documenta soporte para otras frases.
- Limitación de contexto: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional.
- Caveats para producción: la información publicada es muy escasa (sin benchmarks, sin requisitos de hardware, sin licencia clara), lo que dificulta una evaluación rigurosa antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-eyordenador-es-0-2-0-20190815-eltocino-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Mycroft Precise (proyecto original): no disponible en la información proporcionada
- Runtime loom: no disponible en la información proporcionada
