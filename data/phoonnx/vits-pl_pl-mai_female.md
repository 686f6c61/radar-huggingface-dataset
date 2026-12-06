# Phoonnx/vits-pl_pl-mai_female

## Resumen

vits-pl_pl-mai_female es un modelo de sintesis de voz (text-to-speech) en polaco, desarrollado originalmente por Coqui como parte de su toolkit TTS y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema end-to-end que convierte texto en forma de onda de audio directamente, sin necesidad de un vocoder separado.

El modelo esta entrenado sobre el corpus M-AILABS para la variante de voz femenina en polaco (pl-PL). Su relevancia actual radica en que permite sintesis de voz en polaco de forma local y ligera, con un repositorio de apenas 0,1 GB, lo que lo hace adecuado para despliegues en entornos con recursos limitados, asistentes de voz embebidos o integraciones dentro del ecosistema OVOS/Mycroft.

Al estar empaquetado como ONNX, el modelo puede ejecutarse sin depender del framework original de Coqui, lo que simplifica su integracion en pipelines de produccion y en dispositivos de bajas prestaciones. La licencia BSD-3-Clause facilita su uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | polaco (pl-PL) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. El modelo produce directamente la forma de onda, eliminando la necesidad de un vocoder externo y reduciendo la latencia del pipeline. La entrada de texto se procesa a nivel de grafemas mediante el `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en la secuencia de entrada del modelo.

El modelo fue entrenado por Coqui sobre el corpus M-AILABS en su variante polaca de voz femenina. No se dispone de informacion detallada sobre el numero de tokens, horas de audio ni sobre si se aplicaron tecnicas de RLHF o fine-tuning adicional. El empaquetado en ONNX realizado por Phoonnx no modifica los pesos originales, solo adapta el formato para su ejecucion con la libreria phoonnx.

## Capacidades

- Sintesis de voz en polaco (pl-PL) a partir de texto plano.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Procesamiento de entrada a nivel de grafemas (sin fonemizacion fonetica compleja).
- Integracion con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en formato ONNX, sin dependencia del framework original de Coqui.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es exclusivamente TTS).

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi, sistemas empotrados) gracias a su tamano reducido (0,1 GB) y su formato ONNX, generando respuestas habladas en polaco en tiempo real.
- Lectura de textos en polaco: conversion de articulos, notificaciones o documentos a audio para aplicaciones de accesibilidad o consumo de contenido en movilidad.
- Integracion en OVOS/Mycroft: seleccion del modelo como voz polaca en la configuracion `mycroft.conf`, permitiendo asistentes de voz personalizados en este idioma.
- Generacion de avisos y locuciones automatizadas: sistemas de megafonia, alertas o anuncios dinamicos en polaco generados bajo demanda sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: desarrollo rapido de demos y pruebas de concepto de asistentes en polaco sin coste de API externa.
- Pipelines de sintesis offline: aplicaciones que requieren privacidad o funcionamiento sin conexion, donde el audio se genera localmente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de tamano reducido (repositorio de 0,1 GB), por lo que se espera un consumo de memoria bajo, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible. Por su tamano, es probable que funcione en CPU y en GPUs de consumo, pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el formato ONNX sugiere viabilidad en CPU y GPUs modestas.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-pl_pl-mai_female | VITS | pl-PL | 0,1 GB | BSD-3-Clause | ONNX |
| Coqui TTS (otros modelos VITS) | VITS | multiidioma | variable | variable | PyTorch/ONNX |
| Piper (voces polacas) | VITS | pl-PL | variable | variable | ONNX |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo exclusivamente en polaco (pl-PL); no soporta otros idiomas.
- Entrada a nivel de grafemas: puede presentar errores de pronunciacion en palabras extranas o siglas no normalizadas.
- Riesgo de artefactos o prosodia limitada inherente a modelos VITS entrenados sobre corpus acotados (M-AILABS).
- No se dispone de informacion sobre sesgos de genero, edad o acento mas alla de la variante femenina declarada.
- Licencia BSD-3-Clause permite uso comercial con atribucion; es necesario conservar el aviso de copyright y la clausula de exencion de responsabilidad.
- La calidad y latencia en produccion no estan documentadas; se recomienda validacion empirica antes de desplegar.
- Dependencia de la libreria phoonnx (en version pre-release segun la model card) y de scriptconv para el front-end de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-mai_female
- Repositorio original de Coqui TTS (modelo): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--pl--mai_female--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
