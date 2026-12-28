# Scicom-intl/Sidon-Telephony

## Resumen

Sidon-Telephony es un modelo de restauracion de voz para llamadas telefonicas desarrollado por Scicom-intl. Toma audio telefónico de banda estrecha (8 kHz) con ruido de fondo y lo devuelve como voz a 48 kHz, combinando extension de ancho de banda, reduccion de ruido y restauracion de habla en una sola pasada audio-a-audio. Está afinado a partir de sidon-v0.1 (sarulab-speech) y del codificador de w2v-BERT 2.0 de Facebook.

La versión por defecto (`v11`) tiene 441M parametros (1,76 GB en float32) y se construye con las 16 primeras capas de w2v-BERT 2.0 (388M) más el decodificador DAC de sidon-v0.1 (52M). El proyecto está marcado como *work in progress* por el autor: los pesos, el codigo y las cifras pueden cambiar.

Su relevancia actual radica en que mejora de forma medible la inteligibilidad del audio telefonico para sistemas ASR posteriores: Whisper large-v3 reduce su tasa de error de palabras del 3,97% al 3,60% en LibriSpeech con aumentacion telefonica sintetica, y un reconocedor CTC en ingles baja del 8,52% al 3,34%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer w2v-BERT 2.0 (16 capas) + decodificador DAC (audio-audio) |
| Parametros totales | 441M (v11 a v7); 246M en v6 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa audio en ventanas de 25 s con crossfade de 2 s |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en float32) |
| Idiomas soportados | No disponibles de forma oficial; los ejemplos de la model card incluyen ingles, mandarin, aleman, espanol y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors / PyTorch (libreria `pytorch`) |
| Entrada / salida | 8 kHz telefónico con ruido -> 48 kHz restaurado |
| Tamano del repositorio | 27,4 GB |
| Pipeline | `audio-to-audio` |

## Arquitectura y entrenamiento

El modelo parte de dos componentes: el codificador de w2v-BERT 2.0 (`facebook/w2v-bert-2.0`), del que usa las 16 primeras capas (388M parametros), y el decodificador DAC de `sarulab-speech/sidon-v0.1` (52M). El decodificador lee la capa 8 del encoder junto con una proyeccion entrenada de la capa 16. Las versiones v1 a v6 emplean la arquitectura original de sidon-v0.1 (8 capas, 194M) con el mismo decodificador.

El ajuste fino se realizo sobre canales telefonicos y ruido de fondo. La version por defecto `v11` promedia los pesos de siete ejecuciones de entrenamiento, en seis de las cuales se entreno el encoder completo y no solo los adaptadores. Las versiones v11 a v7 conservan la fase del audio telefonico por debajo de 3,6 kHz y la mitad de su nivel en dB; v11 y v10 solo aplican esta mezcla cuando la señal telefonica queda unos 35 dB o más por encima de su propio ruido. El postprocesado incluye una ecualizacion fija por encima de 3,5 kHz, un limitador que mantiene las pausas silenciosas como maximo 3 dB más altas y un filtro paso alto de 30 Hz con pico normalizado a 0,97. No se informa del numero de tokens de entrenamiento ni de si hubo RLHF o DPO; tampoco se detalla la composicion exacta del dataset.

## Capacidades

- Restauracion de voz telefónica: conversion de 8 kHz a 48 kHz con extension de ancho de banda.
- Reduccion de ruido robusta en canales telefonicos con ruido de fondo.
- Mejora directa de la tasa de error de palabras en sistemas ASR posteriores (Whisper large-v3 y reconocedores CTC).
- Procesamiento de audio de cualquier frecuencia de muestreo y duracion; el audio largo se trocea en ventanas de 25 s con crossfade de 2 s.
- Soporte de audio multicanal: los canales se promedian en una sola señal, aunque puede procesarse cada canal por separado.
- No es un modelo de generacion de texto; no ofrece tool calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision ni audio generativo.

## Casos de uso

- Centros de atencion al cliente: limpiar grabaciones de llamadas con ruido de centralita antes de enviarlas a un sistema ASR o a un motor de analitica de calidad, aprovechando la mejora del 3,97% al 3,60% de WER en condiciones sinteticas.
- Transcripcion automatica de llamadas historicas: muchas grabaciones estan en 8 kHz y con ruido de linea; este modelo restaura la señal a 48 kHz y reduce los errores de transcripcion en Whisper large-v3 y reconocedores CTC.
- Analisis de llamadas reales en produccion: en 58 llamadas de un dataset privado, el modelo baja el WER de Whisper large-v3 del 51,5% (audio telefónico) al 43,8% (audio restaurado), lo que mejora la extraccion de entidades y el resumen de conversaciones.
- Automatizacion de postprocesado de audio en pipelines de compliance: procesar lotes de grabaciones telefónicas almacenadas para archivo o auditoria, con el modelo ejecutandose fuera de linea en ventanas de 25 s.
- Mejora previa a modelos de diarizacion o identificacion de hablante: reducir el ruido y extender la banda antes de pasar el audio a modelos de *diarization*, que suelen aprovechar la informacion por encima de 4 kHz.
- Restauracion de contenidos multimedia con audio de baja calidad: mejorar entrevistas, podcasts o videos grabados por telefono o por conexiones VoIP con calidad degradada.
- Entrenamiento de sistemas ASR con audios telefónicos: usar el modelo como preprocesado fijo antes de etiquetar o transcribir corpus, siempre que se respete la licencia Apache 2.0 de los pesos.

## Benchmarks y rendimiento

Los registros de la model card reportan la tasa de error de palabras (WER) en dos reconocedores: Whisper large-v3 y un CTC en ingles. Las pruebas son sobre LibriSpeech con aumentacion telefonica sintetica (media de los cinco canales telefonicos). ↓ indica que un valor menor es mejor.

| Modelo / version | WER Whisper large-v3 ↓ | WER CTC ↓ |
|---|---:|---:|
| **v11 (por defecto)** | 3,60 | 3,34 |
| v10 | 3,69 | 3,39 |
| v9 | 3,59 | 3,35 |
| v8 | 3,66 | 3,52 |
| v7 | 3,73 | 3,58 |
| v6 | 4,35 | 4,38 |
| v5 | 4,34 | 4,23 |
| v4 | 4,62 | 4,44 |
| v3 | 5,65 | 5,14 |
| v2 | 5,76 | 5,19 |
| v1 | 6,09 | 5,39 |
| Audio telefónico sin restaurar | 3,97 | 8,52 |

En el conjunto privado de 58 llamadas reales, Whisper large-v3 obtiene un WER del 43,8% sobre la salida de v11, frente al 51,5% con el audio telefónico original y el 43,0% con v10. No se han publicado resultados de benchmarks sobre MMLU, HumanEval o GSM8K porque el modelo no es de texto; los unicos datos disponibles son estos de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en float32 solo para los pesos de v11 (441M); hay que sumar el espacio de activaciones, que depende de la longitud de la ventana (25 s) y del batch.
- GPU recomendadas: RTX 4090, A100 o H100 para procesar lotes; una GPU consumer de gama media con 8-12 GB es suficiente para audio individual en float32.
- Cabe en GPU consumer: sí, se estima compatible con cualquier tarjeta con al menos 4-6 GB de VRAM para inferencia en batching pequeno.
- Opciones de despliegue: la model card usa PyTorch 2.8.0 y torchaudio 2.8.0 con `descript-audio-codec==1.0.0` y `soundfile`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM y estos motores no aplican de la misma forma). Las versiones antiguas (v1-v6) usan 246M parametros y tienen menor coste.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El modelo procesa audio en modo offline, no en tiempo real; la model card indica explicitamente "Whole files only, not live audio".

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / salida | WER Whisper large-v3 ↓ | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Sidon-Telephony v11 | 441M | 8 kHz -> 48 kHz | 3,60 | Apache 2.0 | Hugging Face |
| Sidon-Telephony v6 | 246M | 8 kHz -> 48 kHz | 4,35 | Apache 2.0 | Hugging Face (revision `v6`) |
| sarulab-speech/sidon-v0.1 | No disponible | Audio-a-audio | No disponible | No disponible | Hugging Face |
| Audio telefónico sin restaurar (baseline) | - | 8 kHz -> 8 kHz | 3,97 | - | - |

La informacion disponible solo permite comparar versiones de la propia familia. No se facilitan modelos comparables de otros autores.

## Limitaciones y advertencias

- *Work in progress*: el autor indica que la model card, los pesos y los codigos pueden cambiar sin aviso.
- No procesa audio en directo; debe esperarse a archivos completos o a ventanas de 25 s con crossfade.
- El modelo mezcla los canales en uno solo; para llamadas estereo hay que restaurar cada canal por separado.
- Los audios usados en los ejemplos de la model card (CallHome) estan bajo licencia CC BY-NC-SA 4.0, que no queda cubierta por la licencia Apache 2.0 de los pesos.
- Caveat importante en la mezcla de fase: la version v11 solo conserva la fase y el nivel del audio telefonico por debajo de 3,6 kHz cuando la señal supera unos 35 dB al ruido de fondo. En condiciones menos limpias, la voz resultante es generada por el modelo.
- Riesgo de artefactos y alucinacion de voz en segmentos muy ruidosos: el modelo reconstruye contenido de habla en vez de limitarse a limpiar; debe validarse la salida en dominios distintos a los de entrenamiento.
- La mejora en llamadas reales (43,8% de WER) sigue siendo alta: la salida es mejor que el audio original pero no garantiza transcripciones fiables en escenarios muy degradados.
- La model card no informa de sesgos demograficos, linguisticos ni de desempeno por idioma mas alla de los ejemplos cualitativos.
- Idiomas soportados oficialmente no disponibles; solo se muestran ejemplos en cinco idiomas.
- El autor senala que sin la mezcla de fase (`merge=None`) se pierde habla tenue, por lo que desactivar los filtros puede degradar el resultado.
- Riesgo de sobreajuste al reconocedor Whisper large-v3 en versiones v10 y v11, ya que el autor menciona haber entrenado con datos de ese modelo; la version v7 evita ese entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Sidon-Telephony
- Modelo base sidon-v0.1: https://huggingface.co/sarulab-speech/sidon-v0.1
- Modelo base w2v-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de ejemplos CallHome: https://huggingface.co/datasets/BrunoHays/callhome-telephony
- CallHome (TalkBank / LDC): https://talkbank.org/ca/access/CallHome/
- Papers citados en los tags (arXiv): https://arxiv.org/abs/2604.14606, https://arxiv.org/abs/2509.21003, https://arxiv.org/abs/2603.07285, https://arxiv.org/abs/2501.00794
- Licencia CC BY-NC-SA 4.0 de los audios de ejemplo: https://creativecommons.org/licenses/by-nc-sa/4.0/
