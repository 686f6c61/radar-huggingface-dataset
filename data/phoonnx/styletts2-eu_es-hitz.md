# Phoonnx/styletts2-eu_es-hitz

## Resumen

styletts2-eu_es-hitz es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por el centro HiTZ (Universidad del Pais Vasco) y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en euskera (variante eu-ES) en audio, partiendo de fonemas IPA generados por el fonemizador AhoTTS. Se trata de un modelo especializado en una unica lengua, no multilingue, orientado a la sintesis de voz de calidad en euskera.

El modelo resuelve la necesidad de sintesis de voz en euskera dentro de ecosistemas de asistentes de voz open source, en particular OVOS (Open Voice OS), donde se integra mediante el plugin ovos-tts-plugin-phoonnx. Al estar empaquetado en ONNX y con un tamano de repositorio de 0,3 GB, esta pensado para inferencia ligera y despliegue en entornos con recursos limitados, sin necesidad de GPU dedicada.

Su relevancia actual radica en que cubre un idioma con escasa representacion en el ecosistema TTS open source, con licencia Apache-2.0 que permite uso comercial, y con una integracion directa en pipelines de asistentes de voz. El autor del empaquetado es Phoonnx, mientras que el modelo original procede de HiTZ/StyleTTS2-eu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |
| Entrada de texto | fonemas ahotts en alfabeto IPA |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS2, una arquitectura de sintesis de voz que combina un generador acustico con un discriminador de estilo y que emplea representaciones de estilo para controlar prosodia y timbre. StyleTTS2 se caracteriza por usar un enfoque de difusion estilistica y un entrenamiento adversario con multiples discriminadores, lo que permite generar voz natural con control de estilo. El modelo original fue entrenado por HiTZ Center para euskera; los detalles concretos sobre el numero de horas de audio, la composicion del dataset y si se aplico RLHF o DPO no estan disponibles en la informacion proporcionada.

El empaquetado de Phoonnx convierte el modelo a ONNX para inferencia en Python y en OVOS. La entrada de texto no es texto crudo, sino fonemas generados por el fonemizador AhoTTS (AhoTTSPhonemizer del paquete scriptconv_copyleft.phonemizers.eu), que normaliza el texto y lo convierte al alfabeto IPA. Esta cadena de procesamiento (scriptconv -> fonemas ahotts -> StyleTTS2 ONNX) es la innovacion practica del empaquetado: abstrae al usuario de la conversion fonetica y permite sintetizar directamente desde texto en euskera.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en euskera (eu-ES).
- Generacion de audio WAV mediante la API de phoonnx (`synthesize_wav`).
- Conversion texto a fonemas IPA mediante el fonemizador AhoTTS integrado en scriptconv.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Dos voces empaquetadas: `hitz/eu-antton` y `hitz/eu-maider`.
- Inferencia en ONNX, apta para CPU y entornos sin GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision ni audio de entrada; solo genera audio de salida.
- Capacidad multilingue: no, unicamente euskera.

## Casos de uso

- Asistentes de voz en euskera con OVOS: el modelo se integra como modulo TTS en `mycroft.conf` mediante el plugin ovos-tts-plugin-phoonnx, permitiendo que un asistente domestico responda en euskera con las voces `hitz/eu-antton` o `hitz/eu-maider`.
- Lectura de contenido en euskera: conversion de articulos, noticias o documentacion a audio para accesibilidad o consumo pasivo, usando la API de phoonnx para generar WAV por frase.
- Sistemas de navegacion o avisos por voz en euskera: sintesis de instrucciones cortas en aplicaciones de transporte o industria, donde la latencia de un modelo ONNX de 0,3 GB es adecuada para respuestas en tiempo real en CPU.
- Prototipado de interfaces de voz: desarrolladores que necesitan una voz en euskera para pruebas de usabilidad o demos sin depender de servicios en la nube, gracias a la licencia Apache-2.0 y al despliegue local.
- Generacion de audiolibros o podcasts en euskera: sintesis por lotes de textos largos divididos en frases, con las dos voces disponibles para alternar narradores.
- Investigacion en TTS para lenguas minoritarias: uso del modelo como linea base o componente en experimentos de sintesis en euskera, al ser un modelo open source con pesos ONNX y licencia permisiva.
- Integracion en pipelines de CI/CD para pruebas de regresion de audio: generacion automatizada de muestras de voz para verificar que las actualizaciones de scriptconv o phoonnx no degradan la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,3 GB, es probable que funcione en CPU sin GPU dedicada, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado; el tamano del repositorio (0,3 GB) sugiere que si, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| styletts2-eu_es-hitz (este modelo) | StyleTTS2 | eu-ES | Apache-2.0 | ONNX | no aplica | Hugging Face, phoonnx |
| HiTZ/StyleTTS2-eu | StyleTTS2 | eu | Apache-2.0 | no disponible | no aplica | Hugging Face |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | varios | variable | ONNX | no aplica | Hugging Face (coleccion Phoonnx) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza euskera (eu-ES); no admite otros idiomas.
- Depende de un front-end fonetico especifico (AhoTTS via scriptconv); errores en la normalizacion o fonemizacion degradan la calidad del audio.
- No hay datos publicados sobre sesgos, calidad percibida ni evaluaciones MOS en la informacion disponible.
- Riesgo de alucinacion acustica: como todo TTS, puede generar prosodia o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento o en prestamos linguisticos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo upstream (HiTZ/StyleTTS2-eu) debe verificarse por separado; la model card indica que el upstream declara Apache-2.0.
- El empaquetado es de tipo "pre" (`pip install --pre phoonnx`), lo que indica que la libreria puede no ser estable para produccion.
- Tamano de repo pequeno (0,3 GB) y solo 138 descargas: ecosistema y validacion comunitaria limitados.
- No apto para tareas de NLP (razonamiento, codigo, etc.); es exclusivamente un modelo de sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-eu_es-hitz
- Modelo upstream: https://huggingface.co/HiTZ/StyleTTS2-eu
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
