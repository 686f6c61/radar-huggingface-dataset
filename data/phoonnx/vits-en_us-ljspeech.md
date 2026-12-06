# Phoonnx/vits-en_us-ljspeech

## Resumen

Phoonnx/vits-en_us-ljspeech es un modelo de sintesis de voz (text-to-speech) de la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con su libreria de TTS basada en ONNX. El modelo convierte texto en ingles estadounidense a audio, tomando como entrada fonemas espeak en alfabeto IPA. Resuelve el problema de la sintesis de voz local y ligera, sin dependencia de servicios en la nube.

El modelo se distribuye como un empaquetado del checkpoint original `tts_models--en--ljspeech--vits` de Coqui TTS v0.6.1, entrenado sobre el corpus LJSpeech. Su relevancia actual reside en su formato ONNX, que permite inferencia eficiente en CPU y su integracion en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`.

El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues con recursos limitados, dispositivos embebidos y aplicaciones de asistente de voz. La licencia declarada es BSD-3-Clause, aunque la model card incluye una nota que menciona Apache-2.0 para el modelo upstream, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | BSD-3-Clause (la model card cita Apache-2.0 para el upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Este enfoque permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado en la inferencia.

Este empaquetado concreto corresponde al checkpoint `tts_models--en--ljspeech--vits` de Coqui TTS v0.6.1, entrenado sobre el dataset LJSpeech (un corpus de una unica hablante en ingles estadounidense). No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovacion principal del empaquetado es la conversion a ONNX para inferencia portable y su integracion con el front-end de texto de phoonnx mediante scriptconv y espeak-ng.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas espeak en alfabeto IPA mediante el front-end scriptconv.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Voz unica (single-speaker) basada en la hablante del corpus LJSpeech.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente en tiempo real, gracias a su tamano reducido (~0,1 GB) y su formato ONNX que permite inferencia en CPU.
- Lectura de notificaciones y alertas: en aplicaciones de escritorio o sistemas embebidos, el modelo sintetiza mensajes cortos en ingles sin depender de la nube, lo que reduce la latencia y preserva la privacidad.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz para lectores de pantalla en entornos Linux, usando la integracion con espeak-ng y la API de phoonnx.
- Prototipado de aplicaciones de voz: desarrolladores que necesitan un TTS ligero para pruebas de concepto pueden cargar el modelo con `TTSModelManager` y generar audio en pocas lineas de codigo.
- Sistemas de domotica con voz: integracion en asistentes de hogar que requieran respuestas habladas en ingles estadounidense con un consumo de recursos minimo.
- Demos web interactivas: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para demostraciones de sintesis de voz sin backend, usando la demo en tigregotico.pt/demo.
- Generacion de audiolibros o contenido narrado de forma local: aunque limitado a una sola voz, puede usarse para narrar textos largos en ingles en pipelines por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de ~0,1 GB en ONNX, es probable que quepa en memoria RAM/VRAM muy reducida, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible; el formato ONNX y el tamano sugieren que puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: no confirmado, pero por tamano es altamente probable que si (cualquier GPU con unos pocos cientos de MB libres).
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`).
- Latencia y throughput estimados: no disponible.
- Dependencia externa: espeak-ng (o el port espyak mediante `phoonnx[espeak]`).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-en_us-ljspeech | VITS | en-US | BSD-3-Clause / Apache-2.0 (upstream) | ONNX | Hugging Face, phoonnx, OVOS |
| Coqui TTS vits (upstream) | VITS | en-US | Apache-2.0 (segun model card) | Checkpoint PyTorch | GitHub Coqui TTS |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | variable | ONNX | Hugging Face (coleccion VITS) |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- Voz unica (single-speaker); no permite seleccion de hablante ni clonacion.
- Requiere espeak-ng instalado; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o nombres propios, al depender de la fonemizacion de espeak.
- Ambiguedad de licencia: la model card declara BSD-3-Clause pero cita Apache-2.0 para el modelo upstream; conviene verificar antes de uso comercial.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No se han publicado benchmarks de calidad (MOS) ni de latencia en la informacion disponible.
- El modelo esta entrenado sobre LJSpeech, un corpus de dominio publico con una unica hablante; puede presentar sesgos de estilo y prosodia limitados a ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-ljspeech
- Upstream Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--vits.zip
- phoonnx (repositorio): https://github.com/TigreGotico/phoonnx
- scriptconv (repositorio): https://github.com/TigreGotico/scriptconv
- phoonnx.js (repositorio): https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
