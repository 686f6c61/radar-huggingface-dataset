# Phoonnx/vits-en_us-ljspeech-high

## Resumen

vits-en_us-ljspeech-high es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo original procede de Rhasspy, concretamente de la coleccion piper-voices en la ruta en/en_US/ljspeech/high, y emplea la voz de LJSpeech en su variante de calidad alta. Su funcion es convertir texto en ingles estadounidense en audio inteligible mediante un front-end fonemico basado en espeak-ng.

El modelo no es un modelo de lenguaje generativo ni un transformer autoregresivo de gran escala: es un sistema TTS condicional de tipo VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que combina un encoder de texto, un decoder acustico y un vocoder neuronal en un unico grafo. Al estar empaquetado en ONNX y distribuido con una libreria especifica, su relevancia practica esta en el despliegue ligero y local de sintesis de voz sin dependencias de frameworks pesados.

El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a inferencia en CPU y dispositivos de bajos recursos. La licencia declarada es MIT y el unico idioma soportado es el ingles estadounidense. No se dispone de informacion sobre el numero de parametros ni sobre la longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo end-to-end de sintesis de voz que integra en un solo sistema la prediccion de duraciones, la generacion de caracteristicas acusticas y la sintesis de forma de onda mediante un vocoder neuronal. El modelo original fue entrenado por Rhasspy dentro del proyecto piper-voices, en la variante en_US/ljspeech/high, sobre el corpus LJSpeech. No se dispone en la informacion proporcionada de datos sobre el numero de tokens, la composicion exacta del dataset ni sobre el uso de RLHF o DPO, que en cualquier caso no aplican a un modelo TTS.

El front-end de texto no forma parte del grafo ONNX: phoonnx delega la normalizacion y la conversion a fonemas en la libreria scriptconv, que utiliza espeak-ng como fonemizador. La entrada del modelo son fonemas en alfabeto IPA generados por espeak. El autor advierte que, si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y ciertas palabras pueden pronunciarse incorrectamente. No se han documentado innovaciones adicionales como decodificacion especulativa o atencion lineal, ya que no aplican a esta categoria de modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Generacion de audio a partir de fonemas IPA proporcionados por espeak-ng o espyak.
- Ejecucion local mediante ONNX, sin necesidad de GPU dedicada.
- Integracion con el ecosistema OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Uso en navegador mediante phoonnx.js, con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, vision ni audio de entrada.
- No es multilingue: unicamente en-US.
- No dispone de modo thinking ni de capacidades especiales mas alla de la sintesis.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente en tiempo real, gracias a su formato ONNX ligero y a su ejecucion en CPU.
- Lectura de notificaciones y alertas: en sistemas embebidos o domoticos, el modelo sintetiza mensajes cortos en ingles sin depender de servicios en la nube.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio, usando phoonnx como backend local.
- Generacion de audiolibros o narraciones: para contenidos en ingles estadounidense, el modelo produce locuciones con la voz de LJSpeech en calidad alta, adecuada para narracion no expresiva.
- Pruebas y prototipado de pipelines TTS: al ser un modelo pequeno y de licencia MIT, sirve para validar integraciones de sintesis antes de migrar a voces mas grandes o comerciales.
- Síntesis en el navegador: mediante phoonnx.js, permite generar voz en cliente sin backend, util para demos interactivas o aplicaciones web offline.
- Automatizacion de respuestas habladas en agentes conversacionales: combinado con un LLM que genere texto, el modelo convierte las respuestas en audio para interfaces telefonicas o de altavoz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de aproximadamente 0,1 GB, es previsible que funcione en CPU sin GPU, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del repositorio es plausible que quepa en cualquier GPU de consumo e incluso en CPU, pero no se aporta dato oficial.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-en_us-ljspeech-high (este) | no disponible | no aplica | no disponible | MIT | Hugging Face, ONNX via phoonnx |
| Otras voces piper-voices (p. ej. en_US variantes) | no disponible | no aplica | no disponible | MIT (segun upstream) | Hugging Face, formato piper/ONNX |
| Modelos TTS comerciales (p. ej. servicios cloud) | no disponible | no aplica | no disponible | propietaria | API cloud |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a la disponibilidad y licencia; los valores de parametros y rendimiento de alternativas no estan confirmados.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es util para otros idiomas.
- Requiere espeak-ng instalado para generar los fonemas correctos; con espyak algunas palabras pueden pronunciarse mal.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de prosodia limitada y falta de expresividad, propia de voces entrenadas sobre LJSpeech.
- No se han publicado metricas de calidad (MOS, WER) en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del upstream rhasspy/piper-voices y del corpus LJSpeech, ya que el autor solo declara la licencia del empaquetado.
- El modelo depende de la libreria phoonnx y de scriptconv; cambios en estas dependencias pueden afectar a la inferencia.
- No hay informacion sobre sesgos, alucinacion (no aplica a TTS) ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-ljspeech-high
- Upstream piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/ljspeech/high
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
