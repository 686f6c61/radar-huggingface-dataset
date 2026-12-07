# saostad/cohere-transcribe-2.0-nano-fa

## Resumen

`saostad/cohere-transcribe-2.0-nano-fa` es un ajuste fino (fine-tune) de reconocimiento automatico del habla (ASR) para persa (farsi), derivado del modelo `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs. Lo desarrolla el usuario saostad y resuelve un problema concreto: el modelo base apenas transcribe persa (WER normalizado superior al 100 % en las pruebas del autor), mientras que tras el ajuste fino el error baja a un 8,48 % en el conjunto Neyshekar y a un 15,54 % en Common Voice 26.0. Es relevante porque demuestra que un modelo ASR pequeno (455,9 millones de parametros, 0,9 GB de repo) puede adaptarse a un idioma de recursos medios con unas 134 horas de audio transcrito y mantener la compatibilidad con el ecosistema `transformers`.

La arquitectura es hibrida: un codificador FastConformer seguido de un decodificador Transformer, con un vocabulario original que ya reserva el token de idioma `<|fa|>` y un mecanismo de respaldo de bytes UTF-8, de modo que no hace falta redimensionar los embeddings. El modelo acepta tanto la etiqueta de idioma explicita como el prompt automatico (`<|unklang|>`), lo que permite usar el troceado automatico de audio largo que trae `transformers` de serie. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + Transformer (decodificador), tipo `cohere_asr_v2` |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; el autor indica clips de hasta 35 s para la etiqueta `fa` explicita y troceado automatico para audio largo) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en el formato original) |
| Idiomas soportados | persa (farsi, `fa`) unicamente; los 14 idiomas del modelo base no se conservan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `CohereLabs/cohere-transcribe-2.0-nano`, un ASR con codificador FastConformer y decodificador Transformer. El ajuste fino conserva el vocabulario original, que ya incluye el token `<|fa|>` preasignado y un respaldo de bytes UTF-8 para caracteres fuera del vocabulario, por lo que no se redimensionan los embeddings. La cabeza de alineacion temporal de palabras (`alignment_head`) se mantuvo congelada durante el entrenamiento; el autor no detalla si se entrenaron otras cabezas ni si hubo etapas de RLHF o DPO (no disponible).

Los datos de entrenamiento son unas 134 horas de audio persa transcrito por humanos, con mas de 3.900 hablantes, procedentes de dos conjuntos: `shekar-ai/Neyshekar` (licencia CC0-1.0, persa nativo formal e informal, con particiones disjuntas por hablante) y `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean` (Mozilla Common Voice v26.0 limpiado). El modelo se entreno con doble prompt (`language=None` y `language="fa"`), lo que permite que la inferencia estandar de `transformers`, incluido el troceado automatico de audio largo, funcione sin configuracion adicional. No se especifican el numero de tokens de audio, la composicion exacta del dataset ni hiperparametros de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en persa (farsi) con puntuacion y mayusculas segun el formato del modelo base.
- Soporte de dos modos de prompt: etiqueta de idioma explicita (`fa`, para clips de hasta 35 s) y prompt automatico (`language=None`, con troceado de audio largo integrado en `transformers`).
- Manejo de audio largo mediante el troceado automatico del procesador cuando se usa el prompt automatico.
- Compatibilidad con el pipeline `automatic-speech-recognition` de `transformers` y con endpoints compatibles.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion (no disponible en la informacion proporcionada).
- Capacidad multilingue limitada: solo persa; el resto de idiomas del modelo base no se conservan.

## Casos de uso

- Transcripcion de reuniones y entrevistas en persa: el modo `language=None` con troceado automatico permite procesar grabaciones de mas de 35 s sin segmentar manualmente, adecuado para actas y notas.
- Subtitulado de contenido audiovisual persa: la salida con puntuacion y el bajo CER (3,00 % en Neyshekar) facilitan la generacion de subtitulos legibles.
- Atencion al cliente en persa: transcripcion de llamadas o mensajes de voz para su analisis posterior, con un WER normalizado del 8,48 % en habla nativa.
- Investigacion linguistica y de ASR: modelo pequeno y de licencia Apache 2.0 para experimentar con adaptacion a idiomas de recursos medios y comparar estrategias de prompt.
- Generacion de datos etiquetados: transcripcion masiva de audio persa para construir corpus de texto o entrenar otros modelos.
- Asistentes de voz y busqueda por voz en aplicaciones persas: el tamano reducido (0,9 GB) permite desplegarlo en servidores modestos o en el borde.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos de habla persa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WER y CER normalizados; el baseline es el modelo base sin ajuste):

| Split | Prompt | WER norm. baseline | WER norm. ajustado | CER norm. ajustado | WER bruto ajustado |
|---|---|---|---|---|---|
| `test_neyshekar` | auto | 105,64 % | 8,48 % | 3,00 % | 32,10 % |
| `test_neyshekar` | `fa` | 106,00 % | 8,50 % | 3,00 % | 32,10 % |
| `test_cv26` | auto | 107,00 % | 15,54 % | 4,17 % | 18,85 % |
| `test_cv26` | `fa` | 114,08 % | 15,54 % | 4,21 % | 18,89 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR; no hay datos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp32 para los 455,9 millones de parametros, mas el margen del codificador de audio; no se publican cifras oficiales (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` (requiere version `main` con `cohere_asr_v2` y Python 3.11+), endpoints compatibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo (no disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saostad/cohere-transcribe-2.0-nano-fa` | 455,9 M | solo persa | clips de 35 s o troceado automatico | Apache 2.0 | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | no disponible | 14 idiomas (persa muy deficiente) | no disponible | Apache 2.0 | Hugging Face |
| Whisper (variantes pequenas) | no disponible en la informacion | multilingue | 30 s por ventana | MIT (familia Whisper) | Hugging Face / OpenAI |

La comparativa con Whisper es orientativa: no se dispone de resultados de benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo transcribe persa; el resto de idiomas del modelo base se pierde en este ajuste fino.
- El WER bruto es notablemente mas alto que el normalizado (32,10 % frente a 8,48 % en Neyshekar), lo que sugiere diferencias de formato, puntuacion o normalizacion que conviene validar en produccion.
- El rendimiento en Common Voice 26.0 es peor (15,54 % de WER normalizado) que en Neyshekar, probablemente por la mayor variabilidad de hablantes y acentos; el modelo puede degradarse con audio ruidoso o dialectos no representados.
- Riesgo de alucinacion y de transcripciones inventadas en segmentos con silencio o ruido, comun en modelos ASR.
- Sesgos potenciales segun la composicion del dataset (predominio de determinados registros y hablantes); no se documenta un analisis de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar el cumplimiento de las licencias de los datasets de origen (Neyshekar es CC0-1.0; Common Voice tiene sus propios terminos).
- Requiere `transformers` desde `main` (o la version que incluya `cohere_asr_v2`) y Python 3.11+, lo que puede complicar despliegues en entornos con versiones fijadas.
- No se documentan soporte de cuantizacion ni formatos GGUF/ONNX, lo que limita opciones de despliegue en el borde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Common Voice Persian Clean: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Repositorio de `transformers`: https://github.com/huggingface/transformers
