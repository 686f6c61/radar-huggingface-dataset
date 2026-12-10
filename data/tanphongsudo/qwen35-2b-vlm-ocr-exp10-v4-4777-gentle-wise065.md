# tanphongsudo/qwen35-2b-vlm-ocr-exp10-v4-4777-gentle-wise065

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo, orientado a la extraccion estructurada de documentos vietnamitas mediante vision y OCR. Se distribuye como un checkpoint fusionado (merged) de 16 bits en formato bfloat16, con 2.213.241.664 parametros totales segun los pesos safetensors del repositorio. La tarea principal es la conversion de imagenes de documentos en JSON estructurado (Part 1 Schema-Guided JSON) y la induccion de esquemas (Part 2 Schema Induction), lo que lo posiciona como una herramienta especializada para pipelines de digitalizacion documental en vietnamita.

El modelo pertenece a la familia Qwen3.5 y hereda la arquitectura multimodal del base (image-text-to-text), aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento mas alla de la nomenclatura del experimento ("exp10 v4 4777 diverse llm_only r16 gentle seed=777 merged bf16 alpha=0.65 16.78MP S0"). Es relevante por su enfoque practico en un nicho concreto (OCR y extraccion documental en vietnamita) y por su tamano reducido, que permite despliegue en hardware modesto.

No obstante, se trata de un modelo de investigacion sin descargas ni interacciones en Hugging Face en el momento de la consulta, con licencia no especificada, lo que limita su adopcion en produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos bfloat16 fusionados) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del base Qwen/Qwen3.5-2B, con revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`, exportado como checkpoint fusionado (merged) en bfloat16. La nomenclatura del experimento sugiere el uso de LoRA (r16, alpha=0.65) con semilla 777 y un entrenamiento "gentle", aunque la model card no confirma explicitamente la tecnica ni el numero de tokens de entrenamiento. El tag "llm_only" sugiere que el ajuste se centro en la parte linguistica del modelo multimodal, mientras que "16.78MP" podria referirse a la resolucion o al volumen de imagenes del dataset, sin que haya confirmacion oficial.

No se dispone de informacion sobre la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Toda la informacion adicional sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Procesamiento de imagenes de documentos (image-text-to-text) para tareas de OCR.
- Extraccion estructurada de documentos en JSON guiado por esquema (Schema-Guided JSON).
- Induccion de esquemas (Schema Induction) a partir de documentos.
- Soporte de conversaciones multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se ha confirmado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha confirmado modo thinking, vision avanzada, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo puede recibir la imagen de una factura y devolver un JSON con campos estructurados (fecha, importe, proveedor), adecuado para pipelines contables automatizados.
- Extraccion de datos de formularios administrativos: conversion de documentos escaneados en estructuras JSON validadas contra un esquema predefinido, util en tramitacion publica o seguros.
- Procesamiento de documentos de identidad: lectura de campos como nombre, numero de documento y fecha de nacimiento en documentos vietnamitas, integrable en procesos de onboarding (KYC).
- Induccion de esquemas para documentos no tipificados: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos relevante, facilitando la creacion de plantillas de extraccion.
- Enriquecimiento de bases de datos documentales: conversion masiva de archivos PDF o imagenes a registros JSON para su carga en sistemas de gestion documental.
- Asistencia en traduccion de documentos: combinando OCR y generacion de texto, puede transcribir y traducir contenido vietnamita a ingles para revisiones internas.
- Prototipado rapido en entornos de investigacion: su tamano de 2,2B parametros permite experimentar en una sola GPU consumer con cuantizacion, sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 6-8 GB en funcion de la longitud de contexto).
- En cuantizacion de 8 bits: alrededor de 2,2-3 GB de VRAM; en 4 bits: aproximadamente 1,5-2 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para inferencia en bfloat16 sin cuantizar; GPUs con 8 GB o mas para cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) usando cuantizacion.
- Opciones de despliegue: transformers (libreria indicada), vLLM, TGI o llama.cpp si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp10-v4-4777-gentle-wise065 | 2,21B | no disponible | vi, en | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | multilingue | no disponible | Hugging Face |
| Otros VLM de ~2B para OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- Modelo de investigacion con 0 descargas y 0 interacciones: no hay evidencia de validacion por parte de la comunidad.
- Idiomas limitados a vietnamita e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en la extraccion de campos: los valores JSON generados deben validarse contra el esquema y, cuando sea posible, contra el documento original.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni posibles sesgos en documentos vietnamitas.
- Longitud de contexto no documentada: puede limitar el procesamiento de documentos extensos o conversaciones largas.
- Sin benchmarks publicados: no es posible estimar su calidad frente a alternativas sin una evaluacion propia.
- La model card es muy escueta y no detalla el proceso de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp10-v4-4777-gentle-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
