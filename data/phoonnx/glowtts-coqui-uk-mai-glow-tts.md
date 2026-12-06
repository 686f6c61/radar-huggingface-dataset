# Phoonnx/glowtts-coqui-uk-mai-glow-tts

## Resumen

GlowTTS UK MAI es un modelo de sintesis de voz (text-to-speech) en formato ONNX, empaquetado por Phoonnx a partir del modelo original `tts_models--uk--mai--glow-tts` publicado por Coqui en la version 0.6.1 de su libreria TTS. El modelo convierte texto en ucraniano (`uk-UA`) en un espectrograma mel, que posteriormente se transforma en audio mediante el vocoder Multiband-MelGAN `multiband_melgan-uk_ua-mai`, descargado automaticamente por la libreria.

La arquitectura subyacente es Glow-TTS, un modelo de sintesis no autorregresivo basado en normalizing flows y alineamiento monotono (MAS) que genera espectrogramas en una sola pasada, lo que se traduce en una inferencia rapida y estable en comparacion con los modelos autorregresivos tipo Tacotron. El repositorio ocupa aproximadamente 0,1 GB y esta distribuido con licencia MIT.

Su relevancia actual reside en que permite desplegar TTS en ucraniano en entornos ligeros y offline: al estar exportado a ONNX y empaquetado para la libreria phoonnx, se puede integrar tanto en Python como en el ecosistema OVOS (OpenVoiceOS) mediante el plugin `ovos-tts-plugin-phoonnx`, sin depender de frameworks de deep learning pesados en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, alineamiento monotono, no autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ucraniano (`uk-UA`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Vocoder | Multiband-MelGAN `multiband_melgan-uk_ua-mai` (ONNX, descargado por phoonnx) |
| Entrada de texto | caracteres (front end `GraphemePhonemizer` de scriptconv) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una transformacion invertible entre la distribucion del espectrograma mel y una distribucion latente gaussiana. A diferencia de Tacotron 2, no utiliza atencion autorregresiva: emplea un alineamiento monotono con busqueda de ruta maxima (Monotonic Alignment Search, MAS) durante el entrenamiento, lo que permite generar el espectrograma completo en una sola pasada hacia adelante. Esto reduce la latencia y evita fallos tipicos de los modelos autorregresivos como repeticiones o saltos en la alineacion.

El modelo original fue entrenado por Coqui dentro de su suite TTS v0.6.1 sobre un corpus en ucraniano (`mai`, presumiblemente el conjunto de datos de Mykyta / MAI usado por Coqui para esta lengua). No se dispone en la informacion proporcionada del numero de tokens, horas de audio, composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicional; estos datos no estan disponibles. La innovacion practica del empaquetado de Phoonnx es la exportacion a ONNX y la integracion con un front end de grafemas (`GraphemePhonemizer`) que evita la necesidad de un diccionario fonetico externo, normalizando el texto mediante la libreria scriptconv.

## Capacidades

- Sintesis de voz en ucraniano (`uk-UA`) a partir de texto plano.
- Generacion de espectrograma mel mediante Glow-TTS y conversion a waveform con el vocoder Multiband-MelGAN.
- Entrada basada en grafemas: no requiere fonemizacion con diccionario, lo que simplifica el despliegue para texto no visto.
- Inferencia no autorregresiva en una sola pasada, adecuada para baja latencia.
- Ejecucion en ONNX Runtime, lo que permite despliegue en CPU y entornos embebidos.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- Capacidad multilingue: limitada al ucraniano; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz offline en ucraniano: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx` y permite respuestas habladas en dispositivos sin conexion, gracias a su ejecucion sobre ONNX Runtime y su tamano reducido (~0,1 GB).
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser no autorregresivo y ligero, puede sintetizar mensajes cortos con baja latencia en CPU, sin necesidad de GPU.
- Accesibilidad para personas con discapacidad visual: conversion de texto de interfaces, documentos o pantallas a voz en ucraniano dentro de lectores de pantalla o herramientas de escritorio.
- Generacion de audiolibros o contenido narrado por lotes: el pipeline texto -> espectrograma -> vocoder permite procesar grandes volumenes de texto de forma determinista y sin dependencia de servicios en la nube.
- Prototipado de interfaces conversacionales en ucraniano: util para desarrolladores que necesitan una voz de referencia rapida en demos y pruebas de integracion antes de invertir en modelos comerciales.
- Sistemas de anuncios en transporte publico o comercio: sintesis de mensajes dinamicos en ucraniano en dispositivos embebidos con recursos limitados, donde un modelo ONNX pequeno es preferible a soluciones basadas en la nube.
- Investigacion en TTS: al ser un modelo Glow-TTS reproducible con licencia MIT y pesos ONNX, sirve como linea base para experimentos de sintesis en lenguas eslavas o para comparar vocoders MelGAN frente a otros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) y la naturaleza ONNX del modelo, la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100, H100); el modelo no requiere VRAM significativa.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la arquitectura no autorregresiva de Glow-TTS es favorable a baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto / entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| GlowTTS UK MAI (este modelo) | Glow-TTS + Multiband-MelGAN | ucraniano (uk-UA) | ONNX | MIT | caracteres | Hugging Face (Phoonnx) |
| Coqui TTS `tts_models--uk--mai--glow-tts` | Glow-TTS + vocoder Coqui | ucraniano (uk-UA) | checkpoint PyTorch | MIT (segun lista Coqui) | caracteres | GitHub releases Coqui v0.6.1 |
| Otros Glow-TTS de la coleccion Phoonnx | Glow-TTS + MelGAN | varias lenguas | ONNX | MIT | caracteres | Hugging Face (Phoonnx) |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas. La comparativa se limita a parametros estructurales y disponibilidad.

## Limitaciones y advertencias

- El modelo solo sintetiza ucraniano; no es multilingue y no debe usarse con texto en otras lenguas sin esperar una calidad degradada.
- Al ser un modelo TTS, no razona ni comprende el texto: no puede corregir errores semanticos ni manejar entradas fuera de distribucion mas alla de la normalizacion de scriptconv.
- La entrada es por grafemas; palabras con ortografia irregular, abreviaturas o numeros dependen del front end de normalizacion y pueden pronunciarse de forma incorrecta.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus concreto puede reflejar las caracteristicas de los hablantes y el estilo de ese dataset (no disponible).
- Riesgo de artefactos y prosodia plana en frases largas o con puntuacion atipica, comun en modelos Glow-TTS con vocoder MelGAN.
- La licencia MIT del modelo original se declara en la lista de modelos de Coqui; conviene verificar los terminos del corpus de entrenamiento subyacente antes de un uso comercial a gran escala.
- El modelo depende de la libreria phoonnx y de scriptconv para el front end; cambios en esas dependencias pueden afectar a la reproducibilidad.
- No se han publicado benchmarks ni evaluaciones de calidad (MOS) en la informacion disponible, por lo que la calidad percibida debe validarse en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-coqui-uk-mai-glow-tts
- Modelo original Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--uk--mai--glow-tts.zip
- Vocoder: https://huggingface.co/Phoonnx/multiband_melgan-uk_ua-mai
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
