# Phoonnx/vits-hu_hu-berta-medium-espeak

## Resumen

vits-hu_hu-berta-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y reempaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo genera audio a partir de texto en hungaro (hu-HU) y forma parte de la coleccion de voces VITS que Phoonnx distribuye para su ecosistema de asistentes de voz OVOS.

El modelo no es un LLM ni un modelo de lenguaje: es un sistema TTS condicionado por fonemas. La entrada de texto se normaliza y convierte a fonemas IPA mediante espeak-ng (a traves de la libreria scriptconv), y la red VITS transforma esa secuencia fonemica en una forma de onda de audio. El repositorio ocupa 0,1 GB, lo que refleja un modelo compacto orientado a inferencia en CPU y dispositivos de bajos recursos.

Es relevante en el contexto de asistentes de voz autoalojados: ofrece sintesis en hungaro con licencia MIT, formato ONNX y una integracion directa con el plugin ovos-tts-plugin-phoonnx. No obstante, el propio autor indica que esta version queda reemplazada por la variante v2, reentrenada sobre los modelos base de Piper 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | hungaro (hu-HU) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis neuronal de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta. El modelo aprende a mapear secuencias de fonemas a formas de onda de audio, con un alineamiento latente que sustituye a los sistemas concatenativos clasicos. La entrada no es texto crudo sino fonemas IPA producidos por espeak-ng, lo que desacopla la normalizacion linguistica del modelo acustico.

El modelo procede de rhasspy/piper-voices (ruta hu/hu_HU/berta/medium) y fue entrenado originalmente por Rhasspy. La model card indica que el autor upstream reentreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la variante v2 que reemplaza a este repositorio. No se detallan en la informacion disponible el numero de horas de audio, la composicion del corpus ni si se aplicaron tecnicas de RLHF o ajuste fino especifico; al tratarse de un modelo TTS, esas tecnicas no son de aplicacion habitual.

## Capacidades

- Sintesis de voz en hungaro (hu-HU) a partir de texto escrito.
- Conversion texto a fonemas IPA mediante espeak-ng, con normalizacion previa del texto a traves de scriptconv.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable via `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js, con entrada por espeak o por unicode.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada; es exclusivamente un modelo de sintesis.
- Capacidad multilingue limitada al hungaro; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz autoalojados en hungaro: el modelo se integra como modulo TTS de OVOS y permite que un asistente domestico responda en hungaro sin depender de servicios en la nube, gracias a su licencia MIT y su formato ONNX.
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede sintetizar mensajes cortos en hungaro para anuncios por altavoz, con una huella de almacenamiento de apenas 0,1 GB.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de lectura de pantalla en hungaro, ejecutable en CPU por el bajo coste computacional de VITS.
- Generacion de audiolibros o contenido narrado en hungaro: sintesis por lotes de parrafos largos, troceando el texto en frases y concatenando los WAV resultantes.
- Prototipado de interfaces conversacionales: uso del modelo como voz de referencia en demos de chatbots o sistemas de IVR en hungaro antes de invertir en voces comerciales.
- Pruebas de integracion en pipelines de CI: verificacion automatizada de que el plugin TTS de OVOS carga y sintetiza correctamente, usando el modelo como fixture ligero.
- Investigacion en TTS: punto de partida para comparar voces Piper frente a otras arquitecturas, o para experimentar con normalizacion de texto y fonemizacion en hungaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza de VITS, la inferencia cabe holgadamente en memoria de CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, en cualquier GPU moderna, aunque no es necesario para un modelo de este tamano.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS y phoonnx.js en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencia externa: requiere espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]` con el port espyak, con posibles diferencias foneticas).

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| vits-hu_hu-berta-medium-espeak | hu-HU | VITS | ONNX | MIT | Reemplazado por v2 |
| vits-hu_hu-berta-medium-espeak-v2 | hu-HU | VITS | ONNX | MIT | Version vigente del mismo autor |
| Otras voces Piper hu_HU (upstream rhasspy/piper-voices) | hu-HU | VITS | ONNX | MIT | Fuente original |
| Voces VITS de la coleccion Phoonnx para otros idiomas | varios | VITS | ONNX | MIT | Disponibles en la misma coleccion |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica explicitamente que esta version queda reemplazada por vits-hu_hu-berta-medium-espeak-v2, reentrenada sobre Piper 1.5. Para nuevos despliegues conviene usar la v2.
- Dependencia de espeak-ng: los fonemas se generan con espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura linguistica limitada al hungaro; no hay soporte declarado para otros idiomas.
- Riesgo de errores de pronunciacion en palabras extranjeras, siglas o numeros mal normalizados por el front-end de texto.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo convierte texto en audio.
- No se detallan sesgos acusticos ni caracteristicas del corpus de entrenamiento en la informacion disponible.
- La licencia MIT se hereda del modelo upstream; conviene verificar los terminos de rhasspy/piper-voices antes de un uso comercial a gran escala.
- Sin datos publicados de calidad (MOS) ni de latencia, por lo que la evaluacion en produccion requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hu_hu-berta-medium-espeak
- Version sucesora (v2): https://huggingface.co/Phoonnx/vits-hu_hu-berta-medium-espeak-v2
- Upstream en Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/hu/hu_HU/berta/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
