# Phoonnx/styletts2-ghananlpcommunity_poto-tts-kokoro-gh

## Resumen

styletts2-ghananlpcommunity_poto-tts-kokoro-gh es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por GhanaNLP y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo esta especializado en la variante del ingles hablado en Ghana (en-GH) y forma parte del proyecto poto-tts-kokoro-gh de la comunidad GhanaNLP, orientado a dar soporte de voz a lenguas y variantes africanas.

El modelo no es un LLM sino un sistema TTS acustico que recibe fonemas en alfabeto IPA generados por espeak-ng y produce audio. Su relevancia radica en que cubre una variante linguistica poco representada en los sistemas TTS comerciales y en que se distribuye con licencia Apache 2.0 en un formato ONNX ligero (0,4 GB) que puede ejecutarse en CPU sin necesidad de GPU.

El empaquetado por parte de Phoonnx anade una capa de integracion practica: gestion de voces, normalizacion de texto mediante scriptconv y un plugin para el ecosistema OVOS, lo que facilita su despliegue en asistentes de voz y aplicaciones de sintesis en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | en-GH (ingles de Ghana) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,4 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de sintesis de voz que combina un generador acustico con componentes de estilo y un discriminador adversarial entrenado con perdidas de estilo y prosodia. A diferencia de los modelos TTS autorregresivos, StyleTTS2 emplea un enfoque no autorregresivo con difusion de estilo, lo que permite una sintesis rapida y un control fino sobre la prosodia. El modelo empaquetado por Phoonnx exporta los pesos a ONNX para inferencia portable.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de horas de audio, la composicion linguistica ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. La model card unicamente indica que el modelo original proviene de GhanaNLP y que la entrada de texto se procesa mediante espeak-ng para obtener fonemas IPA, que posteriormente se introducen en la red. El front-end de texto se gestiona con la libreria scriptconv, que normaliza el texto y lo convierte a la representacion fonetica esperada por el modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles de Ghana (en-GH).
- Generacion de audio WAV mediante la API de phoonnx (`synthesize_wav`).
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto mediante scriptconv.
- Fonemizacion basada en espeak-ng (o en el port espyak si no se instala espeak-ng).
- Ejecucion en CPU sin necesidad de GPU, gracias al formato ONNX.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para Ghana: el modelo permite sintetizar respuestas en la variante en-GH, adecuada para usuarios ghaneses que esperan una pronunciacion local en lugar de un ingles britanico o estadounidense.
- Integracion en OVOS: mediante el plugin `ovos-tts-plugin-phoonnx` se puede seleccionar esta voz en `mycroft.conf` para asistentes de codigo abierto desplegados en dispositivos de bajo consumo.
- Lectura de contenido en aplicaciones moviles: al ser un modelo ONNX de 0,4 GB, puede empaquetarse en apps Android o iOS para lectura de noticias, articulos o mensajes con una voz local.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en entornos donde se requiere la variante en-GH, con inferencia en CPU.
- Sistemas de anuncios publicos y telefonia: sintesis de mensajes pregrabados o dinamicos para centralitas telefonicas y megafonia en Ghana, con licencia Apache 2.0 que permite uso comercial.
- Investigacion en TTS de bajos recursos: el modelo sirve como referencia para estudiar el rendimiento de StyleTTS2 en variantes del ingles africano y para comparar con otros empaquetados de la coleccion StyleTTS2 de Phoonnx.
- Prototipado rapido de interfaces de voz: la instalacion via `pip install --pre phoonnx` y la API de gestion de voces permiten integrar TTS en pocas lineas de codigo en demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; en GPU, el modelo ONNX de 0,4 GB requiere menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no se requiere una GPU dedicada, ya que el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (GTX 1050 o superior) e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias: espeak-ng instalado en el sistema (`apt install espeak-ng`) o el extra `phoonnx[espeak]` que incluye el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| styletts2-ghananlpcommunity_poto-tts-kokoro-gh | StyleTTS2 | en-GH | Apache 2.0 | ONNX | 0,4 GB |
| Otros StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | segun variante | Apache 2.0 | ONNX | variable |
| Modelos TTS comerciales (p. ej. Google Cloud TTS, Amazon Polly) | no disponible | multiples | propietaria | API | no aplica |

La comparativa con modelos comerciales no es directa porque estos ultimos se ofrecen como servicios gestionados y no exponen detalles de arquitectura ni pesos. Dentro de la coleccion StyleTTS2 de Phoonnx, este modelo se distingue por cubrir la variante en-GH, mientras que otros empaquetados cubren distintas lenguas o acentos.

## Limitaciones y advertencias

- El modelo solo soporta en-GH; no esta entrenado para otras variantes del ingles ni para otras lenguas.
- La calidad de la sintesis depende de la fonemizacion con espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se dispone de informacion sobre sesgos acusticos, calidad en voces femeninas o masculinas, ni sobre el rango de prosodia cubierto.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de GhanaNLP.
- El modelo esta empaquetado para phoonnx; su uso fuera de esta libreria requiere manejar manualmente el front-end de fonemizacion y el formato ONNX.
- No se han publicado metricas objetivas (MOS, WER, latencia) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-ghananlpcommunity_poto-tts-kokoro-gh
- Modelo original de GhanaNLP: https://huggingface.co/ghananlpcommunity/poto-tts-kokoro-gh
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
