# Phoonnx/vits-zh_tw-yt_female

## Resumen

vits-zh_tw-yt_female es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original fue desarrollado por colafly a partir de su release colafly/piper_zh_tw, y esta version redistribuye los pesos en formato ONNX con el objetivo de facilitar su ejecucion en Python y en el ecosistema OVOS (Open Voice OS) a traves del plugin ovos-tts-plugin-phoonnx.

El modelo esta especializado en chino taiwanes (zh-TW) con una voz femenina, y utiliza fonemas espeak en alfabeto IPA como entrada de texto, lo que exige la instalacion de espeak-ng o del port espyak para el front-end fonetico. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en CPU y dispositivos de recursos limitados.

Es relevante para desarrolladores que necesitan una voz TTS en chino taiwanes integrable en asistentes de voz locales (OVOS), aplicaciones de escritorio o web (via phoonnx.js), con licencia MIT que permite uso comercial sin restricciones significativas. La ficha se basa unicamente en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh-TW (chino taiwanes) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruction y adversariales, ademas de un alineamiento monotonico aprendido (MAS) para alinear texto y audio sin necesidad de anotaciones foneticas explicitas. Esta arquitectura permite generar audio de forma directa desde la secuencia de fonemas, sin un modelo acustico y un vocoder separados.

No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o fine-tuning especifico. La model card indica que el modelo original es de colafly, procedente de colafly/piper_zh_tw, y que esta version es un empaquetado para phoonnx con conversion a ONNX. El front-end de texto utiliza scriptconv con el fonemizador EspeakPhonemizer de scriptconv_copyleft.phonemizers.mul, que normaliza el texto y lo convierte a fonemas espeak en IPA antes de la sintesis.

## Capacidades

- Sintesis de voz (text-to-speech) en chino taiwanes (zh-TW) con voz femenina.
- Entrada basada en fonemas espeak en alfabeto IPA, con normalizacion de texto previa mediante scriptconv.
- Generacion de audio en formato WAV mediante la API voice.synthesize_wav(text, wav_file) de phoonnx.
- Integracion en OVOS como plugin de TTS (ovos-tts-plugin-phoonnx) configurable via mycroft.conf.
- Ejecucion en navegador mediante phoonnx.js (voces VITS con entrada espeak o unicode).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modos de razonamiento (no aplica a un modelo TTS).
- Capacidad multilingue limitada al idioma declarado (zh-TW); no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin ovos-tts-plugin-phoonnx y permite dotar a un asistente domotico de voz en chino taiwanes sin depender de servicios en la nube, gracias a su licencia MIT y a su reducido tamano (~0,1 GB).
- Lectura de notificaciones y alertas en aplicaciones de escritorio: la API de phoonnx permite sintetizar frases cortas a WAV de forma sincrona, adecuada para avisos del sistema en zh-TW.
- Accesibilidad para usuarios con discapacidad visual: conversion de texto a voz en chino taiwanes para lectores de pantalla o aplicaciones de lectura, con inferencia local en CPU.
- Integracion web en el navegador: mediante phoonnx.js, el modelo puede ejecutarse en el cliente para sintetizar texto en zh-TW sin enviar datos a servidores externos, util en aplicaciones de privacidad.
- Prototipado de interfaces conversacionales: al ser un modelo ligero y de licencia permisiva, sirve para validar flujos de voz en zh-TW antes de invertir en modelos de mayor calidad.
- Generacion de audiolibros o contenido educativo en chino taiwanes: sintesis por lotes de parrafos mediante la API de phoonnx, con la salvedad de que la calidad y prosodia no estan documentadas.
- Pruebas de integracion en pipelines de CI: el modelo puede cargarse en tests automatizados para verificar que el front-end de fonemas espeak y la salida WAV funcionan correctamente en un entorno OVOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (~0,1 GB) es plausible su ejecucion en CPU, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible; no se especifican GPU objetivo. Por tamano, cualquier GPU consumer moderna seria suficiente, pero no hay datos oficiales.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS VITS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-zh_tw-yt_female | VITS | zh-TW | MIT | ONNX | Hugging Face |
| colafly/piper_zh_tw (upstream) | VITS (Piper) | zh-TW | no disponible en esta ficha | no disponible | Hugging Face |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | MIT (segun coleccion) | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- El idioma esta limitado a zh-TW; no se documenta soporte para chino mandarin simplificado ni otros idiomas.
- La dependencia de espeak-ng es critica: sin espeak-ng instalado, phoonnx puede usar el port espyak, cuyos fonemas difieren y pueden provocar pronunciaciones incorrectas de algunas palabras.
- No se documentan sesgos especificos, pero al ser una voz femenina unica, no cubre variedad de genero, edad o acento.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero la prosodia y la naturalidad no estan evaluadas con metricas publicas (MOS no disponible).
- No se documentan limitaciones de longitud de texto; el comportamiento con parrafos largos no esta especificado.
- La licencia MIT permite uso comercial, pero la model card remite a los terminos del release upstream (colafly/piper_zh_tw), cuyas condiciones no se detallan en la informacion disponible.
- El modelo tiene 125 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad; conviene probarlo en el caso de uso concreto antes de produccion.
- No se documentan pruebas de calidad subjetiva ni comparativas con otras voces zh-TW.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-zh_tw-yt_female
- Upstream: https://huggingface.co/colafly/piper_zh_tw
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Referencia de arquitectura VITS: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
