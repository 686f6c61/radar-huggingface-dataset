# Phoonnx/glowtts-en-us-cmu_jmk

## Resumen

Glow-TTS en-us-cmu_jmk es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria de TTS homonima. El modelo convierte fonemas del ingles estadounidense (en-US) en un espectrograma que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small.

El modelo no es un LLM ni un transformer generativo de texto: es un sistema acustico TTS de tipo flow-based que emplea normalizing flows para modelar la distribucion del espectrograma condicionada a la secuencia de fonemas. Su relevancia actual radica en que permite sintesis de voz local, ligera y sin dependencia de servicios en la nube, integrable en asistentes de voz open source como OVOS/Mycroft.

El repositorio tiene un tamano aproximado de 0,1 GB y esta pensado para entornos con recursos limitados. La entrada de texto se realiza mediante fonemas gruut en alfabeto IPA, no mediante texto plano directo, lo que exige un front-end de normalizacion y fonemizacion (scriptconv) antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, normalizing flows) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; limitado por la longitud de la secuencia de fonemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Vocoder asociado | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica que combina un encoder transformer con un bloque de normalizing flows invertibles. El encoder procesa la secuencia de fonemas y el bloque de flows transforma una distribucion latente simple en la distribucion del espectrograma mel condicionada al texto. El alineamiento entre fonemas y frames se aprende de forma monotona mediante busqueda de alineamiento (monotonic alignment search) durante el entrenamiento, sin necesidad de alineamientos externos. La salida del modelo es un espectrograma que se convierte en onda de audio mediante el vocoder HiFi-GAN.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo TTS). El modelo original procede del release v1.0 de Larynx de Rhasspy, orientado a voces de calidad media para asistentes de voz. La innovacion principal es la sintesis rapida y determinista en comparacion con modelos autorregresivos como Tacotron 2, junto con su empaquetado ONNX que facilita el despliegue en CPU.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de fonemas gruut en IPA.
- Generacion de espectrogramas mel que se convierten en audio mediante HiFi-GAN.
- Inferencia local sin conexion a servicios externos.
- Integracion con asistentes de voz OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU gracias al formato ONNX.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un LLM).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft para leer respuestas del asistente en ingles, con inferencia en CPU y sin latencia de red.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en sistemas embebidos o Raspberry Pi donde no cabe un modelo TTS grande.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio, dado el bajo consumo de recursos.
- Pruebas automatizadas de pipelines de voz: generacion de audio sintetico para validar sistemas de reconocimiento de voz o de diarizacion.
- Prototipado de interfaces conversacionales: generacion rapida de respuestas habladas en demos y entornos de desarrollo sin coste de API.
- Sistemas de megafonia o anuncios programados: sintesis de frases predecibles en entornos controlados donde el texto se normaliza previamente a fonemas.
- Educacion y aprendizaje de ingles: reproduccion de frases con pronunciacion controlada a nivel de fonema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa ~0,1 GB, por lo que la inferencia cabe holgadamente en memoria de CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 3060 o superior) aceleraria la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: si, en cualquier GPU con unos pocos cientos de MB libres, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Glow-TTS en-us-cmu_jmk (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Fonemas IPA |
| Piper (rhasspy) | VITS | Multiples | ONNX | MIT (segun voces) | Texto/fonemas |
| Coqui TTS | Varias (Tacotron, VITS, etc.) | Multiples | PyTorch | MPL 2.0 / otras | Texto |
| Larynx (upstream) | Glow-TTS / VITS | Multiples | Diversos | Segun release | Fonemas |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y recomienda consultar el release upstream antes de su uso; el uso comercial no esta garantizado.
- Solo soporta ingles estadounidense; no es multilingue.
- Requiere un front-end de fonemizacion (gruut/scriptconv) para convertir texto en fonemas IPA; no acepta texto plano directamente.
- Calidad de voz de tipo asistente, no orientada a locucion profesional ni clonacion de voz.
- Riesgo de errores de pronunciacion en palabras fuera del lexico o nombres propios, dependiente del fonemizador.
- No apto para tareas de razonamiento, codigo o generacion de texto: es exclusivamente un modelo TTS.
- Dependencia del vocoder externo hifigan-multi-vctk-small, que debe descargarse junto con la voz.
- Sin datos publicados de benchmarks ni de latencia; conviene validar en el hardware objetivo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_jmk
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_jmk-glow_tts.tar.gz
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
