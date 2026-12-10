# tanphongsudo/qwen35-2b-vlm-ocr-exp6-repaired3614-r2-wise065

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp6-repaired3614-r2-wise065` es un ajuste fino (fine-tune) de tipo vision-language (VLM) construido sobre `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario independiente tanphongsudo y esta especializado en extraccion estructurada de documentos vietnamitas, con soporte declarado de OCR y salida en JSON guiado por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). Con 2.213.241.664 parametros y pesos en bfloat16, es un modelo compacto orientado a tareas de document AI en produccion con requisitos de hardware modestos.

El modelo se distribuye como un merge de 16 bits (no como adaptador LoRA), lo que simplifica su despliegue con `transformers`. La model card documenta la receta de entrenamiento de forma criptica: "Exp6 llm_only r16 gentle (lr=1e-4 wd=0.10 drop=0.10) HTML30_repaired+V2 3614 merged bf16 alpha=0.65 native 16.78MP R2". De ahi se deduce un ajuste con LoRA de rango 16 (alpha 0.65) sobre el componente de lenguaje, con una resolucion de imagen nativa de hasta 16,78 megapixeles, sobre un dataset de 3.614 muestras derivado de "HTML30_repaired+V2".

Es relevante porque combina un backbone pequeno (2B) con capacidades de vision y OCR de alta resolucion, apuntando a un nicho concreto: digitalizacion y extraccion de datos de documentos en vietnamita. No obstante, la informacion publica es muy limitada (0 descargas, 1 like, sin licencia declarada, sin benchmarks), por lo que debe evaluarse como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16 (merged 16-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se publica como un merge de 16 bits en bfloat16. Segun la model card, el ajuste se realizo con LoRA de rango 16 y alpha 0.65 aplicado unicamente al componente de lenguaje ("llm_only"), con una tasa de aprendizaje de 1e-4, weight decay de 0.10 y dropout de 0.10. El dataset de entrenamiento consta de 3.614 muestras ("3614") construidas a partir de las fuentes "HTML30_repaired" y "V2", orientadas a extraccion de documentos.

La innovacion tecnica mas destacable es el procesamiento de imagenes a resolucion nativa de hasta 16,78 megapixeles, lo que resulta relevante para OCR de documentos densos (tablas, formularios, facturas). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la arquitectura del encoder visual ni el mecanismo de fusion vision-lenguaje, mas alla de la etiqueta `qwen3_5` y la pipeline `image-text-to-text`.

## Capacidades

- Generacion de texto y razonamiento sobre imagenes de documentos (image-text-to-text).
- OCR de documentos en vietnamita e ingles.
- Extraccion estructurada de informacion en formato JSON guiado por esquema (schema-guided JSON).
- Induccion de esquema: generacion de un esquema de extraccion a partir del documento.
- Procesamiento de imagenes de alta resolucion (hasta 16,78 MP declarados).
- Conversacional (tag `conversational`), apto para interacciones multi-turno.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio o thinking mode: no disponibles.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con campos estructurados (fecha, importe, proveedor), gracias a su ajuste especifico en schema-guided JSON.
- Extraccion de datos de formularios y contratos: con resolucion nativa de hasta 16,78 MP, puede procesar documentos densos donde el OCR convencional pierde detalle en tablas y texto pequeno.
- Induccion automatica de esquemas: ante un tipo de documento nuevo sin plantilla previa, el modelo puede proponer el esquema de campos a extraer (Part 2 Schema Induction), util para pipelines de ingesta heterogenea.
- Automatizacion de back-office en empresas con operaciones en Vietnam: conversion de documentos escaneados a registros estructurados para ERPs o bases de datos, con un modelo de 2B que reduce coste de inferencia frente a VLMs mayores.
- Preprocesamiento para RAG documental: extraer texto y metadatos estructurados de PDFs escaneados antes de indexarlos en un sistema de recuperacion.
- Despliegue en edge o en CPU/GPU de gama baja: al ser un modelo de 2B en bf16 (unos 4,4 GB de pesos), puede ejecutarse en entornos con recursos limitados para tareas de OCR batch.
- Prototipado rapido de pipelines de document AI: su formato safetensors y compatibilidad con `transformers` permiten integrarlo en notebooks y servicios sin infraestructura especial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4-5 GB solo para pesos, mas memoria para el encoder visual, activaciones y cache KV; en la practica, se recomienda al menos 8-10 GB para imagenes de alta resolucion.
- Cuantizacion a 8 bits: unos 2,2-3 GB de pesos; a 4 bits: unos 1,2-1,5 GB (estimaciones teoricas, no verificadas para este modelo).
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion con imagenes de 16 MP; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: `transformers` (formato nativo), vLLM (si el soporte de Qwen3.5-VL esta disponible en la version instalada), TGI; llama.cpp/Ollama solo si existen conversiones GGUF, que no constan en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-exp6 (este) | 2,21B | no disponible | OCR y extraccion de documentos en vietnamita | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | VLM generalista | segun Qwen (no verificada aqui) | Hugging Face |
| Qwen2.5-VL-3B | ~3B | no disponible en esta ficha | VLM generalista con OCR | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Donut (base) | ~0,2B | no disponible | OCR-free document understanding | MIT | Hugging Face |

La comparativa con Qwen2.5-VL-3B y Donut es orientativa por categoria (document AI de bajo parametraje); no se dispone de datos de rendimiento de este modelo para comparar metricas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su calidad en OCR o extraccion JSON.
- Licencia no declarada: no se puede confirmar el uso comercial; ademas, la licencia del modelo base Qwen3.5-2B debe verificarse por separado.
- Idiomas limitados a vietnamita e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Modelo experimental de un autor individual, con 0 descargas y 1 like: sin validacion por la comunidad ni mantenimiento garantizado.
- Riesgo de alucinacion en la generacion de campos JSON: puede inventar valores o claves no presentes en el documento, especialmente con imagenes de baja calidad.
- La receta de entrenamiento es opaca ("HTML30_repaired+V2 3614") y no se detalla la composicion del dataset, lo que impide evaluar sesgos o cobertura.
- Longitud de contexto no documentada: no se puede planificar el procesamiento de documentos multipagina.
- Resolucion nativa de 16,78 MP: imagenes mayores requeriran redimensionado, con posible perdida de detalle.
- No consta soporte de tool calling ni de modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp6-repaired3614-r2-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
