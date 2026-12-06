# Phoonnx/glowtts-coqui-it-mai_female-glow-tts

## Resumen

Glow-TTS Coqui italiano (voz mai_female) es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS desarrollada originalmente por Coqui. El modelo toma texto en italiano como entrada (a nivel de caracteres, sin fonemizacion intermedia en esta variante) y genera audio de voz femenina. La version publicada en Hugging Face por Phoonnx es un empaquetado en formato ONNX del modelo original de Coqui para su uso con la libreria phoonnx, orientada a entornos embebidos y asistentes de voz como OVOS.

El modelo resuelve el problema de la sintesis de voz offline en italiano con un consumo de recursos reducido, lo que lo hace adecuado para dispositivos con recursos limitados y para integraciones en asistentes de voz de codigo abierto. Su tamano de repositorio de 0,1 GB y su formato ONNX facilitan el despliegue en CPU sin necesidad de GPU.

La relevancia actual radica en que permite incorporar TTS en italiano en pipelines de asistentes de voz open source (OVOS/Mycroft) con licencia Apache 2.0, aunque se trata de un modelo de la generacion anterior (Coqui TTS v0.6.1) y no de los sistemas neuronales mas recientes. No se dispone de informacion sobre el numero de parametros ni sobre el contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada a nivel de caracteres) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz no autorregresivo basado en normalizing flows y alineamiento monotono, propuesto por Kim et al. (2020). A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS genera el mel-espectrograma en paralelo, lo que reduce la latencia de inferencia. En esta variante concreta, la entrada de texto se realiza a nivel de caracteres (graphemes) mediante el `GraphemePhonemizer` de la libreria scriptconv, sin conversion a fonemas.

El modelo original fue entrenado por Coqui y publicado en su release v0.6.1 de TTS. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a TTS). La version de Hugging Face es unicamente un reempaquetado a ONNX del checkpoint original, sin reentrenamiento.

## Capacidades

- Sintesis de voz (text-to-speech) en italiano a partir de texto escrito.
- Voz femenina concreta (mai_female).
- Entrada a nivel de caracteres (graphemes), sin fonemizacion explicita.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU en formato ONNX, sin requerir GPU.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de vision o audio de entrada.
- No es un modelo multilingue: solo italiano.

## Casos de uso

- Asistentes de voz open source: integracion en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `coqui-it-mai_female-glow-tts` en `mycroft.conf` para respuestas habladas en italiano.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en italiano en sistemas embebidos o Raspberry Pi, gracias al bajo consumo de recursos del formato ONNX y al tamano reducido del modelo (0,1 GB).
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles con soporte italiano.
- Generacion de locuciones para contenido educativo: produccion de audio en italiano para cursos, audiolibros o materiales didacticos de forma offline.
- Sistemas de megafonia o anuncios automatizados: generacion de avisos hablados en italiano en estaciones, comercios o edificios.
- Prototipado rapido de interfaces de voz: uso de la API de phoonnx para generar muestras de audio en pruebas de concepto de aplicaciones conversacionales en italiano.
- Kioscos interactivos: respuestas habladas en italiano en terminales de informacion sin conexion a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX en CPU, no requiere VRAM dedicada.
- GPU recomendadas: no aplica para el uso previsto; el modelo esta disenado para inferencia en CPU.
- Cabe en GPU consumer: si, aunque no es su uso tipico; puede ejecutarse en cualquier GPU compatible con ONNX Runtime.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; el modelo ONNX puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS Coqui it mai_female (este modelo) | Glow-TTS | Italiano | ONNX | Apache 2.0 | Hugging Face (Phoonnx) |
| Coqui TTS it mai_female original | Glow-TTS | Italiano | Checkpoint Coqui | Apache 2.0 | GitHub Coqui releases v0.6.1 |
| Otros modelos Glow-TTS de la coleccion Phoonnx | Glow-TTS | Varios | ONNX | Apache 2.0 | Hugging Face (coleccion Phoonnx) |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo de la generacion Coqui TTS v0.6.1, anterior a los sistemas neuronales de sintesis de voz mas recientes; la calidad de voz puede ser inferior a la de modelos actuales.
- Entrada a nivel de caracteres (graphemes) sin fonemizacion, lo que puede afectar a la pronunciacion de palabras ambiguas o extranjeras en italiano.
- Unicamente soporta italiano; no es multilingue.
- No se dispone de informacion sobre sesgos de generacion (por ejemplo, sesgos de genero o acento) en la documentacion proporcionada.
- Riesgo de artefactos o pronunciaciones incorrectas en textos con numeros, abreviaturas o simbolos no normalizados por scriptconv.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo original de Coqui y de los datasets de entrenamiento subyacentes.
- El modelo esta empaquetado para la libreria phoonnx; su uso fuera de ese ecosistema requiere cargar el ONNX directamente con ONNX Runtime y gestionar el preprocesado de texto manualmente.
- No dispone de funcionalidades de agente, tool calling ni razonamiento; es exclusivamente un modelo TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-coqui-it-mai_female-glow-tts
- Modelo original Coqui (release v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_female--glow-tts.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
