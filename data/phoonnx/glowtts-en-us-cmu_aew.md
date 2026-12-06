# Phoonnx/glowtts-en-us-cmu_aew

## Resumen

GlowTTS en-US CMU AEW es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy como parte del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense, representado como fonemas gruut en alfabeto IPA, en un espectrograma que posteriormente es convertido en audio por el vocoder HiFi-GAN multi-VCTK small.

Se trata de un modelo compacto (el repositorio completo ocupa 0,1 GB) orientado a la sintesis de voz local y de baja latencia, pensado para integrarse en asistentes de voz y sistemas empotrados. Su principal valor reside en que funciona sin conexion, con un consumo de recursos reducido, y en su integracion con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos exactos de entrenamiento en la informacion proporcionada. La licencia figura como "other" sin que se registre una licencia concreta, por lo que es necesario consultar la release original de Larynx antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, text-to-spectrogram) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia concreta registrada) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una correspondencia monotona entre secuencias de texto (fonemas) y espectrogramas mel, sin necesidad de alineamientos externos ni de atencion autoregresiva. La arquitectura emplea un encoder de texto y un decoder de flujo invertible, lo que permite una sintesis rapida y paralela en comparacion con modelos autoregresivos como Tacotron 2.

El modelo aqui presentado es una adaptacion del checkpoint original de Rhasspy Larynx (`en-us_cmu_aew-glow_tts`), que utiliza el lexicon CMU con el acento AEW. Phoonnx lo ha convertido a ONNX para su ejecucion en Python y en OVOS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicionales. El front-end de texto se gestiona mediante la libreria scriptconv, que normaliza el texto y lo convierte a fonemas gruut.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Generacion de espectrogramas mel que se convierten en audio mediante el vocoder HiFi-GAN multi-VCTK small.
- Procesamiento de texto mediante fonemizacion gruut en alfabeto IPA.
- Ejecucion local sin conexion a internet una vez descargados los pesos y el vocoder.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente TTS).
- No dispone de capacidades multimodales (vision, audio de entrada) ni de modo thinking.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales: el modelo puede generar respuestas habladas en un asistente tipo OVOS o Mycroft sin depender de servicios en la nube, gracias a su ejecucion ONNX y su bajo consumo de recursos.
- Sistemas empotrados y dispositivos IoT: al ocupar solo 0,1 GB y ejecutarse en ONNX, es adecuado para dispositivos con recursos limitados como Raspberry Pi, donde se necesita sintesis de voz offline.
- Lectura de notificaciones y alertas: integracion en sistemas de monitorizacion para convertir mensajes de texto en audio en tiempo real, con latencia baja al no ser autoregresivo.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla o asistencia a personas con discapacidad visual, en entornos donde no hay conectividad.
- Prototipado rapido de interfaces de voz: los desarrolladores pueden probar flujos de interaccion por voz usando la API de phoonnx y el voice `larynx/en-us-cmu_aew-glow_tts` sin entrenar un modelo propio.
- Generacion de audio para pruebas automatizadas: en pipelines de CI/CD de aplicaciones de voz, el modelo puede sintetizar utterances de prueba de forma determinista y local.
- Integracion en domotica: anuncios de voz en sistemas de hogar conectado que requieran privacidad (procesamiento local) y bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de 0,1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se confirman cifras.
- GPU recomendadas: no disponible; por el tamano del repositorio, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs consumer actuales, dado el reducido tamano del modelo.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS en-US CMU AEW (este) | no disponible | no aplica | no disponible | other | Hugging Face (Phoonnx) |
| Piper (Rhasspy) | no disponible | no aplica | no disponible | MIT (segun proyecto) | GitHub / Hugging Face |
| Coqui TTS (VITS) | no disponible | no aplica | no disponible | MPL 2.0 (segun proyecto) | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. La comparativa se limita a aspectos de licencia y disponibilidad; los datos de parametros y contexto no estan publicados para este modelo.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" sin licencia concreta registrada; es imprescindible consultar la release original de Larynx antes de cualquier uso comercial.
- Al ser un modelo TTS, no realiza razonamiento, generacion de codigo ni tareas de texto; su unica funcion es la sintesis de voz.
- Riesgo de errores de pronunciacion en palabras fuera del lexicon CMU o en nombres propios.
- Depende de la fonemizacion gruut y del vocoder HiFi-GAN multi-VCTK small, por lo que la calidad final esta limitada por ambos componentes.
- No se dispone de informacion sobre sesgos, robustez ante entradas adversarias ni comportamiento en produccion a gran escala.
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos, lo que puede indicar un empaquetado reciente con poca validacion externa (0 likes, 81 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_aew
- Release original de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_aew-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en Hugging Face: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
