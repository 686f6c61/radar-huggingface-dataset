# Phoonnx/glowtts-fr_fr-tom

## Resumen

Glow-TTS fr-FR Tom es un modelo de sintesis de voz (text-to-speech) para frances de Francia, originalmente entrenado por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria de inferencia `phoonnx`. No es un modelo de lenguaje generativo, sino un sistema acustico TTS que convierte fonemas IPA en espectrogramas, que posteriormente son transformados en audio por el vocoder HiFi-GAN multi-VCTK small.

El modelo resuelve el problema de la sintesis de voz local y ligera: con un repositorio de apenas 0,1 GB y ejecucion sobre ONNX Runtime, esta pensado para entornos sin GPU dedicada, como asistentes de voz embebidos, sistemas domoticos o el asistente OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`. Su relevancia actual es la de un componente de infraestructura para pipelines de voz offline, no la de un modelo puntero en calidad.

La entrada no es texto crudo, sino fonemas generados por el fonemizador gruut a traves de la libreria `scriptconv`, lo que condiciona tanto su integracion como sus limitaciones: el modelo solo cubre frances de Francia (`fr-FR`) y depende del front-end fonetico para producir una pronunciacion correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based generativo, no autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por fonemas) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | frances de Francia (`fr-FR`) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small (ONNX, descargado por phoonnx) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica basado en normalizing flows: aprende una transformacion invertible entre fonemas y espectrogramas mel, lo que permite generar espectrogramas de forma paralela (no autorregresiva) y con alineamiento monotono aprendido, sin necesidad de un modelo de atencion separado ni de un aligner externo. Esta caracteristica es la que explica su baja latencia y su idoneidad para hardware modesto.

El modelo original procede del proyecto Larynx de Rhasspy (version 1.0), entrenado sobre corpus de voz en frances de Francia. La informacion disponible no detalla el numero de tokens, horas de audio, composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino perceptivo; esos datos deben consultarse en el repositorio upstream de Larynx. La innovacion relevante en este empaquetado es la conversion a ONNX y la integracion con el ecosistema phoonnx/OVOS: front-end fonetico gruut, normalizacion de texto via `scriptconv` y descarga automatica del vocoder HiFi-GAN.

## Capacidades

- Sintesis de voz a partir de texto en frances de Francia, con salida en fichero WAV.
- Conversion texto a fonemas IPA mediante gruut (`GruutPhonemizer` de `scriptconv.phonemizers.mul`).
- Normalizacion de texto y conversion de script a cargo de `scriptconv`.
- Generacion de espectrogramas mel y vocodificacion integrada mediante HiFi-GAN.
- Ejecucion sobre ONNX Runtime, con soporte de CPU.
- Integracion directa con OVOS mediante `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es multilingue: unicamente `fr-FR`.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se configura como modulo TTS en `mycroft.conf` con la voz `larynx/fr-fr-tom-glow_tts`, permitiendo respuestas habladas en frances sin depender de servicios en la nube.
- Domotica y dispositivos embebidos: al ocupar 0,1 GB y ejecutarse en ONNX Runtime sobre CPU, cabe en Raspberry Pi y dispositivos de gama baja para anuncios hablados en frances.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos generados por un sistema (correo, sensores, logs) con latencia baja gracias a la generacion paralela de espectrogramas de Glow-TTS.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles con requisitos de privacidad, al no enviar texto a servidores externos.
- Prototipado de interfaces conversacionales en frances: generacion rapida de clips de audio para pruebas de UX y evaluacion de dialogos antes de invertir en un TTS comercial.
- Pipelines de sintesis por lotes: generacion de audiolibros o material de e-learning en frances de Francia, procesando textos mediante `scriptconv` y el fonemizador gruut antes de la sintesis.
- Investigacion en TTS: linea base ligera para comparar calidad acustica y prosodia frente a modelos neuronales mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU mediante ONNX Runtime y su tamano (0,1 GB) sugiere un consumo de memoria muy bajo.
- GPU recomendadas: no se especifican; no requiere GPU. Cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090 o A100) puede acelerar la inferencia, pero no es un requisito.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en sistemas sin GPU.
- Despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime como motor subyacente. No se documenta soporte para vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS fr-FR Tom (este) | Glow-TTS + HiFi-GAN, ONNX | fr-FR | 0,1 GB | other (sin registrar) | Hugging Face, phoonnx, OVOS |
| Otras voces Larynx (Rhasspy) | Glow-TTS + vocoder | Multiples idiomas | ~0,1 GB por voz | other | GitHub rhasspy/larynx |
| Piper TTS | VITS/ONNX | Multiples idiomas | Decenas de MB | MIT (segun proyecto) | GitHub, Hugging Face |
| Coqui TTS / XTTS | Modelos neuronales grandes | Multilingue | Cientos de MB a GB | MPL-2.0 / Coqui Public | GitHub, Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia: la model card indica explicitamente que no hay licencia registrada para este modelo; es imprescindible revisar la licencia del release upstream de Larynx antes de cualquier uso, especialmente comercial.
- Cobertura linguistica limitada a frances de Francia; no admite otros idiomas ni variantes regionales.
- Dependencia del front-end gruut y `scriptconv`: errores de normalizacion o de fonemizacion degradan directamente la calidad de la sintesis.
- Modelo acustico pequeno y de una generacion anterior (Larynx v1.0): la naturalidad y prosodia seran inferiores a las de TTS neuronales actuales de mayor tamano.
- Riesgo de pronunciacion incorrecta en nombres propios, siglas, numeros y palabras extranas al corpus de entrenamiento.
- No hay informacion sobre sesgos de voz (genero, edad, acento) ni sobre la diversidad de hablantes del dataset original.
- No apto para tareas de razonamiento, generacion de texto, codigo, vision ni agentes; es exclusivamente un componente TTS.
- Sin datos publicados de benchmarks, latencia ni throughput que permitan garantizar SLA en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/glowtts-fr_fr-tom)
- [Release upstream de Larynx v1.0 (fr-fr_tom-glow_tts)](https://github.com/rhasspy/larynx/releases/download/v1.0/fr-fr_tom-glow_tts.tar.gz)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Vocoder hifigan-multi-vctk-small](https://huggingface.co/Phoonnx/hifigan-multi-vctk-small)
- [Coleccion Glow-TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3)
