# Phoonnx/glowtts-uk_ua-mai

## Resumen

Glow-TTS uk_ua-mai es un modelo de sintesis de voz (text-to-speech) para ucraniano, empaquetado en formato ONNX por Phoonnx a partir del modelo original publicado por Coqui en su suite TTS v0.6.1. El modelo emplea la arquitectura Glow-TTS, un modelo generativo de flujo normalizador que transforma texto en espectrogramas mel, y requiere un vocoder externo (en este caso multiband_melgan-uk_ua-mai) para convertir dichos espectrogramas en audio. El repositorio pesa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

La relevancia de este modelo radica en su integracion con el ecosistema phoonnx y OVOS, que permite desplegar sintesis de voz en ucraniano en entornos Python y en asistentes de voz de codigo abierto sin depender de la infraestructura original de Coqui. El front-end de texto utiliza el fonemizador de grafemas de la libreria scriptconv, lo que simplifica la conversion de texto a la entrada del modelo.

Se trata de un modelo especializado y de nicho: un unico idioma (ucraniano), sin capacidades multimodales ni de razonamiento, orientado exclusivamente a la generacion de audio a partir de texto. Su valor esta en ofrecer una voz ucraniana ligera y ejecutable en local dentro de pipelines TTS de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujo normalizador sobre espectrogramas mel) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ucraniano (uk-UA) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Vocoder asociado | multiband_melgan-uk_ua-mai |
| Entrada de texto | caracteres del texto (fonemizador de grafemas) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en flujos normalizadores (normalizing flows) que aprende una transformacion invertible entre la distribucion del texto y la distribucion de los espectrogramas mel. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS genera el espectrograma de forma paralela, lo que reduce la latencia de inferencia. El modelo produce espectrogramas mel que posteriormente son convertidos a forma de onda por un vocoder neuronal independiente, en este caso MultiBand-MelGAN.

El modelo fue entrenado originalmente por Coqui y publicado en su release v0.6.1 de la suite TTS. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las propias de la arquitectura Glow-TTS. El empaquetado por parte de Phoonnx consiste en la conversion a ONNX y la integracion con la libreria phoonnx y el fonemizador de grafemas de scriptconv, sin reentrenamiento indicado.

## Capacidades

- Sintesis de voz a partir de texto en ucraniano (uk-UA).
- Generacion de espectrogramas mel que requieren un vocoder externo para producir audio.
- Normalizacion y conversion de texto mediante el fonemizador de grafemas de scriptconv.
- Integracion con el gestor de voces de phoonnx (`TTSModelManager`).
- Uso como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Salida de audio en formato WAV mediante la API `synthesize_wav`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking.

## Casos de uso

- Asistentes de voz en ucraniano con OVOS: el modelo se integra como plugin TTS y permite que un asistente de codigo abierto responda en ucraniano configurando la voz `coqui-uk-mai-glow-tts` en `mycroft.conf`.
- Lectura de contenido en aplicaciones de accesibilidad: conversion de articulos o notificaciones a audio para usuarios ucranianos con discapacidad visual, ejecutable en local gracias al formato ONNX.
- Generacion de audiolibros o narraciones: sintesis por lotes de textos largos divididos en frases, usando la API de phoonnx para producir ficheros WAV.
- Locuciones para sistemas de megafonia o avisos automatizados: generacion de mensajes de voz pregrabados en ucraniano para transporte, comercio o servicios publicos.
- Prototipado de interfaces de voz: desarrollo de demos y pruebas de concepto de asistentes conversacionales en ucraniano sin coste de API, con licencia MIT.
- Investigacion en TTS de bajo recursos: uso como linea base para experimentos de sintesis en ucraniano, comparando arquitecturas de flujo frente a autorregresivas.
- Integracion en pipelines de localizacion de contenido: generacion automatica de pistas de audio en ucraniano a partir de textos traducidos en flujos de publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa ~0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requieren modelos de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (e incluso es viable en CPU).
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| Glow-TTS uk_ua-mai (este modelo) | ucraniano | Glow-TTS + MultiBand-MelGAN | MIT | ONNX | no disponible |
| Otras voces Glow-TTS de la coleccion Phoonnx | varios | Glow-TTS | MIT (segun upstream) | ONNX | no disponible |
| Modelos TTS de Coqui v0.6.1 (upstream) | varios | Glow-TTS, Tacotron 2, etc. | MIT | PyTorch | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un unico idioma: solo sintetiza ucraniano; no soporta otros idiomas.
- Requiere un vocoder externo (multiband_melgan-uk_ua-mai) para producir audio; sin el, solo genera espectrogramas.
- No se dispone de informacion sobre sesgos, calidad subjetiva (MOS) ni evaluaciones de robustez.
- Riesgo de pronunciacion incorrecta en nombres propios, siglas o texto no normalizado, dado que el front-end usa un fonemizador de grafemas.
- Sin datos publicados sobre limites de longitud de texto por inferencia; conviene dividir entradas largas en frases.
- Licencia MIT declarada por el upstream en la lista de modelos de Coqui TTS; conviene verificar los terminos del modelo original antes de uso comercial.
- Modelo de nicho con bajo numero de descargas (97) y sin likes, lo que sugiere escasa validacion por parte de la comunidad.
- No apto para tareas de razonamiento, codigo, vision ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-uk_ua-mai
- Vocoder: https://huggingface.co/Phoonnx/multiband_melgan-uk_ua-mai
- Upstream Coqui TTS v0.6.1: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--uk--mai--glow-tts.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
