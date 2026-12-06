# Phoonnx/glowtts-en_us-cmu_rxr

## Resumen

Glow-TTS en_us-cmu_rxr es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo convierte fonemas del alfabeto IPA (obtenidos mediante el fonemizador gruut) en espectrogramas acusticos, que posteriormente son transformados en audio por el vocoder HiFi-GAN multi-VCTK small. Esta pensado para sintesis de voz en ingles estadounidense (en-US).

La relevancia de este modelo radica en su caracter ligero y su integracion en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, lo que lo hace adecuado para asistentes de voz locales, sistemas embebidos y aplicaciones que requieren sintesis de voz sin dependencia de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma su naturaleza compacta.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada. La licencia figura como "other" y el autor advierte que no hay licencia registrada, por lo que debe consultarse la release original de Rhasspy antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico generativo basado en flows) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut (alfabeto IPA) |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo de sintesis de voz que emplea normalizing flows y programacion dinamica mononota para alinear texto y audio sin necesidad de un alineador externo. El modelo produce un espectrograma mel a partir de la secuencia de fonemas, y un vocoder HiFi-GAN (en este caso la variante multi-VCTK small) convierte dicho espectrograma en una forma de onda de audio. El front-end de texto se delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante el fonemizador gruut.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo original procede del proyecto Larynx de Rhasspy (release v1.0) y fue empaquetado por Phoonnx en formato ONNX. No se documentan innovaciones tecnicas adicionales mas alla de las propias de Glow-TTS.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Generacion de espectrogramas mel mediante el modelo acustico Glow-TTS.
- Conversion de espectrograma a audio mediante el vocoder HiFi-GAN multi-VCTK small.
- Normalizacion y fonemizacion de texto de entrada mediante scriptconv con gruut (alfabeto IPA).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en Python mediante la libreria phoonnx.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento (es exclusivamente TTS).

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS para sintetizar respuestas habladas sin conexion a internet, gracias a su tamano reducido (~0,1 GB) y su formato ONNX optimizado para inferencia local.
- Sistemas embebidos y dispositivos de bajo consumo: al ser un modelo compacto con vocoder small, es adecuado para Raspberry Pi u otros dispositivos con recursos limitados que necesiten TTS en tiempo real.
- Lectura de notificaciones y alertas: se puede usar para convertir mensajes de texto en audio en aplicaciones de domotica o monitoreo, aprovechando la sintesis rapida de frases cortas en ingles.
- Prototipado de interfaces de voz: desarrolladores que necesiten anadir TTS a un prototipo en Python pueden usar phoonnx con este modelo sin depender de APIs externas.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla o asistencia a personas con discapacidad visual, en entornos donde el ingles estadounidense sea el idioma objetivo.
- Generacion de audio para pruebas automatizadas: util para generar locuciones de prueba en pipelines de QA de sistemas de reconocimiento de voz o de telefonia, al poder sintetizar frases de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa ~0,1 GB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; al ser un modelo ONNX compacto, puede ejecutarse en CPU y en GPUs de consumo sin requisitos especificos documentados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se documentan requisitos concretos.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en_us-cmu_rxr | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face |
| Otros modelos de la coleccion Glow-TTS de Phoonnx | Glow-TTS + HiFi-GAN | segun variante | ONNX | segun variante | Hugging Face |
| Modelos Larynx originales de Rhasspy | Glow-TTS + vocoder | varios | tarball | segun release | GitHub Rhasspy |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" y el autor indica que no hay licencia registrada; es imprescindible consultar la release original de Rhasspy antes de cualquier uso, especialmente comercial.
- Al ser un modelo TTS, puede presentar errores de pronunciacion en palabras poco frecuentes, siglas o nombres propios, dependiendo de la calidad de la fonemizacion con gruut.
- No se documentan sesgos especificos, pero al derivar de un corpus de voz concreto (cmu_rxr) puede reflejar las caracteristicas del hablante o del dataset original.
- No dispone de capacidades de razonamiento, codigo, vision ni tool calling; su unico proposito es la sintesis de voz.
- No se documentan requisitos de contexto ni limites de longitud de texto de entrada; el rendimiento puede degradarse en frases muy largas.
- La integracion esta ligada al ecosistema phoonnx/OVOS; fuera de el, requiere convertir o adaptar el modelo ONNX manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_rxr
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release original de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_rxr-glow_tts.tar.gz
