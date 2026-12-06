# Phoonnx/glowtts-en_us-cmu_fem

## Resumen

Glow-TTS en_us_cmu_fem es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de Rhasspy, concretamente del proyecto Larynx v1.0, y emplea la arquitectura Glow-TTS para generar espectrogramas a partir de fonemas IPA, que posteriormente son convertidos en audio por el vocoder HiFi-GAN multi-VCTK small.

El modelo se distribuye en formato ONNX dentro del repositorio de Phoonnx, con un tamano de repositorio de 0,1 GB, lo que lo hace adecuado para despliegues ligeros en entornos de produccion y dispositivos con recursos limitados. Esta pensado para integrarse en pipelines de sintesis de voz dentro del ecosistema OVOS (Open Voice OS) y en aplicaciones Python que necesiten generacion de voz en tiempo real.

Su relevancia actual radica en que ofrece una alternativa ligera y de codigo abierto (aunque con licencia sin especificar) para TTS en ingles, integrable mediante la libreria phoonnx y el fonemizador gruut, sin necesidad de infraestructura de GPU dedicada. Es un modelo de voz femenina entrenado sobre el corpus CMU para ingles estadounidense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, generacion de espectrogramas) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (formato ONNX, cuantizacion no especificada) |
| Idiomas soportados | en-US |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que transforma fonemas en espectrogramas mel. A diferencia de los modelos autorregresivos, Glow-TTS permite sintesis paralela, lo que reduce la latencia. El modelo genera un espectrograma que posteriormente es convertido a forma de onda por el vocoder HiFi-GAN multi-VCTK small, descargado automaticamente por phoonnx junto con la voz.

El modelo original fue entrenado por Rhasspy para el proyecto Larynx v1.0 sobre el corpus CMU para ingles estadounidense con voz femenina. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El front-end de texto utiliza el fonemizador gruut de scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio WAV mediante HiFi-GAN.
- Normalizacion y fonemizacion de texto mediante gruut (scriptconv).
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en Python a traves de la libreria phoonnx con modelos ONNX.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente a en-US.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra directamente como plugin TTS en mycroft.conf, permitiendo sintesis de respuestas en ingles en asistentes domesticos sin necesidad de GPU.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en aplicaciones de monitorizacion o domotica, con latencia baja gracias a la generacion paralela de Glow-TTS.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual en entornos en ingles.
- Generacion de audiolibros o podcasts automatizados: sintesis por lotes de texto largo en ingles estadounidense con voz femenina consistente.
- Pruebas y prototipado de interfaces de voz: integracion rapida en pipelines de desarrollo gracias al formato ONNX y a la instalacion via pip de phoonnx.
- Sistemas embebidos y dispositivos de borde: el reducido tamano del repositorio (0,1 GB) y el formato ONNX permiten despliegue en Raspberry Pi u otros dispositivos con recursos limitados.
- Generacion de avisos en ingles en aplicaciones de telefonia o IVR: sintesis de mensajes pregrabados dinamicamente en en-US.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, se espera que quepa en CPU sin GPU dedicada.
- GPU recomendadas: no especificadas; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo es lo suficientemente pequeno para ejecutarse en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS.
- Latencia y throughput estimados: no disponibles; Glow-TTS permite sintesis paralela, lo que reduce la latencia frente a modelos autorregresivos, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto/uso |
|---|---|---|---|---|---|
| Glow-TTS en_us_cmu_fem (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin especificar) | TTS ligero para OVOS |
| Piper (rhasspy) | VITS | Multiples | ONNX | MIT (segun proyecto) | TTS ligero para dispositivos de borde |
| Coqui TTS (XTTS) | VITS/flow | Multiples | PyTorch | MPL 2.0 / Coqui | TTS de alta calidad con clonacion |
| Larynx (original) | Glow-TTS + HiFi-GAN | Multiples | PyTorch/ONNX | MIT (segun proyecto) | TTS para Rhasspy |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia sin especificar ("other"): no se registra licencia para este modelo; es imprescindible consultar la licencia del release upstream de Rhasspy antes de cualquier uso comercial.
- Idioma limitado exclusivamente a ingles estadounidense (en-US); no soporta otros idiomas.
- Voz femenina unica: no hay variantes de voz en este repositorio.
- Riesgo de alucinacion o artefactos en la sintesis: como todo modelo TTS, puede generar pronunciaciones incorrectas ante texto anomalo, siglas o palabras fuera del vocabulario entrenado.
- Dependencia del fonemizador gruut: la calidad de la sintesis depende de la correcta fonemizacion del texto de entrada.
- Requiere el vocoder HiFi-GAN multi-VCTK small, que phoonnx descarga automaticamente; sin el, no se puede generar audio.
- No es un modelo de lenguaje: no soporta razonamiento, tool calling ni generacion de texto.
- Sin datos publicados de benchmarks ni evaluaciones de calidad subjetiva (MOS) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_fem
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_fem-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
