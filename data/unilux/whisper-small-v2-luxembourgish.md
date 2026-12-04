# unilux/whisper-small-v2-luxembourgish

## Resumen

unilux/whisper-small-v2-luxembourgish es un modelo de reconocimiento automatico del habla (ASR) basado en openai/whisper-small y ajustado finamente para el idioma luxemburgues (codigo ISO `lb`). Lo desarrolla el proyecto LuxASR de la Universidad de Luxemburgo y es el sucesor de unilux/whisper-small-v1-luxembourgish. Resuelve un problema de nicho: la transcripcion automatica de una lengua germánica occidental de unos 400.000 hablantes, con escasa representacion en los corpus multilingues y practicamente ausente en los conjuntos de entrenamiento de los modelos ASR generalistas.

El modelo parte de la arquitectura transformer encoder-decoder de Whisper small, con 241.734.912 parametros totales (aproximadamente 244M) y pesos en formato safetensors. La ventana de contexto de audio de Whisper small es de 30 segundos por segmento, y el modelo trabaja sobre espectrogramas mel de 80 canales. Esta segunda version se entrena sobre el conjunto de datos LuxASR depurado (clean_v2) y cambia la convencion de salida respecto a la v1: el apostrofo se separa de la palabra siguiente (`d' Leit`), de modo que es necesario unirlos tras la decodificacion para obtener la ortografia habitual (`d'Leit`).

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de un modelo ASR pequeno sobre una lengua de bajos recursos, con una tasa de error de palabra (WER) del 20,86 % en el conjunto de validacion de LuxASR (1.865 clips, 9,1 horas). Es un modelo de un solo idioma, orientado a transcripcion, y no un modelo multilingue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | luxemburgues (`lb`) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de openai/whisper-small, un transformer encoder-decoder con atencion estandar. El encoder procesa espectrogramas mel de 80 canales en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. No se trata de una arquitectura MoE ni hibrida: es un modelo denso de 244M de parametros, pensado para inferencia eficiente en CPU y GPU de gama media.

El entrenamiento se realizo durante 10 epocas con un tamano de lote efectivo de 640, sin SpecAugment y sin context prompts. El checkpoint final se selecciono segun el WER de validacion. El conjunto de datos es la version depurada del corpus LuxASR (clean_v2). La model card no detalla el numero exacto de horas de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo ASR de este tipo). La innovacion principal respecto a la v1 es la limpieza del corpus y la nueva convencion de salida del apostrofo, que exige un postprocesado regex para restaurar la ortografia estandar.

## Capacidades

- Transcripcion de voz a texto en luxemburgues, con deteccion implicita del idioma mediante el parametro `language: "luxembourgish"`.
- Reconocimiento de habla continua en segmentos de hasta 30 segundos.
- Salida de texto con puntuacion basica segun la convencion de entrenamiento (apostrofo separado, ver postprocesado).
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Capacidad multilingue limitada al luxemburgues; no se ha entrenado para otros idiomas.
- No incluye marcas de tiempo explicitas documentadas en la model card.

## Casos de uso

- Transcripcion de reuniones y actas administrativas en luxemburgues: el modelo procesa clips de hasta 30 segundos y permite segmentar grabaciones largas en fragmentos para obtener transcripciones completas, util para instituciones publicas del pais.
- Subtitulado de contenido audiovisual local: integrado en un pipeline de segmentacion de audio, genera subtitulos en luxemburgues para videos, entrevistas o programas de radio, con un WER de referencia del 20,86 % que exige revision humana.
- Investigacion linguistica y corpus orales: permite transcribir entrevistas y grabaciones de campo para construir corpus anotados de luxemburgues, un idioma con recursos limitados.
- Atencion al ciudadano en servicios publicos: transcripcion de llamadas o mensajes de voz en luxemburgues para su posterior enrutado o busqueda, dado el soporte especifico del idioma.
- Archivado y busqueda de audio historico: transcripcion de archivos sonoros para indexacion y busqueda textual, aprovechando el bajo coste de inferencia de un modelo de 244M de parametros.
- Prototipado de aplicaciones de accesibilidad: conversion de voz a texto en tiempo casi real en dispositivos de gama media o en CPU, gracias al reducido tamano del modelo.
- Evaluacion comparativa de ASR de bajos recursos: sirve como referencia para medir el impacto de la limpieza de datos (v1 frente a v2) en un mismo corpus.

## Benchmarks y rendimiento

| Conjunto de prueba | WER % (decodificacion greedy, normalizado) |
|---|---|
| LuxASR validation set (1.865 clips, 9,1 h) | 20,86 |

No se han publicado en la informacion disponible resultados en benchmarks estandar como MMLU, HumanEval o GSM8K (no aplicables a un modelo ASR), ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7M parametros) mas el overhead de activaciones y del pipeline de Transformers; en fp16 se reduce a unos 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para transcripcion por lotes.
- Opciones de despliegue: pipeline de Transformers, vLLM no aplica (no es un modelo de lenguaje generativo), llama.cpp no soporta Whisper de forma nativa, Ollama no lo soporta; alternativas: faster-whisper, whisper.cpp (previa conversion a GGML/GGUF) y TGI no aplica.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER luxemburgues |
|---|---|---|---|---|---|
| unilux/whisper-small-v2-luxembourgish | 241,7M | 30 s | lb | openmdw-1.1 | 20,86 % (validacion LuxASR) |
| unilux/whisper-small-v1-luxembourgish | ~244M | 30 s | lb | no disponible | no disponible |
| openai/whisper-small | 244M | 30 s | multilingue (99 idiomas) | MIT | no disponible para lb |
| openai/whisper-large-v3 | 1.550M | 30 s | multilingue (99 idiomas) | MIT | no disponible para lb |

La comparativa con whisper-large-v3 es relevante por tamano y cobertura multilingue, pero no hay datos publicados de WER en luxemburgues para ese modelo en la informacion disponible.

## Limitaciones y advertencias

- WER del 20,86 % en validacion: aproximadamente una de cada cinco palabras puede contener errores, lo que hace necesaria la revision humana en usos criticos.
- Entrenado exclusivamente en luxemburgues; no debe usarse para otros idiomas.
- La convencion de salida separa el apostrofo de la palabra siguiente; sin el postprocesado regex indicado en la model card, el texto resultante no sigue la ortografia estandar.
- Entrenado sin SpecAugment ni context prompts, lo que puede reducir la robustez ante ruido ambiental o acentos no representados en LuxASR.
- Riesgo de alucinacion en audio silencioso, ruidoso o fuera de dominio, comun en modelos Whisper.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan en la informacion disponible las restricciones concretas.
- Modelo de nicho con solo 25 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente.
- No se documentan sesgos especificos ni la composicion demografica del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unilux/whisper-small-v2-luxembourgish
- Modelo predecesor v1: https://huggingface.co/unilux/whisper-small-v1-luxembourgish
- Modelo base: https://huggingface.co/openai/whisper-small
- Proyecto LuxASR, Universidad de Luxemburgo: https://luxasr.uni.lu/
- Los resultados de busqueda web sobre "Unilux" corresponden a fabricantes de lamparas e inspeccion industrial y no estan relacionados con este modelo; se descartan.
