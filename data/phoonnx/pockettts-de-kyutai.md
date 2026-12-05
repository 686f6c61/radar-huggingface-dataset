# Phoonnx/pockettts-de-kyutai

## Resumen

pockettts-de-kyutai es un modelo de sintesis de voz (text-to-speech) en aleman derivado de Pocket TTS de Kyutai, empaquetado en formato ONNX por el usuario Phoonnx para su uso con la libreria phoonnx. El modelo original procede del repositorio kyutai/pocket-tts, en su rama de lengua alemana, y la conversion a ONNX la realizo KevinAHM. Esta ficha describe el paquete listo para inferencia con phoonnx, no el modelo de investigacion original.

El modelo resuelve la generacion de audio hablado en aleman a partir de texto Unicode, con un enfoque de bajo consumo de recursos: el paquete completo pesa 439,5 MB en fp32 y 165,1 MB en int8, con un pico de memoria de 899 MiB y 630 MiB respectivamente. Esto lo hace viable en CPU sin GPU dedicada, con un factor de tiempo real (RTF) de 0,337 en fp32 y 0,198 en int8 medido en un AMD Ryzen 5 7600 con 4 hilos.

La relevancia actual radica en su integracion con el ecosistema OVOS: phoonnx instala el plugin ovos-tts-plugin-phoonnx, lo que permite usar el modelo como motor de voz en asistentes de codigo abierto. La licencia es CC-BY-4.0, lo que facilita su uso comercial con atribucion. El modelo incluye 26 voces predefinidas en aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (modelo de sintesis de voz de Kyutai) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder, mimi_encoder) |

## Arquitectura y entrenamiento

Pocket TTS es la arquitectura de sintesis de voz desarrollada por Kyutai. El paquete incluye cinco componentes ONNX: flow_lm_main.onnx (modelo de lenguaje de flujo principal), text_conditioner.onnx (acondicionamiento del texto), flow_lm_flow.onnx (modelo de flujo), mimi_decoder.onnx (decodificador de audio Mimi) y mimi_encoder.onnx (codificador Mimi). La entrada de texto se realiza mediante puntos de codigo Unicode del texto, procesados por el fonemizador UnicodeCodepointPhonemizer de la libreria scriptconv.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La conversion a ONNX la realizo KevinAHM a partir de la version original de Kyutai. La cuantizacion int8 procede de la publicacion original, manteniendo text_conditioner.onnx y mimi_encoder.onnx en fp32, igual que la version fp32 de phoonnx.

## Capacidades

- Sintesis de voz en aleman a partir de texto, con salida en formato WAV.
- 26 voces predefinidas en aleman: alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell y vera.
- Procesamiento de texto mediante normalizacion y fonemizacion con scriptconv (fonemizador basado en puntos de codigo Unicode).
- Ejecucion en CPU sin GPU, con un factor de tiempo real inferior a 1 (mas rapido que el tiempo real).
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- No se mencionan capacidades de clonacion de voz, control de emocion, multilenguaje ni tool calling.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como motor TTS mediante el plugin ovos-tts-plugin-phoonnx, configurandose en mycroft.conf con la voz deseada (por ejemplo, pockettts/de/alba). Es adecuado por su bajo consumo de memoria y su RTF inferior a 1 en CPU.
- Lectura de textos en aleman en aplicaciones de escritorio: con 165,1 MB en int8 y 630 MiB de pico de memoria, puede ejecutarse en equipos sin GPU, sintetizando frases en un WAV mediante la API de phoonnx.
- Sistemas de respuesta por voz en kioscos o terminales de bajo coste: la version int8 permite ejecucion en CPU con un RTF de 0,198, lo que deja margen para otras tareas en el mismo equipo.
- Generacion de audiolibros o contenido narrado en aleman: las 26 voces permiten alternar narradores o asignar voces distintas a personajes, con un coste de almacenamiento reducido (439,5 MB en fp32).
- Prototipado de interfaces conversacionales: la instalacion via pip install --pre phoonnx y la API TTSModelManager simplifican la integracion en entornos Python para pruebas rapidas.
- Accesibilidad: conversion de texto a voz en aleman para lectores de pantalla o aplicaciones de asistencia, con la ventaja de que el modelo cabe en memoria en equipos modestos.
- Integracion en pipelines de generacion de audio por lotes: el factor de tiempo real inferior a 1 permite sintetizar lotes de frases en menos tiempo del que dura el audio resultante, en CPU con 4 hilos.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de archivos | 439,5 MB | 165,1 MB |
| Pico de memoria | 899 MiB | 630 MiB |
| Factor de tiempo real (RTF) | 0,337 | 0,198 |
| Tasa de error de palabra (WER) en 5 frases de prueba | 0,220 y 0,220 (dos ejecuciones) | 0,195 |

Las mediciones se realizaron en un AMD Ryzen 5 7600 con 4 hilos. El RTF es la mediana de 3 ejecuciones y un valor menor indica mayor velocidad. El WER se obtuvo con un reconocedor de voz sobre 5 frases de comprobacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo esta disenado para CPU. Pico de memoria RAM de 899 MiB en fp32 y 630 MiB en int8.
- GPU recomendadas: no se especifican; el modelo se ejecuta en CPU. No se dispone de datos de rendimiento en GPU.
- Cabe en cualquier equipo de consumo con al menos 1 GB de RAM libre para fp32 y 700 MB para int8.
- Opciones de despliegue: phoonnx (Python) y OVOS mediante ovos-tts-plugin-phoonnx. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo TTS.
- Latencia y throughput: RTF de 0,337 en fp32 y 0,198 en int8 en un AMD Ryzen 5 7600 con 4 hilos, lo que implica sintesis mas rapida que el tiempo real.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de TTS en aleman (parametros, contexto, rendimiento, licencia y disponibilidad). No disponible.

## Limitaciones y advertencias

- Solo soporta aleman; no se ha validado para otros idiomas.
- La calidad de sintesis se ha evaluado unicamente con 5 frases de comprobacion mediante un reconocedor de voz (WER de 0,195 en int8 y 0,220 en fp32); no hay evaluaciones exhaustivas de naturalidad o prosodia.
- No se dispone de informacion sobre sesgos en las voces o en el texto de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede haber errores de pronunciacion o entonacion en textos complejos, siglas o numeros.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor original (Kyutai) y respetar los terminos de la licencia.
- El modelo depende de la libreria phoonnx en version preliminar (pip install --pre phoonnx), lo que implica posible inestabilidad de la API.
- La fecha de creacion indicada (2026-11-14) es posterior a la fecha actual; conviene verificar la vigencia del repositorio.
- No se documentan limitaciones de longitud de texto de entrada; el uso con parrafos largos requerira segmentacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-de-kyutai
- Modelo original de Kyutai (aleman): https://huggingface.co/kyutai/pocket-tts/tree/main/languages/german
- Conversion ONNX de KevinAHM: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/german
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS para phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
