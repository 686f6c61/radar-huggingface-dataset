# Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo original resuelve el problema de conversion de texto a voz (text-to-speech) con un backbone de 1.700 millones de parametros y una frecuencia de frame de 12 Hz, y esta adaptacion permite desplegarlo en hardware de inferencia de Tenstorrent en lugar de GPUs convencionales.

La relevancia de esta ficha radica en que se trata de una cuantizacion orientada a hardware especifico: no es un modelo nuevo, sino un artefacto de pesos preparado para el stack tt-metal/ttnn/tt-forge de Tenstorrent, con formatos de bloque flotante bfloat4_b y bfloat8_b. El repositorio ocupa 7,0 GB y contiene dos carpetas independientes (bfp4/ y bfp8/), cada una con su propia configuracion de cuantizacion y su propio fichero de licencia y aviso.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. No obstante, la informacion publica disponible es muy limitada: no se detallan idiomas soportados, no hay benchmarks publicados y la validacion realizada por el autor se restringe a comprobaciones de grid en host x86_64, sin resultados de calidad de audio ni de latencia en el dispositivo Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz basado en transformer (talker, code predictor, speech tokenizer decoder y speaker encoder), adaptado a NPU Tensix |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para cabezas y proyecciones no cuantizadas |
| Idiomas soportados | No disponible (el runner permite `--language`, por defecto automatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con grids BFP4/BFP8 (carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-Base emplea una arquitectura de sintesis de voz con varios componentes: un modulo "talker" que genera tokens de habla, un "code predictor" que refina la secuencia de codigos, un decoder de speech tokenizer que reconstruye la forma de onda y un speaker encoder para el condicionamiento de voz. La frecuencia de 12 Hz hace referencia a la tasa de frames de los tokens de audio generados. Esta adaptacion de Xylolabs no reentrena el modelo: parte de los pesos del modelo base y aplica cuantizacion de bloque flotante (block floating point) para que las matrices encajen en los formatos nativos de la NPU Tensix.

La cuantizacion se realiza con la herramienta tensix-bfp-gptq (commit 7c3ff1b). En la carpeta `bfp4/`, las proyecciones de atencion y MLP del talker se almacenan en bfloat4_b, mientras que las proyecciones de atencion y MLP del code predictor y las proyecciones del transformer del decoder del speech tokenizer usan bfloat8_b; las cabezas de codec del talker, la proyeccion de texto, las cabezas LM y el speaker encoder permanecen en bf16. En la carpeta `bfp8/`, todas las proyecciones de atencion y MLP del talker y del code predictor se almacenan en bfloat8_b, manteniendo el resto en bf16. La calibracion GPTQ para `bfp4/` se realizo con textos de calibracion en ingles (`calib_en` y `calib2_en`), fijados por SHA-256 en `quant4.json` y no incluidos en el repositorio, ejecutados a traves de la referencia `qwen-tts` 0.1.1.

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech) con condicionamiento por audio de referencia (`--ref-audio`) y transcripcion de referencia (`--ref-text`), lo que permite clonacion o adaptacion de voz.
- Seleccion de idioma mediante el parametro `--language`, con modo automatico por defecto (los idiomas concretos no estan documentados).
- Generacion de audio en formato WAV mediante la herramienta tensix-runner (`speak ... --out FILE.wav`).
- Dos niveles de precision intercambiables: BFP4 (mayor compresion) y BFP8 (mayor fidelidad numerica), seleccionables por carpeta.
- Ejecucion sobre NPU Tensix de Tenstorrent mediante el stack tt-metal/ttnn/tt-forge.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto de la referencia de voz, ni modo de razonamiento explicito.

## Casos de uso

- Sintesis de voz en produccion sobre hardware Tenstorrent: el modelo permite generar audio a partir de texto en aceleradores Tensix, evitando depender de GPUs NVIDIA en el centro de datos y aprovechando la cuantizacion BFP4/BFP8 para reducir el footprint de memoria.
- Clonacion de voz con referencia corta: gracias a los parametros `--ref-audio` y `--ref-text`, se puede condicionar la salida a una muestra de voz concreta, util para doblaje, audiolibros o asistentes con voz de marca.
- Generacion de locuciones para contenido multimedia: integracion en pipelines de produccion de video o podcast donde se necesita convertir guiones a voz de forma automatizada.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de asistencia, con la ventaja de poder desplegarse en infraestructura con NPU Tensix.
- Prototipado de asistentes conversacionales: el modelo puede servir como capa TTS dentro de un pipeline mayor (ASR + LLM + TTS) en entornos que ya usan hardware Tenstorrent.
- Evaluacion de cuantizacion en hardware alternativo: util para investigadores que quieran medir la calidad de audio con BFP4 frente a BFP8 y comparar con la version original en bf16.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, encaja en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es una comprobacion de grid (`check --host`) que lee de vuelta los 976 tensores de cada carpeta y confirma que las matrices cuantizadas se almacenan correctamente en sus grids BFP y que el resto de tensores permanecen en bf16. No hay datos de calidad de audio (MOS, similitud de voz), latencia ni throughput en dispositivo Tensix.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (stack tt-metal/ttnn/tt-forge). No esta pensado para GPU convencional.
- Host de validacion: CPU x86_64, usado unicamente para las comprobaciones de grid.
- Tamano en disco: 7,0 GB en total; cada carpeta (`bfp4/` y `bfp8/`) ocupa aproximadamente 4.019,35 MiB.
- VRAM estimada: no disponible (el modelo se ejecuta en memoria de la NPU Tensix, no en VRAM de GPU).
- GPU recomendadas: no aplica; el artefacto esta cuantizado para Tensix.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: tensix-runner (comando `speak`), con descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix (este) | 1,7B | No disponible | NPU Tensix (Tenstorrent) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B | No disponible | GPU/CPU convencional | Apache 2.0 | Hugging Face (modelo base) |
| Otras alternativas TTS de ~1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros modelos TTS comparables con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Artefacto de hardware especifico: los pesos estan cuantizados para Tensix y no son directamente utilizables en GPU o CPU sin el stack de Tenstorrent; no se documenta conversion inversa.
- Validacion limitada: el autor solo confirma comprobaciones de grid en host x86_64; no hay evidencia publicada de calidad de audio, latencia ni estabilidad en dispositivo.
- Calibracion GPTQ solo en ingles: los textos de calibracion para `bfp4/` son en ingles, lo que puede degradar la calidad en otros idiomas; los idiomas soportados no estan documentados.
- Perdida de precision: BFP4 puede introducir artefactos en la sintesis de voz frente a BFP8 o al modelo base en bf16; no hay metricas que cuantifiquen esta perdida.
- Riesgo de alucinacion y artefactos de audio: como todo modelo TTS, puede generar pronunciaciones incorrectas, ruido o inestabilidad en textos largos o fuera de dominio; no se documentan limites de longitud de entrada.
- Licencia Apache 2.0: permisiva para uso comercial, pero cada carpeta incluye su propio LICENSE y NOTICE, que deben revisarse y conservarse.
- Sin datos de sesgos: no se documentan sesgos de voz, genero, acento o idioma.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-06) en los metadatos, lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/7c3ff1b
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix/blob/main/LICENSE
