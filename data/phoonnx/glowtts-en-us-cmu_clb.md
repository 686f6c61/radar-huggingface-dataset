# Phoonnx/glowtts-en-us-cmu_clb

## Resumen

GlowTTS en-US CMU CLB es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado posteriormente por Phoonnx para su uso con la libreria ONNX del mismo nombre. El modelo convierte texto en ingles estadounidense, representado como fonemas IPA mediante el fonemizador gruut, en un espectrograma que posteriormente es transformado en audio por el vocoder HiFi-GAN multi-VCTK small.

El modelo no es un modelo de lenguaje generativo ni un transformer de gran tamano: se trata de un modelo acustico especializado, ligero (el repositorio completo ocupa aproximadamente 0,1 GB) y disenado para sintesis de voz local y de baja latencia. Su relevancia actual radica en que permite integrar TTS de calidad razonable en asistentes de voz offline, sistemas embebidos y entornos OVOS/Mycroft sin depender de servicios en la nube.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor. No se dispone de datos sobre numero de parametros, contexto (no aplica a un modelo TTS) ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-speech, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada al texto, sin necesidad de alineamientos externos ni de un modelo de atencion autoregresivo. La arquitectura emplea un encoder de texto y un bloque de flows invertibles que transforma una distribucion latente simple en el espectrograma objetivo, lo que permite una sintesis paralela y por tanto rapida en inferencia. El modelo original fue entrenado por Rhasspy como parte del proyecto Larynx, sobre el corpus CMU CLB (un conjunto de voces en ingles estadounidense), aunque no se dispone en la informacion proporcionada de detalles sobre el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicional.

El paquete distribuido por Phoonnx incluye unicamente los pesos ONNX del modelo acustico; el vocoder HiFi-GAN multi-VCTK small se descarga por separado y se encarga de convertir el espectrograma en waveform de audio. La cadena de procesamiento de texto se delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante el fonemizador gruut. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ya que no aplican a este tipo de modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel que se transforman en audio mediante el vocoder HiFi-GAN.
- Integracion con la libreria phoonnx y con el ecosistema OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en CPU o GPU mediante ONNX Runtime, sin dependencia de servicios externos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada a en-US; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz offline: el modelo puede integrarse en OVOS o Mycroft para sintetizar respuestas habladas en ingles sin conexion a internet, gracias a su tamano reducido (~0,1 GB) y a su ejecucion via ONNX Runtime.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo ligero, puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC) para leer mensajes de texto en voz alta.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual (articulos, correos, interfaces) en tiempo real en aplicaciones de escritorio o moviles.
- Generacion de audio para pruebas automatizadas: creacion de clips de voz sintetica en pipelines de QA para validar sistemas de reconocimiento de voz o de diálogo.
- Prototipado de interfaces conversacionales: desarrollo rapido de demos de asistentes por voz en ingles sin coste de API, usando el plugin de phoonnx.
- Locucion de contenido educativo o divulgativo: conversion de guiones o apuntes a audio para su escucha, con la ventaja de que todo el procesamiento ocurre en local.
- Integracion en sistemas de domotica: anuncios por voz de eventos del hogar (sensores, alarmas) en instalaciones con OVOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repositorio (~0,1 GB en ONNX) se estima un consumo de memoria muy bajo, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: al ser un modelo ligero, puede ejecutarse en CPU sin problema; en GPU, cualquier tarjeta moderna (GTX 1060, RTX 3060, RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de sintesis paralela (Glow-TTS), se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GlowTTS en-US CMU CLB (este modelo) | TTS acustico Glow-TTS + HiFi-GAN | no disponible | en-US | other (sin licencia registrada) | ONNX | Hugging Face (Phoonnx) |
| Piper (rhasspy/piper-voices) | TTS VITS | no disponible | Multiples | MIT (mayoria de voces) | ONNX | Hugging Face / GitHub |
| Coqui TTS (XTTS v2) | TTS zero-shot | no disponible | Multiples | Coqui Public Model License | PyTorch | Hugging Face / GitHub |

La comparativa se limita a alternativas de la misma categoria (TTS ligero y local). No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia: la model card indica explicitamente que no hay licencia registrada para este modelo; es imprescindible revisar el release upstream de Rhasspy antes de cualquier uso, especialmente comercial.
- Idioma: solo soporta en-US; no es adecuado para otros idiomas o acentos sin un modelo especifico.
- Entrada restringida: espera texto normalizado y fonemizado con gruut; un uso directo sin el front-end de scriptconv puede producir errores o silencios.
- Dependencia del vocoder: la calidad final del audio depende del vocoder HiFi-GAN multi-VCTK small, que se descarga por separado; sin el, el modelo solo produce espectrogramas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o en nombres propios.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre el corpus CMU CLB la voz resultante tiene un estilo y acento especificos que pueden no representar otras variedades del ingles.
- Produccion: al no haber benchmarks publicados ni licencia clara, no se recomienda su uso en produccion sin una evaluacion previa de calidad y de aspectos legales.
- Fecha de creacion del repositorio: la metadata indica 2026-11-14, lo que puede ser un error de la plataforma; conviene verificar la vigencia del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_clb
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en Hugging Face: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release upstream de Rhasspy (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_clb-glow_tts.tar.gz
