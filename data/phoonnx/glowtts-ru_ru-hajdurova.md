# Phoonnx/glowtts-ru_ru-hajdurova

## Resumen

Glow-TTS-ru_ru-hajdurova es un modelo de sintesis de voz (text-to-speech) en ruso que implementa la arquitectura Glow-TTS original de Kim et al. (2020), empaquetado en formato ONNX por el proyecto Phoonnx para su uso en Python y en el asistente de voz OVOS. El modelo procede de la coleccion Larynx de Rhasspy (version 1.0), un conjunto de voces TTS entrenadas para asistentes de voz offline, y ha sido reconvertido a ONNX para su ejecucion en la libreria phoonnx.

El modelo genera espectrogramas a partir de fonemas IPA producidos por el fonemizador gruut, y delega la sintesis de audio final en el vocoder HiFi-GAN multi-VCTK small, que se descarga de forma conjunta con la voz. La voz concreta corresponde al hablante "hajdurova" del conjunto de datos ruso, y el identificador interno que utiliza phoonnx es `larynx/ru-ru-hajdurova-glow_tts`.

Se trata de un modelo de proposito especifico y tamano reducido (el repositorio ocupa aproximadamente 0,1 GB), orientado a sintesis de voz en ruso para aplicaciones de asistencia vocal offline, no a generacion de texto ni a tareas generales de lenguaje. Su relevancia actual reside en su integracion con el ecosistema OVOS y en la posibilidad de ejecutar TTS en CPU sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo de sintesis acustica basado en flujo normalizante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy) |
| Formato de pesos | ONNX |
| Vocoder | HiFi-GAN multi-VCTK small (Phoonnx/hifigan-multi-vctk-small) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | aproximadamente 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica generativo que emplea flujos normalizantes para modelar la distribucion condicional de espectrogramas mel dado un texto de entrada. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS utiliza un mecanismo de alineamiento monotono y decodificacion en paralelo, lo que reduce la latencia de sintesis. La arquitectura combina un encoder de texto, un bloque de flujo invertible y un mecanismo de busqueda de alineamiento monotono (MAS) durante el entrenamiento.

El modelo fue entrenado originalmente por Rhasspy como parte de la coleccion Larynx v1.0, orientada a voces de alta calidad para asistentes de voz offline. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo TTS). La innovacion principal de este empaquetado es la conversion a ONNX y la integracion con el fonemizador gruut y el vocoder HiFi-GAN, lo que permite inferencia en CPU dentro de phoonnx y OVOS.

## Capacidades

- Sintesis de voz (text-to-speech) en ruso a partir de texto escrito.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut (scriptconv).
- Generacion de espectrogramas mel que se convierten en audio mediante el vocoder HiFi-GAN multi-VCTK small.
- Ejecucion offline en CPU mediante ONNX Runtime.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Salida de audio en formato WAV.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente al ruso (ru-RU).

## Casos de uso

- Asistentes de voz offline en ruso: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas sin conexion a servicios en la nube, lo que es adecuado para dispositivos con requisitos de privacidad.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: la sintesis en CPU y el tamano reducido (0,1 GB) permiten generar avisos hablados en tiempo real en equipos sin GPU.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en ruso para lectores de pantalla y sistemas de asistencia, gracias a la salida WAV directa.
- Sistemas de megafonia y anuncios automatizados: generacion de locuciones en ruso para aeropuertos, estaciones o comercios, con la posibilidad de pregenerar audio por lotes.
- Prototipado de interfaces conversacionales en ruso: el modelo sirve para validar flujos de voz en fases tempranas de desarrollo sin incurrir en costes de API de TTS comercial.
- Educacion de idiomas: generacion de pronunciaciones en ruso a partir de texto para materiales de aprendizaje, aprovechando la entrada basada en fonemas IPA.
- Investigacion en TTS: el modelo sirve como referencia reproducible de Glow-TTS en ONNX para comparar con otras arquitecturas de sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de aproximadamente 0,1 GB, es probable que la inferencia se realice en CPU, pero no se confirman requisitos de memoria.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: no confirmado, aunque el tamano reducido del repositorio sugiere que si, si bien no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| Glow-TTS-ru_ru-hajdurova (este) | Glow-TTS + HiFi-GAN | Ruso | ONNX | other | no aplica | Empaquetado para phoonnx/OVOS |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + HiFi-GAN | Multiples idiomas | Varios | other | no aplica | Misma familia upstream, distintas voces |
| Piper TTS | VITS | Multiples idiomas | ONNX | MIT (segun proyecto) | no aplica | Alternativa popular para TTS offline en CPU |
| Coqui TTS (XTTS) | VITS/Transformer | Multiples idiomas | Varios | MPL 2.0 / otras | no aplica | Suite TTS mas amplia, mayor coste computacional |

La comparativa se basa en caracteristicas generales de proyectos conocidos; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no registrada ("other"): es imprescindible consultar el release upstream de Rhasspy (Larynx v1.0) antes de cualquier uso comercial.
- El modelo solo soporta ruso (ru-RU); no es multilingue.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- La calidad de sintesis depende del fonemizador gruut y del vocoder HiFi-GAN; errores en la fonemizacion afectan a la pronunciacion.
- Posibles sesgos acusticos derivados del hablante y del corpus de entrenamiento original (voz "hajdurova"), no documentados.
- No se dispone de informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de dominios ni la robustez ante texto fuera de dominio.
- El repositorio tiene muy pocas descargas (88) y ningun "like", lo que sugiere poca validacion por parte de la comunidad.
- No se han publicado benchmarks ni metricas objetivas de calidad (MOS, WER) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-ru_ru-hajdurova
- Release upstream de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/ru-ru_hajdurova-glow_tts.tar.gz
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
