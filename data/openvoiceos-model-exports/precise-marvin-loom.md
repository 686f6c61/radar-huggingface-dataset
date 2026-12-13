# OpenVoiceOS-Model-Exports/precise-marvin-loom

## Resumen

Precise `marvin` para loom es un modelo de deteccion de palabra de activacion (wake word) exportado por OpenVoiceOS-Model-Exports. No se trata de un modelo de lenguaje generativo, sino de un clasificador binario de audio que distingue entre "no activacion" y "activacion" para la palabra clave `marvin`. El modelo original proviene de la familia Precise-lite de Mycroft, alojada en el repositorio OpenVoiceOS/precise-lite-models, y aqui se redistribuye convertido a grafos GGUF para el runtime `loom-py-rt`.

El paquete incluye tres grafos GGUF que dividen el pipeline de inferencia: un extractor de caracteristicas MFCC (`precise_frame.gguf`), un clasificador sobre ventanas de frames (`marvin_classifier.gguf`) y un grafo de ventana completa (`marvin_fullwindow.gguf`) que realiza la clasificacion de extremo a extremo en una sola llamada. Esta modularidad permite integrar el modelo en el plugin `ovos-ww-plugin-loom` con un coste por paso (hop) reducido.

El modelo es extremadamente pequeno: el dato de parametros en safetensors indica 2264 parametros, coherente con un clasificador ligero disenado para ejecutarse en tiempo real en dispositivos de bajos recursos. Su relevancia radica en el ecosistema OpenVoiceOS: permite deteccion de wake word local, sin dependencia de la nube, sobre el runtime loom. No hay informacion sobre arquitectura de red, datos de entrenamiento ni benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio sobre caracteristicas MFCC; grafos GGUF para loom) |
| Parametros totales | 2264 (dato de safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana de audio de 1,5 s / 24000 muestras; clasificador sobre 29 frames) |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; no se detallan variantes) |
| Idiomas soportados | no disponible (deteccion de una palabra clave concreta, independiente de idioma) |
| Licencia | other (el repositorio de origen no tiene fichero de licencia; verificar terminos) |
| Formato de pesos | GGUF (grafos loom) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de la red neuronal subyacente (capas, tipo de capas, funciones de activacion) en la informacion proporcionada. Por la naturaleza del modelo (Precise-lite de Mycroft) y el pipeline descrito, se trata de un clasificador binario que opera sobre caracteristicas MFCC extraidas de audio. El grafo `precise_frame.gguf` toma 1600 muestras float y produce 13 valores MFCC (`m.embed`); el clasificador `marvin_classifier.gguf` toma los ultimos 29 frames de 13 coeficientes (aplanados) y devuelve la probabilidad `[not-wake, wake]`. El grafo de ventana completa `marvin_fullwindow.gguf` procesa 24000 muestras (1,5 s) en una sola llamada.

El proceso de inferencia recomendado consiste en generar un frame por cada 800 muestras nuevas a partir de las ultimas 1600 muestras, y puntuar los ultimos 29 frames con el clasificador. El grafo de ventana completa produce la misma puntuacion en una unica llamada, con mayor coste por hop. No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF/DPO (no aplica a este tipo de modelo). La model card indica que las puntuaciones coinciden con onnxruntime sobre el fichero ONNX original usando el MFCC de sonopy, y que `parity.json` recoge las diferencias medidas.

## Capacidades

- Deteccion de palabra de activacion binaria para la palabra clave `marvin`.
- Extraccion de caracteristicas MFCC a partir de audio PCM float (1600 muestras por frame).
- Clasificacion sobre ventanas de 29 frames consecutivos.
- Clasificacion de extremo a extremo sobre ventanas de 1,5 s (24000 muestras) mediante el grafo de ventana completa.
- Integracion con el plugin `ovos-ww-plugin-loom` mediante los grafos divididos.
- Paridad verificada con onnxruntime sobre el modelo ONNX de origen.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling (no es un modelo de lenguaje).

## Casos de uso

- Deteccion de wake word local en asistentes de voz: el modelo permite activar un asistente al pronunciar `marvin` sin enviar audio a la nube, usando el grafo de ventana completa o los grafos divididos segun el presupuesto de computo.
- Integracion en OpenVoiceOS: el plugin `ovos-ww-plugin-loom` consume los grafos divididos para deteccion continua en tiempo real con bajo coste por hop.
- Dispositivos embebidos de bajos recursos: con 2264 parametros y formato GGUF, el clasificador puede ejecutarse en hardware limitado (Raspberry Pi, microcontroladores con runtime loom) donde un modelo mayor no cabria.
- Sustitucion de onnxruntime por loom: equipos que ya usan el runtime loom pueden desplegar este modelo con paridad de puntuaciones respecto al ONNX original, segun la model card.
- Prototipado de pipelines de audio: los tres grafos separados permiten experimentar con extraccion de caracteristicas y clasificacion por etapas sin reentrenar.
- Verificacion de paridad en migraciones: `parity.json` y los grafos permiten validar que una migracion de onnxruntime a loom no altera las puntuaciones de deteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta paridad de puntuaciones con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`. No se proporcionan tasas de acierto, falsos positivos, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano (2264 parametros) el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte del runtime loom es suficiente. Para despliegue en servidor, una GPU de gama baja basta.
- Cabe en GPU consumer: si, con margen amplio; tambien es viable en CPU y en dispositivos embebidos.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; plugin `ovos-ww-plugin-loom` para OpenVoiceOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card indica que el grafo de ventana completa tiene mayor coste por hop que los grafos divididos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de wake word Precise-lite) con datos de parametros, contexto, rendimiento o licencia que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia `other`: el repositorio de origen (OpenVoiceOS/precise-lite-models) no tiene fichero de licencia; es necesario verificar los terminos antes de cualquier uso, incluido el comercial.
- Modelo de dominio muy especifico: solo detecta la palabra clave `marvin`; no es reutilizable para otras palabras sin reentrenamiento.
- Sin datos de entrenamiento publicados: no se puede evaluar sesgo, cobertura de acentos, ruido de fondo ni condiciones acusticas adversas.
- Riesgo de falsos positivos y negativos inherente a un clasificador binario de wake word; no se publican tasas de error.
- Dependencia del runtime loom y del pipeline MFCC concreto (sonopy); cambios en la extraccion de caracteristicas pueden romper la paridad.
- Sin soporte multilingue declarado ni informacion sobre rendimiento en idiomas distintos del usado en el entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy nicho, con soporte comunitario limitado.
- No apto para tareas de generacion, razonamiento o vision; su uso fuera de la deteccion de wake word no esta contemplado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-marvin-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Plugin de OpenVoiceOS: `ovos-ww-plugin-loom` (referenciado en la model card; no se proporciona URL directa)
