# rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-female-en es un ajuste fino (fine-tune) de un solo hablante en ingles del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-Base, publicado por el usuario rohitdiwane en Hugging Face. El modelo base pertenece a la familia Qwen3-TTS de Alibaba Qwen y esta disenado para conversion de texto a voz (text-to-speech) con una frecuencia de muestreo de trabajo de 12 Hz en la representacion de tokens de audio.

El ajuste se ha realizado sobre el corpus LJSpeech 1.1 (dominio publico), que contiene una unica voz femenina en ingles (Linda Johnson) leyendo textos de no ficcion. Se usaron 600 clips aleatorios (unos 60 minutos de audio) de los 13.100 disponibles, divididos en 570 de entrenamiento y 30 de validacion, remuestreados de 22,05 kHz a 24 kHz. El entrenamiento se hizo durante 5 epocas en una unica GPU NVIDIA A10G, con batch size 4, acumulacion de gradientes 4 y tasa de aprendizaje 1e-5.

Su relevancia es limitada pero practica: demuestra el flujo de trabajo de personalizar un modelo TTS open source con un dataset pequeno y una sola GPU consumer/prosumer, y sirve como punto de partida para quien quiera clonar o adaptar una voz concreta en ingles con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (sintesis de voz basada en tokens de audio a 12 Hz); detalles internos no disponibles |
| Parametros totales | 905.788.672 (aproximadamente 0,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB |
| Pipeline | text-to-speech |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-TTS-12Hz-0.6B-Base, un sistema de texto a voz que opera sobre una representacion de audio a 12 Hz. La model card no detalla la arquitectura interna (tipo de backbone, codec de audio, mecanismo de condicionamiento por hablante), por lo que esos datos figuran como no disponibles. El checkpoint se carga mediante la libreria `qwen_tts` (`Qwen3TTSModel`) y expone una API de generacion con voz personalizada (`generate_custom_voice`) que acepta texto, identificador de hablante e idioma.

El ajuste fino partio del modelo base y se entreno sobre LJSpeech 1.1 con 600 clips (570 de entrenamiento, 30 de validacion), remuestreados de 22,05 kHz a 24 kHz. La configuracion fue: batch size 4, acumulacion de gradientes 4 (batch efectivo 16), learning rate 1e-5 y 5 epocas en una NVIDIA A10G. El checkpoint publicado corresponde a la ultima epoca (epoca 4 contando desde 0), con perdida de entrenamiento de 1,346 y perdida de validacion de 2,375. El autor indica que la seleccion del checkpoint se hizo por escucha subjetiva, no por metrica objetiva. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto plano.
- Generacion con voz personalizada mediante el parametro `speaker` de la API `generate_custom_voice`.
- Salida de audio en formato WAV a traves de `soundfile` (frecuencia de muestreo devuelta por el modelo).
- Inferencia en GPU con `device_map` y `dtype` configurables (el ejemplo usa `cuda:0` y `bfloat16`).
- Soporte de un unico hablante femenino en ingles (Linda Johnson, LJSpeech).
- No se documentan capacidades de clonacion de voz zero-shot, control de emocion, multilenguaje, tool calling ni agentes.

## Casos de uso

- Audiolibros y narracion de textos en ingles: el modelo puede leer parrafos largos con una voz femenina consistente, aprovechando que el dataset de entrenamiento proviene precisamente de lectura de no ficcion de LibriVox.
- Prototipado de asistentes de voz en ingles: integrable en un pipeline Python con `qwen_tts` para generar respuestas habladas en demos y pruebas de concepto.
- Generacion de avisos y locuciones para aplicaciones: frases cortas como anuncios de horarios o indicaciones ("The meeting starts at nine thirty...") son el tipo de entrada para el que el modelo fue ajustado.
- Accesibilidad y lectura de contenido: conversion de articulos, documentacion o correos a audio para usuarios con discapacidad visual, en entornos donde se requiera una voz unica y controlada.
- Creacion de contenido y videojuegos indie: voces de personaje unico en ingles para dialogos no interactivos, con licencia Apache 2.0 que facilita su uso comercial.
- Investigacion en TTS y personalizacion de voz: base reproducible para experimentos de fine-tuning con datasets pequenos en una sola GPU, comparando configuraciones de entrenamiento.
- Pruebas de integracion en pipelines de audio: generacion de clips sinteticos para testear sistemas de reconocimiento de voz o de procesamiento de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (1,346) y de validacion (2,375) en la epoca 4. El autor senala que no se realizo ninguna evaluacion formal de escucha (MOS u similar).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 0,9 B de parametros en bfloat16 (unos 1,8 GB de pesos) mas overhead de activaciones y codec de audio, se estima un rango de 3-6 GB, aunque es una estimacion no confirmada por el autor.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A10G (24 GB); para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque no hay mediciones publicadas.
- Opciones de despliegue: la model card solo documenta la libreria `qwen_tts` con PyTorch (`Qwen3TTSModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; su compatibilidad con esos motores es no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Notas |
|---|---|---|---|---|
| rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en | ~0,9 B | Ingles | Apache 2.0 | Fine-tune de un hablante sobre LJSpeech; checkpoint epoca 4 |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | ~0,9 B | No disponible en la informacion | No disponible en la informacion | Modelo base del que deriva este fine-tune |
| Otras alternativas TTS open source | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Un solo hablante: el modelo solo reproduce la voz femenina de Linda Johnson (LJSpeech); no soporta cambio de hablante ni clonacion de otras voces.
- Dataset de entrenamiento muy pequeno (600 clips, ~1 hora), lo que limita la cobertura fonetica, prosodica y de estilos.
- Sobreajuste probable: la perdida de validacion aumento durante el entrenamiento (2,375 en la epoca final), segun el propio autor.
- Sin evaluacion formal de escucha: la calidad se valido solo por escucha subjetiva del autor; no hay MOS ni metricas objetivas.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de alucinacion y artefactos de audio: como todo modelo TTS, puede producir pronunciaciones erroneas, cortes o ruido en entradas fuera de distribucion; no se documenta su comportamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS y del dataset LJSpeech (dominio publico) antes de desplegar en produccion.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validacion independiente.
- Detalles de arquitectura, contexto y cuantizacion no documentados: dificultan planificar el despliegue sin probar el modelo directamente.

## Enlaces

- Hugging Face: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset LJSpeech 1.1: https://keithito.com/LJ-Speech-Dataset/
- Muestras de audio: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en/resolve/main/samples/sample0.wav (y sample1.wav, sample2.wav en la misma ruta)
