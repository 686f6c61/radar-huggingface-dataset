# Phoonnx/pockettts-en-kyutai-2026_04-unicode

## Resumen

pockettts-en-kyutai-2026_04-unicode es un modelo de sintesis de voz (text-to-speech) del sistema Pocket TTS desarrollado por Kyutai, empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en ingles (variantes en, en-CA y en-US) en audio, tomando como entrada los puntos de codigo Unicode del texto en lugar de una representacion fonetica intermedia. Esta orientado a sintesis local de baja latencia en CPU, sin necesidad de GPU.

El paquete incluye cinco componentes ONNX: el modelo de flujo principal (flow_lm_main), el acondicionador de texto (text_conditioner), el modulo de flujo (flow_lm_flow) y el codificador/decodificador Mimi (mimi_encoder y mimi_decoder). En fp32 ocupa 439,5 MB con un pico de memoria de 918 MiB y un factor de tiempo real de 0,314; en int8 baja a 165,1 MB y 627 MiB con un factor de 0,203, medido en un AMD Ryzen 5 7600 con 4 hilos.

Su relevancia practica esta en que ofrece TTS neuronal de calidad verificada (word error rate de 0,000 en las cinco frases de comprobacion con int8) en un paquete pequeno y ejecutable en CPU, lo que lo hace adecuado para asistentes de voz embebidos, sistemas OVOS/Mycroft y despliegues sin acelerador. Incluye 26 voces predefinidas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (flow matching con codec Mimi) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase) |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | en, en-CA, en-US |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (flow_lm_main.onnx, text_conditioner.onnx, flow_lm_flow.onnx, mimi_decoder.onnx, mimi_encoder.onnx; variantes _int8) |

## Arquitectura y entrenamiento

Pocket TTS es una arquitectura de sintesis neuronal que combina un modelo de flujo (flow matching) para generar representaciones latentes de audio con el codec neuronal Mimi, que actua como codificador y decodificador de audio. La inferencia se reparte en cinco grafos ONNX especializados: el modelo principal de flujo, el acondicionador de texto, el modulo de flujo y los componentes Mimi de codificacion y decodificacion. El front-end de texto no usa fonemizacion linguistica clasica: phoonnx pasa el texto por la libreria scriptconv, que aplica `UnicodeCodepointPhonemizer` y entrega al modelo los puntos de codigo Unicode directamente.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La conversion a ONNX procede del repositorio KevinAHM/pocket-tts-onnx y los ficheros int8 provienen del release upstream; en la variante int8 se mantienen `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32. La validacion de la cuantizacion se hizo comparando la voz int8 con la fp32 mediante un reconocedor de voz sobre cinco frases de comprobacion.

## Capacidades

- Sintesis de voz a partir de texto en ingles (en, en-CA, en-US).
- Entrada directa por puntos de codigo Unicode, sin fonemizacion intermedia.
- 26 voces predefinidas en ingles (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Ejecucion en CPU con inferencia ONNX; factor de tiempo real inferior a 1 (sintesis mas rapida que la reproduccion).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Salida a fichero WAV mediante `voice.synthesize_wav`.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y sintetizar respuestas en local sin depender de servicios en la nube, con un pico de memoria de 627 MiB en int8.
- Sintesis en dispositivos sin GPU: con factor de tiempo real de 0,203 en int8 sobre un Ryzen 5 7600 de 4 hilos, cabe en mini-PC, Raspberry Pi de gama alta o portatiles modestos.
- Generacion de avisos y notificaciones habladas: el modelo sintetiza frases cortas con baja latencia, adecuado para sistemas de megafonia, domotica o senalizacion de transporte.
- Lectura de contenido en ingles para accesibilidad: conversion de articulos o mensajes a audio WAV mediante `synthesize_wav`, con 26 voces para ajustar el timbre al usuario.
- Pruebas automatizadas de pipelines de voz: el WER de 0,000 en las frases de comprobacion lo hace util como referencia en tests de regresion de sistemas ASR/TTS.
- Prototipado rapido de interfaces conversacionales: instalacion con `pip install --pre phoonnx` y carga de la voz en pocas lineas de Python, sin infraestructura de GPU.
- Generacion de doblaje o locucion de bajo coste en ingles: la licencia cc-by-4.0 permite uso comercial con atribucion, y el tamano de 165 MB en int8 facilita el despliegue en contenedores.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 439,5 MB | 165,1 MB |
| Pico de memoria | 918 MiB | 627 MiB |
| Factor de tiempo real (mediana de 3 ejecuciones) | 0,314 | 0,203 |
| Word error rate (5 frases de comprobacion) | 0,000 y 0,016 (dos ejecuciones) | 0,000 |

Medido en AMD Ryzen 5 7600 con 4 hilos. El factor de tiempo real es el tiempo de sintesis dividido por la duracion del audio; un valor menor indica mayor velocidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU mediante ONNX Runtime.
- Memoria RAM: pico de 918 MiB en fp32 y 627 MiB en int8 al cargar la voz y sintetizar una frase.
- CPU: medido en AMD Ryzen 5 7600 con 4 hilos; se recomienda al menos 4 hilos para mantener el factor de tiempo real por debajo de 1.
- GPU: no es necesaria; no se documenta soporte de aceleracion por GPU en la informacion disponible.
- Cabe en cualquier equipo de consumo con al menos 1 GB de RAM libre.
- Despliegue: libreria phoonnx (Python) o plugin `ovos-tts-plugin-phoonnx` para OVOS; los grafos ONNX son ejecutables con ONNX Runtime.
- Latencia y throughput: factor de tiempo real de 0,314 en fp32 y 0,203 en int8, es decir, entre 3 y 5 veces mas rapido que la reproduccion en tiempo real en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|
| pockettts-en-kyutai-2026_04-unicode | TTS flow matching + Mimi | 165-440 MB | en (3 variantes) | cc-by-4.0 | CPU via ONNX |
| Otras voces de la coleccion Pocket TTS (Phoonnx) | TTS flow matching + Mimi | similar | segun idioma | cc-by-4.0 | CPU via ONNX |
| Modelos TTS neuronales de gran tamano (p. ej. basados en difusion o LLM) | TTS neuronal | varios GB | multilingue | variable | GPU recomendada |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos competidores para una comparacion cuantitativa; los datos de la tabla de modelos alternativos son genericos y no verificados en esta busqueda.

## Limitaciones y advertencias

- Solo sintetiza ingles (en, en-CA, en-US); no soporta castellano ni otros idiomas.
- La entrada se procesa por puntos de codigo Unicode, sin fonemizacion linguistica; puede afectar a la pronunciacion de siglas, numeros o palabras extranjeras.
- No hay datos publicados sobre sesgos de voz (genero, acento, edad) ni sobre robustez ante texto ruidoso.
- Riesgo de artefactos o pronunciacion incorrecta en textos fuera de dominio; la validacion documentada se limita a cinco frases de comprobacion.
- La licencia cc-by-4.0 permite uso comercial pero exige atribucion; hay que revisar los terminos del modelo upstream de Kyutai.
- El paquete esta marcado como pre-release (`pip install --pre phoonnx`) y la libreria puede cambiar de API.
- No se documentan limites de longitud de texto por peticion; conviene sintetizar por frases.
- La cuantizacion int8 mantiene dos componentes en fp32, por lo que el ahorro de memoria es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-en-kyutai-2026_04-unicode
- Modelo upstream de Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/english_2026-04
- Conversion ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/english_2026-04
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS empaquetada para phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
