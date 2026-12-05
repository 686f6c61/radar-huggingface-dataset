# Phoonnx/glowtts-de_de-eva_k

## Resumen

Glow-TTS de_de_eva_k es un modelo de sintesis de voz (text-to-speech) en aleman empaquetado en formato ONNX para la libreria phoonnx. El modelo original procede del proyecto Larynx de Rhasspy, un conjunto de voces TTS de codigo abierto orientadas a asistentes de voz locales, y ha sido reempaquetado por Phoonnx para su uso con su runtime de inferencia ONNX. La voz concreta se identifica como `de-de_eva_k` y esta pensada para sintetizar aleman estandar (de-DE) a partir de texto.

Tecnicamente se trata de un modelo Glow-TTS, una arquitectura de sintesis acustica basada en normalizing flows que genera espectrogramas mel a partir de fonemas, combinada con un vocoder HiFi-GAN (en este caso `hifigan-multi-vctk-small`) que convierte el espectrograma en audio. El front-end de texto utiliza fonemas gruut en alfabeto IPA, lo que proporciona una representacion fonetica determinista y ligera.

Su relevancia actual es practica: ofrece una voz alemana de tamano reducido (el repositorio ocupa unos 0,1 GB) que puede ejecutarse en entornos con recursos limitados, integrarse en asistentes de voz locales como OVOS y desplegarse sin dependencia de servicios en la nube. No es un modelo grande ni multimodal; es una pieza de infraestructura TTS para pipelines de voz en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (sintesis acustica) + vocoder HiFi-GAN multi-VCTK-small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (no se registra licencia concreta; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Glow-TTS, un modelo generativo basado en normalizing flows que transforma una distribucion latente en un espectrograma mel condicionado por una secuencia de fonemas. A diferencia de los modelos TTS autorregresivos, Glow-TTS permite sintesis paralela, lo que reduce la latencia de generacion. La salida acustica se convierte en audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`, que phoonnx descarga junto con la voz.

El front-end de texto delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas gruut en alfabeto IPA mediante `GruutPhonemizer`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan publicados en la model card. El modelo proviene del release v1.0 de Larynx, un proyecto de Rhasspy orientado a voces TTS de codigo abierto para asistentes locales.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto plano.
- Conversion texto a fonemas mediante gruut en alfabeto IPA.
- Generacion de espectrogramas mel y sintesis de audio WAV mediante vocoder HiFi-GAN.
- Integracion con la libreria phoonnx en Python y con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en CPU o GPU mediante runtime ONNX, sin dependencia de servicios externos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz locales: el modelo puede sintetizar respuestas en aleman dentro de OVOS configurando la voz `larynx/de-de-eva_k-glow_tts` en `mycroft.conf`, lo que permite un asistente completamente offline sin enviar texto a la nube.
- Lectura de notificaciones y alertas: integrado en un pipeline de automatizacion del hogar, puede convertir mensajes de texto en audio aleman para altavoces locales con baja latencia gracias a la sintesis paralela de Glow-TTS.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles que requieran una voz alemana ligera y ejecutable en el dispositivo.
- Generacion de audiolibros o narraciones: sintesis por lotes de parrafos en aleman con el vocoder HiFi-GAN para producir archivos WAV, adecuado por el tamano reducido del modelo (0,1 GB).
- Pruebas de integracion en CI/CD: validacion de pipelines TTS en entornos de integracion continua usando el runtime ONNX y el plugin de phoonnx, sin necesidad de GPU dedicada.
- Prototipado de interfaces conversacionales: desarrollo de demos de voz en aleman para productos de IVR o kioscos interactivos, aprovechando la instalacion via `pip install --pre phoonnx "scriptconv[gruut]"`.
- Investigacion en TTS: uso como linea base Glow-TTS para comparar calidad acustica y latencia frente a otros modelos de sintesis en aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en GPU consumer de gama baja o incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) seria suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de memoria, dado el tamano del repositorio.
- Opciones de despliegue: phoonnx (runtime ONNX), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion directa en Python mediante `TTSModelManager`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| glowtts-de_de-eva_k (este) | Glow-TTS + HiFi-GAN | de-DE | no aplica | other | ONNX |
| Otras voces Larynx de Rhasspy | Glow-TTS + HiFi-GAN | multiples | no aplica | segun upstream | ONNX/tar.gz |
| Piper (rhasspy/piper) | VITS | multiples | no aplica | MIT (segun proyecto) | ONNX |
| Coqui TTS | VITS/Tacotron | multiples | no aplica | MPL 2.0 (segun proyecto) | varios |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman (de-DE); no es multilingue.
- No se registra una licencia concreta para este empaquetado; es imprescindible revisar la licencia del release upstream de Larynx antes de un uso comercial.
- Al ser un modelo TTS y no un modelo de lenguaje, no razona ni genera texto; su unica funcion es sintetizar audio.
- La calidad de la sintesis depende del front-end gruut y de la normalizacion de scriptconv; textos con abreviaturas, numeros o simbolos no soportados pueden producir pronunciaciones incorrectas.
- No hay datos publicados sobre sesgos, alucinacion acustica o robustez ante entradas adversas.
- El modelo esta empaquetado para phoonnx; su uso fuera de ese runtime requiere adaptar los pesos ONNX y el vocoder.
- El vocoder se descarga por separado con la voz, lo que anade una dependencia de red en el primer uso.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de_de-eva_k
- Upstream Larynx (release v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_eva_k-glow_tts.tar.gz
- phoonnx (repositorio): https://github.com/TigreGotico/phoonnx
- scriptconv (repositorio): https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
