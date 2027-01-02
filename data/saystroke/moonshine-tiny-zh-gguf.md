# Saystroke/moonshine-tiny-zh-gguf

## Resumen

Moonshine Tiny Chinese es un modelo de reconocimiento automático del habla (ASR) en chino mandarín, desarrollado originalmente por UsefulSensors / Moonshine AI y distribuido en formato GGUF por Saystroke para su uso con el runtime transcribe.cpp. Con 27.092.736 parámetros (27M), está diseñado para transcripción de audio en local tras la grabación, con un peso en disco de aproximadamente 35,5 MB en cuantización Q8_0.

El modelo resuelve el problema de la transcripción de voz en chino sin depender de servicios en la nube, lo que resulta relevante para aplicaciones de dictado, notas de voz y procesamiento offline en dispositivos con recursos limitados. Su tamaño reducido permite ejecutarlo en CPU y en GPUs de gama baja, y el formato GGUF facilita su integración en motores de inferencia locales.

Esta ficha se basa exclusivamente en la información pública disponible en Hugging Face; no se han publicado detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks comparativos más allá de una medición de tasa de error de caracteres (CER) del 13,88% en FLEURS zh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento automático del habla; detalles internos no publicados) |
| Parametros totales | 27.092.736 (27M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada) |
| Idiomas soportados | Chino (zh) |
| Licencia | Moonshine AI Community License (uso no comercial; requiere registro y cumplimiento de requisitos para uso comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo (tipo de transformer, capas, mecanismos de atención, etc.) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO). El modelo base es `UsefulSensors/moonshine-tiny-zh`, y la versión aquí descrita es una conversión a GGUF en cuantización Q8_0 realizada por handy-computer y redistribuida sin cambios por Saystroke.

El único dato técnico verificable es que se trata de un modelo de 27M de parámetros orientado a ASR en chino, ejecutable mediante el runtime transcribe.cpp. No se documentan innovaciones técnicas específicas en la información disponible.

## Capacidades

- Reconocimiento automático del habla en chino mandarín (zh).
- Transcripción de audio grabado tras finalizar la grabación (flujo "transcription after recording").
- Inferencia local en el dispositivo mediante transcribe.cpp.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la transcripción ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al chino; no se indica soporte de otros idiomas.

## Casos de uso

- Dictado de notas de voz en chino: el modelo transcribe grabaciones cortas en local, adecuado para aplicaciones de notas personales donde la privacidad y el funcionamiento offline son prioritarios.
- Subtitulado de audios breves en chino: integrado en un pipeline que capture audio y genere transcripciones, aprovechando el bajo consumo de recursos del modelo de 27M.
- Asistentes de voz offline en dispositivos embebidos: su tamaño (35,5 MB en Q8_0) permite desplegarlo en hardware con poca memoria, como Raspberry Pi o móviles, para comandos de voz en chino.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones grabadas en chino en entornos sin conexión.
- Procesamiento por lotes de grabaciones en servidores modestos: al requerir poca VRAM/RAM, puede ejecutarse en CPU para transcribir grandes volúmenes de audio en chino sin coste de API.
- Integración en aplicaciones de mensajería: conversión de mensajes de voz a texto en chino antes de enviarlos, con inferencia local que evita enviar audio a servidores externos.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Valor |
|---|---|---|
| FLEURS zh | Character error rate (CER) | 13,88% |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Saystroke indica que no ha reproducido de forma independiente estas puntuaciones; proceden de mediciones upstream del repositorio de handy-computer.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 35,5 MB para los pesos en Q8_0, más memoria adicional para el motor transcribe.cpp y los buffers de audio (no cuantificada en la información disponible).
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU con unos cientos de MB de memoria libre es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) e incluso en CPU.
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor); no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Tiny Chinese (GGUF, este modelo) | 27M | No disponible | CER 13,88% en FLEURS zh | Moonshine AI Community License (no comercial) | Hugging Face, Saystroke |
| UsefulSensors/moonshine-tiny-zh | 27M | No disponible | No disponible | No disponible | Hugging Face |
| handy-computer/moonshine-tiny-zh-gguf | 27M | No disponible | CER 13,88% en FLEURS zh (origen de la medición) | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de ASR en chino de otros proveedores (por ejemplo, Whisper) en parámetros, contexto o rendimiento dentro de la información proporcionada.

## Limitaciones y advertencias

- Licencia Moonshine AI Community License: uso no comercial; para uso comercial es necesario registrarse y cumplir los requisitos de elegibilidad indicados por Moonshine AI.
- El modelo solo soporta chino (zh); no se documenta cobertura de otros idiomas.
- Riesgo de errores de transcripción: el CER del 13,88% en FLEURS zh implica una tasa notable de caracteres incorrectos, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se han publicado detalles sobre sesgos, composición del dataset ni dominios de entrenamiento, lo que dificulta evaluar su comportamiento en dominios específicos.
- La medición de CER no ha sido reproducida de forma independiente por el distribuidor (Saystroke).
- No se documentan limitaciones de longitud de contexto ni de duración máxima de audio.
- El repositorio indica un tamaño de 0.0 GB en metadatos del Hub y 0 descargas, lo que sugiere un despliegue reciente y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/moonshine-tiny-zh-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
- Conversión GGUF original: https://huggingface.co/handy-computer/moonshine-tiny-zh-gguf/blob/6dbc7db4b3bc8aec307df4302f26f2fc7b30daee/README.md
- Licencia: https://huggingface.co/Saystroke/moonshine-tiny-zh-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-tiny-zh-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Descarga directa GGUF: https://huggingface.co/Saystroke/moonshine-tiny-zh-gguf/resolve/main/moonshine-tiny-zh-Q8_0.gguf?download=true
