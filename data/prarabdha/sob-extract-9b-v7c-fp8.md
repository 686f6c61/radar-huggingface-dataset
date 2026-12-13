# Prarabdha/sob-extract-9b-v7c-fp8

## Resumen

sob-extract-9b-v7c-fp8 es un modelo de extraccion de informacion estructurada publicado por el usuario Prarabdha en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, orientado especificamente a la generacion de salidas estructuradas en formato JSON para la extraccion de datos a partir de documentos de negocio. El sufijo "sob-extract" sugiere un enfoque en documentos de tipo "statement of business" o similar, aunque la model card no detalla el dominio exacto.

El modelo se distribuye en formato FP8 (punto flotante de 8 bits) mediante la libreria compressed-tensors, lo que reduce el peso de los pesos y facilita el despliegue en infraestructura con memoria limitada. La arquitectura declarada es qwen3_5_text, lo que indica que hereda la pila transformer de la familia Qwen3.5 en su variante de texto. Con 9 mil millones de parametros, se situa en la gama media, apta para despliegues en una sola GPU profesional.

La relevancia de este modelo radica en su especializacion: frente a modelos generalistas, ofrece un ajuste orientado a tareas de extraccion con salida JSON, un caso de uso muy demandado en pipelines de automatizacion documental. No obstante, la ausencia de documentacion publica, benchmarks y datos de entrenamiento limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun tag) |
| Parametros totales | 9B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun tag); el campo license aparece como no disponible |
| Formato de pesos | safetensors (con cuantizacion compressed-tensors) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5. La variante publicada incorpora cuantizacion FP8 mediante compressed-tensors, una tecnica que almacena los pesos en 8 bits con esquemas de compresion por bloques, reduciendo el uso de memoria aproximadamente a la mitad respecto a FP16 sin requerir recalibracion en inferencia en GPUs compatibles.

No se dispone de informacion sobre el proceso de ajuste fino: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni tecnicas de alineacion. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. La unica indicacion sobre el entrenamiento es la orientacion a structured-output y extraccion de informacion de documentos de negocio, inferida de los tags.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Generacion de salidas estructuradas en JSON (tags structured-output y json).
- Extraccion de informacion de documentos de negocio (tag business-documents).
- Ajuste especifico para tareas de information-extraction.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Extraccion de campos de facturas y albaranes: el modelo puede recibir el texto de un documento y devolver un JSON con campos como importe, fecha o proveedor, aprovechando su ajuste a structured-output.
- Procesamiento de contratos y polizas: extraccion de clausulas, partes implicadas y fechas en formato JSON para su volcado en bases de datos relacionales.
- Automatizacion de onboarding documental: conversion de formularios y documentos de negocio en registros estructurados dentro de un pipeline ETL.
- Enriquecimiento de CRM: a partir de correos y notas de negocio, generar JSON con entidades y atributos para su ingestion automatica.
- Extraccion en pipelines de RAG: usar el modelo como extractor previo que normaliza documentos no estructurados antes de indexarlos.
- Validacion de documentos en back-office: generar salidas JSON comparables contra un esquema predefinido para detectar campos faltantes o inconsistentes.
- Prototipado rapido en una sola GPU: gracias a su tamano de 9B y cuantizacion FP8, permite desplegar un extractor especializado en una GPU profesional sin infraestructura distribuida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: L40S, A100, H100 o cualquier GPU con soporte nativo de FP8 (Ada Lovelace o Hopper).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs con menos de 12 GB requeriria cuantizacion adicional a 4 bits, no publicada.
- Opciones de despliegue: vLLM (soporte de compressed-tensors FP8), TGI y transformers con kernels compatibles; llama.cpp/Ollama no soportan directamente el formato compressed-tensors sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sob-extract-9b-v7c-fp8 | 9B | no disponible | apache-2.0 (tag) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | segun modelo base | Hugging Face |
| Otros extractores JSON de 7-9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre entrenamiento, datos, evaluacion ni uso previsto.
- Cero descargas y cero likes: el modelo no ha sido validado por la comunidad.
- Riesgo de alucinacion inherente a los modelos generativos; en extraccion estructurada puede inventar campos o valores no presentes en el documento.
- La licencia aparece como no disponible en el campo license, aunque el tag indica apache-2.0; conviene verificar antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- La cuantizacion FP8 puede degradar ligeramente la precision respecto al modelo en BF16, especialmente en tareas de extraccion exacta.
- Requiere infraestructura con soporte de FP8 y compressed-tensors; no es portable a todos los runtimes de inferencia.
- Sin benchmarks ni validacion externa, no es recomendable para produccion sin una evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/Prarabdha/sob-extract-9b-v7c-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
