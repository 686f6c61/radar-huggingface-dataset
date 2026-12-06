# Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-VoiceDesign de Qwen, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix. El trabajo lo publica Xylolabs, que aplica su propio pipeline de cuantizacion GPTQ con formatos de coma flotante por bloques (block floating point, BFP) para reducir el peso del modelo y hacerlo compatible con las NPU de Tenstorrent mediante los stacks tt-metal, ttNN y tt-forge.

El modelo base es un sistema de text-to-speech con 1.700 millones de parametros que incorpora diseno de voz por instrucciones en lenguaje natural (VoiceDesign), es decir, permite describir la voz deseada y generar el audio correspondiente. Esta variante no cambia la arquitectura ni el comportamiento funcional del modelo original: su aportacion es el empaquetado de pesos en dos carpetas, `bfp4/` y `bfp8/`, con matrices almacenadas sobre rejillas BFP4 y BFP8 y el resto de tensores en bf16.

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de cuantizacion orientado a hardware no-GPU, un nicho poco cubierto en el ecosistema de modelos abiertos. Por otro, su publicacion es muy reciente (6 de diciembre de 2026) y no cuenta todavia con descargas ni validacion de la comunidad, por lo que debe tratarse como un artefacto experimental para evaluacion en entornos Tenstorrent, no como una opcion de produccion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en transformer con componentes Talker y code predictor, mas un speech tokenizer con decoder transformer (arquitectura del base Qwen3-TTS-12Hz) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre rejillas block floating point; capas selectivas en bf16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el runner permite `--language`, con modo automatico por defecto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`, cada una de 3996,45 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-TTS-12Hz-1.7B-VoiceDesign, un sistema de sintesis de voz que combina un componente generativo principal (Talker), un predictor de codigos (code predictor) y un tokenizador de voz con decoder transformer. El sufijo "12Hz" del nombre base hace referencia a la tasa de tokens de audio empleada por el modelo original, aunque la model card de esta variante no detalla el esquema completo de tokenizacion ni la longitud de contexto.

El proceso de esta version no incluye entrenamiento nuevo: se trata de una cuantizacion post-entrenamiento. Segun la model card, las proyecciones de atencion y MLP del Talker y del code predictor se almacenan en bfloat4_b o bfloat8_b segun la carpeta; las cabezas de codec, la proyeccion de texto y las cabezas LM quedan en bf16; las proyecciones del decoder del tokenizador de voz van en bfloat8_b; y el resto de tensores se copian del modelo base en bf16. La calibracion GPTQ para `bfp4/` se realizo con textos en ingles (`calib_en` y `calib2_en`, fijados por SHA-256 en `quant4.json` y no incluidos en el repo), ejecutados a traves de la referencia `qwen-tts` 0.1.1. No se documentan datos de entrenamiento originales, numero de tokens ni fases de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto de entrada.
- Diseno de voz mediante instrucciones en lenguaje natural: el parametro `--instruct` permite describir el estilo o timbre deseado.
- Seleccion de idioma mediante el parametro `--language`, con modo automatico por defecto (los idiomas concretos no se detallan).
- Generacion de audio en formato WAV como salida del runner `tensix-runner`.
- Ejecucion sobre aceleradores Tenstorrent Tensix mediante los stacks tt-metal, ttNN y tt-forge.
- Dos perfiles de precision (BFP4 y BFP8) para ajustar el compromiso entre calidad y huella de memoria.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento; el modelo es exclusivamente de sintesis de voz.

## Casos de uso

- Generacion de locuciones para prototipos en hardware Tenstorrent: permite producir audio de voz en entornos con NPU Tensix sin depender de GPU, usando `tensix-runner speak` con la carpeta `bfp4` o `bfp8`.
- Diseno de voces para personajes en videojuegos o contenidos interactivos: el parametro `--instruct` admite descripciones de estilo, lo que facilita iterar variantes de voz sin entrenar un modelo nuevo.
- Doblaje y localizacion de contenido: combinando `--language` con instrucciones de voz se pueden generar pistas de audio en distintos idiomas, siempre que el modelo base los soporte.
- Accesibilidad y lectura de textos: conversion de documentos o interfaces a voz para aplicaciones de lectura asistida.
- Evaluacion comparativa de cuantizacion BFP4 frente a BFP8: el mismo texto y las mismas instrucciones permiten medir la degradacion de calidad entre ambas carpetas en un hardware concreto.
- Investigacion en despliegue de modelos generativos sobre NPU: sirve como caso de estudio de un pipeline GPTQ adaptado a formatos block floating point para Tensix.
- Generacion de avisos y mensajes de voz en sistemas embebidos o de borde basados en Tenstorrent, donde el consumo energetico y la ausencia de GPU son requisitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validacion de integridad: ambas carpetas (`bfp4/` y `bfp8/`) pasan una comprobacion de rejilla (grid check) y `check --host` lee de vuelta los 900 tensores de cada carpeta de forma exacta. No se aportan metricas de calidad de audio (MOS, similitud de voz, inteligibilidad) ni de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (NPU), con soporte de tt-metal, ttNN y tt-forge.
- Host documentado: CPU x86_64, usado para las comprobaciones de rejilla (`check --host`).
- Tamano de cada carpeta de pesos: 3996,45 MiB (aproximadamente 3,9 GiB) tanto para `bfp4/` como para `bfp8/`; el repositorio completo ocupa 7,0 GB.
- VRAM en GPU: no aplica; el modelo esta empaquetado para NPU Tensix, no para CUDA. No se documenta un camino de ejecucion en GPU.
- Cabe en GPU de consumo: no disponible; no se describe inferencia en GPU.
- Despliegue: `tensix-runner` (comando `speak`), previa descarga de la carpeta correspondiente con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix | 1.7B | No disponible | Tenstorrent Tensix (BFP4/BFP8) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1.7B | No disponible | GPU/CPU generico | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas del mismo base | 1.7B | No disponible | No disponible | Apache 2.0 (heredada) | No disponible |

La comparativa directa mas relevante es con el modelo base: misma arquitectura y mismo numero de parametros, pero pesos en bf16 y sin adaptacion a Tensix. Frente a el, esta version reduce la huella mediante BFP4/BFP8 a costa de una posible perdida de calidad que no se ha cuantificado publicamente. No se dispone de informacion sobre otras alternativas TTS comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: publicacion del 6 de diciembre de 2026, con 0 descargas y 0 likes, sin validacion independiente de la comunidad.
- La validacion documentada se limita a comprobaciones de integridad de tensores (grid check); no hay evaluacion de calidad de audio ni comparacion objetiva BFP4 frente a BFP8.
- La calibracion GPTQ de la carpeta `bfp4/` se realizo unicamente con textos en ingles, lo que puede sesgar la calidad en otros idiomas.
- Riesgo de alucinacion y artefactos de audio inherente a los modelos TTS, no cuantificado en esta variante.
- Idiomas soportados no especificados; el modo automatico de `--language` no garantiza cobertura multilingue.
- Dependencia fuerte del hardware Tenstorrent y del runner `tensix-runner`; no se describe un camino de ejecucion en GPU o CPU convencional.
- Aunque la licencia es Apache 2.0, conviene revisar los ficheros `LICENSE` y `NOTICE` de cada carpeta, ya que el repo incluye avisos propios por carpeta.
- No se documentan sesgos de voz (genero, acento, edad) ni mecanismos de mitigacion.
- El repo no incluye los textos de calibracion, lo que dificulta reproducir exactamente el proceso de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Revision concreta del modelo base citada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign/tree/5ecdb67327fd37bb2e042aab12ff7391903235d3
- Codigo del pipeline de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/7c3ff1b
- Runner de inferencia (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
