# Phoonnx/glowtts-en_us-northern_male

## Resumen

GlowTTS en_us northern_male es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy como parte del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense (variante northern) en un espectrograma acustico que posteriormente es transformado en audio por el vocoder HiFi-GAN multi-VCTK small.

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar empaquetado en ONNX y tener un tamano de repositorio de aproximadamente 0,1 GB, puede ejecutarse en entornos con recursos limitados sin depender de servicios en la nube. Esta pensado para integrarse en asistentes de voz como OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.

La relevancia actual del modelo radica en su caracter de componente reutilizable dentro del ecosistema phoonnx: no es un modelo de proposito general, sino una voz concreta (masculina, ingles northern) que se apoya en una cadena de procesamiento de texto (scriptconv con el fonemizador gruut) y un vocoder externo. No se dispone de informacion sobre el numero de parametros ni la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico) + HiFi-GAN multi-VCTK small (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | en-US (variante northern) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz de tipo flow-based que aprende una transformacion invertible entre la distribucion del texto (fonemas) y la distribucion del espectrograma mel. A diferencia de los modelos autorregresivos como Tacotron, Glow-TTS permite una sintesis paralela y monotona gracias a un mecanismo de alineamiento por busqueda de camino mas probable (monotonic alignment search). El modelo genera un espectrograma que luego es convertido a forma de onda por el vocoder HiFi-GAN.

La entrada de texto no es texto crudo: phoonnx delega en scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante el fonemizador gruut (`GruutPhonemizer` de `scriptconv.phonemizers.mul`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original proviene del release v1.0 de Larynx de Rhasspy.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (variante northern), con voz masculina.
- Conversion texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas acusticos que el vocoder HiFi-GAN transforma en audio WAV.
- Integracion con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en formato ONNX, sin dependencia de servicios externos.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft configurando la voz `larynx/en-us-northern_english_male-glow_tts` en `mycroft.conf`, permitiendo respuestas habladas sin conexion a internet.
- Lectura de notificaciones y alertas en sistemas embebidos: al ocupar aproximadamente 0,1 GB y ejecutarse en ONNX, puede desplegarse en dispositivos con recursos limitados para leer mensajes cortos.
- Generacion de audiolibros o contenido narrado en ingles: la sintesis por frase permite procesar textos largos fragmento a fragmento y concatenar los WAV resultantes.
- Pruebas de accesibilidad: conversion de texto a voz para aplicaciones que necesitan una voz masculina en ingles estadounidense sin coste de API.
- Desarrollo y evaluacion de pipelines TTS: sirve como voz de referencia dentro del ecosistema phoonnx para comparar con otras voces de la coleccion Glow-TTS.
- Prototipado de interfaces conversacionales: permite validar flujos de dialogo con salida de voz antes de invertir en voces comerciales o modelos de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo ligero apto para CPU.
- GPU recomendadas: no disponible; por el tamano, es probable que funcione en CPU sin GPU dedicada, aunque no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada, pero el reducido tamano del repositorio hace plausible su ejecucion en hardware de consumo.
- Opciones de despliegue: phoonnx (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-en_us-northern_male (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face |
| Otras voces de la coleccion Glow-TTS de Phoonnx | Glow-TTS + HiFi-GAN | varias | ONNX | other | Hugging Face |
| Modelos TTS neuronales de mayor tamano (p. ej. VITS, FastSpeech2) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada; es imprescindible consultar el release upstream de Rhasspy/Larynx antes de cualquier uso, especialmente comercial.
- El modelo solo soporta ingles estadounidense (variante northern); no es multilingue.
- Es exclusivamente un modelo TTS: no genera texto, no razona, no soporta tool calling ni agentes.
- Requiere un vocoder externo (HiFi-GAN multi-VCTK small) que phoonnx descarga junto con la voz; sin el, el espectrograma no se convierte en audio.
- Depende del fonemizador gruut y de la libreria scriptconv para la normalizacion y conversion a fonemas; errores en el front-end de texto afectan directamente a la calidad de la sintesis.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion acustica ni calidad subjetiva (MOS) del modelo.
- El numero de descargas (86) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-northern_male
- Upstream (release Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_northern_english_male-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
