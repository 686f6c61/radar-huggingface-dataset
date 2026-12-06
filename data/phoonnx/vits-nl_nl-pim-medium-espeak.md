# Phoonnx/vits-nl_nl-pim-medium-espeak

## Resumen

vits-nl_nl-pim-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. Convierte texto en neerlandes (variante nl-NL) en audio, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto plano, lo que exige un front-end de fonemizacion previo.

El modelo resuelve el problema de la sintesis de voz local y ligera para una unica voz (identificada como "pim", de calidad media) en neerlandes. Su relevancia practica es limitada: se trata de un artefacto de empaquetado de un modelo upstream, con solo 81 descargas y sin likes, y el propio autor indica que ha sido reemplazado por una version retrainada sobre los modelos base de Piper 1.5 (vits-nl_nl-pim-medium-espeak-v2).

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento en la documentacion proporcionada. El repositorio ocupa 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | neerlandes (nl-NL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python, OVOS) |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo generativo de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial (GAN) para generar formas de onda directamente a partir de fonemas. Es una arquitectura ampliamente utilizada en el ecosistema Piper por su buena relacion calidad-tamano y su capacidad de ejecucion en tiempo real en CPU.

El modelo es un empaquetado del checkpoint original de Rhasspy en `rhasspy/piper-voices/nl/nl_NL/pim/medium`. Segun la model card, el autor upstream reentreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. No se detallan en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (habitualmente no aplicables a TTS). El front-end de texto se delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas mediante `EspeakPhonemizer`.

## Capacidades

- Sintesis de voz (text-to-speech) en neerlandes nl-NL a partir de fonemas espeak en IPA.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx` para asistentes de voz.
- Ejecucion local en Python y en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Una unica voz predefinida ("pim", calidad media).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No dispone de modo thinking ni capacidades multimodales mas alla de la salida de audio.

## Casos de uso

- Asistentes de voz locales en neerlandes: integracion en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `piper/nl_NL-pim-medium` en `mycroft.conf`, para respuestas habladas sin dependencia de servicios en la nube.
- Lectura de notificaciones y avisos en aplicaciones domesticas: el modelo puede sintetizar frases cortas en nl-NL con latencia baja gracias a su tamano reducido (0,1 GB) y a la inferencia ONNX en CPU.
- Accesibilidad para usuarios neerlandofonos: conversion de texto a voz en lectores de pantalla o interfaces de usuario, ejecutandose localmente sin enviar datos a terceros.
- Sistemas de megafonia o anuncios automatizados: generacion de avisos pregrabados o dinamicos en neerlandes para transporte, comercio o industria.
- Prototipado de pipelines TTS: al ser un modelo pequeno y con licencia MIT, sirve para validar integraciones con phoonnx y scriptconv antes de migrar a la version v2 o a otras voces.
- Pruebas de fonemizacion espeak: util para verificar la conversion de texto a IPA en neerlandes con `EspeakPhonemizer` y detectar discrepancias entre espeak-ng y espyak.
- Educacion e investigacion: referencia ligera para experimentos de sintesis de voz en nl-NL con arquitectura VITS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) es previsible que quepa en CPU y en GPUs de gama baja, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible; al ser un modelo ONNX compacto, no requiere GPU dedicada para funcionar.
- Compatibilidad con GPU de consumo: probable en cualquier GPU moderna por el reducido tamano, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Requisito adicional: espeak-ng instalado en el sistema (por ejemplo `apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| vits-nl_nl-pim-medium-espeak (este) | VITS | nl-NL | MIT | ONNX | Reemplazado por v2 |
| vits-nl_nl-pim-medium-espeak-v2 | VITS | nl-NL | no disponible | ONNX | Version vigente segun el autor |
| piper-voices nl_NL pim medium (upstream) | VITS | nl-NL | MIT | ONNX | Checkpoint original de Rhasspy |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica que la version v2 lo reemplaza; se desaconseja su uso en produccion nueva.
- Dependencia de espeak-ng: sin el binario instalado, algunos fonemas generados por espyak difieren y el modelo puede pronunciar mal ciertas palabras.
- Entrada restringida a fonemas IPA: no acepta texto plano directamente; requiere el front-end de scriptconv.
- Idioma unico: solo neerlandes nl-NL; no soporta otros idiomas ni cambio de voz.
- Sin datos publicados de sesgos, alucinacion o calidad subjetiva (MOS); no se puede evaluar su fidelidad mas alla de la descripcion del autor.
- Licencia MIT declarada por el upstream en la model card de rhasspy/piper-voices; conviene verificar los terminos del proyecto Piper antes de un uso comercial a gran escala.
- Repositorio con muy poca adopcion (81 descargas, 0 likes), lo que reduce la probabilidad de mantenimiento y soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-nl_nl-pim-medium-espeak
- Version v2 que lo reemplaza: https://huggingface.co/Phoonnx/vits-nl_nl-pim-medium-espeak-v2
- Upstream en Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/nl/nl_NL/pim/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
