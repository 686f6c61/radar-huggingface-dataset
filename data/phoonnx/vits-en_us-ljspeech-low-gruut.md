# Phoonnx/vits-en_us-ljspeech-low-gruut

## Resumen

vits-en_us-ljspeech-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado posteriormente por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense en audio, tomando como entrada fonemas generados mediante el fonemizador gruut en alfabeto IPA.

La relevancia de este modelo radica en su ligereza y su integracion en el ecosistema OVOS (Open Voice OS), un asistente de voz de codigo abierto. Al estar empaquetado en ONNX y con un tamano de repositorio de aproximadamente 0,1 GB, esta pensado para despliegues en entornos con recursos limitados, como dispositivos de borde o asistentes de voz locales, donde no es viable ejecutar modelos TTS de gran tamano.

Se trata de una variante "low" del voice ljspeech, lo que implica un modelo de menor complejidad y coste computacional que otras variantes del mismo dataset. La model card no proporciona detalles sobre numero de parametros, arquitectura interna concreta ni datos de entrenamiento mas alla de la referencia al repositorio upstream de Mycroft AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variante low) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo pesa 0,1 GB) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Libreria de ejecucion | phoonnx (Python / OVOS) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. La variante "low" corresponde a una configuracion de menor capacidad dentro de las voces de Mimic3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. La model card unicamente indica que el modelo procede del repositorio MycroftAI/mimic3-voices, en la ruta en_US/ljspeech_low, y que el dataset de referencia es LJSpeech. La entrada de texto no es texto crudo, sino fonemas en alfabeto IPA generados por el fonemizador gruut a traves de la libreria scriptconv.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut antes de la sintesis.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecucion sobre pesos ONNX, lo que permite inferencia en CPU sin dependencias de GPU.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS como modulo TTS para leer respuestas del asistente en tiempo real, gracias a su bajo peso (0,1 GB) y su ejecucion en ONNX sobre CPU.
- Lectura de notificaciones y alertas en dispositivos de borde: al no requerir GPU, puede desplegarse en Raspberry Pi u otros dispositivos embebidos para sintetizar mensajes cortos.
- Accesibilidad para personas con discapacidad visual: conversion de texto de interfaces o documentos a voz en ingles, ejecutandose localmente sin enviar datos a servicios en la nube.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia ligera para validar integraciones con phoonnx y scriptconv antes de pasar a voces de mayor calidad.
- Generacion de audio para prototipos de interfaces conversacionales: permite iterar rapidamente en demos de voz sin coste de infraestructura.
- Sistemas de anuncios automatizados en ingles: sintesis de mensajes pregrabados o dinamicos en aplicaciones de domotica y kioscos.
- Educacion y aprendizaje de ingles: reproduccion de frases con pronunciacion consistente para materiales de practica auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; al ejecutarse en ONNX sobre CPU, no requiere GPU dedicada. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no disponibles; el modelo esta disenado para inferencia en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU (Raspberry Pi, mini-PC).
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| vits-en_us-ljspeech-low-gruut | VITS (low) | en-US | ONNX | CC-BY-SA-4.0 | 0,1 GB |
| Otras voces Mimic3 en_US (p. ej. ljspeech high) | VITS | en-US | ONNX | CC-BY-SA-4.0 | no disponible |
| Piper (voces en_US) | VITS | en-US | ONNX | MIT (segun proyecto) | variable |
| Coqui TTS (modelos VITS) | VITS | multi | PyTorch | MPL-2.0 (segun proyecto) | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- Es una variante "low" del voice ljspeech, por lo que la calidad de audio es inferior a la de variantes de mayor capacidad.
- Requiere texto de entrada fonemizado con gruut; no acepta texto crudo directamente sin el front-end de scriptconv.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o nombres propios, comun en sistemas TTS basados en fonemas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan sesgos especificos, pero al entrenarse sobre LJSpeech (una unica hablante femenina de ingles estadounidense) la voz resultante esta limitada a ese perfil.
- No hay informacion sobre latencia ni throughput, por lo que el rendimiento en produccion debe medirse empiricamente.
- La model card no detalla el numero de parametros ni la configuracion exacta, lo que dificulta estimar con precision los requisitos de computo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-ljspeech-low-gruut
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/ljspeech_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
