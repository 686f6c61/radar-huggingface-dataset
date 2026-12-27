# Pentode/cohere-transcribe-2.0-coreml

## Resumen

Pentode/cohere-transcribe-2.0-coreml es una conversion no oficial a Core ML de los modelos de reconocimiento automatico del habla Cohere Transcribe 2 (2B parametros) y Cohere Transcribe 2 Nano (456M parametros), desarrollados por Cohere y Cohere Labs. El repositorio ofrece siete variantes compiladas en formato `.mlmodelc` junto con el tokenizador y un fichero de configuracion, pensadas para ejecutarse integramente en un iPhone o en un Mac con Apple silicon, aprovechando el Neural Engine y la GPU, sin enviar audio a la nube.

El modelo resuelve transcripcion de voz multilingue en 14 idiomas (arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita) con transcripciones literales o limpias y deteccion de idioma opcional. Su relevancia radica en el rendimiento en dispositivo: la variante `nano-8bit` alcanza 200 veces tiempo real en un Mac M5 Pro y 70 veces tiempo real en un iPhone 16 Pro Max, con un tamano de 473 MB y una tasa de error de palabra de 3,71% sobre 1.817 emisiones, a 0,05 puntos de la referencia PyTorch. La conversion no implica reentrenamiento: los pesos son de Cohere, transformados a precision float32, float16 o float16 con pesos en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla (speech-to-text) de Cohere Transcribe 2; detalles internos de la arquitectura (transformer, encoder-decoder, etc.) no disponibles en la informacion proporcionada |
| Parametros totales | 2B (Cohere Transcribe 2) y 456M (Cohere Transcribe 2 Nano) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 (`-fp32`), float16 (`-fp16`) y float16 con pesos almacenados en 8 bits (`-8bit`, `2b-8bit-ne` para Neural Engine) |
| Idiomas soportados | 14: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`), con tokenizador y fichero de configuracion adjuntos |
| Tamano de variantes | 473 MB (`nano-8bit`), 896 MB (`nano-fp16`), 1,77 GB (`nano-fp32`), 2,20 GB (`2b-8bit-ne`), 8,51 GB (`2b-fp32`); tamano total del repo: 20,1 GB |
| Libreria | coreml (Swift package TranscribeKit) |
| Plataformas | iOS 18 o superior y macOS 15 o superior en Apple silicon |

## Arquitectura y entrenamiento

La conversion parte de los pesos originales de CohereLabs/cohere-transcribe-2.0 y CohereLabs/cohere-transcribe-2.0-nano sin reentrenamiento. Cada carpeta del repositorio corresponde a una variante: un modelo fuente a una precision concreta (`-fp32`, `-fp16`) o el build float16 con pesos almacenados en 8 bits (`-8bit`, y `2b-8bit-ne`, la variante 8 bits del modelo de 2B optimizada para el Neural Engine). Los modelos se distribuyen como `.mlmodelc` compilados con el tokenizador y un fichero de configuracion.

El paquete Swift TranscribeKit reproduce el front end de audio original, el prompt y la decodificacion voraz (greedy) del modelo fuente. La coincidencia con la referencia PyTorch se verifica en cada variante: `nano-8bit` produce los mismos tokens que la referencia en 55 de 57 casos (las diferencias se dan en empates cercanos) y `nano-fp16` en 56 de 57. No se han publicado detalles del dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con modo literal (verbatim) o limpio.
- Deteccion de idioma opcional.
- Reproduccion exacta del front end de audio, prompt y decodificacion voraz del modelo original.
- Ejecucion 100% en dispositivo en iPhone y Mac con Apple silicon (Neural Engine y GPU).
- Procesamiento por lotes: una llamada por lote decodifica hasta 16 fragmentos simultaneamente (desde la version 0.3 de TranscribeKit).
- Descarga y verificacion de integridad mediante SHA-256 por fichero a traves de TranscribeKit.
- Modo de bajo consumo de memoria (0,07 GB en `nano-8bit` con todo en el Neural Engine).
- No consta soporte de tool calling, vision, audio de entrada distinto de voz ni agentes multi-paso.

## Casos de uso

- Transcripcion en dispositivo en apps de notas de voz para iPhone: `nano-8bit` (473 MB) se ejecuta integramente en el Neural Engine a 70 veces tiempo real en un iPhone 16 Pro Max, sin salida a red, apto para privacidad de datos.
- Subtitulado y actas de reuniones en Mac: una llamada por lote decodifica hasta 16 fragmentos y alcanza 469 veces tiempo real en un M5 Pro, adecuado para procesar grabaciones largas en segundo plano.
- Dictado multilingue en apps de mensajeria: la deteccion de idioma opcional y los 14 idiomas cubiertos permiten transcribir sin seleccionar el idioma manualmente.
- Atencion al cliente local en kioscos o terminales iOS: transcripcion sin conexion de llamadas o mensajes de voz con modo limpio de transcripcion, cumpliendo requisitos de procesamiento local.
- Accesibilidad para personas con discapacidad auditiva: conversion de voz a texto en tiempo real en dispositivos Apple con latencia baja gracias a la ejecucion en Neural Engine.
- Preprocesado de audio en flujos de datos en Mac: lotes de hasta 16 fragmentos con prioridad de fondo permiten automatizar transcripciones masivas sin GPU dedicada.
- Aplicaciones de campo sin conectividad: el paquete completo pesa 473 MB, viable para distribuir con la app y operar en entornos sin red.

## Benchmarks y rendimiento

| Metrica | `nano-8bit` | `nano-fp16` | `nano-fp32` / `2b-fp32` | `2b-8bit-ne` | `2b-fp16` (referencia) |
|---|---|---|---|---|---|
| Tasa de error de palabra (1.817 emisiones) | 3,71% | 3,72% | No disponible | No disponible | No disponible |
| Coincidencia exacta de tokens con la referencia | 98,2% (55/57) | 99,1% (56/57) | Identica por construccion | No disponible | No disponible |
| Velocidad en Mac M5 Pro | 200x tiempo real (llamada por fichero, v0.2.0); 469x en lote | No medida desde 0.1.0 (108-115x en 28 clips en 0.1.0) | 44-54x (`nano-fp32`); 22-23x (`2b-fp32`) | 91-95x; ~120x en lote | No disponible |
| Velocidad en iPhone 16 Pro Max | 70x tiempo real (v0.2.0) | 41x (v0.1.0) | No disponible | 27x (v0.1.0) | No disponible |
| Memoria pico | 0,4 GB (0,07 GB modo bajo en Neural Engine); 0,9 GB en iPhone | 0,3-0,4 GB (v0.1.0) | No disponible | No disponible | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible; los datos mostrados corresponden a evaluacion propia del conversion con 1.817 emisiones y mediciones de velocidad en hardware Apple.

## Requisitos de hardware

- VRAM/memoria estimada: 0,4 GB de pico para `nano-8bit` (0,07 GB con el modo de bajo consumo que descarga todo en el Neural Engine); 0,9 GB en iPhone; 0,3-0,4 GB para `nano-fp16`; el resto de variantes sin dato de memoria pico.
- GPU recomendadas: Mac con Apple silicon (M5 Pro es la referencia medida) e iPhone 16 Pro Max; un iPhone con 8 GB de memoria es requisito indicado para `2b-8bit-ne`.
- Cabe en hardware de consumidor Apple: si, todas las variantes caben en iPhone y Mac con Apple silicon; no es compatible con GPU NVIDIA ni AMD, ya que usa Core ML.
- Opciones de despliegue: Core ML con el Swift package TranscribeKit (iOS 18+ / macOS 15+); no consta soporte de vLLM, llama.cpp, Ollama ni TGI al ser un modelo de Core ML.
- Latencia y throughput: `nano-8bit` a 200x tiempo real en M5 Pro y 70x en iPhone 16 Pro Max; `2b-8bit-ne` a 27x en iPhone y 91-95x en Mac; `nano-fp32` y `2b-fp32` a 44-54x y 22-23x en Mac, respectivamente. En lote, `nano-8bit` alcanza 469-555x tiempo real en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pentode/cohere-transcribe-2.0-coreml (`nano-8bit`) | 456M | No disponible | 3,71% WER; 70x tiempo real en iPhone | Apache 2.0 | Hugging Face (conversion no oficial) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 456M | No disponible | Referencia para la conversion | No disponible en la informacion | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (original) | 2B | No disponible | Referencia para la conversion | No disponible en la informacion | Hugging Face |
| Whisper de OpenAI | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos fuente originales, ya que no se han proporcionado datos de otros modelos competidores en la informacion disponible. La diferencia clave de la conversion es el despliegue en dispositivo Apple y la practica equivalencia de errores con el original a menor tamano en `nano-8bit`.

## Limitaciones y advertencias

- La conversion es no oficial: no esta fabricada, respaldada, revisada ni soportada por Cohere ni Cohere Labs. "Cohere" es marca registrada de Cohere Inc. y se usa solo para identificar los modelos originales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; son los heredados del modelo original de Cohere.
- Riesgo de alucinacion en transcripcion: no consta evaluacion especifica; las diferencias de tokens frente a la referencia se producen en empates cercanos de logits.
- Limitacion de plataforma: solo iOS 18 o superior y macOS 15 o superior en Apple silicon; no se ejecuta en otros sistemas.
- La variante `2b-8bit-ne` en iPhone requiere telefonos con 8 GB de memoria.
- Las metricas de velocidad de `nano-8bit` en Mac se midieron en una maquina con carga (busy machine) y las de versiones anteriores no son extrapolables directamente.
- No consta restriccion adicional de licencia para uso comercial: la licencia del repositorio es Apache 2.0, condicionada a la licencia del modelo original de Cohere no detallada aqui.
- Caveat para produccion: al ser una conversion comunitaria con 0 descargas y 1 like en el momento de la ficha, no existe garantia de mantenimiento continuado ni soporte oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Pentode/cohere-transcribe-2.0-coreml
- Modelo base (2B): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base (nano): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Paquete Swift TranscribeKit: https://github.com/zlichtman/TranscribeKit
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
