# Phoonnx/glowtts-sv_se-talesyntese

## Resumen

Glow-TTS sv_se-talesyntese es un modelo de sintesis de voz (text-to-speech) para sueco de Suecia, empaquetado en formato ONNX por el proyecto Phoonnx. El modelo original procede de Rhasspy, concretamente del conjunto de voces Larynx v1.0, y ha sido reempaquetado para su uso con la libreria phoonnx, una biblioteca de TTS basada en ONNX orientada a entornos Python y al ecosistema OVOS (Open Voice OS). El modelo se publica bajo el identificador `Phoonnx/glowtts-sv_se-talesyntese` y esta etiquetado como tarea `text-to-speech` con idioma `sv`.

La arquitectura subyacente es Glow-TTS, un modelo de sintesis acustica basado en flujos normalizadores que genera espectrogramas a partir de fonemas, combinado con un vocoder HiFi-GAN (concretamente `hifigan-multi-vctk-small`) que transforma el espectrograma en audio. El front-end de texto utiliza fonemas gruut en alfabeto IPA, gestionados por la libreria scriptconv. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto y ligero, adecuado para despliegue en entornos con recursos limitados.

La relevancia de esta ficha es doble: por un lado, documenta una voz sueca concreta dentro del ecosistema Larynx/Phoonnx, util para asistentes de voz y aplicaciones de accesibilidad en sueco; por otro, advierte de que el modelo no tiene licencia registrada, lo que condiciona seriamente su uso comercial. El numero de descargas (89) y la ausencia de likes indican un uso muy minoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujos normalizadores) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | sueco de Suecia (sv-SE) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica generativo basado en flujos normalizadores invertibles. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS mapea directamente la secuencia de fonemas a un espectrograma mel mediante transformaciones biyectivas, lo que permite un entrenamiento paralelo y una inferencia rapida y determinista. La alineacion entre fonemas y frames de audio se resuelve mediante busqueda monotona (monotonic alignment search) durante el entrenamiento, sin necesidad de attention autoregresiva. El modelo produce un espectrograma que posteriormente es convertido a forma de onda por el vocoder HiFi-GAN `hifigan-multi-vctk-small`.

El modelo original fue entrenado por Rhasspy como parte del conjunto de voces Larynx v1.0, sobre el corpus Talesyntese (un conjunto de datos de voz sintetica en noruego y sueco). No se dispone de informacion detallada sobre el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan documentados en la model card. El empaquetado realizado por Phoonnx consiste en la conversion a ONNX y la integracion con el front-end de fonemizacion gruut, sin reentrenamiento del modelo.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en sueco de Suecia.
- Generacion de espectrogramas mel a partir de fonemas IPA mediante Glow-TTS.
- Conversion de espectrograma a audio mediante vocoder HiFi-GAN integrado.
- Fonemizacion de texto de entrada mediante gruut (`GruutPhonemizer` de scriptconv).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python a traves de la libreria phoonnx y sus utilidades de gestion de voces.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al sueco de Suecia.

## Casos de uso

- Asistentes de voz en sueco: el modelo puede generar respuestas habladas en sv-SE dentro de un asistente basado en OVOS, seleccionando la voz `larynx/sv-se-talesyntese-glow_tts` en la configuracion de `mycroft.conf`. Su tamano compacto (0,1 GB) lo hace adecuado para dispositivos de borde.
- Lectura de textos y accesibilidad: conversion de articulos, noticias o documentos a audio para usuarios con discapacidad visual o dificultades de lectura en sueco, gracias a la sintesis directa desde texto normalizado por scriptconv.
- Sistemas de anuncios automatizados: generacion de locuciones para transporte publico, aeropuertos o comercios en Suecia, donde se requiere una voz clara y una latencia baja por frase.
- Integracion en pipelines de Python: uso de la API de `TTSModelManager` para sintetizar frases a ficheros WAV en scripts de procesamiento por lotes, por ejemplo para generar audiolibros o material educativo.
- Prototipado de interfaces conversacionales: al ser un modelo ONNX ligero, permite iterar rapidamente en el diseno de flujos de voz sin depender de infraestructura GPU pesada.
- Investigacion en TTS: sirve como referencia de una voz Glow-TTS empaquetada en ONNX para comparar con otros modelos de sintesis y estudiar el comportamiento de flujos normalizadores en sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,1 GB) y la naturaleza ONNX del modelo, cabe esperar un consumo de memoria muy reducido, del orden de cientos de MB incluyendo el vocoder.
- GPU recomendadas: no especificadas. El modelo es lo bastante pequeno para ejecutarse en CPU; en GPU, cualquier tarjeta consumer moderna (por ejemplo, RTX 3060 o superior) seria mas que suficiente.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-sv_se-talesyntese | Glow-TTS + HiFi-GAN | sv-SE | fonemas IPA por frase | other (sin registrar) | Hugging Face (ONNX) |
| Otras voces Larynx (Rhasspy) | Glow-TTS + vocoder | varios (multiples idiomas) | fonemas por frase | segun upstream | GitHub releases de Larynx |
| Piper (Rhasspy) | VITS | varios | texto/fonemas | MIT (segun proyecto) | Hugging Face / GitHub |
| Coqui TTS (voces suecas) | VITS / Tacotron2 | varios | texto | segun modelo | Hugging Face |

La comparativa con Piper y Coqui TTS es orientativa: son familias de TTS open source con voces multilingues, pero no se dispone en la informacion proporcionada de datos de rendimiento comparables para esta voz concreta. No se han publicado metricas objetivas (MOS, WER, latencia) que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia: la model card indica explicitamente que no hay licencia registrada para este modelo y recomienda consultar la release upstream antes de usarlo. Esto supone un riesgo legal importante para cualquier uso comercial.
- Idioma: el modelo solo soporta sueco de Suecia (sv-SE); el texto en otros idiomas producira resultados incorrectos o ininteligibles.
- Entrada restringida: requiere fonemas gruut en alfabeto IPA; el texto debe pasar por el front-end de scriptconv, lo que anade dependencias y pasos de normalizacion.
- Alucinacion y artefactos: como todo modelo TTS, puede generar prosodia incorrecta, pronunciaciones erroneas o artefactos acusticos en frases largas o con caracteres especiales; no se documentan evaluaciones de calidad.
- Sesgos: no se dispone de informacion sobre los hablantes o datos de entrenamiento, por lo que no se pueden evaluar sesgos de voz, genero o acento.
- Contexto: al ser un modelo TTS por frase, no gestiona conversaciones multi-turno ni contexto largo; la unidad de sintesis es la frase.
- Produccion: la ausencia de benchmarks, de licencia clara y de documentacion sobre latencia y robustez desaconseja su uso en produccion sin una evaluacion previa.
- Mantenimiento: el modelo depende de librerias en estado pre-release (`pip install --pre phoonnx`), lo que puede implicar inestabilidad de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-sv_se-talesyntese
- Repositorio original (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/sv-se_talesyntese-glow_tts.tar.gz
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
