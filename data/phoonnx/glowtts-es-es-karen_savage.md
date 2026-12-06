# Phoonnx/glowtts-es-es-karen_savage

## Resumen

Glow-TTS en castellano (variante es-ES) empaquetado en formato ONNX por el proyecto Phoonnx a partir del modelo original de Rhasspy Larynx v1.0. Se trata de un sistema de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, que genera un espectrograma a partir de fonemas IPA obtenidos mediante el fonemizador gruut, y que posteriormente es convertido a audio por el vocoder HiFi-GAN multi-VCTK small. El modelo esta pensado para sintesis de voz offline en castellano de Espana, con una voz concreta identificada como "karen_savage".

El modelo no es un modelo de lenguaje ni un transformer generativo de texto: es un sistema TTS completo con un front-end de normalizacion textual y fonemizacion (scriptconv con gruut), un generador de espectrogramas (Glow-TTS) y un vocoder neuronal (HiFi-GAN). Su relevancia radica en que permite integrar sintesis de voz en castellano en asistentes de voz open source como OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, sin dependencia de servicios en la nube.

El repositorio es de tamano reducido (0,1 GB) y esta orientado a inferencia en CPU o GPU modesta, dado que Glow-TTS es una arquitectura ligera comparada con los TTS neuronales modernos basados en difusion o LLM. La licencia figura como "other" y la model card advierte explicitamente de que no hay licencia registrada, por lo que debe verificarse el release original de Rhasspy antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | es-ES (castellano de Espana) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python), plugin OVOS |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una correspondencia biyectiva entre fonemas y espectrogramas mel, permitiendo sintesis rapida y determinista sin necesidad de alineamientos externos (el alineamiento se aprende mediante monotonic alignment search). El modelo aqui empaquetado corresponde al release es-es_karen_savage-glow_tts de Rhasspy Larynx v1.0, entrenado sobre una voz concreta en castellano de Espana. La salida es un espectrograma que se convierte en audio mediante el vocoder HiFi-GAN multi-VCTK small, descargado automaticamente por phoonnx junto con la voz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o ajuste fino especifico. El front-end de texto no forma parte del modelo: phoonnx delega en scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante GruutPhonemizer (extra `scriptconv[gruut]`). Esta separacion implica que la calidad de la sintesis depende tanto del modelo como de la correccion de la fonemizacion.

## Capacidades

- Sintesis de voz (text-to-speech) en castellano de Espana a partir de texto plano.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio WAV con HiFi-GAN.
- Fonemizacion de entrada mediante gruut en alfabeto IPA (front-end externo, no incluido en el modelo).
- Integracion con asistentes de voz OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`.
- Inferencia offline en Python a traves de la libreria phoonnx.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada a es-ES; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz domoticos offline: integracion como modulo TTS en OVOS/Mycroft para leer respuestas del asistente en castellano sin enviar texto a servicios externos, seleccionando la voz en `mycroft.conf`.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o sistemas embebidos: el modelo es ligero (repo de 0,1 GB) y permite generar WAV localmente con latencia baja por frase.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en castellano en lectores de pantalla o aplicaciones de escritorio, ejecutandose en CPU.
- Generacion de audiolibros o contenido narrado por lotes: sintesis por frases con el vocoder HiFi-GAN, adecuada para pipelines offline de conversion de texto a audio.
- Pruebas y prototipado de interfaces conversacionales: su naturaleza determinista y su empaquetado ONNX facilitan la experimentacion rapida con voces en castellano antes de adoptar un TTS comercial.
- Sistemas de megafonia o avisos automatizados en entornos controlados (estaciones, comercios): sintesis local de mensajes predefinidos en castellano sin dependencia de red.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en castellano de Espana a partir de texto, con control total sobre el contenido sintetizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; Glow-TTS es una arquitectura ligera y el repositorio ocupa 0,1 GB, por lo que cabe holgadamente en GPUs de gama baja y en CPU.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer (por ejemplo, GTX 1060 o superior) es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna con unos pocos GB de VRAM; el dato exacto no esta disponible.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; el formato ONNX permite ejecucion con ONNX Runtime.
- Latencia y throughput estimados: no disponibles.
- Instalacion: `pip install --pre phoonnx "scriptconv[gruut]"`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-es-es-karen_savage (este modelo) | Glow-TTS + HiFi-GAN | es-ES | ONNX | other (sin licencia registrada) | Hugging Face (Phoonnx) |
| Otras voces Larynx es-ES | Glow-TTS + HiFi-GAN | es-ES | ONNX / tarball | segun release de Rhasspy | GitHub Rhasspy Larynx |
| Piper (voces es-ES) | VITS | es-ES | ONNX | MIT (segun proyecto) | GitHub Rhasspy/Piper |
| Coqui TTS (modelos es) | VITS / Tacotron2 | es | varios | segun modelo | GitHub Coqui |

La comparativa detallada de parametros, contexto y rendimiento no esta disponible en la informacion proporcionada. Como referencia cualitativa, Piper y Coqui TTS son alternativas consolidadas para TTS offline en castellano, pero no se dispone de datos de benchmarks comparativos en esta ficha.

## Limitaciones y advertencias

- Licencia "other" sin licencia registrada: la model card advierte explicitamente de que debe verificarse el release original de Rhasspy antes de usar el modelo, especialmente en contextos comerciales.
- Unica voz y unico idioma (es-ES): no cubre otras variantes del castellano ni otros idiomas.
- Dependencia de la fonemizacion externa (gruut/scriptconv): errores en la normalizacion textual o en la fonemizacion degradan la calidad del audio.
- Calidad limitada por el vocoder HiFi-GAN small, que puede producir artefactos en comparacion con vocoders de mayor tamano o TTS modernos basados en difusion.
- Riesgo de prosodia monotonica o incorrecta en frases largas o con puntuacion compleja, propio de arquitecturas Glow-TTS.
- No es un modelo de lenguaje: no razona, no sigue instrucciones complejas ni soporta tool calling.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre el hablante original de la voz.
- Fecha de creacion del repositorio en 2026 y muy pocas descargas (98) y likes (0): ecosistema y validacion comunitaria limitados.
- El modelo se distribuye como pesos ONNX para phoonnx; no se detallan procesos de cuantizacion ni optimizaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-es-es-karen_savage
- Release original de Rhasspy Larynx v1.0 (es-es_karen_savage): https://github.com/rhasspy/larynx/releases/download/v1.0/es-es_karen_savage-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
