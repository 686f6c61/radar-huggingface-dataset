# Phoonnx/glowtts-en-us-cmu_ljm

## Resumen

GlowTTS en-US CMU LJM es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria de inferencia phoonnx. El modelo convierte texto en ingles estadounidense, representado como fonemas IPA mediante el fonemizador gruut, en un espectrograma que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small.

El modelo no es un modelo de lenguaje generativo ni un transformer de gran escala: es un modelo acustico especializado de tamano reducido (el repositorio completo ocupa 0,1 GB, incluyendo pesos y metadatos) disenado para sintesis de voz local, de baja latencia y sin dependencia de servicios en la nube. Su relevancia actual radica en que permite integrar TTS en asistentes de voz locales como OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, con una huella de recursos muy baja.

La ficha se basa en la informacion publicada en Hugging Face y en la model card del autor. No se dispone de datos sobre numero de parametros exactos, corpus de entrenamiento ni resultados de benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy/Larynx) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada al texto fonetizado, sin necesidad de alineamientos externos ni de un modelo autoregresivo de atencion. La arquitectura aprende alineamientos monotonos de forma implicita mediante programacion dinamica, lo que permite una sintesis rapida y paralela. En este caso concreto, el modelo genera un espectrograma a partir de fonemas gruut en IPA, y el vocoder HiFi-GAN multi-VCTK small se encarga de convertir ese espectrograma en forma de onda de audio; phoonnx descarga el vocoder junto con la voz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo TTS). El modelo original procede del proyecto Larynx de Rhasspy, version v1.0, y fue entrenado presumiblemente con el corpus CMU Arctic (voz ljm) y datos multi-hablante de VCTK para el vocoder, aunque estos detalles no se confirman en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles estadounidense.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel y sintesis de audio final mediante vocoder HiFi-GAN.
- Salida directa a fichero WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en ONNX, sin dependencia de GPU ni de servicios externos.
- No soporta tool calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft mediante el plugin de phoonnx y permite dotar de voz a un asistente que se ejecuta en el propio dispositivo, sin enviar texto a la nube.
- Lectura de notificaciones y alertas: sintesis rapida de mensajes cortos en ingles para sistemas de monitorizacion, domotica o aplicaciones de escritorio.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual, con una huella de recursos de 0,1 GB que cabe en hardware modesto.
- Generacion de audio para pruebas automatizadas: creacion de locuciones sinteticas en pipelines de testing de sistemas de reconocimiento de voz o de dialogos.
- Prototipado de interfaces conversacionales: generacion de respuestas habladas en ingles durante el desarrollo de chatbots o agentes de voz antes de contratar un servicio TTS comercial.
- Sistemas embebidos y edge computing: al ejecutarse en ONNX y con un vocoder pequeno, es adecuado para dispositivos con recursos limitados donde no cabe un modelo TTS de mayor tamano.
- Produccion de contenido en lote: sintesis de guiones o textos largos en ingles divididos en frases, con salida WAV por fragmento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) se estima un consumo de memoria muy bajo, compatible con CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque no es necesario disponer de GPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS en-US CMU LJM (este modelo) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face, via phoonnx |
| Piper (rhasspy/piper) | VITS | Multiples | ONNX | MIT (segun proyecto) | Hugging Face, GitHub |
| Coqui TTS (modelos VITS) | VITS / Tacotron2 | Multiples | PyTorch / ONNX | MPL-2.0 en el framework; variable por modelo | GitHub, Hugging Face |
| Larynx (upstream Rhasspy) | Glow-TTS / VITS | Multiples | ONNX | Variable por modelo | GitHub releases |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo de estos modelos; la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El modelo solo sintetiza voz en ingles estadounidense (en-US); no soporta otros idiomas.
- La licencia figura como "other" y no hay licencia registrada en la model card; es imprescindible revisar el release upstream de Rhasspy/Larynx antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos en la voz generada (genero, acento, prosodia) ni sobre la calidad subjetiva de la sintesis.
- Al ser un modelo TTS y no un modelo de lenguaje, no genera contenido semantico nuevo; los errores se manifiestan como pronunciaciones incorrectas o prosodia deficiente, no como alucinaciones de contenido.
- La entrada debe pasar por el fonemizador gruut; textos con caracteres especiales, siglas o numeros dependen de la normalizacion de scriptconv y pueden producir lecturas erroneas.
- No se documentan limitaciones de longitud de entrada; en la practica conviene dividir el texto en frases.
- El modelo esta empaquetado para la libreria phoonnx, lo que limita su uso directo fuera de ese ecosistema (aunque los pesos ONNX podrian cargarse con ONNX Runtime).
- No hay informacion sobre el rendimiento en produccion ni sobre la estabilidad de la API de phoonnx (se instala con `pip install --pre`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_ljm
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release upstream de Rhasspy/Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_ljm-glow_tts.tar.gz
