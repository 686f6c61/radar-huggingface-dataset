# Phoonnx/vits-en_us-vctk-low

## Resumen

vits-en_us-vctk-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en ingles estadounidense, previamente fonemizado con gruut (alfabeto IPA), en audio de voz sintetica. Su identificador interno dentro de phoonnx es `mimic3/en_US/vctk_low`, lo que indica que deriva del conjunto de voces VCTK de baja calidad de mimic3.

El modelo se distribuye en formato ONNX con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para despliegue en entornos con recursos limitados. Forma parte de la coleccion de modelos VITS empaquetados por Phoonnx, un proyecto que facilita el uso de estos modelos en Python y en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`.

Su relevancia radica en que ofrece una solucion de TTS ligera, de licencia abierta (CC-BY-SA-4.0) y con integracion directa en asistentes de voz de codigo abierto, sin necesidad de infraestructura de GPU dedicada. No obstante, la informacion publica disponible es escasa: no se detallan parametros, contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con aprendizaje adversario. El modelo genera waveform directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. Esta variante concreta proviene del conjunto de voces VCTK de Mycroft AI (mimic3-voices), entrenado sobre el corpus VCTK, un dataset multihablante de ingles con acentos variados del Reino Unido e Irlanda.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a TTS). La innovacion principal del empaquetado de Phoonnx es la conversion a ONNX y la integracion con la libreria scriptconv para normalizacion de texto y fonemizacion mediante gruut, lo que permite ejecutar el modelo sin dependencias de PyTorch en produccion.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles estadounidense.
- Fonemizacion de entrada mediante gruut con alfabeto IPA.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU gracias al formato ONNX (no requiere GPU).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente a en-US.

## Casos de uso

- Asistentes de voz de codigo abierto: el modelo se integra directamente en OVOS mediante el plugin de phoonnx, permitiendo dotar de voz a un asistente local sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: su tamano reducido (~0,1 GB) y su ejecucion en CPU lo hacen adecuado para dispositivos con recursos limitados como Raspberry Pi.
- Generacion de audiolibros o contenido narrado en ingles: permite sintetizar textos largos por fragmentos y concatenar los WAV resultantes.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla o asistencia a personas con discapacidad visual en entornos en ingles.
- Pruebas y prototipado de pipelines TTS: sirve como baseline ligero para comparar con otros modelos VITS de la coleccion de Phoonnx antes de escalar a modelos de mayor calidad.
- Automatizacion de respuestas de voz en chatbots o sistemas IVR en ingles: genera respuestas habladas de baja latencia en servidores sin GPU.
- Generacion de avisos y mensajes pregrabados dinamicamente en aplicaciones de domotica o industria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU al estar en formato ONNX. El repositorio ocupa ~0,1 GB, por lo que la RAM necesaria es del orden de cientos de MB.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. Si se desea aceleracion, puede ejecutarse con ONNX Runtime en GPU, pero no se especifican requisitos.
- Cabe en GPU de consumo: si, aunque no es necesario; el modelo esta pensado para CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_us-vctk-low (este) | no disponible | no aplica | en-US | CC-BY-SA-4.0 | ONNX | Hugging Face |
| Otras voces VITS de la coleccion Phoonnx | no disponible | no aplica | variable | variable (segun upstream) | ONNX | Hugging Face (coleccion VITS de Phoonnx) |
| Piper TTS (voces VITS) | no disponible | no aplica | multilingue | variable (MIT en el runtime) | ONNX | GitHub / Hugging Face |

La comparacion cuantitativa con alternativas no es posible con los datos disponibles. La principal diferencia frente a otras voces de la coleccion Phoonnx es el idioma (en-US) y la procedencia del upstream (mimic3-voices de Mycroft AI). Frente a Piper, ambos usan ONNX y VITS, pero no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La calidad de voz es "low" segun el propio nombre del modelo, lo que implica menor naturalidad que variantes de mayor calidad.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o nombres propios, al depender de la fonemizacion gruut.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de audios generados.
- No se dispone de informacion sobre sesgos del dataset VCTK ni sobre evaluaciones de fidelidad o MOS.
- La fecha de creacion del repositorio (2026) y la ausencia de descargas relevantes (99) sugieren un modelo poco validado por la comunidad.
- Para produccion, conviene verificar la calidad subjetiva (MOS) y la latencia real en el hardware objetivo antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-vctk-low
- Upstream (mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/vctk_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
