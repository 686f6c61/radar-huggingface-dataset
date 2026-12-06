# Phoonnx/coqui-vits-fa-custom-vits-female

## Resumen

El modelo `Phoonnx/coqui-vits-fa-custom-vits-female` es un sistema de sintesis de voz (text-to-speech) en persa (`fa`) basado en la arquitectura VITS de Coqui. No se trata de un modelo entrenado desde cero por el autor del repositorio, sino de un reempaquetado del modelo original `Kamtera/persian-tts-female-vits`, adaptado al formato ONNX para su uso con la libreria `phoonnx` de TigreGotico. Su funcion es convertir texto en persa a audio hablado con una voz femenina.

El modelo emplea una arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un encoder de texto, un normalizing flow y un decodificador basado en GAN para producir audio de forma directa a partir de fonemas. La entrada de texto se procesa mediante el fonemizador espeak-ng, que convierte el texto persa en fonemas IPA antes de alimentar el modelo.

La relevancia de este modelo es practica: ofrece una voz TTS femenina en persa en formato ONNX, lo que facilita su despliegue en entornos de produccion con inferencia optimizada, y su integracion con el ecosistema OVOS (Open Voice OS) a traves de plugins de TTS. El tamano del repositorio es de aproximadamente 0,1 GB, lo que indica un modelo ligero y apto para ejecucion en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con normalizing flow y decoder GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no procesa contexto textual largo) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | persa (`fa`) |
| Licencia | openrail (la model card cita tambien CC-BY-4.0 para esta voz concreta) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng, alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un diseno end-to-end para sintesis de voz que integra en un unico modelo un encoder de texto condicionado por alineamiento monotono, un normalizing flow que transforma la distribucion latente y un decodificador generativo entrenado con aprendizaje adversario (GAN). Este enfoque permite generar audio directamente desde fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia.

El modelo original fue desarrollado por Coqui y entrenado sobre datos de voz femenina en persa; este repositorio es un reempaquetado en ONNX realizado por Phoonnx a partir de `Kamtera/persian-tts-female-vits`. No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a TTS). La innovacion tecnica principal de este repositorio es el empaquetado en ONNX para inferencia optimizada y su integracion con el fonemizador espeak-ng a traves de la libreria `scriptconv`.

## Capacidades

- Sintesis de voz (text-to-speech) en persa con voz femenina.
- Conversion de texto a fonemas IPA mediante espeak-ng (a traves de `scriptconv`).
- Normalizacion y conversion de texto de entrada mediante la libreria `scriptconv`.
- Generacion de audio en formato WAV mediante la API de `phoonnx`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante `phoonnx.js` (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en persa: el modelo puede integrarse en OVOS como motor TTS para dar respuestas habladas en persa con una voz femenina, configurandose en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`.
- Lectura de contenido en aplicaciones de accesibilidad: conversion de articulos, noticias o documentos en persa a audio para usuarios con discapacidad visual, gracias a su formato ONNX ligero y su bajo requisito de recursos.
- Generacion de audiolibros o narraciones: sintesis por lotes de textos largos en persa dividiendo el texto en frases y sintetizando cada una con `voice.synthesize_wav`.
- Sistemas de atencion al cliente con respuesta por voz: generacion de respuestas habladas en persa en flujos IVR o chatbots telefonicos, donde la latencia de un modelo VITS ligero es adecuada para interacciones en tiempo real.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan una voz persa para demos o pruebas de concepto pueden usar el modelo con `pip install --pre phoonnx` sin entrenar nada.
- Aplicaciones web con TTS en el navegador: mediante `phoonnx.js`, el modelo puede ejecutarse en el navegador para leer contenido en persa sin depender de un servidor, usando la demo disponible en tigregotico.pt/demo.
- Investigacion en TTS: el modelo sirve como referencia o linea base para experimentos de sintesis en persa y para comparar con otros sistemas VITS empaquetados en la coleccion de Phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; dado el tamano del repositorio (~0,1 GB), el modelo es muy ligero y probablemente cabe en CPU y en GPUs de gama baja, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado el tamano reducido, pero no se especifica en la informacion disponible.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y `phoonnx.js` para navegador. Requiere espeak-ng instalado (o el extra `phoonnx[espeak]` con el port espyak).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coqui-vits-fa-custom-vits-female (este) | VITS | Persa (`fa`) | ONNX | openrail / CC-BY-4.0 | Hugging Face, via phoonnx |
| Kamtera/persian-tts-female-vits | VITS | Persa (`fa`) | no disponible | openrail | Hugging Face (modelo upstream) |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Multiples idiomas | ONNX | variable | Hugging Face, coleccion VITS de Phoonnx |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta persa (`fa`); no es multilingue.
- Requiere espeak-ng instalado para el fonemizado correcto; el port espyak puede producir errores de pronunciacion en algunas palabras, segun advierte la model card.
- Al ser un modelo TTS, no procesa contexto largo ni mantiene conversaciones; su entrada es texto plano que se convierte a fonemas.
- Riesgo de pronunciacion incorrecta en palabras fuera del dominio de entrenamiento, nombres propios o terminologia tecnica, dado que la fonemizacion depende de espeak-ng.
- La licencia es openrail, pero la model card cita tambien CC-BY-4.0 para esta voz concreta; conviene verificar las condiciones exactas antes de uso comercial, ya que la informacion de licencia es ambigua entre ambas referencias.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la calidad de la voz en distintos registros.
- El modelo tiene pocas descargas (80) y ningun like, lo que sugiere una validacion comunitaria limitada.
- No se han publicado benchmarks objetivos de calidad (MOS, WER) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-fa-custom-vits-female
- Modelo upstream: https://huggingface.co/Kamtera/persian-tts-female-vits
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
