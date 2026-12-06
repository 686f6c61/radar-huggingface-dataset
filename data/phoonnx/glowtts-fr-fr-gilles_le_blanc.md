# Phoonnx/glowtts-fr-fr-gilles_le_blanc

## Resumen

`Phoonnx/glowtts-fr-fr-gilles_le_blanc` es un modelo de sintesis de voz (text-to-speech) en frances de Francia, empaquetado en formato ONNX para su uso con la libreria phoonnx. No es un modelo entrenado por el autor del repositorio: se trata de un reempaquetado del modelo original Glow-TTS publicado por Rhasspy dentro del proyecto Larynx (version 1.0), con la voz identificada como `gilles_le_blanc`. El autor del empaquetado es Phoonnx, que mantiene una coleccion de modelos Glow-TTS convertidos a ONNX para su ecosistema.

El modelo resuelve el problema de disponer de sintesis de voz offline en frances dentro del ecosistema OVOS/Mycroft, sin depender de servicios en la nube. Glow-TTS es una arquitectura de sintesis basada en flujo normalizante que genera espectrogramas de mel a partir de fonemas, que posteriormente son convertidos a audio por un vocoder HiFi-GAN (en este caso, `hifigan-multi-vctk-small`).

La relevancia actual es acotada: se trata de un modelo pequeno (repositorio de 0,1 GB), con solo 88 descargas y sin likes, orientado a integraciones de asistente de voz de codigo abierto. No es un modelo de proposito general ni compite con los TTS neuronales modernos de gran escala, sino que cubre un nicho concreto de sintesis offline en frances para sistemas embebidos y asistentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujo normalizante sobre espectrogramas mel) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | frances de Francia (`fr-FR`) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en flujos normalizantes que aprende una biyeccion entre la distribucion de espectrogramas mel y una distribucion latente gaussiana, condicionada por la secuencia de fonemas de entrada. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS permite sintesis en paralelo, lo que reduce la latencia de generacion del espectrograma. La alineacion entre texto y audio se resuelve mediante busqueda monotona (monotonic alignment search) durante el entrenamiento, sin necesidad de alineamientos externos.

El modelo original fue entrenado por Rhasspy como parte de Larynx 1.0 sobre un corpus de voz en frances correspondiente al hablante `gilles_le_blanc`. No se dispone en la informacion proporcionada del numero de tokens, horas de audio, composicion del dataset ni del proceso de ajuste (RLHF/DPO no aplica en TTS). La innovacion practica del empaquetado es la conversion a ONNX y la integracion con la cadena de procesamiento de texto de phoonnx/scriptconv, que normaliza el texto y lo convierte a fonemas gruut antes de la sintesis.

## Capacidades

- Sintesis de voz en frances de Francia a partir de texto escrito.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a forma de onda mediante el vocoder HiFi-GAN.
- Procesamiento de texto con normalizacion y fonemizacion gruut (alfabeto IPA) a traves de scriptconv.
- Integracion con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion offline en local, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- Capacidad multilingue: no, unicamente frances de Francia.

## Casos de uso

- Asistentes de voz locales: integracion en OVOS/Mycroft para que el asistente responda en frances sin enviar texto a servidores externos, usando el plugin `ovos-tts-plugin-phoonnx` y configurando la voz `larynx/fr-fr-gilles_le_blanc-glow_tts` en `mycroft.conf`.
- Lectura de notificaciones y alertas en frances: generacion de avisos hablados en sistemas domoticos o de monitorizacion, aprovechando que el modelo es pequeno (0,1 GB) y puede ejecutarse en hardware modesto.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles con requisitos de funcionamiento offline.
- Pruebas y prototipado de pipelines TTS: al estar en ONNX y disponible via phoonnx, sirve para validar cadenas de sintesis completas (normalizacion, fonemizacion, sintesis, vocoder) antes de invertir en modelos mayores.
- Generacion de audio para contenido educativo o narrativo en frances: sintesis de frases y parrafos para materiales de aprendizaje de idiomas o audiolibros de bajo coste computacional.
- Sistemas embebidos y edge computing: despliegue en dispositivos con recursos limitados donde un TTS neuronal grande no cabe, gracias al formato ONNX y al reducido tamano del repositorio.
- Automatizacion de respuestas telefonicas o IVR en frances: generacion de mensajes pregrabados dinamicamente en entornos sin conectividad garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura Glow-TTS + HiFi-GAN small, es esperable que quepa en menos de 1 GB de memoria, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles. Un modelo de este tamano puede ejecutarse en CPU; para aceleracion, cualquier GPU con soporte ONNX Runtime seria suficiente, pero no hay datos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano, aunque no se especifica que modelos concretos (RTX 4090, etc.) hayan sido probados.
- Opciones de despliegue: phoonnx (Python y OVOS), con ONNX Runtime como backend implicito por el formato de pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| glowtts-fr-fr-gilles_le_blanc (este) | Glow-TTS + HiFi-GAN | fr-FR | ONNX | other (sin registrar) | Empaquetado phoonnx del original de Rhasspy/Larynx 1.0 |
| Otros modelos de la coleccion Glow-TTS de Phoonnx | Glow-TTS + HiFi-GAN | multiples | ONNX | other | Misma cadena tecnica, distintas voces e idiomas |
| Modelos TTS neuronales modernos (p. ej. VITS, XTTS) | VITS / autoregresivos | multilingue | varios | varian | Mayor calidad y expresividad, mayor coste computacional; no disponibles en la informacion proporcionada para comparacion directa |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar el release upstream antes de usarlo. El uso comercial no esta garantizado.
- Modelo antiguo: procede de Larynx 1.0, una generacion anterior de TTS; la calidad y naturalidad probablemente esten por debajo de los sintetizadores neuronales actuales.
- Un solo hablante y un solo idioma: la voz `gilles_le_blanc` esta fijada y solo sintetiza frances de Francia; no hay soporte multilingue ni cambio de voz.
- Dependencia de fonemizacion gruut: la calidad de la sintesis depende de la normalizacion y fonemizacion previa de scriptconv; textos con abreviaturas, numeros o simbolos pueden requerir tratamiento adicional.
- Riesgo de alucinacion acustica: como todo TTS, puede producir pronunciaciones incorrectas o artefactos en palabras fuera del dominio de entrenamiento; no hay datos sobre la cobertura del corpus original.
- Sesgos: no se documentan sesgos conocidos, pero al ser una voz unica y un corpus limitado, la representatividad es reducida.
- Ecosistema limitado: el modelo esta pensado para phoonnx y OVOS; fuera de ese ecosistema requiere trabajo adicional de integracion con ONNX Runtime.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS, WER de sintesis) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-fr-fr-gilles_le_blanc
- Release original de Rhasspy/Larynx 1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/fr-fr_gilles_le_blanc-glow_tts.tar.gz
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder utilizado: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
