# Phoonnx/glowtts-ru-ru-hajdurova

## Resumen

GlowTTS-ru-RU-Hajdurova es un modelo de sintesis de voz (text-to-speech) en ruso, empaquetado en formato ONNX por Phoonnx a partir de un modelo original de Rhasspy perteneciente al proyecto Larynx. El modelo toma fonemas del idioma ruso en notacion IPA generados por el fonemizador gruut y produce un espectrograma que posteriormente convierte en audio mediante el vocoder HiFi-GAN multi-VCTK small. No se trata de un modelo de lenguaje generativo, sino de un sistema acustico especializado en la conversion de texto a voz para una unica voz y un unico idioma.

La relevancia de este modelo reside en su empaquetado: Phoonnx lo distribuye como un artefacto ONNX listo para ejecutarse en Python y en el ecosistema OVOS (Open Voice OS), lo que simplifica su integracion en asistentes de voz y aplicaciones de sintesis sin requerir el stack original de entrenamiento. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto orientado a inferencia en CPU o GPU de gama baja.

La ficha se basa exclusivamente en la model card publicada por Phoonnx. No se dispone de informacion sobre el proceso de entrenamiento, el numero de parametros, los datos utilizados ni los resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Glow-TTS, un modelo acustico basado en normalizing flows que aprende una correspondencia alineada entre secuencias de fonemas y espectrogramas mel sin necesidad de un alineador externo explicito, gracias a su mecanismo de busqueda de alineamiento monotono. La salida del modelo es un espectrograma que se convierte en forma de onda mediante el vocoder HiFi-GAN multi-VCTK small, descargado automaticamente por phoonnx junto con la voz.

El modelo original procede del proyecto Larynx de Rhasspy (release v1.0, archivo `ru-ru_hajdurova-glow_tts.tar.gz`). Phoonnx lo ha convertido a ONNX y lo ha integrado en su libreria de sintesis. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el hablante concreto (la denominacion "hajdurova" sugiere un nombre de voz, pero no se detalla), ni sobre el uso de tecnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto escrito.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel y sintesis de audio WAV mediante el vocoder HiFi-GAN.
- Integracion en Python a traves de `phoonnx.model_manager.TTSModelManager`.
- Integracion en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Una unica voz identificada como `larynx/ru-ru-hajdurova-glow_tts`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en ruso: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente, seleccionando la voz mediante la configuracion de `mycroft.conf`.
- Lectura de notificaciones y alertas: en aplicaciones de escritorio o domotica que necesiten anunciar eventos en ruso, el modelo genera audio WAV de forma local sin depender de servicios en la nube.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual que consuman contenido en ruso, aprovechando la ejecucion local y el reducido tamano del modelo (0,1 GB).
- Generacion de audiolibros o podcasts automatizados: sintesis por lotes de parrafos en ruso, concatenando los WAV generados por cada frase.
- Pruebas de integracion en pipelines de CI: al ser un artefacto ONNX pequeno, puede desplegarse en contenedores ligeros para validar flujos de TTS en pruebas automatizadas.
- Prototipado de interfaces conversacionales en ruso: desarrolladores que necesiten una voz rapida y local para demos o pruebas de usabilidad sin coste de API.
- Educacion de idiomas: generacion de pronunciaciones de referencia en ruso a partir de texto, usando la conversion a fonemas IPA de gruut.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, por lo que la inferencia deberia caber en GPU consumer con pocos GB de VRAM, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por el tamano del artefacto, es plausible su ejecucion en CPU y en GPUs de gama baja, pero no se confirma en la model card.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| glowtts-ru-ru-hajdurova (este) | Glow-TTS + HiFi-GAN | ru-RU | ONNX | other (sin registrar) | no aplica |
| Otras voces Glow-TTS de la coleccion Phoonnx | Glow-TTS + HiFi-GAN | varios | ONNX | variable | no aplica |
| Modelos TTS de Rhasspy Larynx originales | Glow-TTS | varios | tar.gz (stack Larynx) | variable | no aplica |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo mono-idioma: solo sintetiza ruso (ru-RU); el texto en otros idiomas no se procesara correctamente.
- Una unica voz: no hay seleccion de hablante ni control de estilo mas alla de la voz `hajdurova`.
- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar el release upstream antes de usarlo. El uso comercial no esta garantizado.
- Dependencia del front-end gruut: la calidad de la sintesis depende de la correcta fonemizacion del texto de entrada; errores en la normalizacion afectan al audio.
- Riesgo de artefactos acusticos: como todo modelo TTS basado en Glow-TTS con vocoder HiFi-GAN, puede producir pronunciaciones imprecisas en palabras poco frecuentes o nombres propios.
- Sin informacion de sesgos: no se documentan sesgos del hablante ni caracteristicas del dataset de entrenamiento.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan estimar la calidad objetiva (MOS, WER) frente a alternativas.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la vigencia del repositorio antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-ru-ru-hajdurova
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release upstream de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/ru-ru_hajdurova-glow_tts.tar.gz
