# Phoonnx/optispeech-es_co-convnext_marcia-v1

## Resumen

OptiSpeech es una familia de modelos de sintesis de voz (text-to-speech) basada en la arquitectura ConvNext y distribuida en formato ONNX. Esta ficha concreta, `optispeech-es_co-convnext_marcia-v1`, es un empaquetado para la libreria phoonnx del modelo original `bookbot/OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1`, desarrollado por bookbot. El modelo genera audio de voz a partir de texto en espanol de Colombia (`es-CO`) con una voz concreta identificada como "Marcia".

El modelo resuelve el problema de la sintesis de voz en espanol de forma local y sin dependencias de servicios en la nube, al estar distribuido como pesos ONNX ligeros (el repositorio ocupa aproximadamente 0,1 GB). Esto lo hace atractivo para aplicaciones de asistencia por voz, lectores de pantalla o agentes conversacionales que necesitan baja latencia y funcionamiento offline.

Es relevante por su licencia Apache 2.0, que permite uso comercial sin restricciones, y por su integracion con el ecosistema phoonnx/OVOS, orientado a asistentes de voz open source. La informacion disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es limitada: la model card solo referencia la arquitectura OptiSpeech y el modelo upstream, sin detallar hiperparametros ni metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech (ConvNext TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | espanol de Colombia (`es-CO`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La arquitectura es OptiSpeech con bloques ConvNext, segun la model card y el nombre del modelo upstream. Se trata de un modelo de sintesis de voz acustica que convierte texto (previa fonemizacion y normalizacion mediante scriptconv) en audio. No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de horas de audio utilizadas, ni si se emplearon tecnicas de RLHF o fine-tuning especifico.

El modelo original fue entrenado por bookbot y posteriormente empaquetado por Phoonnx en formato ONNX para su ejecucion con la libreria phoonnx. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; al ser un modelo TTS, la innovacion principal es el uso de ConvNext como bloque convolucional en lugar de transformers puros.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en espanol de Colombia.
- Generacion de audio con una voz concreta ("Marcia"), de ahi la designacion `marcia-v1`.
- Ejecucion local mediante ONNX, sin necesidad de GPU dedicada.
- Integracion con el ecosistema phoonnx y OVOS para asistentes de voz.
- Normalizacion de texto y fonemizacion a traves de la libreria complementaria scriptconv.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz offline: el modelo puede ejecutarse localmente en dispositivos con recursos limitados gracias a sus pesos ONNX de ~0,1 GB, ofreciendo respuestas habladas sin conexion a internet.
- Lectores de pantalla y accesibilidad: sintesis de texto a voz en espanol colombiano para aplicaciones de accesibilidad, con latencia baja al no requerir llamadas a API externas.
- Integracion en OVOS: al estar empaquetado para phoonnx, se puede incorporar directamente como motor TTS en asistentes basados en OVOS.
- Generacion de audiolibros o contenido narrado: conversion por lotes de texto a audio en espanol de Colombia con una voz consistente.
- Sistemas de anuncios y notificaciones por voz: integracion en aplicaciones de escritorio o moviles que necesiten leer mensajes en voz alta con licencia Apache 2.0.
- Prototipado de interfaces conversacionales: uso en entornos de desarrollo para validar flujos de voz sin coste de API, dado que la licencia permite uso comercial y modificacion.
- Investigacion en TTS: al ser un modelo ONNX ligero y de licencia permisiva, sirve como base para experimentos de sintesis de voz en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de ~0,1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible. Por tamano, cabria esperar compatibilidad con GPUs consumer (RTX 3060, RTX 4090, etc.) e incluso ejecucion en CPU.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no se documenta.
- Opciones de despliegue: libreria phoonnx (Python y OVOS); al ser ONNX, podria ejecutarse con ONNX Runtime, aunque no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| optispeech-es_co-convnext_marcia-v1 | no disponible | no aplica (TTS) | Apache 2.0 | ONNX | Hugging Face |
| bookbot/OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1 | no disponible | no aplica (TTS) | Apache 2.0 | no disponible | Hugging Face (upstream) |
| Otros modelos OptiSpeech de la coleccion Phoonnx | no disponible | no aplica (TTS) | Apache 2.0 | ONNX | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas como Coqui TTS, Piper o VITS en espanol, por lo que la comparativa se limita a la familia OptiSpeech empaquetada por Phoonnx.

## Limitaciones y advertencias

- La model card indica que el indice de voces de phoonnx no lista una voz para este modelo, lo que puede dificultar su uso directo sin configuracion manual.
- Solo soporta espanol de Colombia (`es-CO`); no se documenta soporte multilingue.
- No hay informacion sobre sesgos de la voz o del dataset de entrenamiento; al ser una voz sintetica concreta, puede presentar sesgos de prosodia o pronunciacion.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o pronunciaciones incorrectas en textos fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de cualquier dato de entrenamiento no documentado.
- No se documentan limitaciones de contexto porque no aplica a un modelo TTS, pero la calidad puede degradarse con entradas muy largas o caracteres especiales.
- Falta de benchmarks y de documentacion tecnica detallada (parametros, dataset, metricas) limita la evaluacion rigurosa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/optispeech-es_co-convnext_marcia-v1
- Modelo upstream: https://huggingface.co/bookbot/OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion OptiSpeech: https://huggingface.co/collections/Phoonnx/optispeech-6af8ea9492a4f8f4e0f1cf30
