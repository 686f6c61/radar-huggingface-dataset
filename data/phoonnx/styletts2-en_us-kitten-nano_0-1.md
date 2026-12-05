# Phoonnx/styletts2-en_us-kitten-nano_0.1

## Resumen

styletts2-en_us-kitten-nano_0.1 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por KittenML como `KittenML/kitten-tts-nano-0.1` y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. Resuelve la necesidad de disponer de un motor TTS ligero, ejecutable en local y en entornos con recursos limitados, dentro del ecosistema OVOS (Open Voice OS) y de asistentes de voz autoalojados.

El modelo opera exclusivamente en ingles estadounidense (en-US) y toma como entrada fonemas en alfabeto IPA generados mediante espeak-ng, no texto en crudo. Esta separacion entre front-end fonetico (scriptconv + espeak-ng) y back-end acustico (StyleTTS2 en ONNX) permite sustituir el fonemizador sin reentrenar el modelo, a costa de depender de la instalacion de espeak-ng para un funcionamiento correcto.

Es relevante ahora por su licencia Apache 2.0 (permisiva para uso comercial), su empaquetado ONNX listo para inferencia sin dependencias pesadas de PyTorch, y su integracion directa como plugin de OVOS. Incluye ocho voces predefinidas (femeninas y masculinas, identificadas como expr-voice-2 a expr-voice-5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Voces incluidas | 8 (expr-voice-2 a expr-voice-5, f y m) |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

StyleTTS2 es un sistema TTS neuronal que combina un modelo acustico basado en difusion con un decoder de estilo y un vocoder integrado, disenado para generar habla con prosodia natural y control de estilo. La variante "nano" de KittenML reduce el tamano del modelo respecto a las versiones completas de StyleTTS2, orientandola a inferencia en tiempo real en CPU. El modelo exportado a ONNX elimina la dependencia de frameworks de deep learning en produccion, aunque el detalle exacto de capas, dimensiones ocultas y numero de parametros no esta publicado en la informacion disponible.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino por preferencias (no aplicable habitualmente en TTS). Tampoco se documentan innovaciones especificas de esta variante nano mas alla de la propia arquitectura StyleTTS2 y del front-end fonetico basado en espeak-ng, que normaliza y convierte el texto a fonemas IPA antes de la sintesis. El empaquetado incluye un paso de conversion de texto mediante la libreria scriptconv.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en fichero WAV.
- Ocho voces predefinidas: cuatro femeninas y cuatro masculinas (expr-voice-2, 3, 4 y 5).
- Control de estilo y expresividad heredado de StyleTTS2 (voces etiquetadas como "expr").
- Inferencia en local mediante ONNX, sin necesidad de GPU ni de PyTorch.
- Integracion como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Entrada fonetica en alfabeto IPA, lo que permite control fino de la pronunciacion si se genera la transcripcion manualmente.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).
- Capacidad multilingue limitada a en-US; no cubre otros idiomas.

## Casos de uso

- Asistentes de voz autoalojados en OVOS: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona la voz en `mycroft.conf`, proporcionando sintesis local sin enviar texto a servicios en la nube.
- Lectura de notificaciones y respuestas en dispositivos de domotica: al ejecutarse en CPU y en formato ONNX, puede correr en Raspberry Pi o mini-PC junto al resto del stack del asistente.
- Generacion de audiolibros o podcasts de prototipo: las ocho voces permiten alternar narradores; la salida WAV se postprocesa con herramientas de audio convencionales.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla en aplicaciones de escritorio, con licencia Apache 2.0 que permite redistribucion en productos comerciales.
- Pruebas automatizadas de interfaces de voz: generar utterances sinteticos en en-US para validar pipelines de reconocimiento de voz (ASR) o de dialog management.
- Locuciones para videojuegos o prototipos multimedia: voces expresivas con inferencia rapida para generar lineas de dialogo temporales antes de la grabacion final con actores.
- Kioscos interactivos o terminales de informacion: sintesis bajo demanda de mensajes cortos en ingles, con baja latencia al no requerir GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas MOS (Mean Opinion Score), tasas de error de pronunciacion, ni comparativas objetivas con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta exportado a ONNX y esta pensado para inferencia en CPU. No se documenta requisito de GPU.
- GPU recomendadas: no disponibles; el uso previsto es CPU.
- Compatibilidad con GPU de consumo: no documentada; al ser ONNX, podria ejecutarse en GPU via ONNX Runtime, pero no hay datos de rendimiento.
- Despliegue: libreria phoonnx (`pip install --pre phoonnx`), con espeak-ng instalado en el sistema (`apt install espeak-ng`) o mediante el extra `phoonnx[espeak]` que incluye el port espyak.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio figura como 0.0 GB en Hugging Face, lo que sugiere un modelo de muy pocos megabytes, coherente con la variante "nano".

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| styletts2-en_us-kitten-nano_0.1 | StyleTTS2 | en-US | Apache 2.0 | ONNX | Variante nano, 8 voces, front-end espeak-ng |
| KittenML/kitten-tts-nano-0.1 | StyleTTS2 | en-US | Apache 2.0 | no disponible | Modelo upstream del que deriva este empaquetado |
| StyleTTS2 original (yl4579) | StyleTTS2 | en (multi-acento) | MIT (segun repo original) | PyTorch | Modelo completo, mayor tamano, requiere PyTorch |
| Piper TTS | VITS | Multiples idiomas | MIT | ONNX | Alternativa ligera en CPU con amplio catalogo de voces |

La comparativa se limita a lo documentado; no se dispone de datos de rendimiento cruzado entre estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); el texto en otros idiomas producira pronunciaciones incorrectas o fallos.
- Depende de espeak-ng para la fonemizacion; con el port espyak incluido en `phoonnx[espeak]` algunos fonemas difieren y ciertas palabras pueden pronunciarse mal.
- Al ser una variante "nano", la calidad acustica y la naturalidad seran inferiores a las de modelos StyleTTS2 completos o sistemas comerciales; no hay datos objetivos que lo cuantifiquen.
- No se documentan sesgos demograficos ni acusticos de las ocho voces incluidas.
- Riesgo de artefactos y errores de pronunciacion en palabras poco frecuentes, siglas o nombres propios, dependientes del diccionario de espeak-ng.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo upstream, no detallada en la informacion disponible.
- El modelo esta marcado como version 0.1 y empaquetado con `pip install --pre`, lo que indica madurez temprana y posibles cambios de API.
- No apto para clonacion de voz ni para sintesis de audio de entrada; es exclusivamente TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-en_us-kitten-nano_0.1
- Modelo upstream: https://huggingface.co/KittenML/kitten-tts-nano-0.1
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
- StyleTTS2 original (referencia de arquitectura): https://github.com/yl4579/StyleTTS2
