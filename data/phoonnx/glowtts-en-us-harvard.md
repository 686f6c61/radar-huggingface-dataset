# Phoonnx/glowtts-en-us-harvard

## Resumen

GlowTTS en-US Harvard es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx para su uso con la libreria ONNX `phoonnx`. El modelo convierte texto en ingles estadounidense, representado como fonemas IPA mediante el fonemizador gruut, en un espectrograma que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small.

Se trata de un modelo ligero (el repositorio completo ocupa aproximadamente 0,1 GB) orientado a sintesis de voz local, sin dependencia de servicios en la nube, y pensado para integrarse en asistentes de voz y sistemas embebidos. Su relevancia actual radica en que permite despliegue en CPU y dispositivos de bajos recursos gracias al formato ONNX, y en su integracion con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos exactos de entrenamiento en la informacion proporcionada. La licencia figura como "other" y la model card advierte explicitamente de que no hay licencia registrada, por lo que es necesario consultar la release original de Larynx antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, text-to-spectrogram) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX (empaquetado para phoonnx) |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en normalizing flows que aprende una correspondencia directa entre secuencias de fonemas y espectrogramas mel, sin necesidad de alineamientos externos ni de atencion autoregresiva. La alineacion entre texto y audio se obtiene mediante busqueda de caminos monotoninos (monotonic alignment search), lo que permite una generacion rapida y paralela del espectrograma. El vocoder HiFi-GAN multi-VCTK small se encarga de convertir ese espectrograma en forma de onda de audio.

El modelo original fue entrenado por Rhasspy dentro del proyecto Larynx, utilizando el corpus Harvard (en-us-harvard) para la voz en ingles estadounidense. No se dispone en la informacion proporcionada de datos sobre el numero de horas de audio, el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning preferencial, ya que estos modelos TTS no siguen ese paradigma. Tampoco se detalla si hubo innovaciones adicionales mas alla de las propias de Glow-TTS.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (`en-US`).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en `scriptconv`.
- Generacion de espectrogramas mel y conversion a audio WAV mediante el vocoder HiFi-GAN.
- Ejecucion local en formato ONNX, sin dependencia de APIs externas.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programatico desde Python a traves de `TTSModelManager` y la interfaz `voice.synthesize_wav`.
- No soporta tool calling, function calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS o en asistentes domesticos que requieran sintesis de voz sin conexion, gracias a su formato ONNX y su bajo peso (~0,1 GB), lo que permite ejecucion en dispositivos de bajos recursos.
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede convertir mensajes de estado en audio en tiempo real con latencia baja al no ser autoregresivo.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles, ejecutandose localmente y preservando la privacidad del contenido leido.
- Audiolibros y contenido narrado de dominio publico: generacion de narraciones en ingles estadounidense para textos largos, dividiendo el texto en frases y sintetizando cada una con el vocoder.
- Pruebas de calidad de audio y pipelines de TTS: uso como modelo de referencia ligero en entornos de desarrollo para validar integraciones de `phoonnx`, `scriptconv` y el vocoder HiFi-GAN antes de desplegar modelos mayores.
- Sistemas embebidos y Raspberry Pi: despliegue en hardware con recursos limitados gracias al formato ONNX y a la ausencia de atencion autoregresiva, que reduce los requisitos de memoria y computo.
- Prototipado de interfaces conversacionales: generacion rapida de respuestas habladas en ingles para demos de chatbots o agentes de voz antes de invertir en modelos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) se estima un consumo de memoria muy bajo, del orden de cientos de MB incluyendo el vocoder, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Al ser un modelo ONNX ligero, es probable que funcione en CPU, pero no se especifica en la model card.
- Compatibilidad con GPU de consumo: no confirmada; por tamano deberia caber en cualquier GPU de consumo moderna, pero no hay datos oficiales.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (TTS Glow-TTS en ingles). Se puede mencionar que existen otros modelos de la coleccion Glow-TTS empaquetados por Phoonnx, pero no se detallan sus caracteristicas ni se ofrecen comparaciones cuantitativas.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar la release upstream de Larynx antes de usar el modelo. El uso comercial no esta garantizado.
- Idioma limitado: solo soporta ingles estadounidense (`en-US`); no se ha entrenado para otros idiomas ni acentos.
- Dependencia del front-end de texto: requiere el fonemizador gruut y la libreria `scriptconv` con el extra `scriptconv[gruut]`; un fallo en la normalizacion del texto afecta directamente a la calidad del audio.
- Calidad de voz: al ser un modelo Glow-TTS de tipo small con vocoder HiFi-GAN small, la calidad no es comparable a la de modelos neuronales modernos de mayor tamano; puede presentar artefactos en prosodia y entonacion.
- Riesgo de alucinacion en TTS: puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o nombres propios, aunque no genera contenido inventado como un LLM.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con el corpus Harvard (lectura de dominio publico) la voz puede sonar formal y poco natural en contextos coloquiales.
- Sin soporte de emociones ni control de estilo: no se documentan capacidades de control de prosodia, emocion o velocidad mas alla de lo que permita el pipeline.
- Fecha de creacion futura en los metadatos (2026-11-14): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.
- Sin benchmarks publicados: no es posible evaluar su rendimiento objetivamente frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-harvard
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_harvard-glow_tts.tar.gz
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
