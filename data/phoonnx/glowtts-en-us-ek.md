# Phoonnx/glowtts-en-us-ek

## Resumen

GlowTTS en-US ek es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense en fonemas IPA mediante el fonemizador gruut y genera un espectrograma que posteriormente se transforma en audio con el vocoder hifigan-multi-vctk-small.

Se trata de un modelo ligero (el repositorio ocupa aproximadamente 0,1 GB) orientado a sintesis de voz local y de baja latencia, pensado para integrarse en asistentes de voz como OVOS/Mycroft. No es un modelo de lenguaje generativo: su unica funcion es la sintesis de habla a partir de texto, por lo que las secciones de razonamiento, codigo o tool calling no aplican.

Su relevancia actual reside en que ofrece una via sencilla de desplegar TTS neuronal en ingles con dependencias minimas y ejecucion en CPU, aunque con la advertencia de que la licencia no esta registrada y debe verificarse en el repositorio upstream antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Glow-TTS, un modelo acustico basado en normalizing flows que aprende una correspondencia biyectiva entre fonemas y espectrogramas mel. A diferencia de los modelos autorregresivos como Tacotron, Glow-TTS permite sintesis paralela, lo que reduce la latencia de generacion. La salida del modelo acustico es un espectrograma que se convierte en forma de onda mediante el vocoder HiFi-GAN (variante multi-VCTK small), descargado automaticamente por phoonnx junto con la voz.

El modelo procede del release v1.0 de Larynx de Rhasspy (en-us_ek-glow_tts), un proyecto de sintesis de voz orientado a asistentes de voz offline. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el hablante de referencia ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. El front-end de texto utiliza el fonemizador gruut a traves de la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de alimentar el modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante gruut (integrado via scriptconv).
- Generacion de espectrogramas mel con arquitectura Glow-TTS y sintesis de audio con HiFi-GAN.
- Ejecucion local en CPU mediante ONNX Runtime a traves de phoonnx.
- Integracion con el ecosistema OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx.
- Salida directa a fichero WAV mediante la API `synthesize_wav`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz offline: el modelo se integra en OVOS/Mycroft como modulo TTS, permitiendo respuestas habladas en ingles sin conexion a servicios en la nube, gracias a su ejecucion local en ONNX.
- Lectura de notificaciones y alertas: en sistemas embebidos o domoticos, el modelo puede sintetizar mensajes cortos en ingles con baja latencia al ser un modelo ligero (~0,1 GB).
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla o asistencia a personas con discapacidad visual, ejecutandose en hardware modesto.
- Pruebas y desarrollo de pipelines TTS: util como voz de referencia para validar integraciones con phoonnx y scriptconv antes de desplegar voces mas complejas.
- Generacion de audio para prototipos: creación rapida de locuciones en ingles para demos, videos internos o pruebas de usabilidad sin depender de APIs comerciales.
- Automatizacion de respuestas en kioscos o dispositivos: sintesis de mensajes predefinidos o dinamicos en ingles en entornos con recursos limitados, donde un modelo grande no seria viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de ~0,1 GB en ONNX, es probable que funcione en CPU sin GPU dedicada, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada, pero el tamano reducido sugiere que cabria en cualquier GPU moderna si se usa aceleracion ONNX.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| GlowTTS en-US ek (este modelo) | Glow-TTS + HiFi-GAN | en-US | ~0,1 GB | other (sin registrar) | ONNX |
| Piper (rhasspy) | VITS | Multiples | Variable | MIT (segun proyecto) | ONNX |
| Coqui TTS (XTTS) | VITS/flow | Multiples | Mayor | MPL/CPML | PyTorch |
| Larynx otras voces | Glow-TTS | Multiples | ~0,1 GB | other | ONNX |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. Piper es el sucesor natural de Larynx en el ecosistema Rhasspy y suele ofrecer mejor calidad con tamano similar; Coqui XTTS ofrece clonacion de voz y multilingueismo a costa de mayor tamano y requisitos.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y recomienda verificar el release upstream antes de usar el modelo, especialmente en produccion comercial.
- Solo soporta ingles estadounidense (en-US); no es multilingue.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni soporta tool calling.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o nombres propios, dependiente del fonemizador gruut.
- La calidad de sintesis depende del vocoder hifigan-multi-vctk-small y puede ser inferior a la de modelos TTS mas recientes.
- Sin datos publicados de benchmarks ni de evaluacion subjetiva (MOS) en la informacion disponible.
- El modelo tiene muy pocas descargas (87) y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- Fecha de creacion futura (2026) en los metadatos de Hugging Face, lo que puede indicar un empaquetado reciente o datos inconsistentes en la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-ek
- Upstream (Larynx v1.0, Rhasspy): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_ek-glow_tts.tar.gz
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
