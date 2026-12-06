# Phoonnx/vits-zh_cn-cmn

## Resumen

vits-zh_cn-cmn es un modelo de sintesis de voz (text-to-speech) en formato ONNX basado en la arquitectura VITS, empaquetado por Phoonnx para su uso con su libreria de inferencia TTS sobre ONNX. El modelo original procede de BricksDisplay (repositorio BricksDisplay/vits-cmn/onnx) y Phoonnx lo redistribuye listo para consumir mediante su gestor de voces, sin necesidad de conversion adicional. Esta orientado a la sintesis de mandarin (zh-CN) a partir de texto en caracteres o pinyin.

El modelo resuelve el problema de disponer de un TTS ligero, ejecutable en CPU y con pesos ya exportados a ONNX, lo que simplifica el despliegue en entornos sin GPU y en asistentes de voz embebidos. Su integracion con el ecosistema OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx lo hace especialmente adecuado para asistentes de voz autoalojados. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata de un modelo compacto.

La relevancia actual radica en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en su formato ONNX, que lo hace portable entre runtimes (ONNX Runtime, etc.) sin depender de PyTorch en produccion. No se dispone de informacion sobre el numero de parametros ni la longitud de contexto en el sentido de los modelos de lenguaje, ya que es un modelo acustico TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS con generacion adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa ~0,1 GB) |
| Idiomas soportados | chino mandarin (zh-CN) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres del texto y pinyin |
| Front-end de texto | GraphemePhonemizer de scriptconv (modo graphemes) |
| Libreria de inferencia | phoonnx (Python), plugin ovos-tts-plugin-phoonnx |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multi-periodo durante el entrenamiento. El resultado es un modelo que genera formas de onda directamente a partir de la representacion fonetica, sin necesidad de un vocoder separado, lo que reduce la latencia y la complejidad del pipeline. En este caso, el modelo se distribuye ya exportado a ONNX, por lo que el entrenamiento no forma parte del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino preferencial (no aplicables habitualmente a TTS). El front-end de texto delega en scriptconv, que normaliza el texto y lo convierte en la entrada del modelo mediante el GraphemePhonemizer; el modelo acepta tanto caracteres como pinyin. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz en mandarin (zh-CN) a partir de texto en caracteres o pinyin.
- Generacion directa de forma de onda (WAV) sin vocoder externo, gracias a la arquitectura VITS.
- Normalizacion y conversion de texto mediante scriptconv (GraphemePhonemizer).
- Inferencia sobre ONNX Runtime, lo que permite ejecucion en CPU y en entornos sin PyTorch.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx para asistentes de voz.
- Gestion de voces mediante TTSModelManager de phoonnx (carga y fusion de voces por defecto).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de voz autoalojados en OVOS: el modelo se selecciona como modulo TTS en mycroft.conf y sintetiza respuestas del asistente en mandarin sin depender de servicios en la nube, gracias al plugin ovos-tts-plugin-phoonnx.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o moviles: al ser un modelo ONNX compacto (~0,1 GB), puede empaquetarse dentro de la aplicacion y generar audio en local sin conexion.
- Accesibilidad para personas con discapacidad visual: conversion de texto de pantalla a voz en mandarin con baja latencia, ejecutable en CPU en equipos de gama baja.
- Sistemas de megafonia o anuncios automatizados en comercios y transporte: sintesis de mensajes predefinidos o dinamicos en zh-CN con un pipeline simple de texto a WAV.
- Prototipado rapido de productos de voz: la instalacion con pip install --pre phoonnx y la carga de la voz mediante TTSModelManager permiten integrar TTS en pocas lineas de Python.
- Investigacion en sintesis de voz: al ser un VITS exportado a ONNX con licencia Apache 2.0, sirve como linea base reproducible para comparar calidad acustica o para experimentar con front-ends alternativos en scriptconv.
- Generacion de audiolibros o contenido educativo en mandarin: sintesis por frases de textos largos con un modelo ligero que no requiere GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es previsible que quepa en memoria de CPU sin GPU, aunque no se documenta el consumo exacto.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion sobre ONNX Runtime, que soporta CPU y GPU, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; por tamano del repositorio, es plausible que funcione en cualquier equipo moderno, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS; al ser ONNX, puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| vits-zh_cn-cmn (este) | VITS | zh-CN | ONNX | Apache 2.0 | texto por frase (caracteres/pinyin) |
| BricksDisplay/vits-cmn (upstream) | VITS | zh-CN | ONNX | Apache 2.0 | texto por frase |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | ONNX | segun modelo | texto por frase |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta chino mandarin (zh-CN); no se documenta soporte multilingue.
- Es un modelo TTS, no un modelo de lenguaje: no realiza razonamiento, generacion de codigo ni tool calling.
- No se dispone de informacion sobre sesgos en la voz generada (genero, edad, acento) ni sobre la composicion del dataset de entrenamiento.
- Riesgo de pronunciacion incorrecta en palabras fuera del dominio de entrenamiento, polifonia del chino o nombres propios; el front-end basado en graphemes puede no resolver todos los casos.
- No se documentan limitaciones de longitud de texto; habitualmente los modelos VITS sintetizan por frases, por lo que textos largos requieren segmentacion previa.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo upstream (BricksDisplay) para descartar riesgos de derechos de voz.
- El modelo depende de la libreria phoonnx en version preliminar (pip install --pre phoonnx), lo que implica posible inestabilidad de API.
- No se han publicado metricas de calidad (MOS, WER) en la informacion disponible, por lo que la calidad acustica no puede evaluarse objetivamente a priori.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-zh_cn-cmn
- Modelo upstream: https://huggingface.co/BricksDisplay/vits-cmn/tree/main/onnx
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
