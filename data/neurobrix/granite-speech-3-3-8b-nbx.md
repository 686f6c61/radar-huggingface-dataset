# Neurobrix/granite-speech-3.3-8b-nbx

## Resumen

Neurobrix/granite-speech-3.3-8b-nbx es una conversión del modelo IBM granite-speech-3.3-8b al formato y runtime propietarios de Neurobrix (formato NBX, librería `neurobrix`, backend Triton), orientada a inferencia local de un modelo de audio-lenguaje para reconocimiento automático del habla (ASR). El modelo base es un audio-LLM de 8.000 millones de parámetros desarrollado por IBM, y esta variante se publica bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

La relevancia de esta ficha radica en que el repositorio no documenta arquitectura, datos de entrenamiento ni benchmarks propios: la información disponible se limita a metadatos de la model card de Hugging Face (pipeline `automatic-speech-recognition`, tamaño del repo de 51,9 GB, 695 descargas, 0 likes). Cualquier evaluación técnica debe remitirse al modelo base `ibm-granite/granite-speech-3.3-8b` para los detalles de arquitectura y rendimiento, que no se han incluido en la información proporcionada.

El caso de uso principal es el despliegue local de transcripción y comprensión de audio con un runtime alternativo basado en Triton, sin salir del ecosistema Neurobrix. Al tratarse de una conversión de pesos y no de un modelo entrenado desde cero, sus capacidades heredan las del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: audio-LLM granite-speech-3.3-8b de IBM) |
| Parámetros totales | 8B (según el identificador del modelo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (formato NBX; el repo ocupa 51,9 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | NBX (runtime Neurobrix, backend Triton); no se indica disponibilidad de safetensors/GGUF en este repo |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) en la información proporcionada. El modelo es una conversión de pesos de `ibm-granite/granite-speech-3.3-8b`, por lo que la arquitectura subyacente corresponde a la del modelo base de IBM, no documentada aquí.

El elemento diferencial de esta variante es el runtime: la librería `neurobrix` con backend Triton y formato de pesos NBX, orientado a inferencia local. No se detallan innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR), según el pipeline declarado `automatic-speech-recognition`.
- Procesamiento de audio en un modelo de lenguaje multimodal (audio-LLM), por herencia del modelo base.
- Generación de texto condicionada a entrada de audio (transcripción y respuestas sobre el contenido de audio, presumiblemente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas figura como no disponible).
- Modo de razonamiento (etiquetas think), visión o audio adicional: no disponible en la información proporcionada.

## Casos de uso

- Transcripción local de reuniones y llamadas: el modelo puede procesar audio en un despliegue local con backend Triton, evitando el envío de grabaciones a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado y generación de actas: al ser un audio-LLM, puede transcribir y resumir el contenido de audio en un solo paso, integrándose en pipelines de post-procesado de vídeo o podcast.
- Integración en pipelines de datos para entrenamiento: transcripción masiva de corpus de audio en infraestructura propia, aprovechando el formato NBX y el runtime Neurobrix para estandarizar el despliegue.
- Asistentes de voz en aplicaciones de escritorio: el modelo puede ejecutarse en local para dictado o comandos por voz, siempre que el hardware cumpla los requisitos del modelo de 8B (no detallados aquí).
- Evaluación comparativa de runtimes: este repo sirve para medir el rendimiento de Triton/Neurobrix frente a vLLM, llama.cpp u otras alternativas sobre el mismo modelo base, en tareas de ASR.
- Investigación en modelos de audio-lenguaje: punto de partida para fine-tuning o experimentación con el modelo base de IBM en un formato de pesos alternativo, sujeto a la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por el tamaño del repo (51,9 GB), el despliegue en precisión completa requeriría del orden de 16-20 GB de VRAM para un modelo de 8B, pero este dato no está confirmado en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Neurobrix con backend Triton (según los tags del repo). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/granite-speech-3.3-8b-nbx | 8B | No disponible | Apache 2.0 | Gated en Hugging Face, formato NBX |
| ibm-granite/granite-speech-3.3-8b (modelo base) | 8B | No disponible | No disponible en esta ficha | Hugging Face (modelo original de IBM) |
| Otras alternativas de audio-LLM de ~8B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear automatizaciones y pipelines de CI.
- Formato propietario NBX y dependencia de la librería `neurobrix` con backend Triton: no hay evidencia de compatibilidad con ecosistemas estándar (transformers, vLLM, llama.cpp), lo que limita la portabilidad.
- Tamaño del repositorio de 51,9 GB: implica requisitos de almacenamiento y ancho de banda considerables; no se especifica qué precisión o cuantización contiene.
- Sin información sobre idiomas soportados: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Sin benchmarks publicados en esta ficha: el rendimiento real en ASR no está verificado aquí; debe consultarse la documentación del modelo base de IBM.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser una conversión de pesos, hereda los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones del acceso gated y los términos del modelo base de IBM.
- Fecha de creación futura en los metadatos (2026-11-13): conviene verificar la vigencia y el mantenimiento del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/granite-speech-3.3-8b-nbx
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-3.3-8b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
