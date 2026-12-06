# Phoonnx/glowtts-de_de-rebecca_braunert_plunkett

## Resumen

Glow-TTS de Rhasspy para aleman (de-DE), empaquetado en formato ONNX por Phoonnx para su uso con la libreria de sintesis de voz phoonnx. Se trata de un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, originalmente publicado por Rhasspy dentro del proyecto Larynx v1.0, y ahora redistribuido como un paquete ONNX listo para ejecutar en Python y en el ecosistema OVOS. La voz concreta corresponde a la variante `de-de_rebecca_braunert_plunkett`, entrenada sobre un corpus de habla alemana.

El modelo no genera audio directamente: produce un espectrograma a partir de fonemas de entrada, que despues es convertido a onda de audio por un vocoder separado, en este caso `hifigan-multi-vctk-small`, descargado automaticamente por phoonnx junto con la voz. La entrada de texto no es texto crudo sino fonemas gruut en alfabeto IPA, de modo que el pipeline requiere una etapa previa de normalizacion y fonemizacion a cargo de la libreria scriptconv.

Es relevante para desarrolladores que necesitan TTS local, ligero y sin dependencias de servicios en la nube para aleman, especialmente en asistentes de voz embebidos (OVOS/Mycroft) o en pipelines de sintesis por lotes. El repositorio ocupa aproximadamente 0,1 GB y el modelo tiene un uso muy limitado en Hugging Face (95 descargas, 0 likes), lo que refleja su caracter de paquete de redistribucion mas que de modelo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico generativo basado en flujo normalizador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Larynx) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small (ONNX, descargado por phoonnx) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz de tipo text-to-spectrogram basado en flujos normalizadores invertibles. A diferencia de los modelos autoregresivos como Tacotron 2, Glow-TTS aprende una asignacion biyectiva entre fonemas y marcos de espectrograma mediante un flujo condicionado por la secuencia de texto, lo que permite sintesis en paralelo y, por tanto, una generacion mas rapida que los enfoques autoregresivos. El modelo original fue propuesto por Kim et al. (2020) y adoptado por Rhasspy en Larynx como motor acustico junto a vocoders HiFi-GAN.

El entrenamiento de esta voz concreta fue realizado por Rhasspy sobre el corpus `de-de_rebecca_braunert_plunkett`, un conjunto de datos de habla alemana. No se dispone en la informacion proporcionada del numero de tokens, horas de audio, composicion exacta del dataset ni del procedimiento de ajuste (si hubo RLHF, DPO u otras tecnicas, que en TTS no son habituales). Tampoco se documentan innovaciones adicionales mas alla de las propias de Glow-TTS. El empaquetado de Phoonnx se limita a convertir los pesos originales a ONNX y a integrar el vocoder HiFi-GAN multi-VCTK small, sin reentrenamiento indicado.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto, con salida en fichero WAV mediante `synthesize_wav`.
- Generacion de espectrogramas mel a partir de fonemas gruut en alfabeto IPA.
- Conversion de espectrograma a audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`, descargado automaticamente.
- Integracion con OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y fonemizacion de texto delegadas a scriptconv (extra `scriptconv[gruut]`).
- Ejecucion local sobre ONNX Runtime, sin llamadas a servicios externos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del aleman.

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: la voz se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, de modo que un asistente domestico en aleman puede responder con sintesis local sin depender de la nube.
- Sintesis por lotes de audiolibros o avisos en aleman: el modelo puede procesar frases de forma independiente y escribir cada resultado en un WAV, lo que encaja en pipelines de generacion masiva de audio.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o sistemas de megafonia en aleman, aprovechando el tamano reducido del paquete (~0,1 GB) y la ejecucion en CPU mediante ONNX Runtime.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de usuario en aleman, con despliegue local que evita enviar contenido del usuario a terceros.
- Pruebas de integracion en CI/CD de aplicaciones de voz: al ser un paquete ONNX determinista y ligero, sirve para validar pipelines de TTS en tests automatizados sin coste de API.
- Prototipado de interfaces conversacionales en aleman: permite evaluar la calidad de la voz y el pipeline de fonemizacion gruut antes de invertir en un modelo TTS de mayor calidad.
- Generacion de contenido educativo o de entrenamiento auditivo en aleman, donde se necesita una voz consistente y reproducible a partir de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamano del repositorio (~0,1 GB) y el uso de ONNX Runtime, es previsible que quepa en CPU y en GPUs de gama baja, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU especificos.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: phoonnx (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. Glow-TTS permite sintesis en paralelo por su naturaleza no autoregresiva, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-de_de-rebecca_braunert_plunkett (este modelo) | Glow-TTS + HiFi-GAN | de-DE | ONNX | other (sin registrar) | Hugging Face, 95 descargas |
| Otras voces Larynx de Rhasspy | Glow-TTS + HiFi-GAN | varios | original / ONNX | segun release upstream | GitHub rhasspy/larynx |
| Coleccion Glow-TTS de Phoonnx | Glow-TTS + HiFi-GAN | varios | ONNX | other | Hugging Face (coleccion Phoonnx) |

No se dispone de datos de benchmarks ni de parametros para establecer una comparacion cuantitativa con alternativas. Las voces de la coleccion Glow-TTS de Phoonnx comparten arquitectura y pipeline, diferenciandose principalmente por el idioma y la voz entrenada.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar el release upstream de Larynx antes de usarlo. El uso comercial no esta garantizado.
- Solo aleman (de-DE): no soporta otros idiomas ni variantes regionales.
- Requiere fonemizacion previa con gruut: el texto crudo no se acepta directamente, lo que anade una dependencia (`scriptconv[gruut]`) y pasos de normalizacion.
- Dependencia de un vocoder externo: la calidad final del audio depende de `hifigan-multi-vctk-small`, que phoonnx descarga por separado.
- Riesgo de alucinacion acustica y errores de pronunciacion en palabras fuera del vocabulario o nombres propios, habitual en modelos TTS entrenados sobre corpus limitados.
- Sesgos potenciales derivados del corpus de entrenamiento (una unica voz y un registro concreto de habla), que pueden afectar a la naturalidad en dominios distintos.
- Sin datos publicados de benchmarks, latencia ni requisitos de hardware, lo que dificulta estimar su idoneidad en produccion.
- Uso muy limitado en la comunidad (95 descargas, 0 likes): menor probabilidad de soporte o mantenimiento.
- No apto para tareas de razonamiento, codigo, vision ni agentes; es exclusivamente un modelo de sintesis de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de_de-rebecca_braunert_plunkett
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_rebecca_braunert_plunkett-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- phoonnx (repositorio): https://github.com/TigreGotico/phoonnx
- scriptconv (repositorio): https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
