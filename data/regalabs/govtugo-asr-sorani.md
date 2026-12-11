# RegaLabs/Govtugo-ASR-Sorani

## Resumen

Govtugo-ASR-Sorani es un modelo de reconocimiento automatico del habla (ASR) especializado en kurdo sorani (ckb), desarrollado por RegaLabs. Se trata de un ajuste fino (finetune) del modelo rzgar/qwen3-asr-sorani-kurdish-ckb-v1, que a su vez parte de la familia Qwen3-ASR. El modelo resuelve un problema concreto: la escasez de sistemas ASR de calidad para lenguas de bajos recursos, en este caso el sorani, una variedad del kurdo hablada principalmente en Irak e Iran y escrita en alfabeto arabe modificado.

Con aproximadamente 2.038 millones de parametros (unos 2,04 mil millones, segun los pesos en safetensors), el modelo se distribuye bajo licencia Apache 2.0 y esta pensado para tareas de transcripcion de audio, con enfasis declarado en transcripcion de reuniones. Su relevancia actual radica en que la mayoria de los sistemas ASR comerciales no cubren el sorani con calidad aceptable, y este modelo ofrece una alternativa abierta y desplegable localmente.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo se integra con la libreria transformers y expone la pipeline de automatic-speech-recognition.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (familia Qwen3-ASR), segun el tag de transformers; detalles internos de capas y atencion no disponibles |
| Parametros totales | 2.038.052.480 (aprox. 2,04 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | kurdo sorani (ckb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | rzgar/qwen3-asr-sorani-kurdish-ckb-v1 |
| Tamano del repositorio | 4,1 GB |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo pertenece a la arquitectura Qwen3-ASR, segun el tag `qwen3_asr` de transformers, y es un ajuste fino del checkpoint rzgar/qwen3-asr-sorani-kurdish-ckb-v1. No se dispone de informacion publica en la ficha proporcionada sobre el numero de capas, la configuracion de atencion, el encoder de audio ni la estrategia de fusion audio-texto. Tampoco se detallan el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o aumento de datos.

El dato objetivo disponible es el tamano del modelo (2,04 B de parametros) y el formato de pesos (safetensors), lo que permite cargarlo directamente con transformers. Cualquier detalle adicional sobre el proceso de entrenamiento, la duracion, el hardware empleado o las tecnicas de regularizacion debe considerarse no disponible. El enfasis declarado en transcripcion de reuniones sugiere que el ajuste fino pudo orientarse a audio conversacional de cierta duracion, pero esto no se confirma en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en kurdo sorani (ckb), incluyendo transcripcion de audio a texto.
- Orientacion a transcripcion de reuniones, segun los tags del repositorio (`meeting-transcription`).
- Soporte de audio como modalidad de entrada a traves de la pipeline de transformers.
- Integracion con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: limitadas al sorani; no se documenta soporte de otras lenguas.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio generativo: no disponible; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones en sorani: el modelo esta etiquetado explicitamente para meeting-transcription, por lo que puede convertir grabaciones de reuniones en actas de texto para equipos que trabajan en kurdo sorani, sin depender de servicios en la nube que no cubren esta lengua.
- Subtitulado de contenido audiovisual: generacion de subtitulos en sorani para videos, entrevistas o material educativo, usando la pipeline de ASR sobre los segmentos de audio.
- Documentacion clinica o administrativa dictada: transcripcion de notas de voz de profesionales que hablan sorani, reduciendo el tiempo de redaccion manual en entornos con poca cobertura de ASR comercial.
- Investigacion linguistica y corpus: generacion de transcripciones para construir corpus de sorani hablado, utiles para entrenar o evaluar otros modelos de la lengua.
- Atencion al ciudadano en administraciones: transcripcion de llamadas o mensajes de voz en sorani para su posterior clasificacion o archivo, alli donde el sorani es lengua oficial o cooficial.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades soranihablantes, desplegando el modelo localmente para preservar la privacidad del audio.
- Archivado de medios locales: indexacion y busqueda de archivos de radio o television en sorani mediante transcripcion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,04 B de parametros, en fp16 se requieren aproximadamente 4,1 GB solo para pesos; en fp32, unos 8,2 GB. A ello hay que sumar el encoder de audio y las activaciones, por lo que conviene reservar margen adicional.
- Cuantizacion: no se publican variantes GGUF ni cuantizadas en el repositorio, por lo que el despliegue en precisión reducida requeriria conversion propia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con margen (RTX 3060 Ti, RTX 4060, RTX 4070); para mayor throughput, A100 o H100. En consumer GPU de gama media el modelo deberia caber en fp16.
- Despliegue: transformers (carga directa desde safetensors); vLLM, llama.cpp, Ollama o TGI no se documentan como soportados para esta arquitectura en la informacion disponible, por lo que habria que verificar compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Govtugo-ASR-Sorani | 2,04 B | no disponible | ckb | Apache 2.0 | gated en Hugging Face |
| rzgar/qwen3-asr-sorani-kurdish-ckb-v1 (modelo base) | no disponible | no disponible | ckb | no disponible | no disponible |
| Whisper large-v3 (referencia generalista) | 1,55 B | 30 s de audio por ventana | multilingue, sin sorani garantizado | MIT | abierto |
| Otros ASR para lenguas de bajos recursos | no disponible | no disponible | variable | variable | variable |

La comparacion con Whisper es orientativa: Whisper large-v3 es un modelo generalista ampliamente usado, pero no esta especializado en sorani, por lo que su rendimiento en esta lengua no esta garantizado. No se dispone de datos de benchmarks que permitan comparar numericamente ambos modelos en ckb.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade un paso burocratico a cualquier despliegue automatizado.
- Cobertura linguistica limitada: solo se documenta sorani (ckb); no se garantiza su comportamiento en kurmanji, otras variedades del kurdo ni en code-switching con arabe o ingles.
- Riesgo de alucinacion: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio ruidoso, con acentos no vistos o con terminologia tecnica.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (WER/CER) en la informacion disponible, por lo que se recomienda evaluar con un conjunto propio antes de usar en produccion.
- Sesgos: no documentados; al entrenarse presumiblemente con corpus limitados de sorani, puede presentar sesgos dialectales o de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- Formato unico: solo safetensors; no hay pesos cuantizados oficiales, lo que limita el despliegue en entornos con poca VRAM sin conversion previa.
- Madurez: con 4 descargas y 2 likes en el momento de la consulta, es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RegaLabs/Govtugo-ASR-Sorani
- Modelo base: https://huggingface.co/rzgar/qwen3-asr-sorani-kurdish-ckb-v1
- DOI asociado: 10.57967/hf/12309
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
