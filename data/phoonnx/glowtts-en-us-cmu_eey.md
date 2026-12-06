# Phoonnx/glowtts-en-us-cmu_eey

## Resumen

Glow-TTS en-US (voz `cmueey`) es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense, originalmente entrenado por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria `phoonnx`. No es un modelo de lenguaje: convierte fonemas IPA generados por el fonemizador gruut en un espectrograma mel, que despues se transforma en audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`.

Su relevancia es practica: ofrece una voz TTS ligera (repo de 0,1 GB), ejecutable en CPU y desplegable en entornos de asistente de voz como OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`. Es un componente de infraestructura para pipelines de voz offline, no un modelo generativo de proposito general.

La ficha se basa unicamente en la informacion publicada en Hugging Face; los datos de arquitectura interna, entrenamiento y benchmarks no estan disponibles en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que aprende una correspondencia monotona entre secuencias de fonemas y marcos de espectrograma mel, sin necesidad de alineamientos externos ni de atencion autoregresiva. El modelo original fue entrenado por Rhasspy como parte del conjunto de voces Larynx v1.0; el artefacto publicado aqui es una conversion a ONNX para inferencia con `phoonnx`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino o RL. La entrada no es texto crudo: `phoonnx` delega la normalizacion y la fonemizacion en `scriptconv`, que usa `GruutPhonemizer` (extra `scriptconv[gruut]`) para producir fonemas IPA. La salida es un espectrograma que el vocoder HiFi-GAN convierte en onda de audio.

## Capacidades

- Sintesis de voz en ingles estadounidense a partir de texto plano.
- Fonemizacion mediante gruut con alfabeto IPA como paso previo.
- Generacion de espectrogramas mel y conversion a audio WAV mediante HiFi-GAN.
- Integracion con asistentes de voz OVOS/Mycroft via `ovos-tts-plugin-phoonnx`.
- Ejecucion local en CPU mediante ONNX Runtime (formato ONNX del repo).
- No incluye tool calling, capacidades de agente, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz offline: el modelo se integra en OVOS/Mycroft seleccionando la voz `larynx/en-us-cmu_eey-glow_tts` en `mycroft.conf`, lo que permite respuestas habladas sin depender de servicios en la nube.
- Lectura de notificaciones y alertas: sintesis de frases cortas en ingles para sistemas embebidos o domotica con recursos limitados, gracias a un repo de 0,1 GB y pesos ONNX.
- Accesibilidad: conversion de texto a voz para lectores de pantalla en aplicaciones de escritorio, usando `synthesize_wav` sobre un fichero WAV.
- Generacion de audiolibros o podcasts de prototipo: sintesis por lotes de parrafos en ingles estadounidense con una voz consistente.
- Pruebas de pipelines TTS: banco de pruebas para evaluar fonemizacion gruut, calidad del vocoder y latencia en CPU antes de pasar a voces de mayor calidad.
- Educacion e investigacion en TTS: referencia ligera para comparar arquitecturas Glow-TTS frente a modelos neuronales mas recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,1 GB y el modelo se ejecuta en ONNX Runtime, por lo que es viable en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime sirve, aunque no es necesaria.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer; tambien en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Glow-TTS en-US cmueey (este) | TTS acustico + HiFi-GAN | en-US | ONNX | other (sin registrar) | Fonemas IPA gruut |
| Otras voces Glow-TTS de la coleccion Phoonnx | TTS acustico | segun voz | ONNX | segun voz | Fonemas IPA |
| Piper (Rhasspy) | TTS neuronal | multiidioma | ONNX | MIT | Texto/fonemas |
| Coqui TTS | TTS neuronal | multiidioma | varios | MPL-2.0 (segun modelo) | Texto |

La comparativa se limita a categoria y formato; no hay datos de rendimiento publicados para este modelo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es multilingue.
- Requiere fonemizacion previa con gruut; no acepta texto crudo directamente sin `scriptconv`.
- La licencia figura como `other` y la model card indica que no hay licencia registrada: es imprescindible revisar la release upstream de Rhasspy/Larynx antes de un uso comercial.
- Al ser un modelo acustico Glow-TTS de 2021 aproximadamente, la calidad de voz es inferior a la de modelos TTS neuronales actuales.
- Riesgo de errores de pronunciacion en palabras fuera del inventario de fonemas o en textos no normalizados.
- No dispone de control de emocion, estilo ni hablante multiple.
- No hay datos publicados sobre sesgos, latencia ni robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_eey
- Repositorio upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_eey-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
