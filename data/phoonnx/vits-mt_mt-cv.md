# Phoonnx/vits-mt_mt-cv

## Resumen

vits-mt_mt-cv es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en maltes (mt-MT) en audio, y su origen se remonta al catalogo de modelos preentrenados de Coqui TTS v0.8.0, donde figura como `tts_models--mt--cv--vits`. Phoonnx lo redistribuye en formato ONNX para su uso dentro de su ecosistema (libreria Python y plugin OVOS), lo que simplifica el despliegue en entornos de produccion y asistentes de voz.

El modelo esta entrenado sobre el corpus Common Voice en maltes, lo que lo convierte en una opcion practica para una lengua con recursos limitados y pocos sistemas TTS disponibles. Se trata de un modelo acustico completo de extremo a extremo que integra codificador de texto, alineamiento por atencion, decoder acustico y vocoder en una sola red, sin necesidad de un vocoder externo.

Su relevancia actual radica en que cubre un idioma de bajos recursos (el maltes) con una licencia permisiva BSD-3-Clause y un formato ONNX ligero (0,1 GB de repositorio), lo que facilita su integracion en aplicaciones de sintesis de voz sin depender de frameworks pesados de aprendizaje profundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con encoder de texto, decoder acustico y vocoder integrados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; se desconoce si incluye variantes cuantizadas) |
| Idiomas soportados | maltes (mt-MT) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto basado en transformer, un alineamiento monotono por atencion, un decoder generativo condicionado por variables latentes y un vocoder basado en flujos normalizadores y convoluciones. Esta integracion permite generar audio directamente a partir de texto sin un vocoder separado, lo que reduce la latencia y la complejidad del pipeline. El modelo usa como entrada los caracteres del texto (front end de grafemas, mediante `GraphemePhonemizer` de scriptconv), no fonemas.

El modelo original fue entrenado por Coqui sobre el corpus Common Voice en maltes, segun se indica en la model card. No se dispone de informacion detallada sobre el numero de tokens, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a TTS). La innovacion destacable es el empaquetado en ONNX para la libreria phoonnx, que permite ejecutar el modelo en Python y en el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

## Capacidades

- Sintesis de voz a partir de texto en maltes (mt-MT), generando audio WAV.
- Entrada basada en grafemas (caracteres), sin necesidad de transcripcion fonetica manual.
- Integracion con la libreria phoonnx para inferencia en Python.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto previa mediante scriptconv.
- Voz unica predefinida (`coqui/mt-cv-vits`); no se documentan voces multiples.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en maltes: el modelo puede integrarse en OVOS para dar respuesta hablada a comandos y consultas en maltes, aprovechando el plugin oficial y la configuracion en `mycroft.conf`.
- Lectura de contenido en aplicaciones de accesibilidad: conversion de texto a audio para usuarios malteses con discapacidad visual, con un modelo ligero (0,1 GB) que puede ejecutarse en local.
- Locucion automatizada de noticias o articulos: sintesis de parrafos en maltes para boletines o podcasts generados automaticamente, usando la normalizacion de texto de scriptconv.
- Senalizacion o anuncios en transporte publico: generacion de avisos hablados en maltes para estaciones y aeropuertos, donde la licencia BSD-3-Clause permite uso comercial sin restricciones.
- Prototipado de interfaces conversacionales: su formato ONNX y su instalacion via `pip install --pre phoonnx` permiten probar rapidamente un TTS maltes en entornos de desarrollo.
- Investigacion en lenguas de bajos recursos: servir como linea base o componente de comparacion en estudios sobre sintesis de voz para maltes, dado el escaso numero de sistemas disponibles.
- Integracion en pipelines de CI/CD de audio: generacion automatizada de locuciones de prueba o doblaje en maltes dentro de flujos de produccion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; al estar en ONNX, puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| vits-mt_mt-cv (este) | VITS | Maltes (mt-MT) | no aplica | BSD-3-Clause | ONNX |
| Coqui TTS mt-cv-vits (upstream) | VITS | Maltes (mt-MT) | no aplica | BSD-3-Clause | Checkpoint PyTorch |
| Otros VITS de Phoonnx | VITS | Multiples idiomas | no aplica | BSD-3-Clause (segun modelo) | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal con el upstream de Coqui es el formato (ONNX frente a checkpoint PyTorch) y el empaquetado para phoonnx/OVOS, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta maltes (mt-MT); no es util para otros idiomas.
- Voz unica: no se documentan voces multiples ni control de estilo o emocion.
- Entrada por grafemas: la calidad depende de la normalizacion de texto de scriptconv; textos con abreviaturas, numeros o simbolos pueden requerir preprocesado.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o nombres propios, comun en modelos TTS entrenados con corpus limitados como Common Voice.
- Posibles sesgos acusticos derivados de la composicion demografica de Common Voice (voces de voluntarios), que pueden afectar a la naturalidad en determinados registros.
- No se dispone de informacion sobre benchmarks de calidad (MOS) ni de evaluaciones subjetivas.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero se recomienda revisar las condiciones del corpus Common Voice subyacente.
- El modelo se distribuye como ONNX; la cuantizacion disponible y el rendimiento exacto en ONNX Runtime no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-mt_mt-cv
- Upstream Coqui TTS (modelo original): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--mt--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
