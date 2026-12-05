# Phoonnx/pocket-tts-german

## Resumen

Phoonnx/pocket-tts-german es un modelo de sintesis de voz (text-to-speech) en aleman, empaquetado en formato ONNX para su uso con la libreria phoonnx. El modelo original procede de Kyutai (la familia Pocket TTS, rama `languages/german`), y esta version ha sido convertida a ONNX por KevinAHM y distribuida por Phoonnx junto con un conjunto de 26 voces predefinidas identificadas por nombre.

El modelo resuelve el problema de generar audio hablado en aleman a partir de texto en Unicode, con un enfoque orientado a eficiencia: el paquete completo en fp32 ocupa 439,5 MB y en int8 apenas 165,1 MB, con un factor de tiempo real (RTF) de 0,337 y 0,198 respectivamente sobre una CPU AMD Ryzen 5 7600 con 4 hilos. Esto lo hace apto para despliegue en entornos sin GPU, como asistentes de voz locales o sistemas embebidos.

Es relevante ahora porque demuestra que la sintesis neuronal de calidad puede ejecutarse en CPU con latencia inferior al tiempo real y con un consumo de memoria pico por debajo de 1 GiB, lo que habilita su integracion en frameworks de asistentes como OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), compuesta por `flow_lm_main`, `text_conditioner`, `flow_lm_flow`, `mimi_decoder` y `mimi_encoder` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (esta ultima con `text_conditioner` y `mimi_encoder` en fp32) |
| Idiomas soportados | aleman (`de`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`.onnx`) |
| Tamano del paquete | 439,5 MB (fp32) / 165,1 MB (int8) |
| Memoria pico | 899 MiB (fp32) / 630 MiB (int8) |
| Factor de tiempo real | 0,337 (fp32) / 0,198 (int8) |
| Entrada de texto | puntos de codigo Unicode del texto |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, un sistema de sintesis neuronal que combina un modelo de flujo (`flow_lm_main` y `flow_lm_flow`) con un codificador y decodificador de audio basados en Mimi (`mimi_encoder`, `mimi_decoder`) y un acondicionador de texto (`text_conditioner`). La entrada de texto se procesa mediante `UnicodeCodepointPhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en puntos de codigo Unicode antes de alimentar el modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a ONNX procede del repositorio `KevinAHM/pocket-tts-onnx/onnx/german`, y la version int8 mantiene dos componentes en fp32 para preservar la calidad. El autor reporta una verificacion de la voz int8 frente a la fp32 mediante un reconocedor de voz: la tasa de error de palabra (WER) fue de 0,195 para int8 frente a 0,220 y 0,220 en dos ejecuciones fp32, lo que sugiere que la cuantizacion no degrada la inteligibilidad en las cinco frases de comprobacion.

## Capacidades

- Sintesis de voz en aleman a partir de texto Unicode.
- Generacion de audio en formato WAV mediante `synthesize_wav`.
- 26 voces predefinidas identificadas por nombre (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Inferencia en CPU con RTF inferior a 1 (mas rapido que el tiempo real).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Soporte de cuantizacion int8 para reducir memoria y latencia.
- No dispone de tool calling, agentes, vision ni audio de entrada; es exclusivamente text-to-speech.

## Casos de uso

- Asistentes de voz locales en aleman: el modelo puede ejecutarse en CPU con 630 MiB de memoria pico en int8, lo que permite integrarlo en dispositivos sin GPU como Raspberry Pi o mini-PC para respuestas habladas en un asistente domestico.
- Lectura de notificaciones y alertas: con un RTF de 0,198 en int8, puede sintetizar mensajes cortos en tiempo real para sistemas de monitorizacion o domotica que necesiten avisos hablados en aleman.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de lectura de pantalla, aprovechando el bajo consumo de memoria y la posibilidad de empaquetar el modelo en una aplicacion de escritorio.
- Integracion en OVOS: seleccionando la voz `pockettts/de/alba` en `mycroft.conf`, el modelo se usa como modulo TTS dentro de un asistente de voz open source ya existente.
- Generacion de audiolibros o contenido narrado por lotes: el bajo RTF permite procesar grandes volumenes de texto en CPU sin necesidad de GPU, con varias voces disponibles para distintos personajes.
- Pruebas de sintesis en pipelines de CI: al ser un paquete ONNX pequeno (165 MB en int8), puede incluirse en entornos de integracion continua para validar la generacion de audio en pruebas automatizadas.
- Prototipado de interfaces conversacionales en aleman: desarrolladores que necesiten un TTS ligero para maquetas o demos pueden cargarlo con `TTSModelManager` y generar audio sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, MCD, etc.) en la informacion disponible. El autor unicamente reporta metricas de eficiencia y una comprobacion de inteligibilidad:

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano del paquete | 439,5 MB | 165,1 MB |
| Memoria pico | 899 MiB | 630 MiB |
| Factor de tiempo real (RTF) | 0,337 | 0,198 |
| WER (5 frases de comprobacion) | 0,220 / 0,220 | 0,195 |

Las mediciones se realizaron en una CPU AMD Ryzen 5 7600 con 4 hilos; la memoria pico corresponde al proceso que carga la voz y sintetiza una frase, y el RTF es la mediana de 3 ejecuciones.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU.
- Memoria RAM: aproximadamente 899 MiB en fp32 y 630 MiB en int8 como pico del proceso.
- GPU: no se requieren; no se documenta soporte GPU en la informacion disponible.
- CPU de referencia: AMD Ryzen 5 7600 con 4 hilos (RTF 0,337 en fp32 y 0,198 en int8).
- Cabe en cualquier equipo de consumo con al menos 1 GiB de RAM libre; no necesita GPU dedicada.
- Despliegue: libreria phoonnx (`pip install --pre phoonnx`) y plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: RTF inferior a 1 en ambos formatos, es decir, sintetiza mas rapido que el tiempo real en la CPU de referencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la familia Pocket TTS de Kyutai incluye variantes por idioma empaquetadas en la misma coleccion de Phoonnx, y el modelo se posiciona frente a otros TTS neuronales ligeros por su formato ONNX y su ejecucion en CPU, pero no se aportan numeros comparativos.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/pocket-tts-german | no disponible | no disponible | CC-BY-4.0 | ONNX | Hugging Face |
| Otras variantes Pocket TTS (coleccion Phoonnx) | no disponible | no disponible | CC-BY-4.0 | ONNX | Hugging Face |
| Alternativas TTS neuronales ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta aleman (`de`); no se documentan otros idiomas.
- Es un modelo exclusivamente text-to-speech: no genera texto, no razona, no soporta tool calling ni agentes.
- No se dispone de informacion sobre sesgos en las voces o en el estilo de habla; al estar entrenado con datos no documentados, puede reproducir sesgos presentes en el corpus original.
- Riesgo de errores de pronunciacion en palabras extranas, nombres propios o siglas, ya que la entrada se procesa como puntos de codigo Unicode sin un fonemizador especifico de aleman.
- La licencia CC-BY-4.0 exige atribucion al autor original (Kyutai) y permite uso comercial, pero conviene revisar los terminos de la model card upstream para confirmar obligaciones adicionales.
- La calidad de la voz int8 se valido solo con cinco frases y un reconocedor automatico; no hay evaluacion perceptual (MOS) publicada.
- El paquete depende de la libreria phoonnx y de scriptconv; cambios en estas dependencias pueden afectar a la compatibilidad.
- No se documentan limitaciones de longitud de texto de entrada; el rendimiento en textos muy largos no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pocket-tts-german
- Modelo upstream de Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/german
- Conversion ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/german
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
