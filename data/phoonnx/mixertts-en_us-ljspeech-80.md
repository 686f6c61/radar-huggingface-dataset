# Phoonnx/mixertts-en_us-ljspeech-80

## Resumen

MixerTTS en_us_ljspeech_80 es un modelo de sintesis de voz (text-to-speech) para ingles estadounidense, desarrollado originalmente por nipponjo en el repositorio mixer-tts-pytorch y empaquetado por Phoonnx para su libreria de inferencia ONNX llamada phoonnx. El modelo toma fonemas en alfabeto IPA generados mediante espeak-ng y produce un espectrograma mel que posteriormente se convierte en audio mediante el vocoder BSC-LT/vocos-mel-22khz, distribuido bajo licencia Apache-2.0.

El modelo esta entrenado sobre el corpus LJSpeech, un conjunto de datos de dominio publico compuesto por lecturas de una unica hablante femenina en ingles estadounidense, lo que explica que la voz resultante sea monocorde y limitada a ese registro. El sufijo "80" del identificador hace referencia a la configuracion de entrenamiento del checkpoint, aunque la model card no detalla su significado exacto.

Su relevancia practica reside en el ecosistema en el que se integra: phoonnx permite ejecutar el modelo en Python y en el asistente de voz OVOS, con pesos en formato ONNX optimizados para inferencia en CPU. Es un modelo de nicho, con 181 descargas y sin likes en el momento de la consulta, orientado a entornos de sintesis embebida y asistentes locales mas que a produccion de audio de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (generador de espectrogramas) + vocoder BSC-LT/vocos-mel-22khz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0.0 GB) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar la release upstream) |
| Formato de pesos | ONNX (libreria phoonnx) |

## Arquitectura y entrenamiento

MixerTTS es una arquitectura de sintesis neuronal que genera espectrogramas mel a partir de secuencias de fonemas IPA. El modelo empaquetado incluye unicamente la etapa de generacion de espectrogramas; la conversion a forma de onda la realiza el vocoder Vocos mel 22 kHz de BSC-LT, que phoonnx descarga junto con la voz. La entrada de texto se procesa mediante scriptconv, que normaliza el texto y lo convierte a fonemas con EspeakPhonemizer (extra scriptconv[espeak]); es necesario instalar espeak-ng en el sistema, ya que la alternativa espyak puede producir fonemas distintos y errores de pronunciacion.

El entrenamiento se realizo sobre el dataset LJSpeech, compuesto por lecturas de una unica hablante en ingles estadounidense. La model card no especifica el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en modelos TTS. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Generacion de espectrogramas mel que se convierten a audio con el vocoder Vocos mel 22 kHz.
- Procesamiento de entrada basado en fonemas IPA, lo que permite un control preciso de la pronunciacion a traves del front-end espeak-ng.
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Voz unica (hablante femenina de LJSpeech); no soporta seleccion de hablante ni clonacion de voz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS y permite dotar de voz a un asistente domestico sin depender de servicios en la nube, gracias a la inferencia ONNX en CPU.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo ligero en formato ONNX, puede sintetizar mensajes cortos en dispositivos con recursos limitados.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz para la lectura de documentos o interfaces en ingles, con una voz clara y entrenada sobre un corpus de lectura limpia.
- Pruebas de integracion en pipelines de CI/CD: verificacion automatizada de que el front-end de fonemas y el vocoder producen audio valido en cada version de phoonnx.
- Generacion de audio para prototipos de aplicaciones conversacionales: su rapidez de despliegue con `pip install --pre phoonnx` permite incorporar TTS en demos sin infraestructura GPU.
- Investigacion en sintesis de voz: como referencia reproducible de MixerTTS sobre LJSpeech para comparar arquitecturas o estudiar el efecto de distintos fonemizadores (espeak-ng frente a espyak).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX y con un repo de 0.0 GB, es probable que quepa en memoria RAM de CPU, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible; el diseno de phoonnx apunta a inferencia en CPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, logicos por otra parte en un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phoonnx/mixertts-en_us-ljspeech-80 | no disponible | no disponible | other | Hugging Face, via phoonnx |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin licencia registrada: la propia model card advierte de que debe consultarse la release upstream antes de cualquier uso, especialmente comercial.
- Una unica hablante femenina (LJSpeech): no hay variedad de voces ni control de estilo o emocion.
- Dominio limitado a lectura de textos en ingles estadounidense; el rendimiento fuera de ese dominio o con texto ruidoso no esta documentado.
- Dependencia de espeak-ng: si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o pronunciaciones incorrectas en palabras fuera del vocabulario o en siglas no normalizadas.
- Sin datos publicados de benchmarks, latencia ni calidad subjetiva (MOS), lo que dificulta evaluar su idoneidad en produccion.
- El identificador del modelo incluye "80" y la model card menciona "espeak" en el titulo, pero no se documenta el significado de esa configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-en_us-ljspeech-80
- Repositorio upstream de MixerTTS: https://github.com/nipponjo/mixer-tts-pytorch
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder BSC-LT/vocos-mel-22khz: https://huggingface.co/BSC-LT/vocos-mel-22khz
- Coleccion MixerTTS en Hugging Face: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
