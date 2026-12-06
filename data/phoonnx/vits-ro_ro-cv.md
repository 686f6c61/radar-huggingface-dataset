# Phoonnx/vits-ro_ro-cv

## Resumen

vits-ro_ro-cv es un modelo de sintesis de voz (text-to-speech) en rumano, empaquetado en formato ONNX por Phoonnx a partir de un modelo VITS original de Coqui. Concretamente, deriva del paquete `tts_models--ro--cv--vits` publicado en la version 0.8.0 de Coqui TTS, entrenado sobre el corpus Common Voice en rumano (ro-RO). El modelo realiza conversion texto-a-espectrograma y espectrograma-a-onda de forma extremo a extremo mediante la arquitectura VITS, que combina un encoder de texto, un prior variacional condicionado por alineamientos monotonos y un decoder generativo adversario.

Su relevancia practica es acotada pero clara: proporciona una voz rumana ligera (repo de 0.1 GB) lista para inferencia ONNX en entornos Python y en el asistente OVOS, sin necesidad de instalar el stack completo de Coqui TTS. El modelo esta pensado para integraciones de sintesis local en aplicaciones de voz, no para generacion de audio de alta fidelidad ni para clonacion de voz.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase, no disponible la longitud maxima) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | rumano (ro-RO) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) mediante `GraphemePhonemizer` de scriptconv |
| Autor original | Coqui |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0.1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema TTS extremo a extremo que integra en una sola red un encoder de texto, un modulo de alineamiento monotono basado en busqueda (MAS), un prior variacional y un decoder generativo entrenado con perdida adversaria (GAN) junto con perdidas de reconstruccion espectral. Esta combinacion permite generar waveforms directamente a partir de texto sin un vocoder externo separado, a diferencia de pipelines en dos etapas.

El entrenamiento original lo realizo Coqui sobre el corpus Common Voice en rumano, segun la model card. No se especifican en la informacion disponible el numero de horas de audio, el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no procede en TTS). El front-end de texto utiliza normalizacion y conversion a grafemas mediante la libreria scriptconv, sin fonemizacion basada en diccionario para este idioma.

## Capacidades

- Sintesis de voz en rumano (ro-RO) a partir de texto en caracteres.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el asistente OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto de entrada mediante scriptconv.
- Inferencia en formato ONNX, apta para despliegue sin el stack completo de Coqui TTS.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada a un unico idioma (rumano).

## Casos de uso

- Lectura de contenido en rumano: el modelo sintetiza articulos, noticias o documentacion en voz alta para aplicaciones de accesibilidad, con calidad suficiente para consumo humano y baja huella de almacenamiento (0.1 GB).
- Asistentes de voz locales: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, permite respuestas habladas en rumano en un asistente domotico sin depender de servicios en la nube.
- Audiolibros y podcasting automatizado: conversion de texto largo en fragmentos de audio por frase, encadenando llamadas a `synthesize_wav` para generar narraciones en rumano.
- Sistemas de navegacion o anuncios por voz: sintesis de indicaciones cortas en tiempo real en aplicaciones de movilidad o kioscos, donde el modelo ligero reduce el consumo de recursos.
- Prototipado de interfaces conversacionales: su formato ONNX y su licencia permisiva facilitan la experimentacion rapida en entornos de investigacion de interaccion voz-texto en rumano.
- Traduccion con salida de voz: combinado con un modelo de traduccion, el TTS permite construir un pipeline de traduccion texto-a-voz hacia el rumano para atencion al cliente o turismo.
- Pruebas de regresion en pipelines TTS: sirve como referencia para comparar calidad de sintesis rumana frente a otros motores en evaluaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0.1 GB) y la naturaleza de VITS, cabe holgadamente en GPUs de consumo, aunque la inferencia ONNX puede ejecutarse en CPU.
- GPU recomendadas: no disponibles; cualquier GPU moderna con soporte ONNX Runtime es suficiente, y la CPU es una opcion viable para cargas moderadas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos unos pocos GB de memoria, aunque no se documenta el requisito exacto.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime y el plugin OVOS `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-ro_ro-cv | VITS (ONNX) | rumano | no aplica | BSD-3-Clause | Hugging Face (Phoonnx) |
| Coqui tts_models--ro--cv--vits | VITS (Coqui TTS) | rumano | no aplica | BSD-3-Clause | GitHub Coqui TTS releases |
| Otros VITS de la coleccion Phoonnx | VITS (ONNX) | varios idiomas | no aplica | variable | Hugging Face (Phoonnx) |

La comparativa se limita a la familia VITS porque no se dispone de datos de benchmarks ni de especificaciones de parametros de alternativas en la informacion proporcionada. No disponible informacion sobre modelos comparables de otros autores con datos verificables.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza rumano (ro-RO); el texto en otros idiomas producira resultados incorrectos o ininteligibles.
- Entrada basada en grafemas: sin fonemizacion con diccionario, la pronunciacion de palabras extranjeras, siglas o numeros puede ser imprecisa; depende de la normalizacion de scriptconv.
- Calidad ligada al corpus Common Voice: al entrenarse sobre un corpus de voz de voluntarios, la calidad puede ser variable y no se documenta la fidelidad prosodica ni la naturalidad.
- No es un modelo de clonacion de voz ni permite control de estilo o emocion; la voz es fija.
- Riesgo de alucinacion acustica: en entradas atipicas (texto muy corto, caracteres especiales, frases largas) puede generar artefactos o silencios; se recomienda segmentar por frases.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; conviene conservar el aviso de copyright original de Coqui y revisar la procedencia del corpus Common Voice.
- El modelo se distribuye como artefacto ONNX empaquetado por un tercero (Phoonnx); la trazabilidad del entrenamiento original no esta documentada en detalle en la model card.
- Fecha de creacion del repositorio posterior a la fecha actual de referencia: verificar la vigencia y el mantenimiento del paquete antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-ro_ro-cv
- Modelo original Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--ro--cv--vits.zip
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coqui TTS (repositorio upstream): https://github.com/coqui-ai/TTS
