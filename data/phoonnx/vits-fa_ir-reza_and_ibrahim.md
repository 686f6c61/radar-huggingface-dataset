# Phoonnx/vits-fa_ir-reza_and_ibrahim

## Resumen

vits-fa_ir-reza_and_ibrahim es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo original fue entrenado por el usuario mah92 y deriva del checkpoint mah92/Reza-And-Ibrahim-FA_EN-Piper-TTS-Model, un modelo Piper orientado a locucion en persa (fa-IR) con capacidad secundaria en ingles. Phoonnx se limita a convertir los pesos a ONNX y a estandarizar la interfaz de uso mediante su gestor de voces.

El modelo resuelve la necesidad de sintesis de voz en persa dentro del ecosistema de asistentes de voz OVOS (Open Voice OS), donde se integra a traves del plugin ovos-tts-plugin-phoonnx. Su relevancia es practica mas que investigadora: permite incorporar una voz persa a un asistente domestico o a una aplicacion de lectura en voz alta sin depender de servicios en la nube, con un repositorio de apenas 0,1 GB que se ejecuta en CPU.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni el volumen de datos de entrenamiento, ya que la model card no los declara. La ficha se limita, por tanto, a los datos verificables: arquitectura VITS, entrada fonetica espeak-ng en alfabeto IPA, idioma fa-IR y licencia CC0-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | persa (fa-IR); el modelo upstream declara tambien ingles (FA_EN) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. El modelo genera waveforms directamente desde fonemas, sin vocoder externo, lo que reduce la latencia y simplifica el despliegue. En este caso los pesos se han exportado a ONNX para su ejecucion mediante phoonnx.

El entrenamiento original corresponde al autor mah92 sobre el checkpoint Reza-And-Ibrahim-FA_EN-Piper-TTS-Model, orientado a Piper. No se han publicado en la informacion disponible detalles sobre el corpus, el numero de horas de audio, el esquema de alineamiento ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. La unica innovacion documentada es el empaquetado: conversion a ONNX, integracion con el fonemizador espeak-ng via scriptconv y exposicion como voz Piper comunitaria dentro de phoonnx.

## Capacidades

- Sintesis de voz a partir de texto en persa (fa-IR) con salida en formato WAV.
- Generacion de audio directamente desde fonemas IPA, sin vocoder separado.
- Normalizacion y conversion de texto de entrada mediante la libreria scriptconv.
- Fonemizacion mediante espeak-ng (o el port espyak incluido como extra de pip).
- Integracion con asistentes de voz OVOS a traves de ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de voz domestico en OVOS: el modelo se selecciona en mycroft.conf como voz del plugin ovos-tts-plugin-phoonnx y responde en persa a las consultas del usuario, con inferencia local en CPU y sin llamadas a la nube.
- Lectura en voz alta de articulos o documentos en persa: se trocea el texto, se normaliza con scriptconv y se sintetiza cada fragmento en WAV para su reproduccion secuencial o empaquetado en un audiolibro.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o aplicaciones de escritorio que necesiten una voz persa ligera (0,1 GB) y de licencia libre para distribuir.
- Generacion de avisos y notificaciones habladas: sintesis de mensajes cortos en sistemas de megafonia, domotica o aplicaciones moviles, aprovechando el bajo coste computacional de VITS.
- Prototipado de interfaces conversacionales en persa: uso del modelo como componente TTS en un pipeline mayor (ASR + LLM + TTS) para demos de agentes de voz, dado que su licencia CC0.0 permite redistribucion sin restricciones.
- Doblaje preliminar o locucion de bajo coste: generacion de pistas de voz para videos internos o contenidos educativos en persa antes de recurrir a locutores profesionales.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ONNX pequeno, sirve como caso de prueba para validar integraciones de phoonnx y scriptconv en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) el modelo cabe holgadamente en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) puede ejecutarlo, aunque es innecesaria para este tamano.
- Cabe en GPU consumer: si, en cualquier GPU moderna e integrada; tambien se ejecuta en CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-fa_ir-reza_and_ibrahim (este) | VITS | fa-IR | CC0-1.0 | ONNX | Hugging Face, phoonnx |
| mah92/Reza-And-Ibrahim-FA_EN-Piper-TTS-Model | VITS (Piper) | fa-IR, en | no disponible en la informacion | no disponible | Hugging Face |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La fonemizacion depende de espeak-ng; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- El modelo upstream declara soporte FA_EN, pero esta ficha solo puede confirmar el idioma fa-IR segun la model card empaquetada.
- No se han publicado datos sobre sesgos, calidad prosodica ni tasas de error de pronunciacion.
- Riesgo de alucinacion acustica: como todo modelo generativo de voz, puede producir artefactos o entonaciones anomalas en textos fuera de dominio o con caracteres no normalizados.
- No hay informacion sobre el corpus de entrenamiento, por lo que no puede evaluarse la cobertura dialectal del persa.
- La licencia CC0-1.0 permite uso comercial y redistribucion sin restricciones, pero el autor original no ofrece garantias.
- No apto para tareas de texto, razonamiento, codigo ni vision.
- No se documentan requisitos minimos de latencia para produccion ni limites de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fa_ir-reza_and_ibrahim
- Modelo upstream: https://huggingface.co/mah92/Reza-And-Ibrahim-FA_EN-Piper-TTS-Model
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
