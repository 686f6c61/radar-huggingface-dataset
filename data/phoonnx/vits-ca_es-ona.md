# Phoonnx/vits-ca_es-ona

## Resumen

vits-ca_es-ona es un modelo de sintesis de voz (text-to-speech) en catalan (ca-ES) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del Pais Vasco) bajo el identificador HiTZ/TTS-ca_ona y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en catalan, previamente fonemizado con espeak-ng en alfabeto IPA, en audio de voz sintetica.

El modelo resuelve el problema de la sintesis de voz neuronal en catalan dentro de ecosistemas de codigo abierto: al estar empaquetado en ONNX y disponible bajo licencia Apache 2.0, puede ejecutarse en Python, en el asistente OVOS (a traves del plugin ovos-tts-plugin-phoonnx) y en navegador mediante phoonnx.js. Su relevancia actual radica en que ofrece una voz catalana ligera (repo de 0,1 GB) integrable en pipelines de TTS sin depender de infraestructura propietaria.

La arquitectura es VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial en entrenamiento. No se dispone de informacion publica sobre el numero de parametros ni sobre el dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | catalan (ca-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que integra en un unico modelo un encoder de texto condicionado por fonemas, un prior variacional con normalizing flows, un decoder generativo basado en HiFi-GAN y un discriminador adversarial multi-periodo que se usa solo durante el entrenamiento. Esta combinacion permite generar audio de forma directa desde la secuencia de fonemas sin necesidad de un vocoder separado en inferencia.

El modelo original fue entrenado por el HiTZ Center (HiTZ/TTS-ca_ona) para catalan. No se dispone en la informacion proporcionada de datos sobre el numero de horas de audio, la composicion del corpus, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en TTS). El empaquetado de Phoonnx convierte los pesos a ONNX y anade la integracion con la libreria phoonnx y con el fonemizador espeak-ng mediante scriptconv.

## Capacidades

- Sintesis de voz (text-to-speech) en catalan (ca-ES) a partir de texto escrito.
- Fonemizacion de entrada mediante espeak-ng en alfabeto IPA; requiere espeak-ng instalado o el extra phoonnx[espeak] con el port espyak.
- Ejecucion en Python mediante TTSModelManager de phoonnx, con salida a fichero WAV.
- Integracion con OVOS como plugin ovos-tts-plugin-phoonnx, seleccionable en mycroft.conf.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o Unicode.
- Normalizacion y conversion de texto previa mediante scriptconv.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en catalan: integracion en OVOS mediante ovos-tts-plugin-phoonnx para dotar de voz catalana a un asistente domestico o de escritorio, seleccionando la voz hitz/ca_ona-vits en mycroft.conf.
- Lectura de contenido web o documentos: sintesis de articulos, noticias o textos largos en catalan dividiendo el texto en frases y generando WAV por fragmento con voice.synthesize_wav.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad en aplicaciones catalanoparlantes, aprovechando que el modelo es ligero (0,1 GB) y puede ejecutarse en local.
- Aplicaciones web sin backend: uso de phoonnx.js para sintetizar voz catalana directamente en el navegador, por ejemplo en demos o herramientas educativas, sin enviar texto a un servidor.
- Generacion de audio para contenido multimedia: produccion de narraciones o locuciones en catalan para videos, podcasts o audiolibros a partir de guiones de texto.
- Prototipado de interfaces conversacionales: pruebas de concepto de IVR o chatbots de voz en catalan donde se necesita una voz local y de licencia permisiva antes de invertir en voces comerciales.
- Sistemas embebidos o de bajos recursos: al estar en ONNX y ocupar 0,1 GB, puede desplegarse en entornos con recursos limitados donde no cabe un modelo TTS de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU dado el reducido tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, phoonnx.js en navegador, y ONNX Runtime como runtime subyacente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo upstream HiTZ/TTS-ca_ona es la fuente directa de esta version empaquetada, y la coleccion VITS de Phoonnx agrupa otras voces empaquetadas de la misma forma. No se dispone de datos de otros modelos TTS en catalan para comparar parametros, contexto o rendimiento.

| Modelo | Arquitectura | Idioma | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| vits-ca_es-ona (este) | VITS | ca-ES | Apache 2.0 | ONNX | no disponible |
| HiTZ/TTS-ca_ona | VITS | ca-ES | Apache 2.0 | no disponible | no disponible |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | segun modelo | ONNX | no disponible |

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta catalan (ca-ES); no es multilingue.
- Dependencia de espeak-ng: la fonemizacion se realiza con espeak-ng; si se usa el port espyak, algunos fonemas difieren y la voz puede pronunciar mal ciertas palabras.
- Calidad dependiente del texto de entrada: la normalizacion y conversion las realiza scriptconv, por lo que textos con abreviaturas, numeros o simbolos pueden requerir preprocesado.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones incorrectas o artefactos en palabras fuera del dominio de entrenamiento; no se dispone de datos sobre sesgos especificos.
- Sin datos de entrenamiento publicos en la informacion disponible: se desconoce la composicion del corpus, lo que dificulta evaluar cobertura dialectal o de registros.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-ca_ona, que el empaquetador declara como Apache 2.0.
- No apto para tareas de razonamiento, codigo, vision ni agentes: es exclusivamente un modelo de sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ca_es-ona
- Modelo upstream: https://huggingface.co/HiTZ/TTS-ca_ona
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
