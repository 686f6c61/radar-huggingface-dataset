# Phoonnx/glowtts-be_by-common

## Resumen

GlowTTS-be_by-common es un modelo de sintesis de voz (text-to-speech) para bielorruso (`be-BY`) basado en la arquitectura Glow-TTS desarrollada originalmente por Coqui. El modelo ha sido empaquetado por Phoonnx como un artefacto ONNX para su uso con la libreria `phoonnx`, una implementacion de inferencia TTS en Python orientada a entornos OVOS (Open Voice OS). El modelo original procede del release v0.16.6 de Coqui TTS, entrenado sobre el corpus Common Voice en bielorruso.

La relevancia de este modelo radica en su caracter practico: ofrece sintesis de voz para un idioma de bajos recursos como el bielorruso en un paquete ONNX ligero (aproximadamente 0,1 GB en el repositorio), lo que facilita su despliegue en entornos con recursos limitados, asistentes de voz embebidos y sistemas domoticos basados en OVOS. Glow-TTS es un modelo de sintesis no autorregresivo que genera espectrogramas mediante flujo normalizador y alineamiento monotono, lo que le confiere una inferencia rapida y estable.

El modelo se distribuye bajo licencia CC-BY-SA 4.0 y requiere un vocoder separado (HiFi-GAN, disponible tambien en el repositorio de Phoonnx) para convertir el espectrograma en audio. No se dispone de informacion sobre el numero de parametros ni sobre la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujo normalizador con alineamiento monotono) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | bielorruso (`be-BY`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX |
| Vocoder asociado | hifigan-be_by-common (HiFi-GAN) |
| Entrada de texto | caracteres (graphemes via GraphemePhonemizer) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz no autorregresivo que combina flujos normalizadores (normalizing flows) con un mecanismo de alineamiento monotono basado en programacion dinamica. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS genera el espectrograma completo en una sola pasada, lo que reduce la latencia y evita problemas de inestabilidad en secuencias largas. El modelo produce un espectrograma mel que posteriormente es convertido a forma de onda por un vocoder HiFi-GAN independiente.

El modelo original fue entrenado por Coqui sobre el corpus Common Voice en bielorruso. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o fine-tuning adicional. El front-end de texto utiliza un `GraphemePhonemizer` de la libreria `scriptconv`, que normaliza el texto y lo convierte directamente en caracteres de entrada al modelo, sin pasar por un sistema de fonemas explicito.

## Capacidades

- Sintesis de voz a partir de texto en bielorruso (`be-BY`).
- Generacion de espectrogramas mel mediante flujo normalizador no autorregresivo.
- Conversion de espectrograma a audio mediante el vocoder HiFi-GAN asociado.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto de entrada mediante `scriptconv` (GraphemePhonemizer).
- Inferencia en formato ONNX, apta para despliegue en CPU y entornos embebidos.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es exclusivamente TTS).

## Casos de uso

- Asistentes de voz domoticos con OVOS: el modelo se integra mediante el plugin `ovos-tts-plugin-phoonnx` y permite dotar de voz en bielorruso a asistentes locales sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en bielorruso: sistemas de monitorizacion o domotica pueden sintetizar mensajes hablados a partir de texto plano con baja latencia gracias a la inferencia no autorregresiva de Glow-TTS.
- Accesibilidad para personas con discapacidad visual: conversion de texto digital (articulos, correos, documentos) a audio en bielorruso en aplicaciones de escritorio o moviles.
- Generacion de audiolibros o contenido narrado: sintesis por lotes de grandes volumenes de texto en bielorruso, aprovechando la estabilidad de Glow-TTS en secuencias largas.
- Prototipado de interfaces conversacionales en bielorruso: desarrolladores que necesiten validar flujos de voz en este idioma pueden desplegar el modelo en local sin coste de API.
- Investigacion en TTS para lenguas de bajos recursos: sirve como linea base reproducible para comparar con modelos mas recientes en bielorruso, al estar empaquetado en ONNX y ser facilmente desplegable.
- Sistemas de anuncios publicos o kioscos interactivos: sintesis de mensajes dinamicos en bielorruso en entornos con hardware modesto (CPU), gracias al reducido tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es ligero (repositorio de 0,1 GB) y esta pensado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de pequeno tamano, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, aunque no se aportan datos concretos de consumo de memoria.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-be_by-common (este modelo) | be-BY | Glow-TTS | ONNX | CC-BY-SA 4.0 | no disponible | Hugging Face (Phoonnx) |
| Otros modelos Glow-TTS de la coleccion Phoonnx | multi (segun modelo) | Glow-TTS | ONNX | segun modelo | no disponible | Hugging Face (Phoonnx) |
| Modelos TTS multilingues genericos (p. ej. VITS, XTTS) | multi | VITS / autoregresivo | varios | variable | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta bielorruso (`be-BY`); no es multilingue.
- Es un modelo TTS: no genera texto, codigo ni razonamiento; no soporta tool calling ni agentes.
- Requiere un vocoder externo (HiFi-GAN) para producir audio; sin el, solo genera espectrogramas.
- La licencia CC-BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su uso comercial.
- No se dispone de informacion sobre sesgos, calidad de sintesis ni tasas de error en la documentacion proporcionada.
- El front-end basado en graphemes (sin fonemas explicitos) puede producir pronunciaciones menos precisas que sistemas con fonemizacion completa.
- El modelo procede de un release antiguo de Coqui TTS (v0.16.6); no se han documentado actualizaciones o mejoras posteriores.
- No se aportan datos sobre latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-be_by-common
- Vocoder asociado: https://huggingface.co/Phoonnx/hifigan-be_by-common
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Modelo original Coqui TTS (v0.16.6): https://github.com/coqui-ai/TTS/releases/download/v0.16.6/tts_models--be--common-voice--glow-tts.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
