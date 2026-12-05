# onocloud/onoai-onyx-2.5-pro-GGUF

## Resumen

Onoai Onyx 2.5 Pro es un modelo multimodal de tipo image-text-to-text desarrollado por Onocloud, distribuido en formato GGUF y construido sobre la arquitectura Qwen2.5-VL, tal como indican las etiquetas del repositorio. Con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones), se posiciona en la franja de modelos de vision-lenguaje de tamano medio, pensados para despliegue en hardware asequible y en entornos de inferencia local mediante Ollama o llama.cpp.

El modelo se presenta bajo la etiqueta "sovereign", que sugiere un enfoque de despliegue soberano o autoalojado, y emplea una licencia propia denominada onocloud-sovereign-license. El repositorio tiene acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El pipeline declarado es image-text-to-text, y las etiquetas incluyen vision, multimodal y conversational.

La relevancia actual del modelo radica en su combinacion de capacidades multimodales con un formato GGUF listo para cuantizacion y ejecucion en GPUs de consumo, ademas de su compatibilidad declarada con endpoints. No obstante, la informacion publica disponible es limitada: no se detallan idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (vision-lenguaje) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye pesos en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible (etiquetas de idioma: ar, en) |
| Licencia | onocloud-sovereign-license (acceso restringido) |
| Formato de pesos | GGUF (repo de 6,0 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2.5-VL, un transformer multimodal disenado para procesar imagenes y texto de forma conjunta. Qwen2.5-VL incorpora un codificador visual acoplado a un modelo de lenguaje, con soporte para entrada de imagenes y generacion de texto condicionada por contenido visual. Al tratarse de una adaptacion de Onocloud, es probable que se hayan aplicado ajustes posteriores sobre la base Qwen2.5-VL, aunque no se especifica en la informacion disponible el tipo de ajuste (fine-tuning supervisado, DPO, RLHF u otros).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion ni innovaciones tecnicas especificas (como decodificacion especulativa o atencion lineal). La informacion publica del repositorio se limita a metadatos de etiquetado, formato y licencia.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Procesamiento multimodal: entrada conjunta de imagenes y texto.
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad declarada con endpoints (etiqueta "endpoints_compatible").
- Despliegue mediante Ollama y formatos GGUF (etiquetas "ollama" y "gguf").
- Soporte de idiomas: las etiquetas indican arabe (ar) e ingles (en); el resto no disponible.
- Capacidades de tool calling, agentes, razonamiento matematico o codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en catalogo: el modelo puede generar descripciones textuales de productos a partir de fotografias, aprovechando su pipeline image-text-to-text para enriquecer fichas de e-commerce.
- Asistencia visual para accesibilidad: conversion de imagenes en descripciones textuales para lectores de pantalla, con inferencia local en GGUF para preservar privacidad.
- Extraccion de informacion de documentos escaneados: procesamiento de imagenes de facturas o formularios y generacion de texto estructurado, adecuado por su naturaleza multimodal.
- Chatbot con soporte de imagenes: conversaciones multi-turno donde el usuario adjunta imagenes y el modelo responde en ingles o arabe, segun las etiquetas de idioma.
- Despliegue soberano en infraestructura propia: al emplear licencia propia y formato GGUF, encaja en escenarios donde se requiere ejecucion local sin dependencia de APIs externas.
- Prototipado rapido con Ollama: integracion en entornos de desarrollo para probar flujos multimodales sin infraestructura GPU dedicada de gran escala.
- Moderacion de contenido visual: analisis de imagenes para detectar contenido no deseado en plataformas, con despliegue en servidores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~7,6 B parametros, una cuantizacion Q4 requiere aproximadamente 5-6 GB de VRAM; Q8 en torno a 8-9 GB; FP16 alrededor de 15-16 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones bajas; A100 o H100 para precision completa y mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones GGUF de 4-5 bits; el codificador visual anade requisitos adicionales no especificados.
- Opciones de despliegue: Ollama (etiqueta explicita), llama.cpp por el formato GGUF, y potencialmente otros runners compatibles con GGUF; vLLM y TGI no estan confirmados para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Onoai Onyx 2.5 Pro | ~7,6 B | no disponible | Si (Qwen2.5-VL) | onocloud-sovereign-license | GGUF |
| Qwen2.5-VL-7B | ~7,6 B | 128K (segun model card original) | Si | Apache 2.0 (modelo base) | safetensors, GGUF |
| LLaVA-OneVision-7B | ~7,6 B | 32K (segun model card) | Si | Apache 2.0 | safetensors |
| InternVL2-8B | ~8 B | 8K-32K (segun variante) | Si | MIT (segun variante) | safetensors |

Nota: los datos de los modelos comparables provienen de sus model cards publicas; los de Onoai Onyx 2.5 Pro se limitan a lo indicado en la informacion disponible. La comparacion de rendimiento no puede realizarse por ausencia de benchmarks publicados para Onyx 2.5 Pro.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia propietaria (onocloud-sovereign-license): es imprescindible revisar los terminos para uso comercial, redistribucion y despliegue en produccion; no es una licencia open source estandar.
- Idiomas limitados segun etiquetas (ar, en); el rendimiento en castellano no esta documentado.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas como MMLU, HumanEval o GSM8K.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado para esta variante.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de alineacion.
- Longitud de contexto no disponible: limita la planificacion de casos de uso con documentos largos.
- Al ser una adaptacion sobre Qwen2.5-VL, las limitaciones del modelo base (errores en razonamiento visual complejo, OCR en imagenes de baja calidad) podrian persistir.
- El tamano del repo (6,0 GB) sugiere pesos cuantizados, pero no se detallan los niveles incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-onyx-2.5-pro-GGUF
- Repositorio base Qwen2.5-VL (referencia de arquitectura): https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Ollama (runtime compatible con GGUF): https://ollama.com
- llama.cpp (runtime compatible con GGUF): https://github.com/ggml-org/llama.cpp
- Paper de Qwen2.5-VL: no disponible en la informacion proporcionada
- Blog o demo oficial de Onocloud: no disponible en la informacion proporcionada
