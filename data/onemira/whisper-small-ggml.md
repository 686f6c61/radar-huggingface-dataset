# onemira/whisper-small-ggml

## Resumen

onemira/whisper-small-ggml es un espejo byte a byte de los pesos cuantizados en formato GGML del modelo Whisper Small de OpenAI, en su variante Q5_1 (aproximadamente 190 MB), publicados originalmente en el repositorio de whisper.cpp. El autor del espejo es onemira, que lo distribuye como artefacto de inferencia para su aplicación de escritorio y movil. El modelo original lo desarrollo OpenAI, y la conversion a GGML la realizo Georgi Gerganov y el equipo de whisper.cpp. No se trata de un fine-tuning ni de una modificacion: los bytes son identicos a los del upstream.

El modelo resuelve el problema del reconocimiento automatico del habla (ASR) multilingue en local, sin subir audio a servidores en la nube. Su relevancia actual reside en que permite transcripcion offline en macOS, Windows, iOS y Android con un consumo de memoria reducido gracias a la cuantizacion Q5_1, y con una licencia Apache-2.0 que facilita su integracion comercial.

Arquitectura transformer encoder-decoder de Whisper Small, con aproximadamente 244 millones de parametros y una ventana de audio de 30 segundos por inferencia. Soporta 99 idiomas con deteccion automatica del idioma, excluyendo el cantonés independiente (yue). Este repositorio contiene unicamente el artefacto GGML `.bin`, no el checkpoint completo en PyTorch; la inferencia debe realizarse con el runtime whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small de OpenAI) |
| Parametros totales | Aproximadamente 244 millones (modelo base Whisper Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por inferencia (Whisper procesa audio en fragmentos de 30 s) |
| Tipos de cuantizacion | Q5_1 (unica incluida en este repositorio) |
| Idiomas soportados | 99 idiomas con deteccion automatica, excluyendo cantonés independiente (yue) |
| Licencia | Apache-2.0 (pesos); MIT (runtime whisper.cpp) |
| Formato de pesos | GGML `.bin` (`ggml-small-q5_1.bin`, 190.085.487 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa espectrogramas Mel de audio en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. Whisper se entreno con un corpus multitarea y multilingue de audio emparejado con transcripciones, que incluye tareas de transcripcion, traduccion al ingles y deteccion de idioma. No se dispone en la informacion proporcionada del numero exacto de horas de audio ni de la composicion detallada del dataset de entrenamiento.

Este repositorio no contiene el checkpoint original en PyTorch, sino la exportacion a GGML realizada por el equipo de whisper.cpp y cuantizada a Q5_1. La cuantizacion Q5_1 reduce el peso a aproximadamente 190 MB manteniendo los pesos en formato de bloque con escala, lo que permite ejecucion en dispositivos moviles y de escritorio. No se ha aplicado RLHF ni DPO adicional en este artefacto; es un espejo byte a byte del upstream, con SHA-256 `ae85e4a935d7a567bd102fe55afc16bb595bdb618e11b2fc7591bc08120411bb` sobre la revision `5359861c739e955e79d9a303bcbc70fb988958b1`.

## Capacidades

- Transcripcion automatica del habla (ASR) en 99 idiomas con deteccion automatica del idioma.
- Traduccion de audio a texto en ingles (capacidad heredada de Whisper).
- Ejecucion completamente offline en el dispositivo tras la descarga inicial del modelo.
- Inferencia en macOS, Windows, iOS y Android mediante el runtime whisper.cpp.
- Procesamiento de audio en ventanas de 30 segundos, con manejo de audio mas largo mediante segmentacion.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No dispone de vision ni audio generativo; solo entrada de audio y salida de texto.
- No se documentan capacidades de diarizacion de hablantes ni marcas de tiempo avanzadas mas alla de las que ofrece whisper.cpp.

## Casos de uso

- Transcripcion offline en aplicaciones de escritorio: integracion en OneMira Desktop para convertir notas de voz o reuniones en texto sin enviar audio a la nube, gracias al runtime whisper.cpp y al peso reducido de 190 MB.
- Transcripcion en moviles iOS y Android: el artefacto Q5_1 esta pensado para ejecutarse en dispositivos moviles con memoria limitada, permitiendo dictado y transcripcion local en apps de notas.
- Subtitulado automatico de video: generacion de subtitulos en multiples idiomas para contenido grabado, procesando el audio en fragmentos de 30 segundos con whisper.cpp.
- Actas de reuniones y entrevistas: transcripcion de grabaciones largas mediante segmentacion, con deteccion automatica del idioma para entornos multilingues.
- Asistentes de voz privados: conversion de voz a texto en local para asistentes que requieren privacidad y no pueden depender de servicios cloud con limites de minutos.
- Herramientas de accesibilidad: transcripcion en tiempo real o diferida para personas con discapacidad auditiva, ejecutandose en el propio dispositivo sin coste recurrente por minuto.
- Preprocesado de audio en pipelines de datos: generacion de transcripciones para corpus de audio antes de tareas posteriores de NLP, con la ventaja de no requerir GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas de WER (word error rate) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q5_1 ocupa aproximadamente 190 MB; el consumo en memoria durante la inferencia es del orden de varios cientos de MB, adecuado para dispositivos con recursos limitados.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con al menos 1-2 GB de memoria libre es suficiente (GTX 1050, RTX 3050, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna, e incluso en CPU y en dispositivos moviles.
- Opciones de despliegue: whisper.cpp (runtime oficial para este artefacto). No esta pensado para vLLM, TGI ni llama.cpp, que no soportan directamente este formato de ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| onemira/whisper-small-ggml (Q5_1) | ~244 M | 30 s por ventana | 99 | Apache-2.0 | GGML `.bin` |
| openai/whisper-small (original) | ~244 M | 30 s por ventana | 99 | Apache-2.0 | PyTorch safetensors |
| openai/whisper-base | ~74 M | 30 s por ventana | 99 | Apache-2.0 | PyTorch safetensors |
| openai/whisper-medium | ~769 M | 30 s por ventana | 99 | Apache-2.0 | PyTorch safetensors |

La diferencia principal frente al checkpoint original de OpenAI es el formato y la cuantizacion: este espejo ofrece un artefacto GGML Q5_1 listo para whisper.cpp, mientras que el original requiere frameworks de inferencia en PyTorch. Frente a whisper-base, este modelo tiene mas parametros y presumiblemente mayor precision, a costa de mas recursos; frente a whisper-medium, es mas ligero y adecuado para dispositivos moviles.

## Limitaciones y advertencias

- Es un espejo byte a byte: no incorpora mejoras ni fine-tuning respecto al Whisper Small original; hereda sus sesgos y errores.
- Riesgo de alucinacion: Whisper puede generar texto plausible en segmentos de silencio o ruido, especialmente en audio de baja calidad.
- Limitacion de contexto: procesa audio en ventanas de 30 segundos; audios mas largos requieren segmentacion y pueden perder coherencia entre fragmentos.
- Idiomas: aunque soporta 99 idiomas, el rendimiento varia notablemente entre ellos; los idiomas con menos datos de entrenamiento tienen mayor tasa de error. No soporta cantonés independiente (yue).
- Licencia: Apache-2.0 para los pesos y MIT para el runtime whisper.cpp, lo que permite uso comercial, pero el espejo no implica respaldo de OpenAI ni de los autores de whisper.cpp.
- Solo formato GGML: no es utilizable directamente con frameworks como PyTorch, vLLM o TGI; requiere whisper.cpp.
- Sin benchmarks publicados en este repositorio: no hay metricas propias que permitan evaluar su calidad frente al original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemira/whisper-small-ggml
- Modelo base original: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Pesos GGML upstream: https://huggingface.co/ggerganov/whisper.cpp/tree/5359861c739e955e79d9a303bcbc70fb988958b1
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Licencia Apache-2.0: https://huggingface.co/onemira/whisper-small-ggml/blob/main/LICENSE
- Licencia MIT de whisper.cpp: https://huggingface.co/onemira/whisper-small-ggml/blob/main/LICENSE.whisper-cpp
- Atribucion: https://huggingface.co/onemira/whisper-small-ggml/blob/main/NOTICE.txt
