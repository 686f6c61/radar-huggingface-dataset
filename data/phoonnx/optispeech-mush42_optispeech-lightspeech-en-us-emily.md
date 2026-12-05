# Phoonnx/optispeech-mush42_optispeech-lightspeech-en-us-emily

## Resumen

OptiSpeech Lightspeech en-US Emily es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense, empaquetado por Phoonnx a partir del trabajo original de mush42. Se trata de un modelo acustico de la familia OptiSpeech, en su variante Lightspeech, distribuido en formato ONNX y pensado para ejecutarse mediante la libreria phoonnx, que actua como motor de inferencia y capa de integracion con el ecosistema OVOS (Open Voice OS).

El modelo no es un LLM ni un modelo generativo de proposito general: es un sistema TTS ligero que recibe texto en ingles, lo normaliza y lo convierte a fonemas mediante espeak-ng (alfabeto IPA), y produce audio sintetizado con una voz identificada como "emily". Su relevancia radica en su caracter practico: al estar empaquetado en ONNX y acompanado de una libreria de inferencia especifica, permite desplegar sintesis de voz en entornos locales y de bajos recursos sin depender de servicios en la nube.

La informacion publicada es escasa: la model card no detalla el numero de parametros, la longitud de contexto (concepto poco aplicable a TTS) ni los datos de entrenamiento. La licencia declarada es MIT, lo que facilita su uso comercial, aunque la trazabilidad de la licencia depende de la declaracion del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech (variante Lightspeech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak (alfabeto IPA) |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Descargas | 116 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es OptiSpeech en su variante Lightspeech, una familia de modelos TTS acusticos. La model card no proporciona detalles sobre el numero de capas, dimensiones ocultas, tipo de decoder ni mecanismo de atencion. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en TTS).

El flujo de inferencia es el tipico de un pipeline TTS en dos etapas: primero, la libreria scriptconv normaliza el texto y lo convierte a fonemas IPA mediante `EspeakPhonemizer` (del extra `scriptconv[espeak]`, que requiere espeak-ng instalado); despues, el modelo ONNX genera la forma de onda a partir de la secuencia de fonemas. La model card advierte que el uso del port espyak de espeak-ng puede producir diferencias foneticas respecto a espeak-ng nativo, con errores de pronunciacion en algunas palabras. No se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Conversion texto a fonemas IPA con espeak-ng como front-end.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Voz identificada como "emily" (una unica voz femenina en ingles).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un LLM).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue: limitada a en-US.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente, gracias al plugin `ovos-tts-plugin-phoonnx` y a su ejecucion en ONNX sin dependencia de la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo ONNX ligero, encaja en dispositivos con recursos limitados que necesitan sintetizar frases cortas en ingles.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual, con una voz en ingles estadounidense.
- Generacion de audio para prototipos y demos: permite producir locuciones en ingles rapidamente en pipelines de desarrollo sin contratar servicios TTS externos.
- Automatizacion de contenidos: sintesis de guiones cortos o respuestas de un chatbot en ingles para generar audio de forma programatica desde Python.
- Pruebas de integracion en CI: al ser determinista y ejecutable localmente, sirve para validar pipelines de audio (generacion de WAV, duracion, formato) en pruebas automatizadas.
- Educacion y aprendizaje de idiomas: reproduccion de frases en ingles con una voz concreta para ejercicios de escucha, siempre que se acepte la limitacion de una unica voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TTS ligero en ONNX, es probable que quepa en CPU y en GPUs de gama baja, pero no se confirma con datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el despliegue documentado es via phoonnx en Python, sin requisitos de GPU especificados.
- Opciones de despliegue: phoonnx (Python) y el plugin OVOS (`ovos-tts-plugin-phoonnx`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Dependencias: espeak-ng instalado en el sistema o el extra `phoonnx[espeak]` (port espyak).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptiSpeech Lightspeech en-US Emily (este) | TTS OptiSpeech/Lightspeech | en-US | ONNX | MIT | Hugging Face, via phoonnx |
| Piper (voces en-US) | TTS neuronal ligero | multiidioma | ONNX | MIT (segun voz) | Hugging Face, via piper |
| Coqui TTS (modelos VITS) | TTS neuronal | multiidioma | varios | MPL-2.0 / otras | GitHub, Hugging Face |
| Kokoro | TTS neuronal | multiidioma | ONNX/PyTorch | Apache-2.0 | Hugging Face |

La comparacion cuantitativa (parametros, calidad MOS, latencia) no esta disponible en la informacion proporcionada. La ventaja principal de este modelo frente a alternativas es su empaquetado especifico para phoonnx y OVOS, no un rendimiento medido.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una unica voz ("emily"), no hay diversidad de hablantes.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero puede producir pronunciaciones incorrectas con espyak en lugar de espeak-ng nativo.
- Limitacion de idioma: solo en-US; no soporta otros idiomas.
- Limitacion de entrada: requiere fonemizacion con espeak-ng, lo que anade una dependencia externa y puede afectar a la calidad si el front-end no esta bien configurado.
- Restricciones de licencia: declarada MIT, pero la model card indica que la licencia proviene de la declaracion del autor original (mush42/optispeech); conviene verificar la cadena de licencias antes de uso comercial.
- Caveat de produccion: el repositorio muestra 0.0 GB de tamano y 116 descargas, lo que sugiere poca validacion comunitaria; no hay benchmarks ni evaluaciones de calidad publicadas.
- Fecha de creacion y actualizacion (2026) inusual en la metadata; verificar la integridad de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/optispeech-mush42_optispeech-lightspeech-en-us-emily
- Modelo upstream: https://huggingface.co/mush42/optispeech/tree/main/onnx/lightspeech/en-us
- Coleccion OptiSpeech para phoonnx: https://huggingface.co/collections/Phoonnx/optispeech-6af8ea9492a4f8f4e0f1cf30
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- espeak-ng: https://github.com/espeak-ng/espeak-ng
