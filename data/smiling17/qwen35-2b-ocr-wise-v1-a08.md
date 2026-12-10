# Smiling17/qwen35-2b-ocr-wise-v1-a08

## Resumen

Smiling17/qwen35-2b-ocr-wise-v1-a08 es un ajuste fino (finetune) del modelo base unsloth/Qwen3.5-2B, desarrollado por el usuario Smiling17 y publicado bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text orientado, segun su nombre, a tareas de OCR (reconocimiento optico de caracteres) y procesamiento de documentos, aunque la model card publicada no documenta el dataset de entrenamiento ni los objetivos concretos del ajuste. El modelo conserva la arquitectura de la familia Qwen 3.5 en su variante de 2B parametros.

El modelo cuenta con 2.274.069.824 parametros (aproximadamente 2,27 mil millones) almacenados en formato safetensors, con un tamano de repositorio de 4,6 GB, lo que sugiere pesos en precision de 16 bits. Al derivar de Qwen3.5-2B, hereda las capacidades del modelo base en cuanto a generacion de texto y comprension de imagenes, si bien la model card no aporta detalles sobre el proceso de ajuste ni sobre mejoras medibles.

La relevancia de esta publicacion es limitada en el momento actual: registra cero descargas y cero likes, carece de documentacion tecnica detallada y no incluye resultados de evaluacion. Resulta util unicamente como referencia de un ajuste fino comunitario realizado con Unsloth y TRL sobre el modelo base de Qwen, y para quien quiera experimentar con un checkpoint de OCR de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen 3.5 (qwen3_5) |
| Parametros totales | 2.274.069.824 (aprox. 2,27 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint unsloth/Qwen3.5-2B, que pertenece a la familia Qwen 3.5 de Alibaba. La etiqueta de pipeline image-text-to-text y el tag qwen3_5 confirman que se trata de un modelo multimodal capaz de procesar imagenes y texto de entrada y generar texto. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre si incorpora innovaciones como atencion lineal o decodificacion especulativa; la model card no las documenta.

En cuanto al entrenamiento, la unica informacion disponible indica que el ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, lo que implica un proceso de fine-tuning supervisado (SFT) o posiblemente DPO/ORPO, aunque no se especifica cual. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, ni las hiperparametros utilizados. El nombre del modelo ("ocr-wise") sugiere un enfasis en tareas de OCR y comprension de documentos, pero esta orientacion no esta respaldada por documentacion tecnica en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Procesamiento de imagenes y texto combinados (image-text-to-text), lo que permite tareas de descripcion de imagenes y, presumiblemente, extraccion de texto de imagenes (OCR), aunque no se documenta explicitamente.
- Conversacion multi-turno segun el tag "conversational".
- Compatibilidad con text-generation-inference (TGI) y endpoints compatibles, segun los tags del repositorio.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): vision probable por el pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Extraccion de texto de documentos escaneados: el modelo, al ser image-text-to-text, podria recibir una imagen de un documento y generar el texto transcrito, aprovechando su supuesta orientacion a OCR. Adecuado por su bajo coste computacional (2,27 B parametros).
- Digitalizacion de facturas y recibos: procesamiento de imagenes de documentos administrativos para extraer campos de texto, integrable en pipelines de automatizacion contable.
- Lectura de capturas de pantalla: conversion de imagenes de interfaces o terminales en texto editable, util para herramientas de accesibilidad o documentacion.
- Preprocesamiento en pipelines de RAG documental: uso del modelo para convertir imagenes de paginas en texto antes de indexarlas en un sistema de recuperacion aumentada.
- Prototipado de asistentes visuales en ingles: conversaciones multi-turno donde el usuario adjunta imagenes y formula preguntas sobre ellas, gracias al tag "conversational".
- Experimentacion e investigacion: como checkpoint ligero para estudiar el comportamiento de ajustes finos de Qwen3.5-2B en tareas multimodales, dado su tamano reducido y licencia permisiva.
- Despliegue en entornos con recursos limitados: al tener 2,27 B parametros, puede ejecutarse en GPUs de consumo tras cuantizacion, sirviendo como base para pruebas de OCR de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano (2,27 B parametros), en FP16 requeriria aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 2,5-3 GB y en 4 bits aproximadamente 1,5-2 GB. Estos calculos son estimaciones, no datos publicados.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas con 8 GB o mas de VRAM, especialmente tras cuantizacion.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (tag TGI) y endpoints compatibles. Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas, aunque al ser safetensors podrian requerir conversion a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-wise-v1-a08 | 2,27 B | no disponible | Apache 2.0 | Finetune comunitario de Qwen3.5-2B, sin benchmarks |
| unsloth/Qwen3.5-2B (modelo base) | ~2 B | no disponible | Apache 2.0 | Modelo base multimodal de Qwen; referencia directa |
| Qwen2.5-VL-3B (familia previa) | ~3 B | 32k (segun version) | Apache 2.0 | Alternativa multimodal de tamano similar de Alibaba |
| SmolVLM-2B (Hugging Face) | ~2 B | 8k (segun version) | Apache 2.0 | Modelo vision-language ligero comparable en tamano |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card no describe dataset, hiperparametros, evaluacion ni limitaciones, lo que impide validar su calidad o su idoneidad para OCR.
- Riesgo de alucinacion: como todo modelo generativo de 2 B parametros, puede inventar texto no presente en la imagen o cometer errores de transcripcion, especialmente en documentos densos o de baja calidad.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-2B y entrenarse presumiblemente en ingles, puede heredar sesgos del modelo base y del dataset de ajuste.
- Limitacion de idioma: la etiqueta de idioma solo incluye ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base.
- Caveat para produccion: con cero descargas y sin evaluacion publica, no es recomendable para entornos productivos sin una validacion exhaustiva previa en el dominio objetivo.
- Contexto y formato: se desconoce la longitud de contexto soportada, lo que limita la planificacion de cargas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-wise-v1-a08
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
