# onocloud/onoai-onyx-2.5-pro

## Resumen

Onoai Onyx 2.5 Pro es un modelo multimodal de tipo image-text-to-text desarrollado por OnoCloud, construido mediante ajuste fino supervisado sobre el modelo base unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit. Con 8.292.166.656 parametros totales (aproximadamente 8,3 mil millones), hereda la arquitectura Qwen2.5-VL y anade capacidades orientadas a entornos empresariales, con enfasis en OCR y en el cumplimiento normativo ZATCA (la autoridad tributaria de Arabia Saudi).

El modelo se distribuye bajo la licencia propietaria onocloud-sovereign-license y con acceso restringido (gated), lo que lo situa en el segmento de soluciones "soberanas" para empresas que necesitan control sobre el despliegue y la residencia de datos. Su pipeline principal es image-text-to-text, con soporte declarado para conversacion y tareas de extraccion de informacion a partir de imagenes.

Es relevante ahora por la creciente demanda de modelos multimodales ajustados para dominios regulados (facturacion electronica, documentos fiscales, OCR estructurado) donde los modelos generalistas no ofrecen garantias de formato ni de cumplimiento. No obstante, la informacion publica disponible es muy limitada: no hay benchmarks publicados ni una model card detallada mas alla de los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (vision-language) |
| Parametros totales | 8.292.166.656 (aprox. 8,3 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base se distribuye en bnb-4bit; el modelo publicado en safetensors) |
| Idiomas soportados | en (ingles); el tag de idioma incluye "ar" pero la ficha oficial declara solo ingles |
| Licencia | onocloud-sovereign-license (propietaria, acceso gated) |
| Formato de pesos | safetensors |
| Tamano del repo | 16,6 GB |
| Modelo base | unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer decoder-only con un codificador visual integrado que procesa imagenes y texto de forma conjunta. Se trata de una adaptacion mediante ajuste fino supervisado (SFT) sobre la version cuantizada en 4 bits de Unsloth, lo que sugiere un proceso de entrenamiento eficiente en memoria orientado a tareas especificas del dominio empresarial y fiscal.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Los tags del repositorio indican especializacion en OCR y en ZATCA (documentos fiscales saudies), lo que apunta a un dataset de ajuste centrado en documentos, facturas y formularios. No se documentan innovaciones tecnicas propias mas alla de la herencia arquitectonica de Qwen2.5-VL.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Comprension de imagenes y texto combinados (image-text-to-text).
- OCR y extraccion de texto estructurado a partir de documentos e imagenes.
- Procesamiento de documentos fiscales y de cumplimiento ZATCA (facturas electronicas).
- Razonamiento sobre contenido visual para tareas de extraccion de campos.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: declarado solo ingles; el tag "ar" sugiere posible soporte parcial de arabe, no confirmado.
- Modo thinking, vision avanzada o audio: no disponible en la informacion.

## Casos de uso

- Digitalizacion de facturas y documentos fiscales: el modelo puede extraer campos estructurados de imagenes de facturas, aprovechando el ajuste especifico en ZATCA para validar formatos exigidos por la autoridad tributaria saudí.
- Automatizacion de OCR en back-office: procesamiento por lotes de documentos escaneados para poblar sistemas ERP o de contabilidad, con salida en texto o JSON.
- Verificacion de cumplimiento documental: comprobacion de que los documentos presentados cumplen los requisitos de formato y contenido de ZATCA antes de su presentacion.
- Atencion al cliente con soporte visual: gestion de conversaciones donde el usuario adjunta capturas o documentos y el modelo responde en funcion del contenido de la imagen.
- Extraccion de datos de formularios y recibos: conversion de imagenes de recibos, albaranes o formularios en registros estructurados para su ingestion en bases de datos.
- Despliegue soberano en infraestructura propia: al ser un modelo de 8,3 B con pesos safetensors y licencia propietaria, puede alojarse en servidores controlados por la empresa para cumplir requisitos de residencia de datos.
- Asistencia documental interna: resumen y consulta sobre documentos escaneados en flujos de trabajo empresariales con necesidad de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- Cuantizacion en 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits: alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama para versiones GGUF (no se distribuyen GGUF oficiales en el repo).
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Onoai Onyx 2.5 Pro | 8,3 B | no disponible | onocloud-sovereign-license (propietaria, gated) | Hugging Face, acceso restringido |
| Qwen2.5-VL-7B-Instruct | 7 B aprox. | 32k tokens (segun model card de Qwen) | Apache 2.0 | Hugging Face, abierto |
| Llama 3.2 11B Vision | 11 B aprox. | 128k tokens | Llama 3.2 Community License | Hugging Face, abierto con condiciones |
| InternVL 2.5 (8B) | 8 B aprox. | variable | MIT / Apache segun variante | Hugging Face, abierto |

La comparativa se basa en caracteristicas publicas generales de los modelos alternativos; no se dispone de datos de rendimiento de Onyx 2.5 Pro para una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones en Hugging Face, lo que limita la evaluacion y el uso sin aprobacion del proveedor.
- Licencia propietaria onocloud-sovereign-license: las condiciones de uso comercial no estan detalladas en la informacion; es imprescindible revisar el texto completo antes de usarlo en produccion.
- Idiomas: declarado solo ingles; el soporte de arabe es incierto pese al tag "ar".
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en tareas de OCR y extraccion documental; se recomienda validacion posterior.
- Especializacion estrecha: el ajuste en ZATCA puede degradar el rendimiento en dominios distintos al fiscal o documental.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Sesgos: no documentados; heredados potencialmente del corpus de entrenamiento de Qwen2.5-VL.
- Longitud de contexto no confirmada: limita la planificacion de cargas con documentos largos o conversaciones extensas.
- Modelo base cuantizado en 4 bits durante el ajuste: puede introducir perdida de precision respecto a un entrenamiento en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-onyx-2.5-pro
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit
- Modelo original Qwen2.5-VL: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
