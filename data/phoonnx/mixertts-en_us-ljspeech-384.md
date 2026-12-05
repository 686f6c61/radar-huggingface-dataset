# Phoonnx/mixertts-en_us-ljspeech-384

## Resumen

MixerTTS en_us ljspeech 384 es un modelo de sintesis de voz (text-to-speech) para ingles estadounidense, empaquetado en formato ONNX por Phoonnx a partir del trabajo original de nipponjo en el repositorio mixer-tts-pytorch. El modelo convierte fonemas IPA generados por espeak-ng en espectrogramas mel, que posteriormente se transforman en audio mediante el vocoder BSC-LT/vocos-mel-22khz. Su proposito es ofrecer una voz TTS ligera y desplegable en entornos Python y en el asistente OVOS.

El modelo esta pensado para integrarse en pipelines de sintesis de voz dentro de aplicaciones de asistente personal y sistemas embebidos, gracias a su empaquetado ONNX y a su reducido tamano de repositorio (0,1 GB). No se trata de un modelo de lenguaje generativo, sino de un modelo acustico especializado: recibe fonemas, no texto crudo, y produce una representacion espectral intermedia.

La relevancia actual radica en su integracion con el ecosistema phoonnx y OVOS, que facilita el despliegue de voces TTS en produccion sin necesidad de infraestructura GPU pesada. Al estar basado en la arquitectura MixerTTS, emplea mezcladores (mixers) en lugar de atencion clasica, lo que reduce coste computacional en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (basada en mezcladores, sin atencion clasica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Vocoder | BSC-LT/vocos-mel-22khz (Apache-2.0) |
| Frecuencia de muestreo de salida | 22 kHz (segun vocoder) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MixerTTS, implementada en el repositorio mixer-tts-pytorch de nipponjo. Se trata de un modelo acustico que transforma secuencias de fonemas IPA en espectrogramas mel, empleando capas de mezcladores en lugar de mecanismos de atencion tradicionales. La salida espectral se convierte en audio mediante el vocoder BSC-LT/vocos-mel-22khz, que opera a 22 kHz.

El modelo fue entrenado sobre el corpus LJSpeech, un conjunto de datos de una unica hablante femenina en ingles estadounidense, ampliamente utilizado en investigacion TTS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El front-end de texto utiliza espeak-ng para la fonemizacion, con soporte alternativo mediante espyak (port de espeak-ng en Python), aunque este ultimo puede producir pronunciaciones incorrectas en algunas palabras.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, previa conversion a fonemas IPA mediante espeak-ng.
- Generacion de espectrogramas mel que se convierten en audio a 22 kHz mediante el vocoder Vocos.
- Integracion con la libreria phoonnx para Python y con el asistente OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Normalizacion y conversion de texto mediante la libreria scriptconv.
- Ejecucion en formato ONNX, lo que facilita el despliegue en entornos sin GPU dedicada.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS mediante ovos-tts-plugin-phoonnx, permitiendo seleccionar la voz en mycroft.conf y sintetizar respuestas del asistente en ingles.
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede convertir mensajes de texto en audio para notificaciones habladas, gracias a su bajo coste computacional en formato ONNX.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual en ingles para lectores de pantalla o aplicaciones de asistencia, con latencia reducida al ejecutarse en CPU.
- Generacion de audio para prototipos y demos: desarrolladores que necesitan una voz TTS rapida para maquetas de aplicaciones pueden integrar el modelo via phoonnx sin entrenar su propio sistema.
- Sistemas embebidos y dispositivos de bajo consumo: el empaquetado ONNX y el reducido tamano del repositorio (0,1 GB) permiten desplegar la voz en hardware limitado, como Raspberry Pi u otros dispositivos edge.
- Pruebas de pipelines TTS en investigacion: el modelo sirve como referencia para comparar arquitecturas basadas en mezcladores frente a transformers clasicos en tareas de sintesis de voz.
- Localizacion de contenido educativo: conversion de material de lectura en ingles a audio para plataformas de aprendizaje, con integracion mediante la API de phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria RAM de CPU sin GPU dedicada, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. El modelo esta empaquetado para ejecucion en ONNX, lo que sugiere inferencia en CPU como caso principal.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecucion en CPU y potencialmente en GPU mediante runtime ONNX, pero no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| MixerTTS en_us ljspeech 384 (este) | MixerTTS | en-US | ONNX | other (sin registrar) | Fonemas IPA |
| Otros modelos MixerTTS de la coleccion Phoonnx | MixerTTS | segun voz | ONNX | other | Fonemas IPA |
| Vocos mel 22kHz (vocoder) | Vocos | no aplica (vocoder) | no disponible | Apache-2.0 | Espectrograma mel |
| Modelos TTS genericos (p. ej. Coqui TTS, Piper) | variable | multiple | variable | variable | Texto o fonemas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre LJSpeech, el modelo reproduce las caracteristicas de una unica hablante femenina en ingles estadounidense, sin diversidad de voces, acentos ni generos.
- Riesgo de alucinacion: en TTS, el riesgo se traduce en pronunciaciones incorrectas o artefactos acusticos, especialmente si se usa espyak en lugar de espeak-ng, ya que algunos fonemas difieren.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles estadounidense y requiere fonemas IPA como entrada; no acepta texto crudo directamente sin el front-end de espeak-ng.
- Restricciones de licencia: la licencia figura como "other" y la model card indica que no hay licencia registrada; se debe consultar el release upstream antes de cualquier uso comercial.
- Dependencia de espeak-ng: sin espeak-ng instalado, el modelo no puede fonemizar correctamente; el fallback a espyak puede degradar la calidad.
- Caveat para produccion: el modelo genera espectrogramas que dependen del vocoder BSC-LT/vocos-mel-22khz; phoonnx lo descarga automaticamente, pero cualquier cambio en el vocoder afectaria a la calidad final.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo ni tool calling; su uso esta restringido a sintesis de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/mixertts-en_us-ljspeech-384
- Repositorio upstream MixerTTS: https://github.com/nipponjo/mixer-tts-pytorch
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion MixerTTS en Hugging Face: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Vocoder BSC-LT/vocos-mel-22khz: https://huggingface.co/BSC-LT/vocos-mel-22khz
