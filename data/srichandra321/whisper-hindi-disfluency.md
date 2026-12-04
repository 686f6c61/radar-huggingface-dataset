# srichandra321/whisper-hindi-disfluency

## Resumen

Whisper-hindi-disfluency es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla Whisper de OpenAI, publicado por el usuario srichandra321 en Hugging Face. El identificador del modelo sugiere que esta especializado en transcripcion de hindi con tratamiento de disfluencias, es decir, pausas, repeticiones, muletillas y falsos comienzos propios del habla espontanea. El modelo cuenta con 241.734.912 parametros, lo que lo situa en el rango de las variantes pequenas y medias de la familia Whisper.

La relevancia de este tipo de ajustes radica en que las transcripciones del habla natural rara vez son limpias: los sistemas ASR genericos tienden a eliminar o a transcribir de forma inconsistente las disfluencias, lo que degrada tareas posteriores como el analisis de sentimiento, la traduccion o la generacion de subtitulos. Un modelo afinado especificamente para hindi puede mejorar la fidelidad de la transcripcion en ese idioma.

No obstante, la informacion publica disponible es muy limitada: la model card no incluye descripcion, datos de entrenamiento, resultados de evaluacion ni idiomas declarados. El repositorio ocupa 1.0 GB y contiene pesos en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper, no confirmado explicitamente en la model card) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper usa ventanas de audio de 30 segundos, no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el nombre indica hindi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura concreta mas alla de la inferida por la familia Whisper: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI para transcripcion y traduccion de audio. El tamano de 241,7 millones de parametros es coherente con las variantes pequenas de Whisper, aunque la model card no especifica cual es la base exacta.

Tampoco hay datos publicados sobre el corpus de entrenamiento, el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. El nombre del modelo sugiere un entrenamiento orientado a preservar o etiquetar disfluencias en hindi, pero no se documenta la metodologia.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi, presumiblemente con manejo de disfluencias.
- Transcripcion de audio a texto mediante la interfaz estandar de Whisper.
- Posible preservacion de pausas, repeticiones y muletillas en la salida (no verificado).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplicable (modelo ASR).
- Capacidades multilingues: no confirmadas; el nombre indica hindi.
- Capacidades especiales (modo thinking, vision, audio adicional): no disponible.

## Casos de uso

- Transcripcion de entrevistas en hindi: el modelo puede convertir grabaciones de habla espontanea en texto, y su supuesta especializacion en disfluencias permitiria conservar informacion sobre pausas y repeticiones util para analisis cualitativo.
- Generacion de subtitulos para contenido audiovisual en hindi: integrable en pipelines de postproduccion para producir subtitulos con marcas de habla natural.
- Analisis de llamadas de atencion al cliente: transcripcion de conversaciones telefonicas en hindi para su posterior procesamiento con NLP (sentimiento, resumen, deteccion de intencion).
- Investigacion linguistica: estudio de patrones de disfluencia en hindi hablado, ya que el modelo podria etiquetar o preservar estos fenomenos.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos de habla hindi.
- Preprocesamiento para traduccion automatica: transcripcion fiel del audio hindi antes de pasar el texto a un sistema de traduccion.
- Moderacion de contenido en audio: transcripcion de material en hindi para revision automatica de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB solo para pesos, mas memoria para activaciones y cache de atencion.
- VRAM estimada en fp16: alrededor de 0,5 GB para pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por tamano; tambien A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), vLLM (soporte limitado para Whisper), llama.cpp (no aplicable a Whisper), faster-whisper (si es compatible con la arquitectura base), TGI (soporte de Whisper limitado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-hindi-disfluency | 241,7 M | no disponible | apache-2.0 | Hugging Face (21 descargas) |
| Whisper small (OpenAI) | 244 M | audio 30 s | MIT | Hugging Face, ampliamente usado |
| Whisper medium (OpenAI) | 769 M | audio 30 s | MIT | Hugging Face |
| Modelos ASR hindi especializados | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especializadas en hindi no esta disponible en la informacion proporcionada. El modelo base mas cercano por tamano es Whisper small, con 244 millones de parametros y licencia MIT.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluacion de sesgos.
- Riesgo de alucinacion: los modelos Whisper son propensos a generar texto inventado en segmentos de silencio o ruido; no se ha evaluado este comportamiento en el ajuste.
- Limitaciones de contexto: Whisper procesa ventanas de audio de 30 segundos; audios mas largos requieren segmentacion.
- Idioma: solo se infiere hindi por el nombre; no hay confirmacion de otros idiomas ni de la calidad en hindi.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento.
- Caveat para produccion: con solo 21 descargas y sin evaluacion publica, el modelo no esta validado para uso en produccion; se recomienda evaluacion propia antes de desplegarlo.
- No se dispone de informacion sobre el proceso de entrenamiento, lo que impide estimar su robustez ante acentos, ruido o dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/srichandra321/whisper-hindi-disfluency
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
