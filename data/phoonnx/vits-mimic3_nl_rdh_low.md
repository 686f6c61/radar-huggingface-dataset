# Phoonnx/vits-mimic3_nl_rdh_low

## Resumen

Phoonnx/vits-mimic3_nl_rdh_low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente desarrollado por Mycroft AI dentro del proyecto mimic3-voices y empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo convierte texto en neerlandes (`nl`) en audio, tomando como entrada fonemas IPA generados por el fonemizador gruut a traves de la libreria scriptconv.

El modelo resuelve el problema de la sintesis de voz ligera y desplegable en entornos con recursos limitados: los pesos se distribuyen en formato ONNX dentro de un repositorio de apenas 0,1 GB, lo que permite ejecucion en CPU sin necesidad de GPU. Su integracion con el ecosistema OVOS (Open Voice OS) lo hace adecuado para asistentes de voz embebidos y aplicaciones de domotica.

La relevancia actual del modelo es acotada: se trata de una voz de baja calidad (`low`) para neerlandes, con 104 descargas y sin resultados de benchmarks publicados. Su interes radica en la licencia CC-BY-SA-4.0, que permite uso comercial con atribucion y compartir igual, y en su empaquetado estandarizado para phoonnx, que simplifica el despliegue en pipelines TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | neerlandes (`nl`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python) / ovos-tts-plugin-phoonnx (OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador variacional (VAE) con un decodificador generativo adversarial y un alineador monotono basado en busqueda (MAS, Monotonic Alignment Search). El modelo aprende a mapear secuencias de fonemas a formas de onda directamente, sin necesidad de un vocoder externo, lo que simplifica el despliegue y reduce la latencia frente a pipelines en cascada.

El modelo original fue entrenado por Mycroft AI para el proyecto mimic3-voices, en la variante `rdh_low` para neerlandes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino. La version distribuida por Phoonnx es un empaquetado del modelo original en formato ONNX, sin reentrenamiento declarado. La innovacion tecnica destacable es el empaquetado estandarizado con phoonnx, que abstrae la carga del modelo y la conversion de texto a fonemas mediante scriptconv.

## Capacidades

- Sintesis de voz a partir de texto en neerlandes, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut (extra `scriptconv[gruut]`).
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Carga programatica en Python mediante `TTSModelManager` y la clave de voz `mimic3/nl/rdh_low`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al neerlandes.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se integra como plugin TTS nativo y permite respuestas habladas en neerlandes en dispositivos de domotica con recursos limitados, gracias a su ejecucion en CPU y su reducido tamano de 0,1 GB.
- Lectura de notificaciones y alertas en sistemas de automatizacion del hogar: la sintesis rapida de frases cortas en neerlandes encaja con el envio de mensajes de estado o alarmas en altavoces inteligentes.
- Accesibilidad para personas con discapacidad visual: conversion de texto en neerlandes a audio para lectores de pantalla ligeros que no requieren hardware dedicado.
- Prototipado rapido de aplicaciones TTS: el empaquetado phoonnx permite cargar la voz con pocas lineas de Python y validar flujos de sintesis antes de invertir en modelos de mayor calidad.
- Generacion de audio para contenidos de baja fidelidad: narracion de textos en neerlandes para videos internos, podcasts de prueba o demos donde la calidad `low` es suficiente.
- Integracion en pipelines de CI/CD para pruebas de regresion de voz: el modelo sirve como referencia estable y ligera para verificar que el pipeline TTS produce audio valido en cada build.
- Educacion y aprendizaje de neerlandes: generacion de pronunciaciones de frases a partir de fonemas IPA para herramientas de practica linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no requeridas; cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: si, aunque su uso previsto es en CPU; el repositorio de 0,1 GB es trivial para cualquier GPU moderna.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| Phoonnx/vits-mimic3_nl_rdh_low | VITS | nl | ONNX | CC-BY-SA-4.0 | 0,1 GB | Voz `low` de Mycroft AI empaquetada para phoonnx |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | ONNX | segun modelo | variable | Mismo empaquetado, distinta voz e idioma |
| Modelos TTS multilingues de gran tamano (p. ej. XTTS, Bark) | variable | multi | safetensors / PyTorch | variable | varios GB | Mayor calidad y cobertura, pero mayor coste computacional |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de sintesis baja (`low`) por diseno; no apta para produccion que requiera naturalidad alta.
- Idioma limitado exclusivamente al neerlandes; no soporta otros idiomas.
- No se han publicado resultados de benchmarks que permitan evaluar su calidad objetiva.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o en prestamos linguisticos no cubiertos por gruut.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia.
- Dependencia de la libreria phoonnx y del extra `scriptconv[gruut]`; cambios en estas dependencias pueden romper la integracion.
- Sin soporte de tool calling ni agentes; es exclusivamente un modelo TTS.
- No se dispone de informacion sobre sesgos en la voz generada (genero, acento o variante dialectal del neerlandes).
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos del repositorio; verificar la vigencia de los enlaces upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_nl_rdh_low
- Repositorio upstream (Mycroft AI mimic3-voices, voz nl/rdh_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/rdh_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS: no disponible en la informacion proporcionada
