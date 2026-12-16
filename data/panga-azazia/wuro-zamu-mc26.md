# Panga-Azazia/Wuro-Zamu-mc26

## Resumen

Wuro-Zamu-mc26 es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-Audio-2B, publicado por el usuario Panga-Azazia en Hugging Face. Se trata de un modelo multimodal de audio y texto orientado a tareas de reconocimiento automatico del habla (ASR) y generacion de texto, con 2.002.332.928 parametros (aproximadamente 2B) y un tamano de repositorio de 4,2 GB en formato safetensors.

El modelo parte de la arquitectura lfm3_audio de LiquidAI y ha sido entrenado mediante la libreria Unsloth, segun los metadatos del repositorio. Su relevancia es limitada: no registra descargas ni likes, el acceso esta restringido (gated) y la informacion publicada es escasa, por lo que debe tratarse como un experimento comunitario mas que como un modelo listo para produccion.

A pesar de su base tecnica solida (hereda las capacidades del LFM3-Audio-2B de LiquidAI), la falta de documentacion, benchmarks y de una model card detallada obliga a evaluarlo con cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_audio (transformers, custom_code) |
| Parametros totales | 2.002.332.928 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en LiquidAI/LFM3-Audio-2B, un modelo de la familia LFM3 de LiquidAI con soporte de audio, etiquetado como `lfm3_audio` en los metadatos de Hugging Face. La arquitectura concreta (transformer, hibrida o SSM) no se detalla en la informacion disponible, aunque el campo `custom_code` indica que requiere codigo personalizado para su carga en transformers.

El ajuste fino se realizo con Unsloth, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del fine-tune.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, segun el pipeline declarado.
- Generacion de texto a partir de audio o texto.
- Integracion con text-generation-inference (TGI).
- Carga mediante transformers con codigo personalizado.
- Capacidades multilingues: solo ingles declarado.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking, vision o audio adicional: no disponible en la informacion.

## Casos de uso

- Transcripcion de reuniones en ingles: el modelo puede convertir audio en texto gracias a su pipeline ASR, adecuado para actas y notas automaticas en entornos donde solo se trabaja en ingles.
- Subtitulado de contenido audiovisual: integrado en un pipeline de transcripcion, permite generar subtitulos en ingles para videos o podcasts.
- Asistentes de voz en ingles: al combinar ASR y generacion de texto, puede servir de base para prototipos de asistente conversacional por voz.
- Analisis de llamadas de atencion al cliente: transcripcion de grabaciones para su posterior clasificacion o busqueda, aprovechando el soporte de audio.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contenidos en ingles.
- Investigacion en fine-tuning multimodal: al estar entrenado con Unsloth y publicarse con licencia Apache 2.0, sirve como punto de partida para experimentos academicos de ajuste de modelos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~2B parametros, en fp16 rondaria los 4-5 GB y en cuantizacion de 4 bits podria bajar a 2-3 GB (estimacion orientativa, no confirmada).
- GPU recomendadas: no disponible en la informacion; por tamano, cabria en GPUs consumer como RTX 3060/4060 en cuantizacion y en RTX 4090 sin problema.
- Cabe en GPU consumer: probablemente si, segun el tamano de 2B, aunque no hay datos oficiales.
- Opciones de despliegue: transformers (con custom_code), text-generation-inference (TGI) y, potencialmente, llama.cpp u Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wuro-Zamu-mc26 | ~2B | no disponible | Apache 2.0 | Gated, 0 descargas |
| LiquidAI/LFM3-Audio-2B | ~2B | no disponible | no disponible | Modelo base publico |
| Whisper large-v3 (OpenAI) | ~1,55B | no disponible | MIT | Publico, ampliamente usado en ASR |
| Qwen2-Audio | ~7B | no disponible | no disponible | Publico |

La comparativa se limita a datos de parametros y licencia, ya que no hay benchmarks publicados para Wuro-Zamu-mc26. Frente a Whisper, el modelo de Panga-Azazia anade generacion de texto, pero carece de la documentacion y el soporte comunitario de aquel.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Sin model card detallada ni benchmarks: no hay evidencia publicada de su rendimiento real.
- Solo ingles declarado: no apto para tareas multilingues.
- Riesgo de alucinacion en generacion de texto: no evaluado.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base LFM3-Audio-2B puede tener condiciones adicionales que deben verificarse.
- Requiere codigo personalizado (custom_code) para cargarse en transformers, lo que puede complicar el despliegue.
- Cero descargas y cero likes: sin validacion de la comunidad.
- Fecha de creacion futura (2026-12-16) en los metadatos, lo que sugiere posible error o publicacion programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Panga-Azazia/Wuro-Zamu-mc26
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Unsloth: https://github.com/unslothai/unsloth
- Text-generation-inference: https://github.com/huggingface/text-generation-inference
