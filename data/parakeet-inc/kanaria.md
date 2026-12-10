# Parakeet-Inc/kanaria

## Resumen

Kanaria v1.0 es un modelo de reconocimiento automático del habla (ASR) para japones desarrollado por Parakeet-Inc. Se trata de un sistema RNN-T (Recurrent Neural Network Transducer) de aproximadamente 262 millones de parametros, distribuido exclusivamente en formato ONNX para inferencia en CPU. El modelo parte de los pesos de ReazonSpeech k2-v2 y se ha refinado con un entrenamiento adicional sobre unas 44.300 horas de audio japones, lo que le permite mejorar la precision de su predecesor sin aumentar el coste computacional.

La propuesta de valor del modelo es el equilibrio entre precision y ligereza: con un factor de tiempo real (RTF) de 0,016 en CPU, procesa audio unas 62 veces mas rapido que tiempo real en un nucleo de escritorio, con una tasa de error de caracteres (CER) estricta del 6,19 % en el promedio ponderado de cinco conjuntos de evaluacion japoneses. Esto lo situa en la misma liga que modelos notablemente mas grandes, como Parakeet TDT-CTC 0.6B ja, pero con un coste de inferencia mucho menor.

El modelo se publica bajo licencia Apache 2.0, incluye los tres componentes del RNN-T (encoder, decoder y joiner) y un ejemplo de inferencia en Python, y esta pensado para integrarse en aplicaciones de transcripcion en tiempo real, como demuestra la app Parapper del mismo autor. Su relevancia actual radica en que ofrece una alternativa open source, sin dependencia de GPU, para ASR japones de calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder + predictor + joiner), exportado a ONNX |
| Parametros totales | ~262 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (utterance de 0,09 a 60 segundos por inferencia) |
| Tipos de cuantizacion | FP32 y INT8 dinamico (encoder.q8.onnx) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) + tokens.txt + model.json |

## Arquitectura y entrenamiento

Kanaria es un transductor RNN-T compuesto por un encoder, un predictor (decoder) y un joiner. El encoder incorpora proyecciones pointwise de tipo ConvNeXt que se fusionan en la version INT8, mientras que el predictor y el joiner se mantienen en FP32. El modelo se inicializa a partir de ReazonSpeech k2-v2 (Apache 2.0) y de ModernBERT-Ja-70M (MIT), y se refina mediante fine-tuning supervisado sobre audio japones.

El entrenamiento final utilizo aproximadamente 44.300 horas de audio japones, distribuidas en ReazonSpeech v2.0 (34.806 h), YODAS v3 japones (6.788 h), YODAS v2 japones (2.678 h) y Common Voice 26.0 split de entrenamiento (24 h). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal es la exportacion a ONNX con cuantizacion INT8 dinamica del encoder, que permite inferencia en CPU con un RTF de 0,016 en modo greedy.

## Capacidades

- Transcripcion de voz a texto en japones para utterances de entre 0,09 y 60 segundos.
- Decodificacion greedy y beam search (anchura 4) sobre el mismo grafo RNN-T.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Preprocesado integrado: conversion a 16 kHz mono y calculo de caracteristicas Kaldi filterbank.
- Dos variantes de encoder intercambiables (FP32 e INT8) que comparten decoder, joiner y vocabulario.
- Integracion en aplicaciones de transcripcion en tiempo real (referencia: app Parapper).
- No se documenta soporte de tool calling, agentes, vision, audio de entrada mas alla de ASR ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion en tiempo real desde microfono o audio de sistema: el modelo procesa utterances de hasta 60 segundos con RTF de 0,016 en CPU, lo que permite alimentar subtitulos en directo en una app de escritorio como Parapper sin GPU dedicada.
- Subtitulado de reuniones y clases: con un CER estricto del 5,99 % en JSUT y del 7,48 % en TEDxJP-10K, es adecuado para generar actas y transcripciones de charlas tecnicas en japones con revision humana posterior.
- Asistentes de voz embebidos: al ejecutarse en CPU con ONNX Runtime y un encoder INT8, puede desplegarse en portatiles y mini-PC sin acelerador, reduciendo coste de infraestructura frente a modelos de 0,6B parametros.
- Pipeline de transcripcion por lotes: el ejemplo en Python y la API de sherpa-onnx permiten procesar grandes volumenes de audio archivado con cuatro hilos de encoder y obtener throughput alto en servidores sin GPU.
- Traduccion y TTS encadenados: la app Parapper combina Kanaria con traduccion y sintesis de voz, de modo que el modelo sirve como primer eslabon de un pipeline de interpretacion simultanea japones-ingles.
- Investigacion en ASR japones: al ser Apache 2.0 y partir de ReazonSpeech k2-v2, es una base reproducible para experimentos de fine-tuning y comparacion de metricas CER con jacer sobre asr-ja-bench.
- Prototipado rapido en portatiles: la descarga selectiva de solo el encoder q8, decoder, joiner y tokens (frente a los 1,3 GB del repo completo) permite montar un demo funcional en minutos.

## Benchmarks y rendimiento

Resultados de CER (%) sobre asr-ja-bench, segun la model card:

| Modelo | Decodificacion | Media ponderada 5 sets (strict / flex / kana) | FLEURS (strict) | JSUT (strict) | JVNV (strict) | TEDxJP-10K (strict) | SpeechBSD (strict) |
|---|---|---|---|---|---|---|---|
| Kanaria v1.0 | Greedy | 6,19 / 3,89 / 2,65 | 5,19 | 5,99 | 5,21 | **7,48** | **4,83** |
| Kanaria v1.0 | Beam search (anchura 4) | 6,14 / **3,85** / **2,58** | 5,02 | 6,02 | 4,72 | 7,52 | 4,94 |
| Haas-ja-v1.0 | Greedy | **6,12** / **3,85** / 2,87 | **3,67** | **5,32** | **4,53** | 8,35 | 5,47 |
| Parakeet TDT-CTC 0.6B ja | Greedy | 7,23 / 3,91 / 2,95 | 5,50 | 6,35 | 9,24 | 8,40 | 4,92 |
| ReazonSpeech k2-v2 (int8) | Greedy | 7,99 / 4,93 / 3,80 | 7,10 | 6,63 | 8,73 | 9,70 | 6,07 |

Velocidad de inferencia en CPU (sherpa-onnx 2.0.3, cuatro P-cores de Intel Core i9-12900K, RTF mediano):

| Modelo | RTF CPU |
|---|---|
| Kanaria v1.0 (greedy) | 0,016 |
| Kanaria v1.0 (beam search, anchura 4) | 0,018 |
| ReazonSpeech k2-v2 | 0,014 |
| Parakeet TDT-CTC 0.6B ja | 0,028 (TDT) |
| Haas-ja-v1.0 | 0,027 |

## Requisitos de hardware

- Inferencia exclusivamente en CPU con ONNX Runtime; no requiere GPU.
- VRAM estimada: no aplica (0 GB de VRAM); el modelo corre en memoria RAM del sistema.
- Tamano del repo completo: 1,3 GB; la descarga selectiva del encoder q8 mas decoder, joiner, tokens y model.json reduce considerablemente el espacio en disco.
- CPU de referencia en las mediciones: cuatro P-cores de Intel Core i9-12900K con cuatro hilos de encoder, uno de decoder y uno de joiner.
- Cabe en cualquier portatil o mini-PC moderno; no necesita GPU de consumo.
- Opciones de despliegue: ONNX Runtime, sherpa-onnx (2.0.3 o superior) y el ejemplo en Python incluido; la implementacion Rust de Parapper sirve para beam search.
- Latencia y throughput: RTF de 0,016 en greedy y 0,018 en beam search, es decir, procesa unas 62 veces mas rapido que tiempo real en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / utterance | CER estricto (media 5 sets) | RTF CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanaria v1.0 | ~262 M | 0,09-60 s | 6,19 % (greedy) | 0,016 | Apache 2.0 | ONNX en Hugging Face |
| Haas-ja-v1.0 | no disponible | no disponible | 6,12 % (greedy) | 0,027 | no disponible | no disponible |
| Parakeet TDT-CTC 0.6B ja | ~600 M | no disponible | 7,23 % (greedy) | 0,028 (TDT) | no disponible | no disponible |
| ReazonSpeech k2-v2 | no disponible | no disponible | 7,99 % (int8) | 0,014 | Apache 2.0 | Hugging Face |

Kanaria mejora a su modelo base ReazonSpeech k2-v2 en todas las metricas de CER y en dos de los cinco conjuntos supera a Haas-ja-v1.0, con un coste de CPU inferior al de Haas y al de Parakeet TDT-CTC 0.6B ja. La ventaja de ReazonSpeech k2-v2 es su RTF ligeramente menor (0,014 frente a 0,016), a costa de peor precision.

## Limitaciones y advertencias

- Solo soporta japones; no se ha entrenado ni evaluado para otros idiomas.
- La ventana de inferencia por utterance esta acotada a 60 segundos; audios mas largos requieren segmentacion previa.
- El CER en JVNV (5,21 %) y FLEURS (5,19 %) es peor que el de Haas-ja-v1.0, por lo que en dominios concretos puede no ser la mejor opcion.
- No se documentan evaluaciones de sesgo, robustez ante ruido de fondo ni acentos regionales mas alla de los conjuntos de asr-ja-bench.
- Riesgo de alucinacion en audio con silencio prolongado o ruido no linguistico: no se reportan datos al respecto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE exige mantener la atribucion a ReazonSpeech k2 v2 y ModernBERT-Ja-70M.
- El modelo se distribuye solo en ONNX; no hay pesos en safetensors ni GGUF, lo que limita su uso con frameworks como transformers, vLLM o llama.cpp.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe aun validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Parakeet-Inc/kanaria
- Modelo base ReazonSpeech k2-v2: https://huggingface.co/reazon-research/reazonspeech-k2-v2
- ModernBERT-Ja-70M: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset ReazonSpeech: https://huggingface.co/datasets/reazon-research/reazonspeech
- Blog de ESPnet YODAS v3: https://huggingface.co/blog/espnet/yodasv3
- Datasets YODAS v2: https://huggingface.co/datasets/espnet/yodas2
- Anuncio de Common Voice 26.0: https://discourse.mozilla.org/t/release-live-mcv-scripted-speech-v26-0-and-spontaneous-speech-v4-0/148687
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Metricas jacer: https://github.com/third-intelligence/jacer
- Post de lanzamiento de Haas-ja-v1.0: https://third-intelligence.com/ja/posts/haas-ja-v1-release
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- App Parapper (repositorio): https://github.com/Parakeet-Inc/Parapper-ASR
- Demo Parapper en el navegador: https://huggingface.co/spaces/Parakeet-Inc/parapper-browser
