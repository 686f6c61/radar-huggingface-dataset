# Phoonnx/glowtts-en_us-southern_female

## Resumen

GlowTTS en_us southern female es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y reempaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte fonemas IPA del ingles estadounidense (variante sureña femenina) en espectrogramas mel, que posteriormente son transformados en audio por un vocoder HiFi-GAN independiente (hifigan-multi-vctk-small). No es un modelo de lenguaje ni un transformer autoregresivo: es un modelo generativo normalizing flow especificamente disenado para sintesis de voz.

Su relevancia actual radica en que ofrece una voz concreta y ligera (repo de 0,1 GB) lista para desplegar en entornos de asistencia por voz de bajo consumo, como el ecosistema OVOS/Mycroft, sin necesidad de GPUs dedicadas. Al estar empaquetado en ONNX y acompanado de una libreria de inferencia especifica, se integra en pipelines de TTS locales y offline.

La informacion disponible es limitada: no se publican parametros totales, contexto (no aplica a TTS) ni resultados de benchmarks. La model card advierte ademas de que no consta licencia registrada para este empaquetado, por lo que su uso comercial requiere verificar la licencia del release original de Rhasspy/Larynx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (variante southern english, voz femenina) |
| Licencia | other (sin licencia registrada en el empaquetado; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz no autoregresivo basado en normalizing flows, que aprende una correspondencia biyectiva entre la distribucion de fonemas y la de espectrogramas mel mediante transformaciones invertibles. A diferencia de los transformers autoregresivos (Tacotron), permite sintesis paralela, lo que reduce la latencia de generacion del espectrograma. El modelo original procede de Rhasspy/Larynx v1.0 y fue entrenado sobre corpus de habla inglesa estadounidense con voz femenina de variante sureña, aunque la informacion proporcionada no detalla el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino (no aplicables en este tipo de modelo).

El pipeline completo consta de dos etapas: el modelo Glow-TTS genera el espectrograma mel a partir de los fonemas y el vocoder HiFi-GAN (hifigan-multi-vctk-small) lo convierte en forma de onda. La entrada de texto se procesa mediante scriptconv con el fonemizador gruut (GruutPhonemizer), que normaliza el texto y lo transforma a fonemas IPA. El empaquetado de Phoonnx exporta el modelo a ONNX y gestiona la descarga conjunta del vocoder con la voz.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (variante southern english, voz femenina).
- Generacion de espectrogramas mel mediante flujo normalizador con sintesis paralela (no autoregresiva).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Normalizacion de texto previa a la fonemizacion (numeros, simbolos y formato) a traves de scriptconv.
- Integracion como plugin de TTS en OVOS/Mycroft (ovos-tts-plugin-phoonnx).
- Salida de audio en formato WAV mediante la API synthesize_wav de phoonnx.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo de sintesis.

## Casos de uso

- Asistentes de voz locales y offline: el modelo se integra en OVOS/Mycroft como plugin de TTS y permite respuestas habladas sin conexion a servicios en la nube, adecuado por su tamano reducido (0,1 GB) y su ejecucion en CPU mediante ONNX Runtime.
- Sistemas de domotica con feedback hablado: en un servidor domestico de bajos recursos se puede sintetizar confirmaciones y estados de dispositivos en tiempo real, ya que la sintesis paralela de Glow-TTS evita la latencia de los modelos autoregresivos.
- Lectura de notificaciones y alertas: integrado en scripts o servicios que generan avisos de texto (correo, monitorizacion, logs), el modelo convierte mensajes cortos en audio WAV para su reproduccion en altavoces conectados.
- Prototipado de interfaces conversacionales: desarrolladores que evaluan la experiencia de usuario de un asistente pueden desplegar esta voz concreta con pocas lineas de Python (TTSModelManager) antes de invertir en voces comerciales.
- Generacion de audiolibros o contenido narrado de dominio publico: para textos en ingles estadounidense con cadencia sureña, el modelo permite producir narraciones por lotes, aunque la calidad y naturalidad no se han documentado con metricas en la informacion disponible.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual o dificultades de lectura en entornos sin conectividad, al ejecutarse localmente sobre ONNX.
- Pruebas de regresion en pipelines de TTS: equipos que mantienen infraestructura de voz pueden usar esta voz como referencia fija para comparar cambios en fonemizadores o vocoders dentro del ecosistema phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y el uso de ONNX Runtime, el modelo esta pensado para ejecucion en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ligero de TTS no requiere GPU dedicada. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) podria acelerar la inferencia via ONNX Runtime con proveedor CUDA, aunque no hay datos publicados.
- Cabe en GPU consumer: si, en la practica totalidad de GPU consumer actuales, dado el reducido tamano del modelo y del vocoder.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs, no aplicables).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| GlowTTS en_us southern female (este modelo) | Glow-TTS + HiFi-GAN | en-US | 0,1 GB | other (sin registrar) | ONNX |
| Piper (rhasspy/piper-voices) | VITS (end-to-end) | Multiples | Variable por voz | MIT (segun proyecto Piper) | ONNX |
| Coqui TTS (voces VITS) | VITS / Tacotron2 | Multiples | Variable | MPL-2.0 (segun proyecto Coqui) | Varios |
| Larynx (upstream Rhasspy) | Glow-TTS / VITS | Multiples | Variable | Ver repositorio Larynx | Varios |

La comparativa se limita a datos publicos de los proyectos; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada para este modelo concreto.

## Limitaciones y advertencias

- Licencia ambigua: la model card indica explicitamente que no consta licencia registrada para este empaquetado y recomienda verificar el release original de Rhasspy/Larynx antes de usarlo, especialmente en contextos comerciales.
- Idioma unico: solo soporta ingles estadounidense con variante sureña femenina; no es multilingue ni permite cambio de voz.
- Dependencia de fonemizacion: la calidad depende del fonemizador gruut y de scriptconv; textos con siglas, nombres propios o dominios especializados pueden fonemizarse de forma incorrecta.
- Riesgo de artefactos acusticos: al ser un modelo de sintesis, puede producir prosodia poco natural o artefactos en frases largas o con puntuacion atipica; no se han publicado evaluaciones MOS en la informacion disponible.
- Sin control de emocion ni estilo: no se documentan capacidades de prosodia expresiva ni marcado de estilos.
- Sesgos de la voz: al estar entrenado sobre una unica voz femenina sureña, reproduce las caracteristicas y posibles sesgos del corpus original, no documentados.
- Sin garantias de rendimiento en produccion: no hay benchmarks, latencias ni metricas de calidad publicadas; la idoneidad para produccion debe validarse empiricamente.
- El termino "alucinacion" no aplica en el sentido de los LLM, pero el modelo puede generar audio ininteligible o mal pronunciado ante entradas fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-southern_female
- Upstream original (Rhasspy/Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_southern_english_female-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
