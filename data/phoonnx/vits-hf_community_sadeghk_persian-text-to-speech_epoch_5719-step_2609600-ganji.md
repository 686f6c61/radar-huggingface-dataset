# Phoonnx/vits-hf_community_SadeghK_persian-text-to-speech_epoch_5719-step_2609600-ganji

## Resumen

vits-fa_ir-ganji-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por SadeghK dentro del proyecto persian-text-to-speech y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en persa (fa-IR) a audio, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng. Su publicacion responde a la necesidad de voces TTS ligeras y ejecutables en local para el idioma persa, un idioma con cobertura limitada en los sistemas comerciales de sintesis de voz.

El empaquetado en formato ONNX y su integracion en phoonnx lo hacen util para despliegues sin GPU dedicada, en entornos de escritorio, asistentes de voz embebidos y sistemas OVOS (Open Voice OS). El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto orientado a inferencia rapida en CPU. La licencia Apache 2.0 facilita su uso comercial, aunque el autor original no publica detalles sobre el dataset de entrenamiento ni metricas de calidad.

Se trata de una voz concreta (identificada como "ganji") dentro de un conjunto mayor de voces persas, no de un modelo fundacional de proposito general. Su relevancia actual radica en la escasez de alternativas abiertas para TTS en persa y en la posibilidad de integrarlo en pipelines de voz sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | persa (fa-IR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Autor original | SadeghK |
| Empaquetado por | Phoonnx |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Este diseno permite generar audio de forma directa a partir de fonemas sin necesidad de un modelo acustico y un vocoder separados, lo que reduce la latencia y simplifica el despliegue. La variante empaquetada aqui corresponde a un checkpoint del paso 2.609.600 de la epoca 5.719 del entrenamiento original de SadeghK.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el hablante de referencia ni si se aplicaron tecnicas de RLHF o ajuste fino posterior. El texto de entrada debe pasar por un front-end de fonemizacion basado en espeak-ng (o su port espyak) que normaliza el texto y lo convierte a IPA antes de la inferencia; esta dependencia es relevante porque diferencias entre espeak-ng y espyak pueden provocar errores de pronunciacion en algunas palabras.

## Capacidades

- Sintesis de voz a partir de texto en persa (fa-IR) con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng o espyak.
- Inferencia en CPU gracias al formato ONNX y al reducido tamano del modelo.
- Integracion nativa con la libreria phoonnx en Python.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador a traves de phoonnx.js (voces VITS con entrada espeak o unicode).
- No soporta tool calling, agentes, vision ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documentan capacidades multilingues mas alla del persa.

## Casos de uso

- Asistentes de voz en local para OVOS: el modelo se selecciona como voz en mycroft.conf y permite sintetizar respuestas del asistente sin conexion a internet, aprovechando su licencia Apache 2.0 y su bajo consumo de recursos.
- Lectura de contenido en persa: conversion de articulos, noticias o documentos a audio para aplicaciones de accesibilidad o consumo en movilidad, con un modelo de 0,1 GB que cabe en dispositivos modestos.
- Sistemas de navegacion y avisos por voz: generacion de indicaciones habladas en persa en entornos embebidos donde no hay GPU ni conectividad, usando la inferencia ONNX en CPU.
- Prototipado de interfaces conversacionales: integracion en pipelines de Python mediante phoonnx para validar flujos de voz antes de invertir en voces comerciales o modelos mayores.
- Educacion y aprendizaje de idiomas: sintesis de frases en persa para ejercicios de pronunciacion y escucha, con la posibilidad de ajustar el texto de entrada foneticamente.
- Investigacion en TTS de bajos recursos: uso como linea base para comparar calidad de sintesis en persa frente a otros sistemas abiertos, dado que el checkpoint y el empaquetado son reproducibles.
- Demos web de sintesis de voz: despliegue en navegador con phoonnx.js para demostraciones interactivas sin backend, usando la entrada unicode o espeak.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas MOS, MCD, WER de sintesis ni comparaciones objetivas de calidad para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoria de despliegues; el modelo corre en CPU por su formato ONNX y su tamano de ~0,1 GB.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna, e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, phoonnx.js en navegador, ONNX Runtime directamente.
- Dependencias: espeak-ng instalado en el sistema (por ejemplo `apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-fa_ir-ganji-espeak (este modelo) | VITS | Persa (fa-IR) | ~0,1 GB | Apache 2.0 | ONNX |
| Otras voces de la coleccion VITS de Phoonnx | VITS | Multiples | Variable | Segun modelo | ONNX |
| SadeghK/persian-text-to-speech (upstream) | VITS | Persa | no disponible | Apache 2.0 | Pesos originales |
| Alternativas comerciales de TTS en persa | Propietarias | Persa | no disponible | Propietaria | API |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre persa (fa-IR); no soporta otros idiomas.
- La calidad de pronunciacion depende del fonemizador: espyak puede diferir de espeak-ng y producir errores en algunas palabras.
- No hay informacion publica sobre el dataset de entrenamiento, el hablante de referencia ni posibles sesgos de genero, acento o registro.
- Riesgo de alucinacion acustica o artefactos en textos fuera de dominio, aunque no se documenta formalmente.
- El checkpoint corresponde a un paso y epoca concretos del entrenamiento original; no se garantiza que sea la version de mayor calidad del proyecto upstream.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del proyecto upstream y de espeak-ng para uso comercial.
- No es un modelo de lenguaje: no admite instrucciones, razonamiento ni tool calling.
- La integracion en produccion requiere gestionar la dependencia de espeak-ng, lo que anade complejidad al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_SadeghK_persian-text-to-speech_epoch_5719-step_2609600-ganji
- Modelo upstream: https://huggingface.co/SadeghK/persian-text-to-speech/tree/main/farsi/ganji
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
