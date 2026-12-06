# Phoonnx/glowtts-de-de-hokuspokus

## Resumen

Glow-TTS de-de-hokuspokus es un modelo de sintesis de voz (text-to-speech) en aleman, empaquetado en formato ONNX para su uso con la libreria phoonnx. El modelo original fue desarrollado por Rhasspy como parte del proyecto Larynx v1.0, y esta version ha sido reempaquetada por Phoonnx para su integracion en el ecosistema OVOS (Open Voice OS). Se trata de un modelo Glow-TTS que genera espectrogramas a partir de fonemas IPA, que posteriormente son convertidos a audio por el vocoder HiFi-GAN multi-VCTK small.

El modelo resuelve el problema de la sintesis de voz local y offline en aleman, sin dependencia de servicios en la nube. Su empaquetado en ONNX y su integracion con phoonnx lo hacen adecuado para asistentes de voz embebidos y sistemas de domotica que requieren TTS de baja latencia en hardware modesto. El repositorio ocupa solo 0,1 GB, lo que refleja un modelo compacto orientado a despliegue en dispositivos con recursos limitados.

La relevancia actual del modelo radica en su integracion con el stack OVOS y su formato ONNX, que permite inferencia en CPU sin necesidad de GPU. No obstante, se trata de un modelo derivado de un proyecto (Larynx) cuya ultima version data de 2021, por lo que su rendimiento y naturalidad estan por debajo de los modelos TTS neuronales mas recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based generative model) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, precision no especificada) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que mapea secuencias de fonemas a espectrogramas mel. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS permite sintesis paralela, lo que reduce la latencia de inferencia. El modelo utiliza un encoder de texto, un bloque de flow reversible y un decoder que produce el espectrograma. La alineacion entre texto y audio se aprende mediante monotonic alignment search (MAS) durante el entrenamiento, sin necesidad de alineaciones externas.

El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0, un proyecto de TTS local para asistentes de voz. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El front-end de texto utiliza el fonemizador gruut para convertir texto aleman en fonemas IPA, que son la entrada directa del modelo. El vocoder HiFi-GAN multi-VCTK small convierte el espectrograma generado en audio waveform.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto escrito.
- Generacion de espectrogramas mel mediante arquitectura Glow-TTS con sintesis paralela (no autorregresiva).
- Conversion de espectrograma a audio mediante vocoder HiFi-GAN.
- Normalizacion y fonemizacion de texto de entrada mediante scriptconv con el fonemizador gruut.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Inferencia en CPU gracias al formato ONNX, sin requerir GPU.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-step (es un modelo exclusivamente TTS).
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Asistentes de voz locales en aleman: el modelo puede integrarse en OVOS para proporcionar respuestas habladas en un asistente domestico sin conexion a internet, usando el plugin ovos-tts-plugin-phoonnx y seleccionando la voz en mycroft.conf.

- Domotica y control por voz: en sistemas de hogar inteligente que requieren confirmaciones habladas en aleman (por ejemplo, "la luz del salon se ha encendido"), el modelo genera audio de forma local con baja latencia gracias a la sintesis paralela de Glow-TTS.

- Lectura de notificaciones y alertas: el modelo puede sintetizar mensajes cortos de sistemas de monitorizacion o alertas en aleman, integrándose en pipelines de notificaciones por voz sin depender de APIs externas.

- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aleman para lectores de pantalla o aplicaciones de accesibilidad que requieren un TTS ligero que funcione en hardware modesto.

- Pruebas y prototipado de interfaces de voz: desarrolladores que necesitan un TTS aleman rapido para prototipar interacciones de voz pueden usar el modelo con phoonnx en Python sin configurar infraestructura de GPU.

- Generacion de audio para contenido educativo o documentacion: sintesis de textos alemanes para materiales de aprendizaje, tutoriales o documentacion tecnica en formato audio, aprovechando la capacidad de procesar frases completas.

- Integracion en sistemas embebidos: gracias al formato ONNX y al tamano reducido del repositorio (0,1 GB), el modelo puede desplegarse en dispositivos con recursos limitados como Raspberry Pi u otros SBC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que funcione en CPU sin GPU dedicada, pero no se especifican requisitos exactos.
- GPU recomendadas: no disponible; el modelo esta disenado para inferencia en CPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del repositorio, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, y cualquier runtime compatible con ONNX (ONNX Runtime).
- Latencia y throughput estimados: no disponibles; la arquitectura Glow-TTS permite sintesis paralela, lo que reduce la latencia frente a modelos autorregresivos, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-de-de-hokuspokus (este modelo) | no disponible | no aplica | de-DE | other (sin registrar) | ONNX | Hugging Face (Phoonnx) |
| Piper TTS (voces alemanas) | no disponible | no aplica | de-DE | MIT (segun proyecto) | ONNX | GitHub / Hugging Face |
| Coqui TTS (XTTS v2) | no disponible | no aplica | multilingue (incluye de) | Coqui Public Model License | PyTorch | Hugging Face / GitHub |
| VITS aleman (Larynx) | no disponible | no aplica | de-DE | other (segun release) | ONNX / tflite | GitHub (rhasspy/larynx) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada para este modelo y recomienda consultar el release upstream antes de usarlo. Esto supone un riesgo legal para uso comercial.
- Modelo derivado de Larynx v1.0 (2021): la calidad de sintesis y naturalidad esta por debajo de modelos TTS neuronales mas recientes como XTTS v2 o Piper.
- Idioma unico: solo soporta aleman (de-DE); no es multilingue.
- Dependencia del front-end gruut: la calidad de la sintesis depende de la correcta fonemizacion del texto de entrada; errores en la normalizacion pueden degradar el audio.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos en la model card, pero al ser un modelo entrenado con datos no especificados, pueden existir sesgos en la pronunciacion o prosodia.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- Sin soporte de SSML ni control prosodico avanzado documentado.
- El vocoder se descarga junto con la voz mediante phoonnx; requiere gestion de dependencias adicional.
- No apto para aplicaciones que requieran clonacion de voz, emociones o control fino de prosodia.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de-de-hokuspokus
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_hokuspokus-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en Hugging Face: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
