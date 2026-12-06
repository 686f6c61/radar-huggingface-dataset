# Phoonnx/glowtts-en_us-ljspeech-coqui

## Resumen

GlowTTS en_US LJSpeech Coqui es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Coqui a partir del modelo `tts_models--en--ljspeech--glow-tts` de la version 0.6.1 de Coqui TTS. Phoonnx lo ha reempaquetado en formato ONNX para su libreria de TTS homonima, lo que permite ejecutarlo sin depender del framework original de PyTorch.

El modelo genera espectrogramas de mel a partir de fonemas IPA en ingles estadounidense, que posteriormente se convierten en audio mediante el vocoder Multiband-MelGAN (`multiband_melgan-en_us-ljspeech`). Se trata de un modelo acustico no autorregresivo que emplea normalizing flows para modelar la alineacion entre texto y audio, una tecnica que permite sintesis rapida y paralelizable en comparacion con los modelos autorregresivos tipo Tacotron.

Su relevancia actual radica en el despliegue ligero: el repositorio ocupa aproximadamente 0.1 GB, se distribuye como ONNX y se integra con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. Es una opcion adecuada para asistentes de voz locales, sistemas embebidos y aplicaciones donde no se desea depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (el upstream declara MPL en la lista de modelos de Coqui TTS) |
| Formato de pesos | ONNX |
| Vocoder | Multiband-MelGAN (`multiband_melgan-en_us-ljspeech`) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0.1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica basado en normalizing flows que modela directamente la distribucion conjunta de texto y espectrogramas de mel mediante transformaciones invertibles. A diferencia de Tacotron 2, no requiere atencion autorregresiva ni un aligner externo: la alineacion texto-audio se aprende de forma monotona dentro del propio flujo, lo que permite generar el espectrograma completo en una sola pasada y de forma paralela. El modelo produce espectrogramas de mel que despues son vocodificados por Multiband-MelGAN.

El modelo original fue entrenado por Coqui sobre el corpus LJSpeech, un dataset de dominio publico con alrededor de 24 horas de audio de una unica hablante femenina en ingles estadounidense. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens o pasos de entrenamiento, ni sobre si se aplicaron tecnicas de RLHF o DPO (no habituales en modelos TTS de esta generacion). La innovacion principal de Glow-TTS es su naturaleza no autorregresiva y su capacidad de sintesis rapida manteniendo inteligibilidad.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Generacion de espectrogramas de mel mediante normalizing flows y vocodificacion con Multiband-MelGAN.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut de la libreria scriptconv.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python mediante la API `TTSModelManager` de phoonnx.
- Salida de audio en formato WAV.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision ni audio de entrada; unicamente texto como entrada y audio como salida.
- Voz unica (hablante femenina de LJSpeech); no dispone de clonacion ni multi-hablante.

## Casos de uso

- Asistentes de voz locales: el modelo puede sintetizar respuestas en ingles dentro de OVOS configurando el plugin `ovos-tts-plugin-phoonnx` en `mycroft.conf`, sin necesidad de conexion a servicios en la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: su tamano reducido (~0.1 GB) y su formato ONNX permiten desplegarlo en dispositivos con recursos limitados para leer mensajes cortos.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de escritorio o moviles en ingles, con latencia baja gracias a la generacion paralela del espectrograma.
- Prototipado rapido de interfaces conversacionales: la API de phoonnx permite integrar la sintesis en pocas lineas de Python, util para validar flujos de voz antes de invertir en modelos comerciales.
- Generacion de audiolibros o contenido narrado en ingles: al estar entrenado sobre LJSpeech (voz unica y consistente), es adecuado para narraciones monologo de caracter divulgativo.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ONNX deterministico, sirve como referencia estable para comparar calidad acustica frente a otros modelos en entornos de CI.
- Educacion e investigacion en sintesis de voz: util como linea base de Glow-TTS para experimentos academicos sobre normalizing flows y vocoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del repositorio (~0.1 GB) se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; al ejecutarse en ONNX, puede correr en CPU y en GPUs consumer de gama baja.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano del modelo y del vocoder, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y ejecucion via ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS en_US LJSpeech Coqui (este) | Glow-TTS + Multiband-MelGAN | en-US | ONNX | other (MPL upstream) | Hugging Face, phoonnx |
| Coqui TTS `tts_models--en--ljspeech--glow-tts` | Glow-TTS | en-US | PyTorch | MPL | GitHub Coqui TTS |
| Tacotron 2 LJSpeech | Tacotron 2 (autorregresivo) + vocoder | en-US | PyTorch | no disponible | Repositorios academicos |
| VITS LJSpeech | VITS (end-to-end) | en-US | PyTorch | no disponible | Repositorios academicos |

La comparativa se limita a alternativas de la misma familia (TTS en ingles sobre LJSpeech); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre LJSpeech: una unica hablante femenina, dominio y estilo limitados; puede sonar menos natural fuera de ese registro.
- Solo soporta ingles estadounidense (en-US); no es multilingue.
- Riesgo de errores de pronunciacion en palabras extranas, siglas o nombres propios no cubiertos por el fonemizador gruut.
- No dispone de control de emocion, prosodia ni estilo mas alla del que emerge del texto de entrada.
- La licencia figura como "other"; el upstream declara MPL, por lo que conviene verificar las condiciones exactas antes de un uso comercial.
- Al ser un modelo TTS y no un LLM, no razona ni mantiene contexto conversacional; la calidad depende del texto normalizado por scriptconv.
- La calidad final depende del vocoder Multiband-MelGAN, que se descarga junto con la voz; versiones o sustituciones del vocoder pueden alterar el resultado.
- No se han publicado metricas objetivas (MOS, WER) en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-ljspeech-coqui
- Modelo upstream (Coqui TTS v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--glow-tts.zip
- Vocoder Multiband-MelGAN: https://huggingface.co/Phoonnx/multiband_melgan-en_us-ljspeech
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
