# Phoonnx/vits-lb_lu-marylux

## Resumen

vits-lb_lu-marylux es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por mbarnig y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo genera audio a partir de texto en luxemburgues (lb-LU), una lengua germánica occidental hablada principalmente en Luxemburgo, y esta disenado para integrarse en pipelines de TTS ligeros que funcionan sobre CPU.

La relevancia de este modelo radica en su caracter especializado: cubre un idioma de bajos recursos con un modelo compacto (0,1 GB de repositorio) y una licencia permisiva (CC-BY-4.0) que permite uso comercial con atribucion. El empaquetado en formato ONNX a traves de phoonnx facilita su despliegue en entornos sin GPU, como asistentes de voz embebidos o sistemas OVOS (Open Voice OS).

El modelo no es un LLM ni un transformer generativo de texto: es un sistema TTS condicionado por fonemas espeak en alfabeto IPA. Por tanto, sus especificaciones, capacidades y casos de uso difieren radicalmente de los de un modelo de lenguaje, y esta ficha lo refleja en consecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no procesa contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repositorio ocupa 0,1 GB) |
| Idiomas soportados | luxemburgues (lb-LU) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto basado en transformer, un prior variacional, un decoder generativo (normalizing flows y HiFi-GAN como vocoder) y un discriminador adversarial multi-periodo entrenado con perdida adversarial. El modelo recibe fonemas en alfabeto IPA generados por espeak-ng y produce formas de onda de audio directamente, sin necesidad de un vocoder separado en inferencia.

El modelo original fue entrenado por mbarnig y publicado dentro del repositorio `mbarnig/lb_rhasspy_piper_tts`, en la ruta `lb/lb_LU/marylux/medium`. No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset, el uso de RLHF/DPO (no aplica en TTS) ni detalles del proceso de entrenamiento en la informacion proporcionada. El empaquetado por Phoonnx consiste en la conversion a ONNX y la integracion con la libreria `phoonnx` y el front-end de texto `scriptconv`.

## Capacidades

- Sintesis de voz a partir de texto en luxemburgues (lb-LU).
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fonetico preciso.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU sin GPU, gracias al formato ONNX y al tamano reducido del modelo.
- Soporte de inferencia en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para luxemburgues: el modelo permite dotar a un asistente domotico (por ejemplo, OVOS) de una voz en lb-LU sin depender de servicios en la nube, gracias a su ejecucion local en CPU y su licencia permisiva.
- Lectura de contenido accesible: conversion de articulos, avisos o documentos administrativos en luxemburgues a audio para personas con discapacidad visual, usando la API de phoonnx para generar WAV directamente.
- Sistemas de anuncios publicos en Luxemburgo: generacion de mensajes hablados en estaciones, comercios o edificios publicos donde el luxemburgues es la lengua de uso cotidiano.
- Prototipado de interfaces de voz: desarrolladores que necesiten una voz lb-LU para pruebas de concepto pueden integrarla con `pip install --pre phoonnx` y el plugin de OVOS en minutos.
- Aplicaciones educativas de aprendizaje de idiomas: sintesis de frases en luxemburgues para ejercicios de pronunciacion, aprovechando la entrada fonetica IPA para controlar la salida.
- Investigacion en TTS de bajos recursos: el modelo sirve como linea base para comparar tecnicas de sintesis en lenguas con pocos datos, dado su caracter open y su licencia CC-BY-4.0.
- Despliegue en dispositivos embebidos: por su tamano (0,1 GB) y formato ONNX, puede ejecutarse en Raspberry Pi u otros dispositivos sin GPU para tareas de TTS offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecucion en CPU (ONNX Runtime).
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU consumer: si, aunque su uso tipico es CPU; el repositorio ocupa 0,1 GB.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano repo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-lb_lu-marylux (este) | VITS | lb-LU | 0,1 GB | CC-BY-4.0 | ONNX | Hugging Face, phoonnx |
| mbarnig/lb_rhasspy_piper_tts (upstream) | VITS | lb-LU | no disponible | CC-BY-4.0 | Piper | Hugging Face |
| Otros modelos VITS de Phoonnx (coleccion) | VITS | multiples | variable | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en luxemburgues (lb-LU); no soporta otros idiomas.
- Requiere espeak-ng instalado para la fonemizacion; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero la sintesis puede producir pronunciaciones incorrectas ante entradas fuera de dominio o fonemas no vistos en entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor original (mbarnig) y respetar los terminos.
- No se dispone de informacion sobre sesgos de voz (genero, acento, edad) ni sobre la composicion del dataset de entrenamiento.
- Para produccion, conviene validar la calidad de sintesis en el dominio concreto de uso, dado que no hay benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-lb_lu-marylux
- Modelo upstream: https://huggingface.co/mbarnig/lb_rhasspy_piper_tts/tree/main/lb/lb_LU/marylux/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
