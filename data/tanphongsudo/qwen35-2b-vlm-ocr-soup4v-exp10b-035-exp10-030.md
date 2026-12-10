# tanphongsudo/qwen35-2b-vlm-ocr-soup4v-exp10b-035-exp10-030

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup4v-exp10b-035-exp10-030` es un modelo de vision-lenguaje (VLM) de 2.213 millones de parametros derivado del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen. Ha sido ajustado por el usuario tanphongsudo para una tarea muy concreta: la extraccion estructurada de documentos vietnamitas, incluyendo la generacion de JSON guiado por esquema (Part 1 Schema-Guided JSON) y la induccion de esquemas a partir de documentos (Part 2 Schema Induction). El resultado se ha exportado como un modelo fusionado en precision de 16 bits (`bfloat16`), no como adaptadores LoRA separados.

El modelo emplea la arquitectura `qwen3_5` implementada en la libreria `transformers`, con pipeline `image-text-to-text`, lo que significa que acepta imagenes y texto como entrada y genera texto como salida. Su tamano compacto (2.2B parametros) y su enfoque especifico en OCR y extraccion documental lo hacen adecuado para despliegues con recursos limitados, aunque su ambito de aplicacion esta deliberadamente acotado al idioma vietnamita y al ingles.

El autor describe el proceso como un "model soup" (fusión de pesos) que combina dos experimentos de ajuste fino: Exp10b con rango 32 sobre el modelo completo y Exp10 con rango 16 sobre el LLM unicamente, con pesos alpha de 0.35 y 0.30 respectivamente y una suma alpha de 0.65. El repositorio no incluye informacion sobre licencia, benchmarks publicados ni detalles del dataset de entrenamiento, por lo que muchas especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `qwen3_5` (vision-lenguaje) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportado en bfloat16; el repositorio no documenta otras cuantizaciones) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`), un transformer multimodal de la familia Qwen 3.5 con capacidad de procesamiento de imagenes y texto. Sobre esa base se han realizado al menos dos experimentos de ajuste fino con LoRA (rangos 32 y 16) orientados a extraccion documental vietnamita, y posteriormente se han fusionado los pesos resultantes mediante una tecnica de model soup en precision float32. La fusion combina `0.35 * Exp10b (llm_full r32)` y `0.30 * Exp10 (llm_only r16 gentle)`, con una suma alpha de 0.65, y el resultado se ha exportado como modelo merged en `bfloat16`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla de la propia fusion de pesos. La model card menciona un "16.78MP S0" que probablemente hace referencia a la resolucion o al preprocesado de imagen empleado durante el ajuste, pero no se detalla su significado.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) para tareas de OCR y comprension documental.
- Extraccion estructurada de documentos: generacion de JSON guiado por un esquema predefinido (Part 1 Schema-Guided JSON).
- Induccion de esquemas: capacidad de inferir la estructura de un documento a partir de su imagen (Part 2 Schema Induction).
- Soporte bilingue vietnamita-ingles, segun los tags del repositorio.
- Formato conversacional (`conversational`), compatible con el pipeline de `transformers`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision adicional, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y genera un JSON con los campos definidos por el esquema (importe, fecha, proveedor), lo que permite integrarlo en pipelines de contabilidad automatizada.
- Extraccion de datos de formularios administrativos: dada una imagen de un formulario, el modelo produce la estructura de campos rellenados, adecuado para procesos de back-office en organizaciones que operan en vietnamita.
- Induccion de esquemas para documentos desconocidos: cuando no existe un esquema previo, el modelo puede inferir la estructura del documento, util para catalogar archivos historicos o lotes heterogeneos.
- Procesamiento de documentos de identidad y certificados: extraccion de campos clave de imagenes de DNI, pasaportes o certificados vietnamitas para sistemas de KYC o verificacion.
- Enriquecimiento de bases de datos documentales: conversion de PDFs escaneados en vietnamita a registros JSON estructurados para su carga en sistemas de gestion documental.
- Prototipado rapido en entornos con GPU de consumo: su tamano de 2.2B parametros permite ejecutar pruebas de extraccion documental en una unica GPU consumer, lo que facilita la validacion de ideas antes de escalar a modelos mayores.
- Traduccion asistida de documentos: al soportar vietnamita e ingles, puede emplearse para extraer contenido y presentarlo en ingles en flujos de revision bilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB de VRAM para imagenes de resolucion moderada.
- En cuantizacion de 8 bits: alrededor de 2,2-3 GB de pesos, viable en GPUs consumer con 8 GB.
- En cuantizacion de 4 bits: alrededor de 1,2-1,5 GB de pesos, aunque el repositorio no documenta versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en bfloat16, y en 6 GB con cuantizacion.
- Opciones de despliegue: `transformers` (libreria nativa del repositorio), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones compatibles, aunque no estan documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-soup4v-exp10b-035-exp10-030 | 2,2B | no disponible | vi, en | no disponible | OCR y extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (base) | 2,2B | no disponible | multilingue | no disponible en la informacion | VLM generalista |
| Qwen2.5-VL-3B | ~3B | 32k (segun documentacion publica de Qwen) | multilingue | Apache 2.0 (segun documentacion publica de Qwen) | VLM generalista con OCR |

La comparativa se limita al modelo base y a la familia Qwen VL por ser los referentes mas directos; no se dispone de datos de rendimiento del modelo ajustado para comparar metricas de extraccion documental.

## Limitaciones y advertencias

- Ambito muy restringido: el ajuste esta orientado a extraccion documental vietnamita; su rendimiento en otras tareas o idiomas puede degradarse respecto al modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o revisar el repositorio antes de un despliegue en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en OCR, extraccion JSON o induccion de esquemas.
- Riesgo de alucinacion en campos JSON: como todo modelo generativo, puede inventar valores o claves no presentes en el documento; se recomienda validacion posterior contra el esquema.
- Idiomas limitados a vietnamita e ingles; el rendimiento en castellano no esta documentado ni garantizado.
- Longitud de contexto no documentada, lo que impide planificar el procesamiento de documentos largos o multiples imagenes por peticion.
- Modelo con 0 descargas y 0 likes en Hugging Face: no hay validacion comunitaria ni casos de uso reportados.
- El proceso de model soup puede introducir comportamientos impredecibles si los experimentos fusionados divergen; conviene evaluar con un conjunto de validacion propio.
- Sin informacion sobre sesgos, datos de entrenamiento ni procedencia del dataset, lo que dificulta una evaluacion de riesgos completa.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup4v-exp10b-035-exp10-030
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Qwen en GitHub: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
