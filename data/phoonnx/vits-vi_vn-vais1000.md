# Phoonnx/vits-vi_vn-vais1000

## Resumen

vits-vi_vn-vais1000 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo original fue entrenado por phcatan9921 dentro del proyecto piper_tts y esta especializado en vietnamita (vi-VN), tomando como entrada fonemas espeak en alfabeto IPA. Su relevancia practica reside en que es un modelo ligero (repo de 0,1 GB) y desplegable en CPU mediante ONNX Runtime, lo que lo hace apto para asistentes de voz embebidos y sistemas de lectura en tiempo real.

El repositorio esta marcado como reemplazado: el autor upstream reentro la voz sobre los modelos base de Piper 1.5 y publico una version v2 (Phoonnx/vits-vi_vn-vais1000-espeak-v2) que sustituye a esta. Por tanto, esta ficha documenta una version heredada que sigue disponible pero que no deberia elegirse para nuevos desarrollos.

La integracion con el ecosistema phoonnx permite usarlo tanto desde Python como desde OVOS (OpenVoiceOS) mediante el plugin ovos-tts-plugin-phoonnx, y tambien en navegador a traves de phoonnx.js. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con alineamiento monotono) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | vietnamita (vi-VN) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Libreria de inferencia | phoonnx (Python), phoonnx.js (navegador), OVOS |
| Tamano del repositorio | 0,1 GB |
| Estado | reemplazado por la version v2 |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. El alineamiento entre fonemas y frames de audio se aprende de forma monotona sin necesidad de un modelo acustico separado ni de un vocoder externo, lo que reduce la latencia de inferencia y simplifica el despliegue.

En este caso concreto, el modelo fue entrenado por phcatan9921 sobre el dataset VAIS-1000 (de ahi el sufijo vais1000) para vietnamita, y posteriormente reentrenado por el autor upstream sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. No se dispone de informacion sobre el numero de pasos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de fine-tuning adicionales. La entrada de texto no es texto crudo: phoonnx delega la normalizacion y la fonemizacion en scriptconv, que usa EspeakPhonemizer para generar los fonemas IPA que consume el modelo.

## Capacidades

- Sintesis de voz a partir de texto en vietnamita (vi-VN).
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemizacion basada en espeak-ng (con fallback al port espyak incluido en el extra `phoonnx[espeak]`).
- Integracion con OVOS como plugin TTS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en navegador mediante phoonnx.js.
- Inferencia ONNX, apta para CPU sin GPU dedicada.
- No soporta tool calling, agentes, vision, audio de entrada ni modos de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para vietnamita en dispositivos embebidos: al ser un modelo ONNX de 0,1 GB, puede ejecutarse en Raspberry Pi o dispositivos de bajo consumo para respuestas habladas en tiempo real.
- Lectura de contenidos en aplicaciones moviles: integracion via phoonnx.js para sintetizar articulos o notificaciones en el navegador sin enviar texto a un servidor.
- Sistemas de megafonia y anuncios automatizados: generacion de avisos pregrabados o dinamicos en vietnamita para transporte publico, aeropuertos o comercios.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en lectores de pantalla y aplicaciones de lectura asistida en vietnamita.
- Integracion en asistentes domoticos con OVOS: configuracion del plugin `ovos-tts-plugin-phoonnx` en `mycroft.conf` para respuestas habladas en un asistente local.
- Prototipado rapido de interfaces conversacionales: su instalacion via `pip install --pre phoonnx` y su API simple permiten validar flujos de voz en pocas lineas de codigo.
- Generacion de audiolibros o podcasts automatizados: sintesis por lotes de textos largos en vietnamita con un modelo ligero y sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo corre en CPU mediante ONNX Runtime. El repositorio ocupa 0,1 GB, por lo que la huella en memoria es del orden de cientos de MB incluyendo el runtime.
- GPU recomendadas: no requiere GPU. Cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| Phoonnx/vits-vi_vn-vais1000 | VITS (ONNX) | vi-VN | 0,1 GB | MIT | reemplazado por v2 |
| Phoonnx/vits-vi_vn-vais1000-espeak-v2 | VITS (ONNX) | vi-VN | no disponible | MIT (segun upstream) | version vigente |
| phcatan9921/piper_tts | Piper/VITS | vi-VN | no disponible | MIT | repositorio upstream |
| Otros modelos TTS para vietnamita | no disponible | vi-VN | no disponible | no disponible | no disponible |

La alternativa directa y recomendada es la version v2 del mismo autor, que sustituye a este repositorio. El repositorio upstream phcatan9921/piper_tts es la fuente original del modelo y puede contener variantes adicionales.

## Limitaciones y advertencias

- Modelo reemplazado: el autor indica explicitamente que la version v2 sustituye a este repositorio; usarlo en produccion implica asumir una version heredada sin mantenimiento.
- Dependencia de espeak-ng: la fonemizacion requiere espeak-ng instalado en el sistema; el fallback espyak puede producir fonemas distintos y pronunciar mal algunas palabras.
- Cobertura limitada a vietnamita: no soporta otros idiomas ni cambios de voz; es un modelo mono-hablante y mono-idioma.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos, prosodia incorrecta o pronunciaciones erroneas en palabras fuera del dominio de entrenamiento (nombres propios, siglas, prestamos).
- Sin datos de benchmarks: no hay metricas objetivas publicadas (MOS, WER, latencia) que permitan evaluar su calidad frente a alternativas.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia del dataset VAIS-1000 y las condiciones del repositorio upstream antes de redistribuir el modelo.
- Entrada fonemica: no acepta texto crudo directamente; requiere el pipeline de normalizacion de scriptconv, lo que anade una dependencia adicional.
- Sin soporte de SSML ni control prosodico avanzado documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-vi_vn-vais1000
- Version v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-vi_vn-vais1000-espeak-v2
- Repositorio upstream: https://huggingface.co/phcatan9921/piper_tts
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
