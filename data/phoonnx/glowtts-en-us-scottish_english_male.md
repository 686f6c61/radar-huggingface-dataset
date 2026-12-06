# Phoonnx/glowtts-en-us-scottish_english_male

## Resumen

GlowTTS en-us-scottish_english_male es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo genera representaciones espectrales (mel-espectrogramas) a partir de texto en ingles estadounidense con acento escoces masculino, y delega la conversion a audio en el vocoder HiFi-GAN multi-VCTK small.

El modelo no es un modelo de lenguaje ni un transformer de gran escala: es un sistema TTS de dos etapas (acustico + vocoder) con un front-end fonemico basado en gruut, que convierte el texto a fonemas IPA antes de la sintesis. Su relevancia radica en que permite sintesis de voz offline, ligera (repo de 0,1 GB) y ejecutable en CPU mediante ONNX Runtime, lo que lo hace util para asistentes de voz embebidos como OVOS/Mycroft.

La informacion publicada es limitada: la model card no incluye numero de parametros, datos de entrenamiento ni resultados de benchmarks. Se trata de una voz concreta dentro de una coleccion mayor de voces Glow-TTS empaquetadas por Phoonnx, orientada a integracion practica mas que a evaluacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; no disponible la longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US), voz masculina con acento escoces |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica basado en normalizing flows que modela directamente la distribucion de mel-espectrogramas condicionada a la secuencia de fonemas, sin necesidad de un alineador externo entrenado por separado (el alineamiento se aprende de forma monotona durante el entrenamiento). La salida del modelo acustico es un mel-espectrograma que el vocoder HiFi-GAN transforma en forma de onda de audio. El front-end utiliza gruut para normalizar el texto y convertirlo a fonemas IPA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El modelo original proviene del release v1.0 de Larynx de Rhasspy; el empaquetado de Phoonnx se limita a convertir y distribuir los pesos en ONNX junto con el vocoder asociado, que se descarga automaticamente con la voz.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense con timbre masculino y acento escoces.
- Generacion de mel-espectrogramas mediante el modelo acustico Glow-TTS y conversion a audio con HiFi-GAN.
- Normalizacion y fonemizacion de texto mediante gruut (alfabeto IPA).
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos: integracion en OVOS/Mycroft seleccionando la voz en `mycroft.conf`, con sintesis local sin dependencia de servicios en la nube.
- Lectura de notificaciones y alertas: generacion de avisos de voz en aplicaciones de escritorio o domotica donde se requiere una voz masculina con acento escoces.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual, ejecutandose en CPU.
- Pruebas y prototipado de pipelines TTS: validacion de flujos de fonemizacion gruut y vocoder HiFi-GAN antes de desplegar voces en produccion.
- Generacion de contenido de audio para videojuegos o narrativa interactiva: voces de personaje con acento diferenciado sin coste de infraestructura GPU.
- Investigacion en sintesis de voz: comparacion de voces Larynx empaquetadas en ONNX para estudios de inteligibilidad y naturalidad por acento.
- Automatizacion de locuciones en entornos sin conectividad: generacion offline de mensajes hablados en dispositivos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU el modelo es muy ligero (repo de 0,1 GB), aunque no se especifica el consumo exacto.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requiere una GPU de datacenter.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer, e incluso funciona en CPU.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GlowTTS en-us-scottish_english_male (este) | Glow-TTS + HiFi-GAN | no disponible | no aplica | other | ONNX |
| Otras voces Larynx Glow-TTS (coleccion Phoonnx) | Glow-TTS + HiFi-GAN | no disponible | no aplica | other | ONNX |
| Piper (Rhasspy) | VITS | no disponible | no aplica | MIT (segun proyecto) | ONNX |
| Coqui TTS (voces VITS/Tacotron) | VITS / Tacotron2 | no disponible | no aplica | MPL-2.0 (segun proyecto) | varios |

La comparacion se limita a la categoria TTS ligero offline; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada; es imprescindible revisar el release upstream de Larynx antes de cualquier uso comercial.
- Solo soporta ingles estadounidense con acento escoces masculino; no es multilingue.
- No hay datos publicados sobre sesgos, calidad de sintesis ni tasas de error de pronunciacion.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento o en nombres propios.
- Depende de la fonemizacion gruut; errores en el front-end afectan directamente a la calidad del audio.
- No es adecuado para tareas de generacion de texto, razonamiento o codigo.
- El repo tiene muy pocas descargas (92) y un solo like, lo que sugiere poca validacion comunitaria.
- La fecha de creacion indicada (2026) resulta anomala y conviene verificar la procedencia del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-scottish_english_male
- Release upstream Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_scottish_english_male-glow_tts.tar.gz
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
