# Phoonnx/glowtts-en_us-kathleen

## Resumen

GlowTTS en_us_kathleen es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su libreria de TTS homonima. El modelo convierte texto en ingles estadounidense, representado como fonemas IPA mediante el fonemizador gruut, en un espectrograma que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small.

El modelo no es un modelo de lenguaje ni un transformer generativo de texto: es un sistema acustico de sintesis neuronal que produce representaciones mel-espectrales a partir de secuencias foneticas. Su relevancia actual reside en que permite sintesis de voz ligera y ejecutable en CPU mediante ONNX Runtime, integrable en asistentes de voz como OVOS o Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`, sin necesidad de GPUs dedicadas.

El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos en formato ONNX del modelo acustico; el vocoder se descarga por separado desde el repositorio `Phoonnx/hifigan-multi-vctk-small`. La licencia figura como "other" y la model card advierte explicitamente de que no se ha registrado una licencia concreta, por lo que se recomienda consultar la release original de Larynx antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada a la secuencia de fonemas, sin necesidad de un aligner externo ni de atencion autoregresiva. La alineacion entre texto y frames de audio se resuelve mediante busqueda de trayectorias (monotonic alignment search) durante el entrenamiento, lo que permite una sintesis rapida y determinista en inferencia. El modelo acustico genera el espectrograma y el vocoder HiFi-GAN multi-VCTK small lo convierte en forma de onda de audio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial, ya que la model card no detalla el proceso de entrenamiento. El modelo procede de la release v1.0 de Larynx, el proyecto de sintesis de voz de Rhasspy orientado a asistentes de voz offline. La innovacion practica destacable es el empaquetado en ONNX y la integracion con el ecosistema phoonnx/scriptconv, que gestiona la normalizacion de texto y la fonemizacion con gruut antes de alimentar el modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel y sintesis de audio final mediante vocoder HiFi-GAN.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programatico en Python a traves de `TTSModelManager` y la API `synthesize_wav`.
- No soporta tool calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz offline: el modelo se integra en OVOS o Mycroft como motor TTS local, permitiendo respuestas habladas sin conexion a servicios en la nube y con baja latencia en CPU.
- Lectura de notificaciones y alertas: en sistemas embebidos o domoticos, el modelo puede sintetizar mensajes cortos en ingles con una huella de memoria reducida (~0,1 GB de pesos).
- Generacion de audiolibros o narracion automatizada de textos en ingles: la voz Kathleen permite producir audio por lotes desde pipelines Python llamando a `synthesize_wav` frase a frase.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla o interfaces para personas con discapacidad visual, ejecutable en hardware modesto.
- Pruebas y desarrollo de pipelines TTS: sirve como referencia ligera para validar integraciones con phoonnx, scriptconv y vocoders HiFi-GAN antes de escalar a modelos mayores.
- Prototipado de interfaces conversacionales: permite generar respuestas habladas en demos de asistentes y chatbots de voz en ingles sin depender de APIs externas.
- Generacion de contenido multimedia: sintesis de locuciones para videos, podcasts o tutoriales en ingles con control programatico desde Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX Runtime puede correr en CPU con consumo de RAM del orden de cientos de MB (repositorio de ~0,1 GB mas el vocoder).
- GPU recomendadas: no se documentan; el modelo esta disenado para inferencia en CPU.
- Compatibilidad con GPU de consumo: no se especifica, pero por tamano y formato ONNX es viable en cualquier equipo moderno, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| glowtts-en_us-kathleen (Phoonnx) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Fonemas gruut IPA |
| Piper (voces en_US) | VITS | Multiples idiomas | ONNX | MIT (segun proyecto) | Texto plano |
| Larynx original (Rhasspy) | Glow-TTS / VITS | Multiples idiomas | Diversos | Consultar upstream | Texto plano / fonemas |
| Coqui TTS (modelos VITS) | VITS / Tacotron | Multiples idiomas | PyTorch | MPL 2.0 (segun modelo) | Texto plano |

La comparacion con Piper es la mas directa por tratarse de TTS neuronal ligero en ONNX orientado a asistentes offline; sin embargo, no se dispone de datos de rendimiento comparativo en la informacion proporcionada. El modelo Kathleen es esencialmente un reempaquetado de la voz homonima de Larynx, por lo que su calidad acustica coincide con la de la release original de Rhasspy.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" y la model card indica que no hay licencia registrada: es imprescindible verificar la licencia de la release original de Larynx antes de uso comercial.
- No se documentan sesgos especificos, pero al ser una voz entrenada con un corpus concreto puede presentar sesgos de pronunciacion o prosodia limitados al dominio de entrenamiento.
- Riesgo de errores de pronunciacion en palabras fuera de vocabulario, siglas o nombres propios, dependientes del fonemizador gruut.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- No se dispone de informacion sobre cuantizaciones alternativas ni sobre rendimiento medido (latencia, MOS) en la documentacion disponible.
- El vocoder se descarga por separado; en entornos sin red hay que preinstalar `hifigan-multi-vctk-small`.
- La fecha de creacion del repositorio (2026) y el bajo numero de descargas (84) sugieren un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-kathleen
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Release original de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_kathleen-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
