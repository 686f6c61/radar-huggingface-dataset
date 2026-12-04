# Phoonnx/pockettts-en-kyutai-2026_10-18m-unicode

## Resumen

pockettts-en-kyutai-2026_10-18m-unicode es un modelo de sintesis de voz (text-to-speech) del tipo Pocket TTS, desarrollado originalmente por Kyutai (modelo `english_18m_2026-10`) y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx, una biblioteca de TTS basada en ONNX orientada a entornos Python y al asistente de voz OVOS. El modelo convierte texto en ingles en audio mediante un front end que trabaja directamente sobre los puntos de codigo Unicode del texto de entrada.

Se trata de un modelo muy pequeno (el paquete ONNX en fp32 ocupa 112,5 MB y el repositorio completo 0,2 GB), disenado para inferencia en CPU. El autor reporta un factor de tiempo real (RTF) de 2,394 y un pico de memoria de 471 MiB en un portatil con CPU de 4 hilos, lo que lo situa en la categoria de TTS ligero para despliegue en dispositivos sin GPU.

Su relevancia actual radica en que permite anadir sintesis de voz a aplicaciones locales o embebidas con un coste de recursos minimo, sin dependencia de servicios en la nube, bajo licencia CC-BY-4.0. El modelo incluye 27 voces predefinidas en ingles y se distribuye como un conjunto de grafos ONNX (codificador de texto, flow matching, decoder Mimi y encoder Mimi).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (modelo generativo de audio con flow matching y codec Mimi) |
| Parametros totales | no disponible (modelo de 18M segun el nombre `18m`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (unico formato publicado en el repo) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC-BY-4.0 (pesos); codigo de Kyutai bajo MIT |
| Formato de pesos | ONNX (`flow_lm_main.onnx`, `text_conditioner.onnx`, `flow_lm_flow.onnx`, `mimi_decoder.onnx`, `mimi_encoder.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, un sistema de sintesis de voz que combina un condicionador de texto, un modelo de flow matching para generar representaciones latentes de audio y un decoder del codec neuronal Mimi para producir la forma de onda. El paquete ONNX incluye tambien el encoder Mimi, necesario para el procesamiento de las voces de referencia. El front end de texto utiliza `UnicodeCodepointPhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en puntos de codigo Unicode como entrada del modelo.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial; la model card no detalla el proceso de entrenamiento. El modelo upstream es `kyutai/pocket-tts`, variante `english_18m_2026-10`, y los pesos del encoder Mimi provienen del bundle VelvetVoice de YatharthS (revision `926c179f`). La unica innovacion tecnica documentada es el propio diseno Pocket TTS orientado a inferencia ligera en CPU, con un RTF de 2,394 medido en 4 hilos.

## Capacidades

- Sintesis de voz a partir de texto en ingles, con salida en formato WAV.
- 27 voces predefinidas en ingles (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, daan, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Front end de texto basado en puntos de codigo Unicode, sin fonemizacion linguistica especifica.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en CPU con un pico de memoria de 471 MiB y un RTF de 2,394 en 4 hilos.
- Calidad de pronunciacion verificada con un reconocedor de voz: WER de 0,000 en la frase de comprobacion reportada por el autor.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo de TTS.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se integra mediante el plugin `ovos-tts-plugin-phoonnx` y permite que un asistente domestico sin conexion genere respuestas habladas en ingles con un consumo de memoria inferior a 500 MiB.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ejecutarse en CPU con un RTF de 2,394, puede sintetizar mensajes cortos en segundo plano sin afectar al rendimiento de la aplicacion principal.
- Sistemas embebidos y dispositivos de bajo consumo: el paquete fp32 de 112,5 MB y el pico de 471 MiB permiten desplegarlo en Raspberry Pi u otros equipos sin GPU.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de asistencia en ingles, con multiples voces para adaptar el tono al usuario.
- Prototipado rapido de interfaces conversacionales: la API de phoonnx (`TTSModelManager`, `voice.synthesize_wav`) permite integrar la sintesis en pocas lineas de Python.
- Generacion de audio para pruebas automatizadas: el WER de 0,000 reportado en la frase de comprobacion lo hace util para validar pipelines de reconocimiento de voz con audio sintetico controlado.
- Locucion de contenido en ingles para aplicaciones educativas o de aprendizaje de idiomas, seleccionando entre las 27 voces disponibles.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Factor de tiempo real (RTF) | 2,394 | Mediana de 3 ejecuciones, CPU de portatil con 4 hilos y cuota de CPU |
| Pico de memoria residente | 471 MiB | Proceso nuevo que carga la voz y pronuncia una frase 3 veces |
| Tamano del paquete ONNX (fp32) | 112,5 MB | 5 ficheros ONNX |
| Word error rate (WER) | 0,000 | Frase de comprobacion transcrita por un reconocedor de voz |

No se han publicado resultados de benchmarks comparativos (MOS, MCD u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU y no requiere GPU.
- GPU recomendadas: no disponibles; el autor no documenta ejecucion en GPU.
- Cabe en cualquier CPU moderna: pico de memoria de 471 MiB y paquete de 112,5 MB en fp32.
- Despliegue mediante phoonnx (`pip install --pre phoonnx`) en Python, o a traves del plugin `ovos-tts-plugin-phoonnx` en OVOS.
- Latencia y throughput: RTF de 2,394 en CPU de portatil con 4 hilos, es decir, la sintesis tarda aproximadamente 2,4 veces la duracion del audio generado; valores mas bajos son mas rapidos.
- No se documentan opciones de cuantizacion ni despliegue con vLLM, llama.cpp o TGI, que no son aplicables a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| pockettts-en-kyutai-2026_10-18m-unicode | 18M (segun nombre) | no disponible | en | CC-BY-4.0 | ONNX | TTS ligero para CPU, 27 voces, RTF 2,394 |
| Piper (rhasspy) | variable por voz | no aplica | multiples | MIT | ONNX | TTS ligero para CPU, muy extendido en asistentes locales |
| Coqui TTS (XTTS) | cientos de millones | no aplica | multilingue | CPML / MPL segun variante | PyTorch | Clonacion de voz, mayor coste computacional |
| Kokoro | 82M | no aplica | en y otros | Apache-2.0 | ONNX / PyTorch | TTS de alta calidad en CPU, comparable en tamano |

No se dispone de comparaciones directas de calidad (MOS) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta ningun otro idioma.
- El front end utiliza puntos de codigo Unicode en lugar de fonemizacion linguistica, lo que puede afectar a la pronunciacion de palabras irregulares o extranjeras.
- No se han publicado datos sobre sesgos de generacion (por ejemplo, sesgos de género o acento en las voces) ni evaluaciones de robustez.
- Al ser un modelo generativo de audio, existe riesgo de artefactos o pronunciaciones incorrectas en textos fuera de dominio; el WER de 0,000 corresponde unicamente a una frase de comprobacion.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero exige mantener los creditos a Kyutai, YatharthS y Phoonnx; el codigo de Kyutai es MIT.
- El paquete solo se distribuye en fp32; no hay versiones cuantizadas publicadas en el repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se documentan limitaciones de longitud de texto de entrada ni el comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-en-kyutai-2026_10-18m-unicode
- Modelo upstream de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Coleccion Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
- Bundle VelvetVoice de YatharthS: https://huggingface.co/YatharthS/VelvetVoice/tree/926c179f
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Scripts de conversion ONNX: https://github.com/TigreGotico/phoonnx/tree/dev/scripts/conversion/pockettts
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
