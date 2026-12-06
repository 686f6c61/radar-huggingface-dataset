# Phoonnx/vits-bg_bg-dimitar-medium-espeak

## Resumen

vits-bg_bg-dimitar-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de inferencia TTS. El modelo genera audio en bulgaro (bg-BG) a partir de texto, tomando como entrada fonemas espeak en alfabeto IPA. Su tamano reducido (repo de 0,1 GB) lo situa en la categoria de voces ligeras orientadas a despliegue en dispositivos con recursos limitados.

El modelo resuelve el problema de sintesis de voz offline y de baja latencia para el bulgaro, un idioma con cobertura limitada en sistemas TTS comerciales. Al estar empaquetado en formato ONNX y distribuirse bajo licencia MIT, puede integrarse en asistentes de voz, sistemas de accesibilidad y aplicaciones de lectura sin dependencia de servicios en la nube.

Es relevante senalar que este repositorio ha sido reemplazado por una version retreinada sobre los modelos base de Piper 1.5, disponible como vits-bg_bg-dimitar-medium-espeak-v2. Para nuevos desarrollos se recomienda evaluar esa version sucesora, aunque este repositorio sigue accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | bulgaro (bg-BG) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor original | Rhasspy (piper-voices) |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para entrenamiento. Este diseno permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. El modelo concreto corresponde a la voz "dimitar" de Rhasspy para bulgaro en calidad "medium", dentro del catalogo piper-voices.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial, dado que la model card no los documenta. El autor indica que la version sucesora (v2) fue retreinada sobre los modelos base de Piper 1.5, lo que sugiere que esta version se entreno sobre la generacion anterior de la base Piper. La entrada de texto se procesa mediante espeak-ng para obtener fonemas IPA, que alimentan directamente al modelo.

## Capacidades

- Sintesis de voz en bulgaro (bg-BG) a partir de texto escrito.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Procesamiento de entrada basado en fonemas espeak-ng en alfabeto IPA, con normalizacion de texto previa mediante la libreria scriptconv.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al bulgaro; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz offline en bulgaro: el modelo puede integrarse en OVOS o en aplicaciones locales para convertir respuestas textuales en audio sin conexion a internet, gracias a su formato ONNX y su reducido tamano (0,1 GB).
- Lectura de contenido para accesibilidad: conversion de articulos, notificaciones o mensajes en voz alta para usuarios con discapacidad visual en entornos de habla bulgara, con latencia baja al ejecutarse en CPU.
- Sistemas de navegacion o automocion: generacion de indicaciones verbales en bulgaro dentro de vehiculos o dispositivos embebidos, donde el modelo cabe en memoria y no requiere GPU.
- Audiolibros y podcasts automatizados: sintesis por frases de textos largos en bulgaro, encadenando llamadas a `synthesize_wav` para producir narraciones completas.
- Prototipado de interfaces conversacionales: desarrollo rapido de demos de voz en bulgaro usando la API de phoonnx en Python, sin necesidad de infraestructura de inferencia compleja.
- Aplicaciones web de lectura: uso de phoonnx.js para sintetizar voz directamente en el navegador, sin servidor, en sitios dirigidos a audiencia bulgara.
- Integracion en pipelines de atencion al cliente: generacion de respuestas de voz pregrabadas dinamicamente para sistemas IVR en bulgaro, con coste de computo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza de VITS medium, la inferencia es viable en CPU sin GPU.
- GPU recomendadas: no requeridas; cualquier GPU moderna (RTX 3060 o superior, A100, H100) puede ejecutarlo, pero no es necesario para un rendimiento aceptable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-bg_bg-dimitar-medium-espeak (este) | VITS | bulgaro (bg-BG) | 0,1 GB | MIT | Hugging Face, via phoonnx |
| vits-bg_bg-dimitar-medium-espeak-v2 | VITS (Piper 1.5) | bulgaro (bg-BG) | no disponible | MIT (heredada) | Hugging Face, via phoonnx |
| Otras voces piper-voices para bulgaro | VITS | bulgaro | variable | MIT | rhasspy/piper-voices |

La alternativa mas directa es la version v2 del mismo modelo, que sustituye a este repositorio y fue retreinada sobre Piper 1.5. Para otros idiomas o voces, el catalogo piper-voices ofrece modelos equivalentes con la misma arquitectura y licencia.

## Limitaciones y advertencias

- Repositorio reemplazado: el autor indica explicitamente que la version v2 sustituye a este modelo; usar la version antigua puede implicar menor calidad.
- Dependencia de espeak-ng: la fonemizacion requiere espeak-ng instalado; el uso del port espyak puede producir errores de pronunciacion en algunas palabras, segun advierte la model card.
- Cobertura limitada a un solo idioma (bulgaro); no se documentan capacidades multilingues.
- Calidad "medium": la voz corresponde a la categoria medium de Piper, inferior a las variantes high en naturalidad.
- Sin datos de benchmarks ni evaluaciones objetivas de calidad (MOS u otras) en la informacion disponible.
- Riesgo de artefactos en textos con caracteres no soportados o fuera del dominio de entrenamiento; no se documenta el dataset, por lo que no puede evaluarse el sesgo.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la licencia upstream de piper-voices y las dependencias (espeak-ng tiene licencia GPL, lo que puede afectar a la distribucion combinada).
- No apto para tareas de comprension, razonamiento ni generacion de texto: es exclusivamente un modelo TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-bg_bg-dimitar-medium-espeak
- Version sucesora (v2): https://huggingface.co/Phoonnx/vits-bg_bg-dimitar-medium-espeak-v2
- Upstream en piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/bg/bg_BG/dimitar/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
