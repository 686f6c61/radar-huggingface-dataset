# Phoonnx/vits-hf_community_kakao-enterprise_vits-ljs

## Resumen

`Phoonnx/vits-hf_community_kakao-enterprise_vits-ljs` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su libreria de TTS. El modelo original es `kakao-enterprise/vits-ljs`, desarrollado por Kakao Enterprise, y este repositorio constituye una redistribucion lista para produccion dentro del ecosistema phoonnx, que incluye integracion con OVOS (Open Voice OS).

El modelo sintetiza voz en ingles estadounidense (`en-US`) a partir de texto normalizado y convertido a fonemas IPA mediante espeak-ng. No se trata de un modelo de lenguaje generativo ni de un transformer autoregresivo de gran escala, sino de un modelo acustico neuronal de sintesis de voz, por lo que sus especificaciones, casos de uso y requisitos de hardware difieren sustancialmente de los de un LLM.

Su relevancia radica en que ofrece una voz TTS ligera (repositorio de 0,1 GB), con licencia MIT y empaquetado ONNX que facilita el despliegue en entornos de asistente de voz, aplicaciones de lectura o sistemas embebidos, sin necesidad de infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX (tamano de repo 0,1 GB) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. El modelo original `kakao-enterprise/vits-ljs` fue entrenado por Kakao Enterprise sobre el corpus LJSpeech (ingles estadounidense), aunque la informacion proporcionada no detalla el numero de tokens, horas de audio ni la composicion exacta del dataset de entrenamiento.

La innovacion principal de VITS es la generacion directa de forma de onda desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline. En este empaquetado, el front-end de texto utiliza espeak-ng para la fonemizacion (alfabeto IPA) a traves de `scriptconv`; el modelo consume fonemas, no texto crudo. No se dispone de informacion sobre RLHF, DPO ni otras tecnicas de alineacion, que no aplican a un modelo TTS.

## Capacidades

- Sintesis de voz en ingles estadounidense a partir de texto normalizado.
- Conversion texto a fonemas IPA mediante espeak-ng (o el port espyak, con posibles diferencias de pronunciacion).
- Generacion de audio en formato WAV mediante `voice.synthesize_wav`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx` y configuracion en `mycroft.conf`.
- Ejecucion en navegador mediante `phoonnx.js` (con entrada espeak o unicode).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta vision, audio de entrada ni modo thinking.
- Multilingue: no; unicamente `en-US`.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite dotar de voz a un asistente domestico sin GPU dedicada, gracias a su tamano reducido (0,1 GB) y formato ONNX.
- Lectura de texto en aplicaciones de accesibilidad: sintesis de articulos o notificaciones en ingles estadounidense para lectores de pantalla, con latencia baja al no requerir vocoder separado.
- Generacion de audiolibros o narraciones: conversion por lotes de textos largos a WAV, adecuada para contenido en ingles con pronunciacion controlada mediante fonemas espeak.
- Sistemas embebidos y dispositivos de bajo consumo: el empaquetado ONNX y el tamano del repositorio permiten ejecucion en hardware modesto, incluyendo Raspberry Pi o similares.
- Demos y prototipos web: `phoonnx.js` permite sintetizar voz en el navegador, util para demos interactivas o interfaces web de lectura.
- Pruebas de integracion en pipelines de CI: el modelo sirve como referencia determinista para validar pipelines TTS, normalizacion de texto y fonemizacion antes de desplegar voces mas complejas.
- Localizacion de contenido en ingles: generacion de pistas de voz para videos o tutoriales dirigidos a audiencia estadounidense, con licencia MIT que facilita su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) es plausible ejecucion en CPU, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX y el tamano sugieren viabilidad en hardware modesto, pero no hay datos oficiales.
- Opciones de despliegue: libreria `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y `phoonnx.js` para navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano repo |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_kakao-enterprise_vits-ljs | VITS | en-US | MIT | ONNX | 0,1 GB |
| kakao-enterprise/vits-ljs (upstream) | VITS | en-US | MIT | no disponible en la informacion | no disponible |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable | variable | ONNX | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos, por lo que la comparativa se limita a aspectos estructurales.

## Limitaciones y advertencias

- Solo sintetiza ingles estadounidense; no soporta otros idiomas ni cambio de voz o hablante.
- La calidad de pronunciacion depende de espeak-ng; con el port espyak algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]`; sin ello el pipeline de fonemizacion falla.
- Riesgo de artefactos o prosodia incorrecta en textos con abreviaturas, numeros o simbolos no normalizados correctamente por `scriptconv`.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo convierte texto en audio.
- Licencia MIT declarada por el upstream, lo que permite uso comercial, pero se recomienda verificar la procedencia del corpus LJSpeech y las condiciones de sus grabaciones originales.
- No se dispone de informacion sobre sesgos de voz, acento o genero; el modelo reproduce una unica voz del corpus de entrenamiento.
- Para produccion, conviene validar la calidad de audio y la latencia en el hardware objetivo, dado que no hay benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_kakao-enterprise_vits-ljs
- Modelo upstream: https://huggingface.co/kakao-enterprise/vits-ljs
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
