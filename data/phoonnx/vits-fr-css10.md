# Phoonnx/vits-fr-css10

## Resumen

Phoonnx/vits-fr-css10 es un modelo de sintesis de voz (text-to-speech) en frances basado en la arquitectura VITS, originalmente entrenado por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo toma texto en frances como entrada (a nivel de caracteres o grafemas) y genera audio de voz sintetica, resolviendo el problema de la conversion texto-a-habla para aplicaciones en frances sin necesidad de infraestructura de entrenamiento propia.

La relevancia de este modelo reside en su empaquetado ligero (0,1 GB de repositorio) y su integracion con el ecosistema OVOS/phoonnx, lo que facilita el despliegue en asistentes de voz y sistemas embebidos. VITS es una arquitectura de sintesis end-to-end que combina un codificador de texto, un decodificador basado en flujos normales y un discriminador adversarial, lo que permite generar audio de alta calidad de forma eficiente. El modelo esta entrenado sobre el corpus CSS10 (Common Voice Single Speaker 10), un dataset multilingue de un solo hablante por idioma.

Al estar orientado a un unico idioma (frances) y a una unica voz, su ambito de aplicacion es acotado pero bien definido: sintesis de voz francesa de calidad razonable en entornos con recursos limitados. La licencia BSD-3-Clause permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, Coqui) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | frances (fr) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), desarrollada por Coqui. VITS combina un codificador de texto basado en transformer, un prior normalizing flow, un decodificador generativo y un discriminador adversarial multi-periodo, lo que permite sintesis end-to-end sin necesidad de alineamiento explicito entre texto y audio. La entrada de texto se procesa a nivel de grafemas (caracteres), sin fonemizacion previa, segun indica la model card.

El entrenamiento se realizo sobre el corpus CSS10 (Common Voice Single Speaker 10) para frances, un dataset de un unico hablante. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a TTS). El modelo fue originalmente publicado por Coqui en la version 0.8.0 de TTS y posteriormente empaquetado en ONNX por Phoonnx. No se detallan innovaciones tecnicas adicionales mas alla de las propias de VITS.

## Capacidades

- Sintesis de voz (text-to-speech) en frances a partir de texto de entrada.
- Procesamiento de entrada a nivel de grafemas (caracteres), sin requerir fonemizacion externa.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto y conversion de script a traves de la libreria scriptconv.
- Voz unica (un solo hablante) en frances.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en frances: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente en frances, gracias a su empaquetado ligero y su plugin nativo.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en frances para sistemas de notificacion en dispositivos con recursos limitados, dado el bajo tamano del repositorio (0,1 GB).
- Accesibilidad para personas con discapacidad visual: conversion de texto en frances a audio para lectores de pantalla y aplicaciones de accesibilidad en entornos de escritorio o moviles.
- Sistemas de navegacion y anuncios por voz: generacion de indicaciones verbales en frances en dispositivos embebidos o de bajo consumo.
- Prototipado rapido de aplicaciones TTS: al estar en formato ONNX y disponible via pip, permite integrar sintesis de voz francesa en prototipos Python con pocas lineas de codigo.
- Automatizacion de locuciones en frances: generacion de audio para videos, podcasts o contenido educativo en frances con una voz consistente.
- Pruebas de integracion en pipelines de CI/CD: verificacion de la cadena texto-audio en aplicaciones que requieran TTS frances sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno apto para CPU.
- GPU recomendadas: no disponibles; por el tamano, es probable que funcione en CPU y en GPUs consumer de gama baja, aunque no se confirma en la informacion.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no se confirma.
- Opciones de despliegue: phoonnx (Python y OVOS), con pesos en ONNX; compatible con runtime ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| Phoonnx/vits-fr-css10 | VITS | fr | no disponible | no disponible | BSD-3-Clause | ONNX |
| Coqui TTS fr-css10-vits (upstream) | VITS | fr | no disponible | no disponible | BSD-3-Clause | checkpoint Coqui |
| Otros modelos VITS de Phoonnx | VITS | varios | no disponible | no disponible | variable | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (frances) y una sola voz; no soporta otros idiomas ni cambio de hablante.
- Entrenado sobre CSS10, un corpus de un unico hablante; la diversidad de estilos y prosodia es limitada.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas o terminos tecnicos no presentes en el corpus de entrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La calidad de sintesis puede degradarse con textos muy largos o con caracteres especiales no normalizados correctamente por scriptconv.
- No se dispone de informacion sobre sesgos especificos del hablante ni sobre la composicion demografica del corpus CSS10.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin garantias; revisar los terminos exactos del upstream de Coqui.
- El modelo se distribuye en formato ONNX y depende de la libreria phoonnx (version pre-release, `pip install --pre phoonnx`), lo que puede implicar inestabilidad en la API.
- No se dispone de informacion sobre latencia, throughput ni calidad subjetiva (MOS) del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-fr-css10
- Upstream Coqui TTS (v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--fr--css10--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
