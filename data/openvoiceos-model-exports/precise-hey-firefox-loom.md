# OpenVoiceOS-Model-Exports/precise-hey-firefox-loom

## Resumen

`precise-hey-firefox-loom` es un modelo de detección de palabra de activación (wake word) para el término "hey firefox", exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Lo publica la organización OpenVoiceOS-Model-Exports y deriva del modelo Precise-lite `hey_firefox` original de OpenVoiceOS/precise-lite-models. No es un modelo de lenguaje generativo: es un clasificador binario de audio que distingue entre "no activación" y "activación" a partir de muestras de voz.

El modelo es muy pequeño (2264 parámetros totales según los safetensors del repo) y está pensado para ejecutarse de forma local y con muy baja latencia en dispositivos de borde, como asistentes de voz domésticos. Su función es alimentar el plugin `ovos-ww-plugin-loom` del ecosistema OpenVoiceOS, sustituyendo la ruta ONNX original por grafos GGUF optimizados para el runtime loom.

La relevancia actual es acotada: se trata de un artefacto de exportación de infraestructura más que de un modelo novedoso. Resulta útil para desarrolladores que ya trabajan con OpenVoiceOS o con detección de wake word embebida y quieren ejecutar el clasificador con loom en lugar de onnxruntime, con paridad de puntuaciones verificada frente al fichero ONNX de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de audio (Precise-lite), exportada como grafos GGUF para loom |
| Parametros totales | 2264 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24000 muestras (1,5 s) para el grafo full-window y 29 frames x 13 coeficientes MFCC para el clasificador |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (depende del término de activación "hey firefox", en inglés) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia; hay que revisar sus términos antes de usar) |
| Formato de pesos | GGUF (tres grafos: `precise_frame.gguf`, `hey_firefox_classifier.gguf`, `hey_firefox_fullwindow.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Precise-lite de Mycroft, un clasificador de audio ligero que opera sobre características MFCC. La exportación a loom se divide en tres grafos: un extractor de características (`precise_frame.gguf`) que recibe 1600 muestras float y devuelve 13 valores MFCC en `m.embed`; un clasificador (`hey_firefox_classifier.gguf`) que recibe los últimos 29 frames x 13 coeficientes en formato plano y devuelve la tupla [not-wake, wake] en `m.speech2class.infer`; y un grafo full-window (`hey_firefox_fullwindow.gguf`) que recibe 24000 muestras (1,5 s) float y devuelve directamente la clasificación.

El flujo de uso recomendado consiste en generar un frame por cada 800 muestras nuevas a partir de las últimas 1600 muestras, y puntuar los últimos 29 frames con el clasificador. El grafo full-window produce la misma puntuación en una sola llamada, a mayor coste por salto. El plugin `ovos-ww-plugin-loom` emplea los grafos divididos. No se dispone de información sobre el dataset de entrenamiento, número de tokens o técnicas de ajuste, al tratarse de un modelo de audio y no de lenguaje. La exportación incluye un fichero `parity.json` con las diferencias medidas y una carpeta `export/` con el script extractor; las puntuaciones coinciden con onnxruntime sobre el ONNX de origen usando el MFCC de sonopy.

## Capacidades

- Detección de palabra de activación binaria para el término "hey firefox".
- Extracción de características MFCC (13 coeficientes) a partir de ventanas de 1600 muestras.
- Clasificación por ventana deslizante de 29 frames con el grafo dividido.
- Clasificación de ventana completa de 1,5 s en una sola llamada.
- Ejecución local de baja latencia mediante el runtime loom (`loom-py-rt`).
- Integración con el plugin `ovos-ww-plugin-loom` de OpenVoiceOS.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Asistentes de voz domésticos: activar el asistente al pronunciar "hey firefox", usando el grafo dividido para mantener baja la latencia por frame en dispositivos con recursos limitados.
- Sustitución de onnxruntime por loom: migrar un pipeline de wake word existente a `loom-py-rt` manteniendo las puntuaciones, gracias a la paridad verificada en `parity.json`.
- Dispositivos de borde y microcontroladores: el tamaño de 2264 parámetros y el formato GGUF permiten ejecutar el clasificador en hardware embebido sin acelerador dedicado.
- Prototipado de pipelines de audio: usar el grafo full-window para validar rápidamente el comportamiento del clasificador sobre grabaciones de 1,5 s antes de pasar a la ruta dividida.
- Integración en OpenVoiceOS: desplegar el plugin `ovos-ww-plugin-loom` con este modelo como dependencia para habilitar la activación por voz en el ecosistema.
- Evaluación comparativa de runtimes: medir coste por salto y precisión entre el grafo dividido y el full-window para elegir la configuración adecuada en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es la paridad de puntuaciones con onnxruntime sobre el ONNX de origen usando el MFCC de sonopy, recogida en `parity.json`.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del modelo (2264 parámetros) la huella de memoria es mínima y previsiblemente cabe en CPU.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución local en CPU o dispositivos embebidos.
- Cabe en GPU de consumo: sí, con margen amplio, aunque no se documentan requisitos específicos.
- Opciones de despliegue: runtime loom (`loom-py-rt`) y el plugin `ovos-ww-plugin-loom`; no se documentan otras rutas de despliegue.
- Latencia y throughput: no disponibles; la model card solo indica que el grafo full-window tiene mayor coste por salto que la ruta dividida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-hey-firefox-loom | Clasificador wake word (Precise-lite) | 2264 | GGUF (loom) | other | Hugging Face, OpenVoiceOS-Model-Exports |
| precise-lite `hey_firefox` (origen) | Clasificador wake word (Precise-lite) | no disponible | ONNX | sin fichero de licencia en el repo de origen | OpenVoiceOS/precise-lite-models |
| Modelos Precise de Mycroft | Clasificador wake word | no disponible | varios | no disponible | repositorios de Mycroft |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin fichero de licencia en el repositorio de origen: es imprescindible revisar los términos de OpenVoiceOS/precise-lite-models antes de cualquier uso, incluido el comercial.
- Modelo especializado en un único término de activación ("hey firefox"); no generaliza a otras frases sin reentrenar o exportar otro modelo.
- Idioma no declarado; el término de activación es en inglés y no se documenta soporte multilingüe.
- Riesgo de falsos positivos y falsos negativos inherente a los clasificadores de wake word; no se publican tasas de error.
- Sin datos de sesgos, robustez ante ruido o acentos; conviene validar en el dominio de despliegue concreto.
- Artefacto de exportación con 0 descargas y 0 likes en el momento de la consulta; ecosistema y mantenimiento limitados.
- Dependencia del runtime loom y del plugin `ovos-ww-plugin-loom`; no se documentan alternativas de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-firefox-loom
- Repositorio de modelos de origen: OpenVoiceOS/precise-lite-models (referenciado en la model card)
- Plugin de OpenVoiceOS: `ovos-ww-plugin-loom` (referenciado en la model card)
