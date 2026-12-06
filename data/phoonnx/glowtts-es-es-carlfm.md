# Phoonnx/glowtts-es-es-carlfm

## Resumen

Glow-TTS es un modelo de sintesis de voz (text-to-speech) basado en arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con la libreria Python `phoonnx`. El modelo concreto `glowtts-es-es-carlfm` sintetiza voz en castellano de Espana (es-ES) a partir de texto fonemizado con gruut (alfabeto IPA) y emplea el vocoder `hifigan-multi-vctk-small` para convertir el espectrograma generado en audio.

El modelo resuelve el problema de la sintesis de voz offline y ligera para aplicaciones de asistencia por voz, domotica e interfaces conversacionales. Su empaquetado en ONNX y su integracion con OVOS (Open Voice OS) lo hacen relevante para despliegues en dispositivos de bajos recursos donde no es viable ejecutar modelos TTS neuronales de gran tamano. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto.

La licencia no esta registrada en el repositorio de Hugging Face (aparece como "other"), por lo que es necesario consultar la release original de Rhasspy antes de cualquier uso en produccion. El modelo acumula 94 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (text-to-speech, normalizing flow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | es-ES (castellano de Espana) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en normalizing flows que modela directamente la alineacion entre fonemas y frames de espectrograma sin necesidad de un alineador externo (como Tacotron 2). La arquitectura combina un encoder de texto, un bloque de flow generativo y un decoder que produce el espectrograma mel. En este caso, el modelo se distribuye en formato ONNX y se ejecuta mediante la libreria `phoonnx`, que se encarga de la conversion de texto a fonemas (mediante `scriptconv` con el fonemizador gruut) y de encadenar el modelo TTS con el vocoder HiFi-GAN.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicional. El modelo procede de la release v1.0 de Larynx de Rhasspy, un proyecto orientado a voces TTS ligeras y multilingues para asistentes de voz. La innovacion principal del empaquetado es la conversion a ONNX y la integracion con el ecosistema phoonnx/OVOS, que permite ejecutar la sintesis en Python y en dispositivos de asistencia por voz sin dependencias de frameworks pesados.

## Capacidades

- Sintesis de voz (text-to-speech) en castellano de Espana (es-ES) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut (integrado en `scriptconv`).
- Generacion de espectrograma mel y conversion a audio WAV mediante el vocoder HiFi-GAN (`hifigan-multi-vctk-small`).
- Ejecucion offline en Python mediante la libreria `phoonnx`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Salida en formato WAV.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision ni audio de entrada (solo texto de entrada).
- No dispone de modo thinking.

## Casos de uso

- Asistentes de voz en el hogar: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para dar respuestas habladas en castellano en dispositivos de domotica, con un consumo de recursos bajo gracias al formato ONNX y al tamano compacto del repositorio (~0,1 GB).
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede sintetizar mensajes dinamicos en es-ES para alertas por voz, aprovechando la ejecucion offline y la ausencia de dependencia de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de lectura de pantalla o lectores de documentos en castellano, ejecutandose localmente en el dispositivo.
- Interfaces conversacionales embebidas: en dispositivos de bajos recursos (Raspberry Pi y similares), el modelo puede generar respuestas habladas en tiempo real al no requerir GPU dedicada.
- Generacion de locuciones para prototipos y demos: sintesis rapida de frases en es-ES para pruebas de usabilidad, videojuegos o aplicaciones educativas, con la ventaja de ser totalmente offline.
- Automatizacion de avisos telefonicos o IVR: generacion de mensajes de voz pregrabados de forma dinamica en castellano para sistemas de respuesta interactiva de voz, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX compacto (~0,1 GB de repositorio), se espera que la inferencia sea posible en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo esta pensado para ejecucion en CPU.
- Opciones de despliegue: libreria `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-es-es-carlfm (este modelo) | Glow-TTS + HiFi-GAN | es-ES | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| Otras voces Larynx de Rhasspy | Glow-TTS | Multiples (segun voz) | Tar.gz / ONNX | Segun release upstream | GitHub Rhasspy/Larynx |
| Piper TTS | VITS | Multiples | ONNX | MIT (segun proyecto) | GitHub rhasspy/piper |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta registrada en el repositorio ("other"); es imprescindible consultar la release original de Rhasspy antes de cualquier uso comercial.
- El modelo solo soporta castellano de Espana (es-ES); no cubre otras variantes del espanol ni otros idiomas.
- Al ser un modelo TTS de tipo flow, puede presentar artefactos o prosodia limitada en frases largas o con puntuacion compleja; no se han publicado evaluaciones de calidad subjetiva (MOS).
- Riesgo de errores en la fonemizacion de palabras extranjeras, siglas o numeros, ya que depende de gruut y de las reglas de normalizacion de `scriptconv`.
- No se dispone de informacion sobre sesgos de voz (genero, acento, edad) ni sobre la diversidad del dataset de entrenamiento.
- El modelo requiere el vocoder `hifigan-multi-vctk-small` para producir audio; sin el, solo genera espectrogramas.
- No apto para tareas de razonamiento, generacion de texto, codigo o vision.
- El repositorio tiene muy pocas descargas (94) y ningun like, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-es-es-carlfm
- Release upstream de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/es-es_carlfm-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
