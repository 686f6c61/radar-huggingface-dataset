# Phoonnx/kitten-tts-mini-0.1

## Resumen

Kitten TTS Mini 0.1 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por KittenML y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense (en-US) en audio, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto crudo, lo que lo hace dependiente de una etapa de fonemizacion previa.

Este repositorio concreto no contiene los pesos originales de KittenML, sino una version reempaquetada y optimizada para inferencia ONNX dentro del ecosistema phoonnx, una libreria Python de TTS orientada a asistentes de voz (OVOS). El modelo se distribuye con licencia Apache 2.0 y un tamano de repositorio de 0,2 GB, lo que sugiere un modelo compacto disenado para despliegue ligero en CPU o GPU de baja capacidad.

Su relevancia radica en la integracion con el stack OVOS y en la disponibilidad de ocho voces predefinidas (cuatro femeninas y cuatro masculinas) con etiqueta "expr", orientadas a sintesis expresiva. Es una opcion practica para proyectos de asistentes de voz open source en ingles que necesiten un TTS local, ligero y con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Voces incluidas | 8 (expr-voice-2-f, 2-m, 3-f, 3-m, 4-f, 4-m, 5-f, 5-m) |
| Tamano del repositorio | 0,2 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis neuronal que combina un generador acustico con modulos de estilo para controlar la prosodia y la expresividad de la voz. StyleTTS2 se caracteriza por usar difusion estilistica y un discriminador de estilo para producir habla mas natural que los modelos TTS clasicos, manteniendo un coste computacional moderado. El modelo toma fonemas IPA generados por espeak-ng como entrada, no texto directo, por lo que la calidad final depende de la precision del fonemizador.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El repositorio es un reempaquetado ONNX del modelo original de KittenML (KittenML/kitten-tts-mini-0.1), por lo que los detalles de entrenamiento corresponden al modelo upstream y no se documentan en esta ficha. La innovacion principal de este empaquetado es la conversion a ONNX y la integracion con phoonnx y scriptconv para normalizacion de texto y fonemizacion.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de fonemas IPA.
- Ocho voces predefinidas con etiqueta "expr" (expresivas), cuatro femeninas y cuatro masculinas.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Normalizacion de texto y conversion a fonemas mediante scriptconv y espeak-ng.
- Inferencia ONNX, apta para despliegue en CPU sin GPU dedicada.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS nativo mediante `ovos-tts-plugin-phoonnx`, permitiendo anadir sintesis de voz local a un asistente sin depender de servicios en la nube. Es adecuado por su licencia Apache 2.0 y su formato ONNX ligero.
- Lectura de notificaciones y alertas en ingles: el modelo puede sintetizar mensajes cortos en en-US para sistemas de monitorizacion o domotica, con latencia baja gracias al modelo compacto (0,2 GB).
- Prototipado de interfaces conversacionales: desarrolladores que construyan chatbots de voz en ingles pueden usar las ocho voces para generar respuestas de audio en pruebas de concepto sin coste de API.
- Generacion de audiolibros o contenido narrado en ingles: las voces expresivas permiten producir narraciones con cierta variacion prosodica, aunque la calidad dependera del fonemizador espeak.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla en ingles, ejecutable en local en equipos sin GPU.
- Investigacion en TTS: al ser un modelo StyleTTS2 empaquetado en ONNX, sirve como base para experimentos de comparacion de fonemizadores (espeak-ng frente a espyak) y evaluacion de calidad de sintesis.
- Integracion en pipelines de audio por lotes: la API de phoonnx permite sintetizar frases de forma programatica y escribir WAV, util para generar datasets de audio o pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de 0,2 GB en disco y esta pensado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; al ser un modelo ONNX compacto, puede ejecutarse en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: previsiblemente si, al tratarse de un modelo de 0,2 GB, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python) y el plugin OVOS `ovos-tts-plugin-phoonnx`; requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]` (espyak).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kitten TTS Mini 0.1 (este repo) | StyleTTS2 | en-US | Apache 2.0 | ONNX | Empaquetado phoonnx, 8 voces |
| KittenML/kitten-tts-mini-0.1 (upstream) | StyleTTS2 | en-US | Apache 2.0 | no disponible en esta ficha | Modelo original de KittenML |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | variable | variable | ONNX | Misma libreria, distintas voces/idiomas |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- Depende de espeak-ng para la fonemizacion; si se usa espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No acepta texto crudo directamente: requiere la etapa de normalizacion y fonemizacion de scriptconv.
- Riesgo de prosodia poco natural o errores de pronunciacion en palabras fuera de vocabulario o nombres propios.
- No se documentan sesgos del dataset de entrenamiento; al ser un TTS, puede reproducir sesgos acusticos de las voces originales.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream de KittenML y de espeak-ng (GPL) si se redistribuye.
- El repositorio tiene pocas descargas (131) y cero likes, lo que sugiere poca validacion comunitaria; no se han publicado evaluaciones de calidad.
- No apto para tareas de razonamiento, codigo, vision ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/kitten-tts-mini-0.1
- Modelo upstream: https://huggingface.co/KittenML/kitten-tts-mini-0.1
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
