# pythainlp/pythaiasr-lomasub-open-onnx

## Resumen

pythaiasr-lomasub-open-onnx es un modelo de reconocimiento automatico del habla (ASR) en tailandes, publicado por el proyecto PyThaiNLP. Se trata de una conversion a formato ONNX del modelo lomasub/lomasub-open, lo que permite su despliegue en entornos de inferencia ligeros y multiplataforma sin depender de frameworks de deep learning completos.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales, y esta especializado exclusivamente en el idioma tailandes (`th`). Su pipeline declarado es `automatic-speech-recognition` y su arquitectura se etiqueta como Whisper en los metadatos del repositorio, aunque la model card original no aporta detalles sobre tamano, contexto de audio ni proceso de entrenamiento.

La relevancia de esta publicacion radica en su formato: al estar exportado a ONNX, puede ejecutarse con runtimes como ONNX Runtime en CPU, GPU o dispositivos edge, lo que reduce la friccion de despliegue frente a pesos en safetensors o PyTorch. El repositorio ocupa 1,7 GB, un tamano coherente con una variante de Whisper de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (según tags del repositorio); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; se desconoce si cuantizada) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de lomasub/lomasub-open y que se etiqueta como Whisper en los metadatos de Hugging Face. Whisper es una arquitectura encoder-decoder basada en transformer, entrenada originalmente por OpenAI para transcripcion y traduccion de voz, que procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel.

No se han publicado en la informacion proporcionada datos sobre el numero de parametros, el volumen de horas de audio empleadas en el entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias. Tampoco se detalla el proceso de exportacion a ONNX (versiones de opset, optimizaciones aplicadas ni si se realizo cuantizacion durante la conversion).

## Capacidades

- Transcripcion de voz a texto en tailandes.
- Procesamiento de audio mediante pipeline `automatic-speech-recognition`.
- Ejecucion en formato ONNX, compatible con ONNX Runtime y otros runtimes que soportan el estandar.
- Despliegue en entornos sin PyTorch, incluidos servicios ligeros y dispositivos edge.
- No se documentan capacidades de traduccion, diarizacion, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tailandes: el modelo convierte grabaciones de audio en texto plano que puede indexarse o resumirse posteriormente con un LLM.
- Subtitulado automatico de contenido audiovisual: integrado en un pipeline de video, genera subtitulos en tailandes para plataformas de streaming o archivos corporativos.
- Atencion al cliente por voz: transcripcion de llamadas en centros de contacto tailandeses para su analisis, clasificacion y registro en sistemas CRM.
- Busqueda sobre archivos de audio: conversion previa de podcasts o grabaciones a texto para habilitar busqueda semantica y recuperacion de fragmentos.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenidos en tailandes.
- Despliegue en dispositivos edge: gracias al formato ONNX, puede ejecutarse en hardware limitado para transcripcion local sin enviar audio a la nube, lo que ayuda con requisitos de privacidad.
- Investigacion en NLP tailandes: el proyecto PyThaiNLP lo publica como recurso para experimentacion con ASR en ese idioma dentro de la comunidad open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 1,7 GB, por lo que la huella en memoria es probablemente de ese orden en precision original.
- GPU recomendadas: no disponibles; al ser ONNX, puede ejecutarse en GPU NVIDIA mediante ONNX Runtime con CUDA o TensorRT.
- Compatibilidad con GPU de consumo: probable en tarjetas con 4-8 GB de VRAM si el modelo es de tamano base o small, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), servidores de inferencia compatibles con ONNX, integracion con la libreria PyThaiNLP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pythaiasr-lomasub-open-onnx | no disponible | no disponible | th | Apache 2.0 | ONNX |
| lomasub/lomasub-open | no disponible | no disponible | th (presumible) | no disponible | no disponible |
| Whisper original (OpenAI) | 39M-1.55B según variante | 30 s | multilingue | MIT | PyTorch, safetensors, GGUF |

La comparacion con otras alternativas tailandesas especificas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta tailandes; no se documenta capacidad multilingue ni traduccion.
- No se especifican sesgos conocidos, pero al derivar de un modelo de un unico idioma puede presentar peor rendimiento con acentos regionales, ruido de fondo o audio telefónico.
- Riesgo de alucinacion en pasajes de audio ininteligible, comun en modelos tipo Whisper.
- No se documenta el rendimiento en audio de mas de 30 segundos ni la estrategia de segmentacion.
- La model card es minima: no hay informacion sobre el proceso de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base lomasub/lomasub-open antes de un uso comercial, ya que no se detalla en la informacion disponible.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/pythaiasr-lomasub-open-onnx
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Proyecto PyThaiNLP: https://github.com/PyThaiNLP/pythainlp
