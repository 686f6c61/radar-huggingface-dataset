# voicing-ai/Ear-2

## Resumen

Voicing Ear 2 es el componente de reconocimiento automatico del habla (ASR) de la pila de voz de Voicing AI, disenado especificamente para alimentar sistemas conversacionales en tiempo real. El modelo se presenta como la pieza de transcripcion de un stack orientado a agentes de voz, centros de contacto y asistentes conversacionales, priorizando latencia baja y calidad de transcripcion final sobre otras metricas.

El repositorio de Hugging Face no contiene pesos ni checkpoints descargables: se trata de una "documentacion preview" en la que el autor describe el marco de evaluacion y publica resultados de referencia, pero no la arquitectura, los datos de entrenamiento ni la licencia. Esta ficha se basa unicamente en esa documentacion, por lo que muchos parametros tecnicos figuran como "no disponible".

La relevancia actual del modelo radica en su propuesta de evaluacion para ASR en streaming: mide WER final, WER parcial, tiempo hasta transcripcion final y tiempo hasta el primer parcial, con comparaciones frente a sistemas comerciales como ElevenLabs Scribe v3 Live, AssemblyAI 3.7 RT Agent, Deepgram Flux o Zoom Scribe. No obstante, los propios resultados publicados corresponden a configuraciones de referencia de terceros y no a mediciones del despliegue propio de Ear 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no incluye artefactos del modelo) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo (transformer, convolucional, híbrido u otra), ni el numero de parametros, ni la composicion del dataset de entrenamiento. Tampoco se documenta si hubo entrenamiento con RLHF, DPO u otras tecnicas de ajuste, ni innovaciones como decodificacion especulativa o atencion lineal.

Lo unico que se indica es que el modelo esta pensado para operar en modo streaming, con transcripciones parciales y finales, y que su evaluacion se organiza en torno a cuatro ejes: WER final, WER parcial, tiempo hasta transcripcion final y tiempo hasta el primer parcial, ademas de robustez por idioma, acento, ruido y dominio. La seccion de release information del autor afirma que la arquitectura, los datos de entrenamiento y los idiomas se documentaran cuando se apruebe su publicacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) para turnos de agentes de voz interactivos.
- Transcripcion en streaming, con transcripciones parciales intermedias y transcripcion final.
- Procesamiento de voz para centros de contacto.
- Entrada de voz para asistentes conversacionales.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio generativo ni modo thinking.
- El soporte multilingue no esta confirmado: la model card menciona robustez "por idioma" como criterio de evaluacion, pero no enumera idiomas.

## Casos de uso

- Agentes de voz en tiempo real: el modelo esta disenado para transcribir cada turno del usuario con baja latencia hasta la transcripcion final, lo que permite que el agente responda sin esperas perceptibles en conversaciones telefonicas o por voz.
- Centros de contacto: transcripcion de llamadas entrantes para enrutamiento automatico, busqueda de intencion y generacion de resumenes posteriores a la llamada.
- Asistentes conversacionales integrados en apps: conversion de voz a texto como primer paso de un pipeline de NLU, con transcripciones parciales para mostrar feedback en pantalla mientras el usuario habla.
- Subtitulado en vivo de reuniones o sesiones: el modo streaming con transcripciones parciales permite mostrar texto segun se habla, aunque el autor advierte que la precision varia con ruido y solapamiento de hablantes.
- Automatizacion de notas clinicas o de atencion al cliente: transcripcion de conversaciones para su posterior analisis, con validacion obligatoria de entidades criticas (numeros de cuenta, nombres) antes de actuar.
- Integracion en el stack Voicing AI: el modelo se plantea como componente interno de la plataforma del autor, por lo que su uso practico queda supeditado a la API y las instrucciones de despliegue que se publiquen con la release.

## Benchmarks y rendimiento

Los datos publicados corresponden a un snapshot de streaming de Artificial Analysis (informe de diciembre de 2026, via AssemblyAI). El propio autor advierte que las puntuaciones resaltadas son resultados de configuraciones de referencia publicadas y no mediciones del despliegue de Ear 2.

WER final en streaming (%):

| Configuracion de referencia | Score |
|---|---:|
| Zoom Scribe V2.1 Pro Live | 2,44 |
| ElevenLabs Scribe v3 Live | 2,86 |
| Ear 2 reference configuration | 3,06 |
| AssemblyAI 3.7 RT Agent | 3,22 |
| Soniox v5 Real-Time | 4,5 |
| Deepgram Flux | 7,36 |

Tiempo hasta transcripcion final (ms):

| Configuracion de referencia | Score |
|---|---:|
| ElevenLabs Scribe v3 Live | 81 |
| AssemblyAI 3.7 RT Agent | 101 |
| Ear 2 reference configuration | 163 |
| Grok Voice Transcribe 2.0 | 490 |
| Zoom Scribe V2.1 Pro Live | 660 |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco se detallan los datasets, la normalizacion ni las condiciones de medicion de los resultados anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.): no disponible; el repositorio no incluye checkpoints ni endpoint de inferencia.
- Latencia y throughput: el unico dato publicado es el tiempo hasta transcripcion final de la configuracion de referencia (163 ms), que no equivale a una medicion del modelo desplegado.

## Comparativa con modelos similares

| Modelo | Tipo | WER final streaming (%) | Tiempo a transcripcion final (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Voicing Ear 2 | ASR streaming | 3,06 (referencia) | 163 (referencia) | no disponible | Solo documentacion, sin pesos |
| ElevenLabs Scribe v3 Live | ASR streaming comercial | 2,86 | 81 | propietaria | API comercial |
| AssemblyAI 3.7 RT Agent | ASR streaming comercial | 3,22 | 101 | propietaria | API comercial |
| Deepgram Flux | ASR streaming comercial | 7,36 | no disponible | propietaria | API comercial |

Los datos de los competidores proceden del mismo informe de referencia citado por el autor; no se dispone de comparaciones independientes ni de especificaciones de parametros o contexto para ninguno de ellos.

## Limitaciones y advertencias

- El repositorio no contiene pesos, checkpoints ni endpoint de inferencia: es imposible evaluar o desplegar el modelo a partir de esta publicacion.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido.
- No se detallan arquitectura, parametros, datos de entrenamiento ni idiomas soportados.
- Los resultados de benchmarks publicados son de configuraciones de referencia de terceros, no mediciones del modelo; el autor lo advierte explicitamente.
- La precision varia con la calidad de grabacion, acentos, hablantes solapados, ruido de fondo y vocabulario especializado.
- Riesgo de errores en entidades criticas (numeros de cuenta, nombres): el autor recomienda validarlas antes de cualquier accion posterior.
- Requiere consentimiento adecuado para el procesamiento de audio.
- No hay informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion en la transcripcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voicing-ai/Ear-2
- Perfil de la organizacion: https://huggingface.co/voicing-ai
- Informe de referencia citado: Artificial Analysis streaming snapshot via AssemblyAI, diciembre de 2026 (no se proporciona URL directa en la model card).
