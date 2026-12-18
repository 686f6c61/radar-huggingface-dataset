# yeshh008/yulabs-telugu-stt-soup3

## Resumen

YuLabs Telugu STT soup3 es un checkpoint intermedio de reconocimiento automático del habla (ASR) en telugu, desarrollado por el usuario yeshh008 dentro del proyecto YuLabs. Se trata de un ajuste fino del modelo openai/whisper-large-v3-turbo orientado exclusivamente al idioma telugu (codigo `te`), con 808,9 millones de parametros y una licencia MIT permisiva.

El modelo resuelve la transcripcion de audio a texto en telugu, un idioma con recursos limitados en comparacion con el ingles. Su relevancia radica en que ofrece una alternativa abierta y ligera para ASR en telugu, con pesos en formato safetensors y una huella de repositorio de 3,2 GB. Segun la model card, este checkpoint es un promedio de pesos entre el modelo final y la version v10, y el propio autor recomienda usar el modelo principal `yeshh008/yulabs-telugu-stt` para produccion, ya que obtiene mejores resultados (FLEURS WER 21,62; IndicVoices WER 27,91).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), ajuste fino de openai/whisper-large-v3-turbo |
| Parametros totales | 808.878.080 (808,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, una arquitectura transformer encoder-decoder disenada para reconocimiento automatico del habla. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel y genera transcripciones mediante decodificacion autorregresiva. La version turbo reduce el numero de capas del decoder respecto a whisper-large-v3, lo que explica su tamano de 808,9 millones de parametros frente a los 1.550 millones de la version completa.

Segun la model card, este checkpoint es un promedio de pesos (weight average) entre el modelo final y la version v10 del entrenamiento de YuLabs para telugu. No se detallan en la informacion proporcionada el numero de tokens de audio, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. El autor remite a la model card del modelo principal para los detalles completos de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en telugu (ASR) a partir de audio.
- Ajuste especifico para telugu, lo que previsiblemente mejora la precision frente al Whisper base en este idioma.
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face y con librerias que soportan Whisper (transformers, faster-whisper).
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla del ASR.
- No se documenta soporte multilingue: el modelo esta etiquetado unicamente para `te`.

## Casos de uso

- Transcripcion de reuniones y llamadas en telugu: el modelo convierte grabaciones de audio en texto para actas o resumenes, aprovechando su ajuste especifico al idioma.
- Subtitulado de contenido audiovisual en telugu: generacion de subtitulos automaticos para videos, podcasts o material educativo en este idioma.
- Atencion al cliente por voz en telugu: integracion en sistemas IVR o call centers para transcribir consultas antes de pasarlas a un sistema de analisis o enrutado.
- Accesibilidad: conversion de audio en telugu a texto para personas con discapacidad auditiva o para indexar contenido hablado.
- Analisis de encuestas y entrevistas: transcripcion de respuestas abiertas grabadas en telugu para su posterior analisis cualitativo o cuantitativo.
- Generacion de corpus para NLP en telugu: creacion de datasets de texto a partir de fuentes de audio para entrenar otros modelos en un idioma con pocos recursos.
- Busqueda sobre contenido hablado: indexacion de archivos de audio en telugu para permitir busqueda por texto.

## Benchmarks y rendimiento

| Conjunto de prueba | WER (%) |
|---|---|
| FLEURS te test (471 clips) | 22,01 |
| IndicVoices te valid (500 clips) | 27,72 |

Como referencia, el autor indica que el modelo principal `yeshh008/yulabs-telugu-stt` obtiene FLEURS WER 21,62 e IndicVoices WER 27,91. No se han publicado en la informacion disponible comparaciones con otros modelos ASR en telugu.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 808,9 millones de parametros, en precision FP16 rondaria 1,6-2 GB de pesos, mas overhead de activaciones y espectrogramas.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090; tambien en A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en FP16.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), faster-whisper y servidores compatibles con Whisper; no se documentan opciones como vLLM, llama.cpp ni Ollama (no aplicables a Whisper de forma estandar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | WER telugu documentado |
|---|---|---|---|---|---|
| yulabs-telugu-stt-soup3 (este) | 808,9 M | no disponible (Whisper 30 s) | te | MIT | FLEURS 22,01 / IndicVoices 27,72 |
| yulabs-telugu-stt (principal) | no disponible | no disponible (Whisper 30 s) | te | MIT (segun repo del autor) | FLEURS 21,62 / IndicVoices 27,91 |
| openai/whisper-large-v3-turbo (base) | 808,9 M | 30 s | multilingue | MIT | no disponible en la informacion |

## Limitaciones y advertencias

- Es un checkpoint intermedio: el propio autor recomienda usar el modelo principal `yeshh008/yulabs-telugu-stt` para produccion.
- El modelo esta especializado unicamente en telugu; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio con ruido, acentos marcados o vocabulario tecnico.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (openai/whisper-large-v3-turbo, tambien MIT).
- La ventana de audio de Whisper es de 30 segundos por segmento; audios mas largos requieren segmentacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente o poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-soup3
- Modelo principal recomendado por el autor: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
