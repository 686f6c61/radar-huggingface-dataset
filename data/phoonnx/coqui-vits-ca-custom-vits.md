# Phoonnx/coqui-vits-ca-custom-vits

## Resumen

Phoonnx/coqui-vits-ca-custom-vits es un modelo de sintesis de voz (text-to-speech) en catalan basado en la arquitectura VITS, originalmente entrenado por Coqui y publicado en su release de modelos v0.10.1. Phoonnx lo ha reempaquetado en formato ONNX para su propia libreria de inferencia TTS, con el objetivo de facilitar su despliegue en aplicaciones Python y en el ecosistema OVOS (Open Voice OS).

El modelo resuelve el problema de generar voz sintetica en catalan a partir de texto, aceptando como entrada fonemas en alfabeto IPA generados por espeak-ng. Es relevante para proyectos de asistentes de voz, lectores de pantalla y sistemas de accesibilidad en catalan, un idioma con menos recursos TTS que el castellano o el ingles.

El repositorio es pequeno (0,1 GB), lo que sugiere un modelo compacto y ligero, adecuado para inferencia en CPU o en hardware modesto. La licencia CC-BY-4.0 permite uso comercial con atribucion. No se dispone de informacion sobre el numero de parametros ni la longitud de contexto en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | catalan (ca) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para entrenamiento. Permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia.

El modelo fue entrenado originalmente por Coqui y distribuido en su release v0.10.1. No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning adicional. La model card indica que la entrada son fonemas espeak-ng en alfabeto IPA, lo que implica que el front-end de texto debe convertir el texto catalan a fonemas antes de la sintesis. Phoonnx realiza esta conversion mediante su libreria scriptconv y el fonemizador EspeakPhonemizer.

## Capacidades

- Sintesis de voz en catalan a partir de texto, con salida en formato WAV.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control preciso de la pronunciacion.
- Integracion con la libreria phoonnx para inferencia en Python.
- Soporte en el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o Unicode).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingue limitada al catalan.

## Casos de uso

- Asistentes de voz en catalan: el modelo puede integrarse en OVOS para generar respuestas habladas en catalan, aprovechando el plugin ovos-tts-plugin-phoonnx y la configuracion via mycroft.conf.
- Lectores de pantalla y accesibilidad: conversion de texto a voz para usuarios con discapacidad visual que necesiten contenido en catalan, con un modelo ligero que puede ejecutarse en local.
- Sistemas de navegacion y anuncios automaticos: generacion de mensajes de voz dinamicos en catalan para transporte publico, aeropuertos o comercios, donde la latencia baja y el tamano reducido son ventajosos.
- Audiolibros y contenido educativo: sintesis de textos largos en catalan para producir audio bajo demanda, con la posibilidad de procesar por fragmentos y concatenar.
- Integracion en aplicaciones web: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para generar voz en catalan sin depender de un servidor, util para demos interactivas o herramientas educativas.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz catalana rapida para pruebas de concepto pueden desplegar este modelo en CPU con phoonnx sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,1 GB) sugiere que el modelo es muy ligero y probablemente puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no disponible; por el tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria mas que suficiente, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, dado el tamano reducido del repositorio, aunque no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-ca-custom-vits | no disponible | no aplica | Catalan | CC-BY-4.0 | ONNX | Hugging Face |
| Coqui TTS vits-ca-custom (original) | no disponible | no aplica | Catalan | CC-BY-4.0 | Checkpoint Coqui | GitHub releases |
| Otros modelos VITS para catalan en phoonnx | no disponible | no aplica | Catalan | variable | ONNX | Coleccion VITS de Phoonnx |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta catalan; no es multilingue.
- La calidad de la sintesis depende de la correcta fonemizacion con espeak-ng; si se usa espyak en lugar de espeak-ng, algunos fonemas pueden diferir y provocar pronunciaciones incorrectas.
- No se dispone de informacion sobre sesgos en el habla generada (acento, genero, edad de la voz).
- Riesgo de alucinacion no aplica en el sentido textual, pero puede haber errores de pronunciacion en palabras no cubiertas por el fonemizador.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor original (Coqui) y respetar los terminos.
- No hay informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de sesgos y cobertura lexica.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requerira adaptar el formato ONNX y el front-end de fonemas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-ca-custom-vits
- Modelo original Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.10.1_models/tts_models--ca--custom--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
