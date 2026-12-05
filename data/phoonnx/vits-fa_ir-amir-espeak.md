# Phoonnx/vits-fa_ir-amir-espeak

## Resumen

vits-fa_ir-amir-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo original fue desarrollado por SadeghK dentro del proyecto persian-text-to-speech, y esta version concreta corresponde a la voz "amir" para persa de Iran (fa-IR). El texto de entrada se procesa como fonemas espeak en alfabeto IPA, lo que exige la presencia de espeak-ng en el sistema para generar una sintesis correcta.

Se trata de un modelo ligero (repositorio de 0,1 GB) orientado a sintesis de voz en tiempo real o de baja latencia, adecuado para integrarse en asistentes de voz, sistemas de lectura o pipelines de audio. Su relevancia actual radica en que permite sintesis en persa con una licencia permisiva (Apache 2.0) y un formato ONNX portable, lo que facilita el despliegue en entornos sin GPU dedicada.

Conviene senalar que el propio autor indica que este repositorio ha sido reemplazado por una version posterior, Phoonnx/vits-fa_ir-amir-espeak-v2, reentrenada sobre los modelos base de Piper 1.5. Para nuevas integraciones se recomienda evaluar esa version, aunque esta ficha documenta la version original por ser la disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | persa de Iran (fa-IR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta, junto con un modelado de duracion por alineamiento monotono. Esta combinacion permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado.

Los detalles concretos de entrenamiento (numero de horas de audio, composicion del corpus, numero de pasos, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Se sabe que el modelo upstream fue desarrollado por SadeghK y que posteriormente se reentreno la voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. El empaquetado de Phoonnx anade una capa de conversion a ONNX y una integracion con la libreria scriptconv para la normalizacion de texto y la fonemizacion mediante espeak.

## Capacidades

- Sintesis de voz a partir de texto en persa (fa-IR) en formato de audio WAV.
- Procesamiento de entrada basado en fonemas espeak en alfabeto IPA, con normalizacion de texto previa mediante scriptconv.
- Integracion con la libreria phoonnx en Python y con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador a traves de phoonnx.js, con soporte de entrada espeak o unicode.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente TTS).
- No soporta vision, audio de entrada ni modo thinking.

## Casos de uso

- Asistentes de voz en persa: el modelo puede generar respuestas habladas en tiempo real dentro de un asistente domestico o movil, gracias a su tamano reducido (0,1 GB) y a su formato ONNX ligero.
- Lectura de textos y articulos: conversion de contenido textual en persa a audio para aplicaciones de accesibilidad o consumo de noticias en movilidad.
- Integracion en OVOS/Mycroft: mediante el plugin ovos-tts-plugin-phoonnx se puede seleccionar la voz "piper_community/SadeghK/amir" en la configuracion mycroft.conf para dotar de voz persa a un asistente open source.
- Sistemas de navegacion o avisos por voz: generacion de mensajes cortos y repetitivos (indicaciones, alertas) donde la baja latencia y el reducido consumo de recursos son prioritarios.
- Prototipado de interfaces conversacionales: al ser un modelo pequeno y con licencia Apache 2.0, resulta adecuado para pruebas de concepto y demos de TTS en persa sin coste de licencia.
- Síntesis en navegador: mediante phoonnx.js se puede ejecutar la voz en el cliente, habilitando aplicaciones web con TTS en persa sin backend dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) se espera un consumo muy bajo, compatible con CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-fa_ir-amir-espeak (este) | VITS | fa-IR | Apache 2.0 | ONNX | Version original, reemplazada por v2 |
| Phoonnx/vits-fa_ir-amir-espeak-v2 | VITS | fa-IR | Apache 2.0 | ONNX | Reentrenado sobre Piper 1.5, sustituye a este |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | Apache 2.0 | ONNX | Misma libreria de ejecucion, distinta voz/idioma |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio reemplazado: el autor indica que la version v2 (Phoonnx/vits-fa_ir-amir-espeak-v2) sustituye a este modelo; usar la version original puede implicar menor calidad o falta de mantenimiento.
- Dependencia de espeak-ng: la fonemizacion requiere espeak-ng instalado; el uso del port espyak puede producir errores de pronunciacion en algunas palabras.
- Cobertura linguistica limitada al persa de Iran (fa-IR); no se documenta soporte para otros idiomas o variantes.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones incorrectas ante texto no normalizado, siglas o prestamos linguisticos.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un corpus concreto puede reflejar las caracteristicas de la voz y el registro del hablante original.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del corpus de entrenamiento upstream antes de un despliegue en produccion.
- No apto para tareas de generacion de texto, razonamiento, codigo o vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fa_ir-amir-espeak
- Version sucesora: https://huggingface.co/Phoonnx/vits-fa_ir-amir-espeak-v2
- Modelo upstream: https://huggingface.co/SadeghK/persian-text-to-speech/tree/main/farsi/amir
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65 (referencia de la coleccion; paper original no enlazado en la informacion disponible)
