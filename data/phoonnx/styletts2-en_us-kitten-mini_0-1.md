# Phoonnx/styletts2-en_us-kitten-mini_0.1

## Resumen

styletts2-en_us-kitten-mini_0.1 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por KittenML como `KittenML/kitten-tts-mini-0.1` y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte fonemas IPA generados por espeak-ng en audio inteligible en ingles estadounidense (en-US), y su proposito principal es ofrecer una voz TTS ligera y ejecutable en local dentro del ecosistema OVOS.

El empaquetado resuelve el problema de desplegar TTS neuronal sin depender de servicios en la nube: el repositorio ocupa solo 0,2 GB y se distribuye como ONNX, lo que permite inferencia en CPU y en entornos con recursos limitados. La integracion con phoonnx y scriptconv abstrae la normalizacion de texto y la fonemizacion, de modo que el desarrollador solo aporta texto en en-US y recibe un WAV.

Es relevante ahora porque el ecosistema de asistentes de voz open source (OVOS, Mycroft) necesita voces locales, ligeras y con licencia permisiva. La licencia Apache 2.0 del modelo upstream facilita su uso comercial, aunque la calidad y el conjunto de idiomas estan acotados al ingles estadounidense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; no especificado) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,2 GB |
| Voces incluidas | 8 (expr-voice-2-f/m, 3-f/m, 4-f/m, 5-f/m) |
| Libreria de inferencia | phoonnx (Python, OVOS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, un sistema TTS neuronal que combina un codificador de estilo y un decodificador acustico con un vocoder integrado para generar forma de onda directamente. StyleTTS2 se caracteriza por separar el contenido linguistico del estilo prosodico, lo que permite controlar la expresividad de la voz. En este caso, el modelo upstream es la variante "mini" de KittenML, pensada para reducir el coste computacional frente a versiones mayores.

El front-end de texto no forma parte del modelo ONNX: phoonnx delega en scriptconv la normalizacion del texto y la fonemizacion mediante `EspeakPhonemizer` (extra `scriptconv[espeak]`), que produce fonemas IPA a partir de espeak-ng. Por tanto, la calidad de pronunciacion depende de la version de espeak-ng instalada; el autor advierte que la implementacion alternativa espyak puede diferir en algunos fonemas y provocar errores de pronunciacion. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US), con salida en fichero WAV.
- Ocho voces predefinidas con etiqueta "expr" (voces expresivas), con variantes femeninas y masculinas (2-f, 2-m, 3-f, 3-m, 4-f, 4-m, 5-f, 5-m).
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite un control linguistico preciso sobre la pronunciacion.
- Inferencia local mediante ONNX, sin dependencia de API externa.
- Integracion como plugin de OVOS (`ovos-tts-plugin-phoonnx`) para asistentes de voz.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.
- No dispone de modo thinking ni capacidades multilingues mas alla del ingles estadounidense.

## Casos de uso

- Asistentes de voz locales: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, el modelo permite que un asistente domotico responda en ingles sin enviar texto a la nube, manteniendo la privacidad y funcionando sin conexion.
- Lectura de notificaciones y alertas: un sistema de monitorizacion puede sintetizar mensajes cortos en en-US con latencia baja gracias al reducido tamano del modelo ONNX (0,2 GB).
- Accesibilidad para personas con discapacidad visual: conversion de texto de articulos o correos a audio en aplicaciones de escritorio o moviles con recursos limitados.
- Generacion de audiolibros o podcasts de bajo coste: el modelo puede procesar lotes de frases y generar WAVs que se concatenan posteriormente, aunque requiere revision de prosodia por frase.
- Prototipado de interfaces conversacionales: desarrolladores que evaluan un pipeline TTS antes de invertir en modelos mayores pueden usar esta variante mini para validar la integracion con phoonnx y scriptconv.
- Sistemas embebidos y Raspberry Pi: al ejecutarse en ONNX y ocupar poco espacio, es adecuado para dispositivos con CPU modesta que necesiten locucion en ingles.
- Pruebas de regresion de TTS: las ocho voces permiten comparar prosodia y pronunciacion entre variantes dentro de un mismo pipeline de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de 0,2 GB, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100) puede acelerar la inferencia, pero el modelo esta disenado para funcionar en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin OVOS `ovos-tts-plugin-phoonnx`, ONNX Runtime. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencia externa: es necesario instalar espeak-ng (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con espyak.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo upstream `KittenML/kitten-tts-mini-0.1` es la fuente directa de estos pesos, y el resto de la coleccion StyleTTS2 de Phoonnx comparte arquitectura y formato de empaquetado. No se puede comparar rendimiento numerico con alternativas como Piper, Coqui TTS o VITS sin datos publicados.

| Modelo | Arquitectura | Idioma | Licencia | Formato |
|---|---|---|---|---|
| styletts2-en_us-kitten-mini_0.1 | StyleTTS2 | en-US | Apache 2.0 | ONNX |
| KittenML/kitten-tts-mini-0.1 (upstream) | StyleTTS2 | en-US | Apache 2.0 | no disponible |
| Otros StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | no disponible | no disponible | ONNX |

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La pronunciacion depende de la version de espeak-ng; con espyak pueden producirse errores en algunos fonemas.
- No se han publicado benchmarks objetivos de calidad (MOS, WER) en la informacion disponible, por lo que la calidad subjetiva no esta cuantificada.
- Al ser una variante "mini", es probable que la naturalidad y la expresividad sean inferiores a las de modelos StyleTTS2 de mayor tamano, aunque no se aportan datos que lo confirmen.
- La licencia Apache 2.0 permite uso comercial, pero el autor delega la responsabilidad en la declaracion del modelo upstream; conviene verificar la licencia de `KittenML/kitten-tts-mini-0.1` antes de un despliegue comercial.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede haber artefactos acusticos o pronunciaciones incorrectas en palabras fuera del vocabulario cubierto por espeak-ng.
- Requiere instalar dependencias adicionales (phoonnx en version pre-release, espeak-ng o espyak) y no funciona como un ONNX autonomo sin el front-end de scriptconv.
- El modelo no incluye control de emociones ni estilos mas alla de las voces predefinidas etiquetadas como "expr".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-en_us-kitten-mini_0.1
- Modelo upstream: https://huggingface.co/KittenML/kitten-tts-mini-0.1
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
