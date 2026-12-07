# Phoonnx/vits-el_gr-rapunzelina-low-mycroft_ai-espeak

## Resumen

vits-el_gr-rapunzelina-low-mycroft_ai-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su conjunto de voces Mimic 3 y empaquetado por Phoonnx en formato ONNX para su libreria de inferencia TTS. El modelo genera audio en griego moderno (el-GR) a partir de texto, utilizando fonemas en alfabeto IPA obtenidos mediante espeak-ng como representacion intermedia de entrada.

Se trata de un modelo de voz individual ("rapunzelina_low"), no de un modelo de lenguaje generativo de proposito general. Su relevancia practica radica en que permite sintesis de voz offline en griego dentro del ecosistema OVOS/Mycroft y de la libreria phoonnx, sin dependencia de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues ligeros en dispositivos con recursos limitados.

La informacion publicada no incluye el numero de parametros, la longitud de contexto (no aplica en el sentido de un LLM, sino la longitud maxima de texto sintetizable) ni detalles sobre el dataset de entrenamiento. La model card se limita a describir el origen, la licencia, el front-end de texto y las instrucciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de texto sintetizable no documentada) |
| Tipos de cuantizacion | no disponible; el modelo se distribuye como ONNX (precision no documentada) |
| Idiomas soportados | griego moderno (el-GR) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional condicionado por alineamiento monotono (MAS), un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo entrenado con perdidas GAN, ademas de una perdida de reconstruccion espectral. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado.

En este caso concreto, el modelo procede del repositorio mimic3-voices de Mycroft AI, en la ruta `voices/el_GR/rapunzelina_low`, y Phoonnx lo ha reempaquetado para su libreria. La entrada de texto no es texto crudo, sino fonemas en alfabeto IPA generados por espeak-ng (o por el port espyak, con posibles divergencias foneticas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especificas.

## Capacidades

- Sintesis de voz en griego moderno (el-GR) a partir de texto.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fonetico preciso.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion offline en Python y en navegador (a traves de phoonnx.js).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz offline en griego: el modelo puede integrarse en OVOS/Mycroft para responder oralmente en griego sin conexion a internet, configurando el plugin `ovos-tts-plugin-phoonnx` en `mycroft.conf`.
- Lectura de contenido en griego: conversion de articulos, noticias o documentacion a audio para aplicaciones de accesibilidad o consumo pasivo.
- Sistemas de navegacion o anuncios por voz en griego: generacion de locuciones cortas y predecibles en dispositivos embebidos gracias al tamano reducido del repositorio (0,1 GB).
- Prototipado de interfaces conversacionales en griego: uso de la API de phoonnx para generar respuestas habladas en pruebas de concepto y demos.
- Integracion en aplicaciones web: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para sintetizar voz en griego sin backend.
- Automatizacion de avisos y notificaciones: generacion de mensajes de voz en griego para sistemas de alerta o domotica con requisitos de baja latencia y sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y probablemente cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, aunque no se documenta.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la model card.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS VITS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-el_gr-rapunzelina-low-mycroft_ai-espeak | VITS | el-GR | ~0,1 GB (repo) | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | variable | variable | ONNX |
| Voces Mimic 3 originales (Mycroft AI) | VITS | varios | variable | variable | varios |

No se dispone de datos de rendimiento (MOS, latencia, WER) para establecer una comparativa cuantitativa con alternativas concretas. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza griego moderno; no soporta otros idiomas.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se documentan sesgos especificos, pero al ser una voz unica ("rapunzelina") no cubre variedad de hablantes ni registros.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o con fonetica irregular, derivado del front-end basado en reglas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir bajo la misma licencia las obras derivadas; revisar implicaciones antes de integrar en productos propietarios.
- No se documentan la precision del modelo ONNX ni los requisitos exactos de memoria, lo que dificulta planificar el despliegue en produccion.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS) ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-el_gr-rapunzelina-low-mycroft_ai-espeak
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/el_GR/rapunzelina_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
