# tanphongsudo/qwen35-2b-vlm-ocr-exp6-repaired3614-r2-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp6-repaired3614-r2-a100` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` de Alibaba, orientado a la extraccion estructurada de documentos vietnamitas. Lo desarrolla el usuario independiente tanphongsudo y se distribuye como un modelo multimodal de tipo image-text-to-text, es decir, recibe imagenes y texto y genera texto. El problema que aborda es la conversion de documentos escaneados o fotografias en JSON estructurado, con dos modos de trabajo: extraccion guiada por esquema (Part 1) e induccion de esquema (Part 2).

El modelo tiene 2.213.241.664 parametros (aproximadamente 2,2 mil millones) en precision de 16 bits, con pesos en formato safetensors y un tamano de repositorio de 4,4 GB. Se ha exportado como modelo fusionado (merged) en `bfloat16`, lo que significa que los pesos del adaptador de ajuste fino se han integrado en el modelo base para facilitar el despliegue directo con la libreria transformers.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de nicho para OCR y extraccion documental en vietnamita, un idioma con poca cobertura en modelos abiertos; por otro, sirve como ejemplo de ajuste fino sobre la familia Qwen 3.5 en un caso de uso muy concreto. La informacion publicada por el autor es escasa y no incluye benchmarks, por lo que muchas especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (2,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportacion merged en bfloat16) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de exportacion | merged (adaptador fusionado en el modelo base) |
| Tamano del repositorio | 4,4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-2B, un transformer multimodal de aproximadamente 2,2 mil millones de parametros que procesa entradas de imagen y texto y genera texto. El autor no detalla en la model card la composicion interna (numero de capas, dimensiones, mecanismo de atencion ni el codificador visual), por lo que esos datos se consideran no disponibles. El modelo se publica como exportacion fusionada en `bfloat16`, con los pesos del ajuste fino integrados en el modelo base.

En cuanto al entrenamiento, la model card indica que se trata de un ajuste fino con configuracion LoRA (prefijo r16, es decir, rango 16; lr=1e-4, weight decay 0.10, dropout 0.10) sobre un conjunto de datos denominado "HTML30_repaired+V2" con 3.614 ejemplos, fusionado con alpha=1.00. El entrenamiento se orienta a dos tareas: extraccion de JSON guiada por esquema y induccion de esquema sobre documentos vietnamitas. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "native 16.78MP" sugiere el uso de imagenes de hasta 16,78 megapixeles en el pipeline de entrenamiento o inferencia, aunque el autor no lo explica.

## Capacidades

- Generacion de texto y extraccion estructurada de informacion a partir de imagenes de documentos.
- Conversion de documentos a JSON guiado por un esquema predefinido (schema-guided extraction).
- Induccion de esquema: generacion de la estructura de campos a partir del documento, sin esquema previo.
- Procesamiento de documentos en vietnamita, con soporte secundario de ingles.
- Entrada multimodal image-text-to-text (imagenes de documentos y texto de instrucciones).
- Capacidad conversacional segun la etiqueta "conversational" del repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- No se documenta modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos en el esquema (importes, fechas, proveedor), lo que permite alimentar sistemas de contabilidad directamente.
- Extraccion de datos de formularios administrativos: dado un esquema de campos, el modelo localiza y transcribe los valores del formulario escaneado, reduciendo la introduccion manual en tramites.
- Procesamiento de documentos de identidad y certificados: con un esquema fijo, se extraen nombre, numero de documento y fechas para procesos de alta de clientes (KYC) en entornos vietnamitas.
- Induccion de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo propone la estructura de campos a partir del documento, util para catalogar lotes heterogeneos antes de definir un extractor fijo.
- Construccion de pipelines OCR con post-procesado estructurado: el modelo actua como capa de extraccion sobre imagenes de alta resolucion (hasta 16,78 MP segun la nomenclatura del autor), integrándose en flujos de digitalizacion masiva.
- Prototipado rapido de extraccion documental: al ser un modelo de 2,2 mil millones de parametros en bf16, cabe en GPUs de gama media y permite iterar sobre esquemas y prompts sin infraestructura de gran escala.
- Enriquecimiento de archivos historicos en vietnamita: conversion de documentos antiguos escaneados a datos estructurados para busqueda y analisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para los pesos, mas memoria para el codificador visual, activaciones y cache KV; en la practica se recomienda al menos 8-12 GB de VRAM para imagenes de alta resolucion.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; el repositorio solo contiene pesos en bfloat16. Seria necesario convertir a otros formatos para reducir requisitos.
- GPU recomendadas: A100 o H100 para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y produccion de volumen moderado.
- GPU de consumo: si cabe en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB) siempre que se gestione la resolucion de imagen y el tamano de lote.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de servir mediante vLLM o TGI si se valida la compatibilidad del modelo multimodal; llama.cpp u Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; dependen de la resolucion de imagen y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp6 | 2,2 mil millones | no disponible | vi, en | no disponible | Extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (base) | 2,2 mil millones | no disponible | multilingue (segun modelo base) | no disponible | Modelo multimodal general |
| Alternativas OCR/VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este ajuste fino y el modelo base ni con otras alternativas, por lo que la comparativa se limita a parametros y enfoque.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de cualquier uso comercial es imprescindible verificar los terminos del modelo base Qwen3.5-2B y del autor del ajuste.
- El modelo esta especializado en vietnamita e ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- No se han publicado benchmarks ni evaluaciones independientes, por lo que el rendimiento real en extraccion documental es desconocido.
- Riesgo de alucinacion en la generacion de JSON: el modelo puede inventar campos o valores cuando la imagen es de baja calidad o el esquema es ambiguo; se recomienda validacion posterior contra el esquema.
- El conjunto de entrenamiento es pequeno (3.614 ejemplos) y especifico ("HTML30_repaired+V2"), lo que puede limitar la generalizacion a otros tipos de documento.
- No se documentan sesgos conocidos, pero al entrenarse sobre documentos vietnamitas puede reflejar sesgos de ese corpus.
- La resolucion de imagen elevada (16,78 MP segun la nomenclatura) incrementa el consumo de memoria y latencia; conviene ajustar la resolucion en produccion.
- No hay versiones cuantizadas ni formatos alternativos publicados, lo que limita el despliegue en entornos con poca VRAM.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp6-repaired3614-r2-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
