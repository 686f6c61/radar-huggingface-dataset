# Phoonnx/matcha-proxectonos_icia-matcha-phonemes-ljspeech

## Resumen

matcha-gl_es-icia_phonemes_ljspeech-cotovia es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nós y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo esta especializado en la sintesis de voz en gallego (codigo `gl-ES`) y toma como entrada fonemas en el alfabeto Cotovia, un estandar de transcripcion fonetica para esta lengua.

El modelo no es un modelo de lenguaje generativo ni un transformer autoregresivo de gran escala, sino un sistema TTS acustico de tipo flow-matching que convierte secuencias de fonemas en formas de onda de audio. Su relevancia radica en que proporciona una via practica para integrar sintesis de voz en gallego en asistentes de voz y aplicaciones de accesibilidad dentro del ecosistema OVOS, sin necesidad de infraestructura de GPU dedicada, gracias a su empaquetado en ONNX.

El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata de un modelo compacto orientado a inferencia ligera. La licencia declarada es Apache 2.0, lo que permite uso comercial y modificacion con atribucion. No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto ni los datos exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acustico TTS basado en flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, no por tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | Fonemas Cotovia (alfabeto Cotovia) |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz que emplea un enfoque de flow matching para modelar la distribucion acustica condicionada por fonemas, combinada con un decoder basado en transformers y un vocoder neuronal para generar la forma de onda final. A diferencia de los modelos TTS autoregresivos clasicos, Matcha-TTS utiliza un proceso de generacion no autoregresivo que permite sintesis rapida y estable, adecuada para despliegue en produccion y en dispositivos con recursos limitados.

El modelo deriva del checkpoint original `proxectonos/Nos_TTS-icia-matcha-phonemes-ljspeech`, entrenado por Proxecto Nós sobre el corpus LJSpeech adaptado al gallego y con entrada fonemica en el alfabeto Cotovia. Phoonnx se limita a empaquetar dicho checkpoint en ONNX y a proporcionar la capa de normalizacion y fonemizacion mediante la libreria scriptconv. No se dispone de informacion publica sobre el numero exacto de horas de audio, el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO, algo por otra parte poco habitual en modelos TTS.

## Capacidades

- Sintesis de voz en gallego (`gl-ES`) a partir de texto de entrada.
- Conversion de texto a fonemas Cotovia mediante el fonemizador `CotoviaPhonemizer` de scriptconv.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion como plugin de voz en el ecosistema OVOS (`ovos-tts-plugin-phoonnx`).
- Inferencia en CPU y GPU a traves de ONNX Runtime, sin requerir frameworks de deep learning completos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales, al ser un modelo puramente acustico.
- No soporta otros idiomas distintos del gallego.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS como modulo TTS para que un asistente domestico responda en gallego, aprovechando el plugin `ovos-tts-plugin-phoonnx` y la configuracion en `mycroft.conf`.
- Accesibilidad y lectura de pantalla: aplicaciones que necesiten leer contenido textual en gallego para usuarios con discapacidad visual pueden invocar la API de phoonnx para generar audio WAV a partir de parrafos, con latencia baja gracias al enfoque no autoregresivo de Matcha-TTS.
- Audiolibros y contenido narrado: conversion de textos largos en gallego a audio para publicacion de audiolibros o podcasts, procesando el texto por fragmentos y concatenando las salidas WAV.
- Sistemas de megafonia y avisos automatizados: generacion dinamica de mensajes de voz en gallego para estaciones, aeropuertos o comercios, donde se requiere sintesis rapida y reproducible en hardware modesto.
- Prototipado de interfaces conversacionales: desarrolladores que construyan chatbots de voz en gallego pueden usar el modelo como capa TTS dentro de un pipeline ASR-LLM-TTS, sustituyendo la sintesis por un componente local en ONNX.
- Investigacion en fonetica y prosodia del gallego: el uso de fonemas Cotovia como entrada permite estudiar la relacion entre representaciones fonemicas y realizacion acustica, asi como comparar variantes del modelo con distintas entradas foneticas.
- Despliegue en dispositivos embebidos: el tamano reducido del repositorio (0,1 GB) y el formato ONNX facilitan la ejecucion en Raspberry Pi u otros dispositivos de borde para aplicaciones de voz sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy reducido, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime, incluidas NVIDIA GTX 1060 o superiores, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de gama alta.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; el enfoque no autoregresivo de Matcha-TTS sugiere latencias bajas, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matcha-gl_es-icia_phonemes_ljspeech-cotovia (este modelo) | Matcha-TTS | Gallego | ONNX | Apache 2.0 | Hugging Face, via phoonnx |
| proxectonos/Nos_TTS-icia-matcha-phonemes-ljspeech | Matcha-TTS | Gallego | no disponible | Apache 2.0 | Hugging Face (upstream) |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | Multiples idiomas | ONNX | segun modelo | Hugging Face, via phoonnx |

No se dispone de informacion suficiente para comparar con alternativas TTS de otros desarrolladores en parametros, contexto o rendimiento medido.

## Limitaciones y advertencias

- El modelo solo sintetiza voz en gallego; no soporta castellano ni otros idiomas.
- Requiere que el texto de entrada se convierta a fonemas Cotovia mediante scriptconv; un texto mal normalizado o fuera de ese alfabeto puede producir una sintesis incorrecta.
- No se han publicado evaluaciones objetivas de calidad (MOS, WER de sintesis) ni benchmarks en la informacion disponible.
- Al ser un modelo TTS, no genera texto ni razona; no debe emplearse para tareas de lenguaje natural.
- Riesgo de artefactos acusticos y prosodia irregular en frases largas o con puntuacion atipica, comun en modelos TTS entrenados sobre corpus limitados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del checkpoint upstream y de los datos de entrenamiento originales antes de un despliegue en produccion.
- El modelo tiene un numero muy bajo de descargas (96) y ningun like, lo que sugiere una validacion comunitaria escasa.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus limitado puede reflejar sesgos de prosodia, acento o estilo del hablante original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-proxectonos_icia-matcha-phonemes-ljspeech
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-icia-matcha-phonemes-ljspeech
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
