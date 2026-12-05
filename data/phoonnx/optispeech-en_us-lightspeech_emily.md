# Phoonnx/optispeech-en_us-lightspeech_emily

## Resumen

OptiSpeech en_us lightspeech emily es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense, empaquetado por Phoonnx a partir del modelo original de mush42 alojado en el repositorio `mush42/optispeech/onnx/lightspeech/en-us`. El modelo emplea la arquitectura OptiSpeech con un decodificador de tipo LightSpeech y se distribuye en formato ONNX para su ejecucion mediante la libreria phoonnx, una biblioteca de TTS basada en ONNX mantenida por TigreGotico.

El modelo no es un modelo de lenguaje generativo ni un sistema de reconocimiento; es un sintetizador acustico que convierte fonemas IPA en audio. La entrada de texto se procesa mediante el fonemizador espeak-ng (a traves de la libreria scriptconv), que normaliza el texto y lo transforma en la secuencia de fonemas que consume el modelo. Esto lo hace adecuado para integracion en asistentes de voz, sistemas de lectura y pipelines de sintesis dentro del ecosistema OVOS.

Su relevancia actual reside en su ligereza y su despliegue en CPU: al estar exportado a ONNX y disenado con la arquitectura LightSpeech (pensada para inferencia eficiente), puede ejecutarse sin GPU en entornos de produccion modestos. La licencia MIT facilita su uso comercial, aunque el modelo solo cubre ingles estadounidense y depende de espeak-ng para el front-end fonetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech con decodificador LightSpeech |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Descargas | 116 |
| Fecha de creacion | 2026-11-14 |
| Ultima actualizacion | 2026-11-16 |

## Arquitectura y entrenamiento

La arquitectura es OptiSpeech, un sistema de sintesis de voz neuronal cuyo decodificador en esta variante es LightSpeech, un diseno orientado a reducir el coste computacional de la generacion acustica manteniendo la calidad perceptual. El modelo se distribuye exclusivamente en formato ONNX, lo que permite su ejecucion mediante el runtime de ONNX en CPU o GPU sin dependencias de frameworks de entrenamiento como PyTorch.

El front-end de texto no forma parte del modelo: phoonnx delega la normalizacion y la conversion a fonemas en scriptconv, que utiliza `EspeakPhonemizer` del modulo `scriptconv_copyleft.phonemizers.mul` con el motor espeak-ng. La entrada al modelo es, por tanto, una secuencia de fonemas IPA, no texto crudo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO; la model card no detalla el proceso de entrenamiento del modelo original.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV mediante `synthesize_wav`.
- Conversion texto a fonemas IPA mediante espeak-ng (integrado a traves de scriptconv), con normalizacion de texto previa.
- Ejecucion en CPU mediante ONNX, sin requerir GPU.
- Integracion nativa con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Carga y gestion de voces mediante `TTSModelManager`, incluyendo `merge_default_voices`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo TTS.
- No dispone de modo thinking ni de capacidades de audio de entrada (no es un modelo de reconocimiento de voz).

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y la voz `hf_community/mush42/optispeech-lightspeech-en-us-emily`, permitiendo respuestas habladas en ingles dentro de un asistente domestico o de escritorio.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: la inferencia ONNX en CPU permite sintetizar mensajes cortos sin latencia de arranque de GPU, adecuado para sistemas embebidos o servidores sin acelerador.
- Generacion de audio para contenidos educativos en ingles: sintesis por lotes de frases y parrafos a WAV para materiales de aprendizaje de idiomas, con control total sobre el texto de entrada.
- Pruebas de accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de linea de comandos en entornos Linux donde espeak-ng ya esta instalado.
- Prototipado de pipelines TTS: al ser un modelo ONNX ligero con licencia MIT, sirve como base para comparar calidad y latencia frente a otros modelos de la coleccion OptiSpeech antes de comprometerse con una solucion en produccion.
- Integracion en servicios de atencion automatizada en ingles: sintesis de respuestas de voz en flujos IVR o bots telefonicos, siempre que el texto se normalice y fonemice correctamente con espeak-ng.
- Generacion de voces para videojuegos o demos: sintesis de dialogos cortos en ingles con una voz concreta (emily) para prototipos de doblaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de tipo LightSpeech, esta disenado para ejecucion en CPU y no requiere VRAM dedicada.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU. La ejecucion en CPU es el modo previsto por la libreria phoonnx.
- Compatibilidad con GPU de consumo: no se documenta, pero el diseno ONNX y la arquitectura LightSpeech sugieren que puede ejecutarse en CPU sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y runtime ONNX directamente. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.
- Dependencias: espeak-ng instalado en el sistema (`apt install espeak-ng`) o la alternativa `phoonnx[espeak]` con el port espyak; esta ultima puede producir errores de pronunciacion en algunas palabras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| optispeech-en_us-lightspeech_emily (este modelo) | OptiSpeech + LightSpeech | en-US | ONNX | MIT | no aplica | Empaquetado por Phoonnx, entrada por fonemas espeak |
| Otros modelos de la coleccion OptiSpeech (Phoonnx) | OptiSpeech (variantes) | segun variante | ONNX | MIT (segun upstream) | no aplica | Misma libreria de inferencia; variantes de voz y arquitectura |
| Modelos TTS de espeak-ng nativo | Sintesis por reglas | multiidioma | binario | GPL | no aplica | Calidad inferior, sin red neuronal, pero muy ligero |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa de calidad (MOS, WER de sintesis) con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no hay capacidades multilingues.
- Depende de espeak-ng para la fonemizacion; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- El modelo no procesa texto crudo de forma autonoma: requiere el front-end de scriptconv y espeak-ng, lo que anade dependencias al despliegue.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la calidad perceptual de la voz (no hay MOS publicado).
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede producir pronunciaciones incorrectas ante entradas no normalizadas o fuera del dominio del ingles.
- La licencia MIT del upstream permite uso comercial, pero conviene verificar la licencia de espeak-ng (GPL) si se distribuye el binario junto con el modelo.
- El repositorio tiene 0.0 GB reportados y 116 descargas, lo que sugiere un modelo de baja difusion; no hay garantias de mantenimiento a largo plazo.
- No dispone de benchmarks publicados que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/optispeech-en_us-lightspeech_emily
- Modelo upstream: https://huggingface.co/mush42/optispeech/tree/main/onnx/lightspeech/en-us
- Coleccion OptiSpeech para phoonnx: https://huggingface.co/collections/Phoonnx/optispeech-6af8ea9492a4f8f4e0f1cf30
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
