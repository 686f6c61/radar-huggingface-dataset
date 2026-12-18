# yeshh008/yulabs-telugu-stt-v4

## Resumen

YuLabs Telugu STT v4 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo Whisper large-v3-turbo de OpenAI, especializado en reconocimiento automatico del habla (ASR) en telugu. Lo publica el usuario yeshh008 bajo el paraguas del proyecto YuLabs, con licencia MIT y un total de 808.878.080 parametros en pesos safetensors. Su proposito es transcribir audio en telugu con vocabulario y fonetica adaptados a esa lengua, partiendo de la base multilingue de Whisper.

El modelo se presenta explicitamente como un checkpoint intermedio dentro de una serie de entrenamiento: segun la model card, parte de la mezcla de datos de la version v3 y emplea una tasa de aprendizaje de 7e-6. El autor recomienda usar la version principal `yeshh008/yulabs-telugu-stt` para produccion, que reporta un WER de 21,62 en FLEURS y 27,91 en IndicVoices, frente a los 24,1 y 29,13 de esta v4.

Su relevancia radica en que el telugu es un idioma con relativamente pocos modelos ASR abiertos de calidad, y este ajuste ofrece una alternativa ligera (arquitectura turbo de Whisper, con menos capas de decodificador que large-v3) y de licencia permisiva para aplicaciones de transcripcion en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) large-v3-turbo |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-large-v3-turbo |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 3,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3-turbo: un encoder-decoder de tipo transformer que procesa audio en ventanas de 30 segundos y genera tokens de texto. La variante turbo reduce el numero de capas del decodificador respecto a large-v3 para acelerar la inferencia manteniendo la calidad del encoder. El checkpoint cuenta con 808.878.080 parametros en pesos safetensors.

El entrenamiento consiste en un ajuste fino supervisado sobre el modelo base `openai/whisper-large-v3-turbo`, reutilizando la mezcla de datos de la version v3 de la serie YuLabs y con una tasa de aprendizaje de 7e-6. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. No se mencionan innovaciones tecnicas adicionales mas alla del propio ajuste fino.

## Capacidades

- Reconocimiento automatico del habla en telugu a partir de audio.
- Transcripcion de audio en ventanas de hasta 30 segundos (limitacion nativa de Whisper).
- Generacion de texto asociado a la transcripcion (tareas de traduccion o deteccion de idioma segun el prompt de Whisper, aunque no se documentan en la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al telugu segun la etiqueta de idioma del modelo.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en telugu: el modelo puede convertir grabaciones de hasta 30 segundos por segmento en texto, adecuado para actas o subtitulado en entornos donde el telugu es la lengua principal.
- Subtitulado automatico de video: integrado en un pipeline de procesamiento de audio, permite generar subtitulos en telugu para contenido educativo o divulgativo.
- Atencion al cliente en telugu: transcripcion de llamadas o mensajes de voz para su posterior analisis o derivacion a agentes humanos, aprovechando la licencia MIT para uso comercial.
- Analisis de encuestas y entrevistas cualitativas: conversion de grabaciones de campo en telugu a texto para su posterior etiquetado y analisis.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de contenido hablado en telugu.
- Investigacion linguistica y ASR comparativo: uso como linea base ajustada en telugu para experimentos academicos, dado su caracter de checkpoint intermedio documentado.
- Evaluacion de pipelines ASR: util como paso intermedio en experimentos de ajuste fino, ya que el autor publica WER en FLEURS e IndicVoices.

## Benchmarks y rendimiento

| Conjunto de prueba | WER (%) |
|---|---|
| FLEURS te test (471 clips) | 24,1 |
| IndicVoices te valid (500 clips) | 29,13 |

El autor indica que la version principal `yeshh008/yulabs-telugu-stt` obtiene un WER de 21,62 en FLEURS y 27,91 en IndicVoices, por lo que este checkpoint v4 es inferior a la version recomendada. No se han publicado resultados de benchmarks adicionales (como MMLU o HumanEval, no aplicables a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 808 millones de parametros en fp32 el modelo ronda los 3,2 GB de pesos, y en fp16 aproximadamente 1,6 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 en adelante) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en fp16, aunque no se documenta oficialmente.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo Whisper en safetensors, es compatible con librerias estandar de Hugging Face Transformers y con herramientas derivadas como faster-whisper o whisper.cpp, si bien esto no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER telugu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeshh008/yulabs-telugu-stt-v4 | 808,9 M | 30 s (Whisper) | 24,1 (FLEURS) / 29,13 (IndicVoices) | MIT | Hugging Face |
| yeshh008/yulabs-telugu-stt | no disponible | 30 s (Whisper) | 21,62 (FLEURS) / 27,91 (IndicVoices) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | 30 s (Whisper) | no disponible | MIT (segun el modelo base) | Hugging Face / OpenAI |

La comparativa se limita a las alternativas mencionadas en la informacion disponible; no se dispone de datos de otros modelos ASR en telugu para comparar.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no la version final: el autor recomienda expresamente usar `yeshh008/yulabs-telugu-stt` para el mejor rendimiento.
- Riesgo de alucinacion propio de los modelos Whisper, especialmente en audio con ruido, silencios o acentos no representados en los datos de entrenamiento.
- Limitacion de contexto de audio: Whisper procesa ventanas de 30 segundos, por lo que audios mas largos requieren segmentacion externa.
- El modelo esta ajustado exclusivamente al telugu; su uso en otros idiomas puede degradarse respecto al modelo base.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El numero de descargas (5) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v4
- Version recomendada por el autor: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
