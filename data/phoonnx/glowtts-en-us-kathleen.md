# Phoonnx/glowtts-en-us-kathleen

## Resumen

glowtts-en-us-kathleen es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, originalmente desarrollado por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx para su uso con su biblioteca de inferencia ONNX. El modelo genera espectrogramas a partir de fonemas IPA procesados por el fonemizador gruut, que posteriormente son convertidos a audio mediante el vocoder HiFi-GAN multi-VCTK small. Se trata, por tanto, de un sistema TTS en dos etapas con una voz femenina concreta identificada como "kathleen" para ingles estadounidense.

El modelo no es un modelo de lenguaje ni un transformer autoregresivo de gran escala: Glow-TTS es un modelo de flujo normalizador (normalizing flow) que mapea secuencias de fonemas a espectrogramas mel de forma no autoregresiva, lo que le permite sintetizar audio con latencia baja y de forma paralela. Su relevancia practica reside en que es un componente ligero (repo de 0,1 GB) y desplegable en CPU, pensado para asistentes de voz integrados como OVOS (Open Voice OS) a traves del plugin `ovos-tts-plugin-phoonnx`.

La informacion disponible es escasa: no se publican parametros, contexto, benchmarks ni composicion del dataset de entrenamiento. Ademas, la model card indica explicitamente que no hay licencia registrada para el empaquetado, lo que constituye una advertencia importante antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en flujos normalizadores que aprende una transformacion invertible entre fonemas y espectrogramas mel. A diferencia de los TTS autoregresivos como Tacotron 2, permite sintesis paralela, lo que reduce la latencia y facilita el despliegue en hardware modesto. La entrada no es texto crudo sino fonemas en alfabeto IPA generados por gruut, lo que exige un front-end de normalizacion y fonemizacion (la libreria scriptconv de Phoonnx) antes de la inferencia. La salida es un espectrograma que el vocoder HiFi-GAN multi-VCTK small convierte en forma de onda.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino. El modelo original proviene de la release v1.0 de Larynx de Rhasspy, un proyecto orientado a voces TTS offline para asistentes de voz. Phoonnx se limita a empaquetar los pesos en ONNX y a integrar el pipeline de fonemizacion y vocoder; no se documenta ningun reentrenamiento adicional.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio con HiFi-GAN.
- Fonemizacion de entrada mediante gruut (alfabeto IPA), con normalizacion de texto a cargo de scriptconv.
- Inferencia en ONNX, apta para CPU y para entornos sin GPU.
- Integracion con asistentes de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Voz unica predefinida ("kathleen"), sin soporte documentado de clonacion ni de multiples hablantes.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz integrados en OVOS: el modelo se selecciona como modulo TTS en `mycroft.conf` y sintetiza respuestas del asistente en local, sin depender de servicios en la nube, gracias a su formato ONNX y su tamano reducido (0,1 GB).
- Lectura de notificaciones y alertas en sistemas embebidos: al ejecutarse en CPU y con sintesis paralela, es adecuado para dispositivos de bajos recursos que necesitan anunciar eventos por voz.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de escritorio o moviles que requieran una voz femenina en ingles estadounidense.
- Prototipado rapido de interfaces conversacionales: permite validar flujos de dialogo con audio real antes de invertir en voces comerciales o modelos TTS de mayor calidad.
- Generacion de audio para pruebas automatizadas de pipelines de voz: sirve para producir utterances sinteticas en en-US que alimenten tests de reconocimiento de voz o de diarizacion.
- Sistemas de kiosco o domotica con respuestas habladas: la latencia baja de Glow-TTS y la ausencia de dependencia de GPU lo hacen viable en hardware tipo Raspberry Pi o mini-PC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es previsible que funcione en CPU sin GPU dedicada, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el diseno ONNX y el tamano sugieren viabilidad en CPU, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| glowtts-en-us-kathleen | Glow-TTS + HiFi-GAN | en-US | 0,1 GB (repo) | other (sin registrar) | ONNX |
| Piper (voces en-US) | VITS | en-US y otros | variable, tipicamente decenas de MB | MIT (segun proyecto Piper) | ONNX |
| Coqui TTS (voces VITS) | VITS / Tacotron 2 | multiidioma | variable | MPL 2.0 (segun proyecto Coqui) | varios |
| Larynx (upstream de este modelo) | Glow-TTS + HiFi-GAN | multiidioma | variable | otras licencias por voz | varios |

La comparacion con Piper y Coqui se ofrece como referencia de categoria (TTS ligero offline); los datos de esos proyectos no provienen de la informacion proporcionada y deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- Licencia: la model card indica "No licence is recorded for this model" y recomienda verificar la release upstream antes de usarlo. Esto impide asumir permisos de uso comercial.
- Idioma unico: solo soporta en-US; el texto en otros idiomas producira una pronunciacion incorrecta o fallos en la fonemizacion con gruut.
- Voz unica: no hay soporte documentado de multiples hablantes, control de emocion ni prosodia avanzada.
- Calidad: al ser un modelo Glow-TTS de la release v1.0 de Larynx, la naturalidad es inferior a la de modelos TTS neuronales modernos de mayor escala; no se publican metricas MOS.
- Riesgo de artefactos: los vocoders HiFi-GAN pequenos pueden introducir ruido o artefactos en fonemas poco frecuentes.
- Dependencia del front-end: errores en la normalizacion de scriptconv o en la fonemizacion de gruut degradan directamente el audio resultante.
- Sin datos de entrenamiento publicados: no es posible evaluar sesgos de voz, cobertura fonetica ni calidad en dominios especificos.
- Uso en produccion: la ausencia de licencia clara y de benchmarks desaconseja su adopcion en entornos comerciales sin una revision legal previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-kathleen
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release upstream de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_kathleen-glow_tts.tar.gz
