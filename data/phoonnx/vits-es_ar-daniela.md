# Phoonnx/vits-es_ar-daniela

## Resumen

vits-es_ar-daniela es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede del repositorio larcanio/piper-voices, una coleccion comunitaria de voces para Piper, y ha sido adaptado para funcionar con el ecosistema phoonnx, que incluye integracion con el asistente de voz OVOS. Su autoria original corresponde a larcanio, mientras que Phoonnx se encarga del empaquetado y la distribucion en formato ONNX.

El modelo esta especializado en espanol de Argentina (es-AR) y utiliza fonemas espeak en alfabeto IPA como entrada de texto. Con un tamano de repositorio de aproximadamente 0,1 GB, es un modelo ligero disenado para inferencia eficiente, adecuado para despliegues en entornos con recursos limitados. Su licencia MIT facilita tanto el uso comercial como la modificacion.

La relevancia actual de este modelo radica en su integracion con el stack de phoonnx y OVOS, que permite incorporar sintesis de voz en castellano rioplatense en asistentes de voz open source, aplicaciones de accesibilidad y sistemas de respuesta por voz sin depender de servicios en la nube. Al estar empaquetado en ONNX, puede ejecutarse en CPU y en navegador mediante phoonnx.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto de texto largo) |
| Tipos de cuantizacion | no disponible (formato ONNX empaquetado; no se detallan variantes de cuantizacion) |
| Idiomas soportados | espanol de Argentina (es-AR) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un decoder generativo basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia y reduce la latencia. La entrada se compone de fonemas espeak en alfabeto IPA, generados mediante espeak-ng o su port espyak.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original procede de larcanio/piper-voices, una coleccion comunitaria de voces para Piper, y ha sido empaquetado por Phoonnx sin cambios en los pesos, unicamente adaptando el formato a ONNX y proporcionando la integracion con su libreria. La normalizacion y conversion de texto se delega a scriptconv, que utiliza el fonemizador EspeakPhonemizer para transformar el texto en la secuencia de fonemas que consume el modelo.

## Capacidades

- Sintesis de voz en espanol de Argentina (es-AR) a partir de texto.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite un control preciso de la pronunciacion.
- Integracion con el asistente de voz OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js, con soporte para entrada espeak o unicode.
- Inferencia en CPU gracias al formato ONNX y al reducido tamano del modelo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al espanol de Argentina; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz open source: integracion en OVOS mediante el plugin ovos-tts-plugin-phoonnx para dotar de voz en castellano rioplatense a asistentes domesticos, con seleccion de voz mediante mycroft.conf y sintesis local sin dependencia de la nube.
- Accesibilidad y lectores de pantalla: conversion de texto a voz en aplicaciones de lectura para personas con discapacidad visual, aprovechando el reducido tamano del modelo (0,1 GB) y su capacidad de ejecucion en CPU.
- Sistemas de respuesta por voz (IVR): generacion de mensajes de audio dinamicos en espanol de Argentina para centralitas telefonicas y sistemas de atencion automatizada, con latencia baja gracias a la arquitectura end-to-end de VITS.
- Contenido audiovisual y podcasting: sintesis de narraciones en castellano rioplatense para produccion de audiolibros, doblaje o locuciones, con control de pronunciacion mediante fonemas espeak.
- Aplicaciones web interactivas: uso de phoonnx.js para sintetizar voz directamente en el navegador, sin servidor, en demos y aplicaciones educativas o de entretenimiento.
- Prototipado rapido de interfaces de voz: su licencia MIT y su formato ONNX permiten integrarlo en pipelines de desarrollo y pruebas sin restricciones de uso comercial, facilitando la experimentacion con voces en espanol de Argentina.
- Sistemas embebidos y edge computing: despliegue en dispositivos con recursos limitados (Raspberry Pi, moviles) gracias al bajo peso del modelo y a la inferencia ONNX en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria RAM convencional y que la inferencia se realice en CPU sin necesidad de GPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte CUDA ni requisitos de VRAM.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-es_ar-daniela | VITS | es-AR | 0,1 GB | MIT | ONNX | Hugging Face (Phoonnx) |
| Otras voces de piper-voices | VITS | multiidioma | variable | variable | ONNX | Hugging Face (larcanio/piper-voices) |
| Modelos TTS comerciales (p. ej., ElevenLabs, Azure TTS) | no disponible | multiidioma | no disponible | propietaria | API | servicios en la nube |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La principal ventaja diferencial de vits-es_ar-daniela frente a soluciones comerciales es su licencia MIT, su ejecucion local y su integracion con el ecosistema OVOS.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser una voz entrenada con datos comunitarios, puede reflejar sesgos de pronunciacion o prosodia del corpus original.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la sintesis puede producir pronunciaciones incorrectas en palabras no vistas durante el entrenamiento o con fonemas espeak mal generados.
- Limitacion de idioma: el modelo solo soporta espanol de Argentina (es-AR); no se garantiza un rendimiento adecuado en otras variantes del espanol ni en otros idiomas.
- Dependencia de espeak-ng: la calidad de la sintesis depende de la correcta generacion de fonemas por parte de espeak-ng; el uso del port espyak puede provocar errores de pronunciacion en algunas palabras, segun advierte la model card.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion, pero el autor original (larcanio) establece sus propios terminos en la publicacion upstream, que deben verificarse.
- Caveat para produccion: no se documentan pruebas de robustez, latencia ni calidad en entornos de produccion; se recomienda validar la pronunciacion y la prosodia en el dominio de aplicacion antes de desplegar.
- Limitacion de contexto: al ser un modelo TTS, no procesa texto largo de forma nativa; la sintesis se realiza por fragmentos de texto, y la calidad puede degradarse en frases muy largas o con puntuacion compleja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_ar-daniela
- Repositorio upstream (piper-voices): https://huggingface.co/larcanio/piper-voices
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo de phoonnx.js: https://tigregotico.pt/demo
- Coleccion de modelos VITS empaquetados para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
