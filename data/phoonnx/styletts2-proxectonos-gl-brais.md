# Phoonnx/styletts2-proxectonos-gl-brais

## Resumen

styletts2-proxectonos-gl-brais es un modelo de sintesis de voz (text-to-speech) en gallego empaquetado en formato ONNX para la libreria phoonnx. El modelo original, Nos_StyleTTS2-Brais-GL, fue desarrollado por Proxecto Nós y este repositorio lo adapta para su ejecucion mediante la libreria phoonnx de TigreGotico, permitiendo su integracion en pipelines de Python y en el asistente de voz OVOS.

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis neuronal que combina un encoder de texto con un decoder basado en difusion y un discriminador de estilo para generar voz natural. La variante empaquetada trabaja con fonemas y alfabeto Cotovia, el front-end fonetico empleado para el gallego, y clona la voz de un hablante concreto (Brais) a partir de audio de referencia.

Es relevante para desarrolladores que necesitan TTS en gallego dentro de entornos de produccion ligeros: el repositorio ocupa 0,8 GB, se distribuye bajo licencia Apache 2.0 y se integra con el ecosistema OVOS/Mycroft mediante un plugin especifico. Su publicacion es reciente (noviembre de 2026) y el numero de descargas es todavia reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Cotovia, alfabeto Cotovia |
| Tamano del repositorio | 0,8 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS2, una arquitectura de sintesis de voz que integra un encoder de texto y estilo con un decoder generativo y un discriminador que modela el estilo prosodico. La version empaquetada en este repositorio esta exportada a ONNX para su inferencia mediante phoonnx, lo que permite ejecucion sin dependencia de frameworks de deep learning completos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especificas. El modelo upstream (proxectonos/Nos_StyleTTS2-Brais-GL) es la fuente de los pesos originales; este repositorio solo los empaqueta. El front-end de texto delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas Cotovia mediante CotoviaPhonemizer del modulo scriptconv_copyleft.phonemizers.gl.

## Capacidades

- Sintesis de voz en gallego (gl-ES) a partir de texto escrito.
- Clonacion de voz de un hablante concreto (Brais) mediante audio de referencia.
- Conversion de texto a fonemas Cotovia como paso previo a la sintesis.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion como plugin de TTS en OVOS (ovos-tts-plugin-phoonnx) configurable via mycroft.conf.
- Ejecucion en Python mediante TTSModelManager y la interfaz de voces de phoonnx.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en gallego: integracion como motor TTS en OVOS/Mycroft para responder al usuario en gallego con una voz concreta, seleccionando la voz proxectonos/brais-styletts2 en la configuracion del plugin.
- Lectura de contenidos en gallego: conversion de articulos, noticias o documentacion a audio para aplicaciones de accesibilidad o podcasts automatizados, usando la API de phoonnx para generar WAV.
- Sistemas de navegacion o avisos por voz: generacion de mensajes cortos y repetibles en gallego dentro de aplicaciones embebidas, aprovechando el formato ONNX para despliegue ligero.
- Prototipado de interfaces conversacionales: uso del modelo como capa de salida de voz en bots de voz experimentales en gallego, con clonacion de la voz Brais para mantener consistencia de marca.
- Investigacion en TTS de lenguas minoritarias: base para experimentos de sintesis en gallego con front-end Cotovia, comparando calidad y prosodia frente a otros sistemas.
- Educacion y aprendizaje de idiomas: generacion de ejemplos de pronunciacion en gallego a partir de texto, con audio de referencia del hablante clonado.
- Integracion en pipelines de Python: uso de TTSModelManager para cargar el modelo y sintetizar frases dentro de scripts de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB en disco, lo que sugiere un modelo ligero apto para CPU.
- GPU recomendadas: no disponible; al ser un modelo ONNX de 0,8 GB, es probable que funcione en CPU y en GPUs consumer, pero no se confirma en la informacion.
- Compatibilidad con GPU consumer: no confirmada; el tamano reducido sugiere que podria ejecutarse en tarjetas como RTX 3060 o superiores, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft, inferencia ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| styletts2-proxectonos-gl-brais | StyleTTS2 | Gallego (gl-ES) | Apache 2.0 | ONNX | no aplica |
| proxectonos/Nos_StyleTTS2-Brais-GL | StyleTTS2 | Gallego (gl-ES) | Apache 2.0 | no disponible | no aplica |
| Otros modelos de la coleccion Phoonnx StyleTTS2 | StyleTTS2 | Multiples idiomas | Apache 2.0 | ONNX | no aplica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta gallego (gl-ES); no se documentan otros idiomas.
- El modelo clona una voz concreta (Brais); su uso puede requerir consideraciones eticas y de consentimiento sobre la voz clonada.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la calidad de la sintesis en dominios especificos.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero la sintesis puede producir artefactos o pronunciaciones incorrectas en palabras fuera del vocabulario Cotovia.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y las condiciones del dataset original.
- El ecosistema phoonnx y scriptconv son dependencias especificas; la integracion en produccion requiere instalar el extra scriptconv[gl].
- El numero de descargas (87) y la ausencia de likes sugieren poca validacion comunitaria; conviene probar el modelo antes de usarlo en produccion.
- No hay datos publicados de latencia, throughput ni calidad objetiva (MOS) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/styletts2-proxectonos-gl-brais
- Modelo upstream: https://huggingface.co/proxectonos/Nos_StyleTTS2-Brais-GL
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
