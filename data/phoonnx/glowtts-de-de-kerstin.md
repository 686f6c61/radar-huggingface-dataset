# Phoonnx/glowtts-de-de-kerstin

## Resumen

Glow-TTS de-de-kerstin es un modelo de sintesis de voz (text-to-speech) para aleman (de-DE) empaquetado en formato ONNX por el proyecto Phoonnx. El modelo original procede de Rhasspy, en concreto del release v1.0 de Larynx, y utiliza la arquitectura Glow-TTS para generar espectrogramas a partir de fonemas IPA obtenidos mediante el fonemizador gruut. La sintesis final del audio la realiza un vocoder HiFi-GAN (variante hifigan-multi-vctk-small), que Phoonnx descarga junto con la voz.

El modelo esta pensado para integrarse en el ecosistema Phoonnx, una libreria Python de TTS basada en ONNX, y en OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx. Su relevancia actual es la de ofrecer una voz alemana ligera (repo de 0,1 GB) y ejecutable localmente sin dependencias de servicios en la nube, util para asistentes de voz, sistemas domoticos y aplicaciones de sintesis offline.

Se trata de un modelo acustico de tamano reducido, sin parametros publicados, orientado exclusivamente a la sintesis de voz en aleman estandar. No es un modelo de lenguaje generativo ni soporta razonamiento, codigo o vision; su unica funcion es convertir texto (normalizado y fonemizado) en audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; limitado por la longitud de la frase de entrada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en normalizing flows que aprende una correspondencia monotona entre fonemas y frames de espectrograma mediante alineamiento dinamico sin atencion explicita. El modelo acustico genera un espectrograma mel a partir de la secuencia de fonemas IPA producida por gruut, y el vocoder HiFi-GAN (hifigan-multi-vctk-small) transforma ese espectrograma en la forma de onda final. Esta separacion en dos etapas (acustica + vocoder) es habitual en pipelines TTS ligeros y permite sustituir el vocoder de forma independiente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial. El modelo original fue entrenado por Rhasspy dentro del proyecto Larynx y posteriormente reempaquetado por Phoonnx en ONNX para su ejecucion con la libreria phoonnx. La innovacion destacable en este empaquetado es la conversion a ONNX, que facilita el despliegue en CPU y en entornos embebidos sin necesidad de frameworks de deep learning pesados.

## Capacidades

- Sintesis de voz a partir de texto en aleman (de-DE), con salida en formato WAV.
- Normalizacion y conversion de texto a fonemas IPA mediante scriptconv y el fonemizador gruut.
- Generacion de espectrogramas mel y conversion a audio con vocoder HiFi-GAN.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion local en CPU a traves de ONNX Runtime (sin GPU obligatoria).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente al aleman.

## Casos de uso

- Asistentes de voz domoticos: integrado en OVOS mediante el plugin ovos-tts-plugin-phoonnx, permite que un asistente local responda en aleman sin enviar texto a servicios externos, lo que reduce latencia y preserva la privacidad.
- Lectura de notificaciones y alertas: el modelo puede sintetizar mensajes cortos (recordatorios, avisos de sensores, estado de dispositivos) en tiempo real gracias a su tamano reducido y a la ejecucion en CPU.
- Accesibilidad para personas con discapacidad visual: conversion de texto en pantalla a voz alemana en aplicaciones de escritorio o moviles, con un modelo de 0,1 GB que cabe en dispositivos de gama baja.
- Sistemas de megafonia y anuncios automatizados: generacion de avisos pregrabados o dinamicos en estaciones, comercios o fabricas, donde se requiere una voz consistente y sin conexion.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz alemana rapida para probar pipelines de dialogo, sin depender de APIs comerciales ni de GPU.
- Educacion y aprendizaje de idiomas: sintesis de frases en aleman para ejercicios de pronunciacion o materiales didacticos, con control local sobre el contenido generado.
- Integracion en pipelines de CI/CD para pruebas de audio: generacion automatizada de muestras de voz en tests de regresion de sistemas de reconocimiento o de calidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se requieren; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia, pero no es necesaria.
- Compatibilidad con GPU de consumo: si, el modelo cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos embebidos (Raspberry Pi, mini-PC).
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| glowtts-de-de-kerstin (este modelo) | Glow-TTS + HiFi-GAN | de-DE | ONNX | other (sin registrar) | 0,1 GB |
| Otras voces Larynx de Rhasspy | Glow-TTS + HiFi-GAN | multi-idioma | tarball / ONNX | segun release upstream | variable |
| Piper (rhasspy/piper) | VITS | multi-idioma | ONNX | MIT (segun proyecto) | variable |
| Coqui TTS (voces alemanas) | VITS / Tacotron2 | de-DE | PyTorch / ONNX | segun modelo | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La licencia figura como "other" y no hay licencia registrada para este modelo; es imprescindible revisar el release upstream de Rhasspy/Larynx antes de cualquier uso comercial.
- El modelo solo soporta aleman (de-DE); no es multilingue.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas en palabras extranas, siglas o nombres propios no cubiertos por el fonemizador gruut.
- No dispone de control de emocion, estilo ni prosodia mas alla de lo aprendido en el entrenamiento.
- La calidad depende del vocoder hifigan-multi-vctk-small, que es una variante pequena y puede presentar artefactos en audio de alta exigencia.
- No es adecuado para tareas de razonamiento, generacion de texto, codigo o vision; su uso esta limitado a sintesis de voz.
- No se han publicado evaluaciones de sesgos ni de robustez en la informacion disponible.
- El modelo fue creado y actualizado en fechas futuras segun los metadatos (2026), lo que puede indicar un empaquetado reciente y poca validacion comunitaria (0 likes, 89 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de-de-kerstin
- Release upstream (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_kerstin-glow_tts.tar.gz
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
