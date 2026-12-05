# Phoonnx/matcha-ca-multispeaker_hifigan

## Resumen

matcha-ca-multispeaker_hifigan es un modelo de sintesis de voz (text-to-speech) para catalan, empaquetado en formato ONNX por Phoonnx a partir del modelo original matxa-tts-cat-multispeaker desarrollado por el Projecte AINA. El modelo emplea la arquitectura Matcha-TTS, un modelo de difusion condicionada por texto basado en flow matching, y va acompanado de un vocoder HiFi-GAN fusionado que convierte los espectrogramas generados en forma de onda de audio. El resultado es un sistema TTS completo, multispeaker (varias voces en un mismo modelo), que acepta texto en catalan y produce audio de forma local sin dependencias de servicios en la nube.

La relevancia de este empaquetado reside en su orientacion practica: Phoonnx convierte el modelo original en artefactos ONNX ejecutables con la libreria phoonnx, lo que permite su despliegue en entornos Python y en el asistente de voz OpenVoiceOS (OVOS) mediante el plugin ovos-tts-plugin-phoonnx. El front-end de texto se delega a la libreria scriptconv, que normaliza el texto y lo fonemiza con espeak-ng (fonemas en alfabeto IPA), de modo que el modelo recibe una representacion fonetica estable en lugar de caracteres crudos.

Se trata de un modelo especializado y de alcance acotado: un unico idioma (catalan), sin capacidades de generacion de texto ni razonamiento, con un repositorio de apenas 0,1 GB y una licencia GPL-3.0 que condiciona su uso comercial. Es adecuado para integrar sintesis de voz catalana en aplicaciones de codigo abierto, prototipos y sistemas de asistencia por voz, no para tareas generales de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (difusion por flow matching) con vocoder HiFi-GAN fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | catalan (ca) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng, alfabeto IPA |
| Voces | multispeaker (varias voces en un mismo modelo) |
| Tamano del repositorio | 0,1 GB |
| Libreria de ejecucion | phoonnx (Python) / plugin OVOS |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un esquema de sintesis neuronal no autoregresivo que modela la generacion de espectrogramas mel como un problema de flow matching (una variante de modelos de difusion con trayectorias rectas), condicionado por la secuencia de fonemas de entrada. Frente a los TTS autoregresivos clasicos, este enfoque permite una sintesis rapida y paralela, adecuada para inferencia en tiempo real o casi real. El vocoder asociado es un HiFi-GAN fusionado en el paquete, encargado de transformar el espectrograma en audio de forma de onda.

El empaquetado de Phoonnx convierte los pesos del modelo original de Projecte AINA a ONNX y anade el front-end de texto: scriptconv normaliza el texto catalan y lo convierte a fonemas IPA mediante el fonemizador espeak-ng (clase EspeakPhonemizer de scriptconv_copyleft.phonemizers.mul). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial; esos detalles corresponden al modelo original de Projecte AINA y no se recogen en la informacion disponible.

## Capacidades

- Sintesis de voz (text-to-speech) en catalan a partir de texto plano.
- Soporte multispeaker: multiples voces dentro de un mismo modelo.
- Fonemizacion mediante espeak-ng con salida en alfabeto IPA, lo que aporta una representacion fonetica consistente.
- Generacion de audio en formato WAV mediante la API synthesize_wav de phoonnx.
- Integracion con OpenVoiceOS (OVOS) a traves del plugin ovos-tts-plugin-phoonnx.
- Ejecucion local en ONNX, sin llamadas a servicios externos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es un modelo de lenguaje: no genera texto ni responde a instrucciones.

## Casos de uso

- Asistentes de voz en catalan sobre OpenVoiceOS: el modelo se configura como modulo TTS en mycroft.conf y permite que el asistente responda hablando en catalan de forma local, sin depender de APIs de terceros.
- Lectura de articulos y documentos: integrado en un pipeline que extrae texto y lo pasa a synthesize_wav, permite generar audiolibros o versiones habladas de contenido catalan con varias voces segun el tipo de seccion.
- Accesibilidad para personas con discapacidad visual: conversion de contenido web o de aplicaciones a voz catalana, ejecutandose en el propio dispositivo y evitando el envio de texto a servidores externos.
- Sistemas de megafonia y avisos automatizados: generacion de anuncios pregrabados o dinamicos en catalan (transporte, aeropuertos, comercios) con voces multiples para distintos contextos.
- Prototipado de interfaces conversacionales: su tamano reducido (0,1 GB) y su formato ONNX permiten iterar rapidamente en el desarrollo de productos de voz en catalan antes de escalar a soluciones comerciales.
- Aprendizaje de idioma y pronunciacion: la salida fonetica IPA y la sintesis permiten construir herramientas de practica de pronunciacion catalana con retroalimentacion auditiva.
- Investigacion en TTS: como referencia reproducible de Matcha-TTS en catalan para experimentos de comparacion de arquitecturas o de vocoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza del modelo (TTS con vocoder HiFi-GAN), la huella de memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; cualquier GPU moderna con soporte ONNX Runtime deberia ser suficiente. Para produccion con alta concurrencia, se puede considerar A100 o H100, aunque el modelo no las requiere.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores; tambien es viable la ejecucion en CPU para cargas moderadas.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OpenVoiceOS y, en general, cualquier runtime compatible con ONNX (ONNX Runtime). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Voces | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/matcha-ca-multispeaker_hifigan | Catalan | Matcha-TTS + HiFi-GAN | Multispeaker | GPL-3.0 | ONNX |
| projecte-aina/matxa-tts-cat-multispeaker | Catalan | Matcha-TTS + HiFi-GAN | Multispeaker | GPL-3.0 | Pesos originales (no ONNX) |
| Otros TTS catalanes de Projecte AINA | Catalan | Varias (no detalladas) | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original del que deriva este empaquetado; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft, lo que puede condicionar la distribucion de productos derivados.
- Unicamente soporta catalan; no es multilingue.
- Depende de espeak-ng para la fonemizacion; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o con grafias ambiguas, derivado del front-end de fonemas.
- No es un modelo de lenguaje: no razona, no responde preguntas ni ejecuta herramientas.
- No se dispone de informacion sobre sesgos de las voces, calidad en dominios especificos ni evaluaciones formales de naturalidad.
- El repositorio tiene pocas descargas (118) y ningun like, lo que sugiere una validacion comunitaria limitada.
- Al ser un empaquetado ONNX, la fidelidad respecto al modelo original depende del proceso de conversion; no se documentan pruebas de equivalencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-ca-multispeaker_hifigan
- Modelo original: https://huggingface.co/projecte-aina/matxa-tts-cat-multispeaker
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
