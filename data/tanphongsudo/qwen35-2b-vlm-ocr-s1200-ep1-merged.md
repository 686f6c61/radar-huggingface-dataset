# tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-merged

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-merged` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo. Se trata de un modelo de vision-lenguaje (VLM) especializado en extraccion estructurada de documentos vietnamitas, concretamente en dos tareas: extraccion de JSON guiada por esquema (Part 1) e induccion de esquema (Part 2). El modelo se distribuye como un merge en precision de 16 bits (bfloat16) de los pesos ajustados.

El modelo resuelve el problema de convertir documentos vietnamitas en datos estructurados JSON, una tarea relevante para pipelines de digitalizacion documental, automatizacion de procesos administrativos y extraccion de informacion en entornos donde el vietnamita es el idioma principal. Con 2.213.241.664 parametros totales, es un modelo compacto que puede desplegarse en hardware modesto.

El ajuste se realizo durante 1 epoca sobre el conjunto de datos VI_DocJSON_V2 (train_full_1200) con un prompt unificado S0. Los resultados reportados por el autor en el conjunto de desarrollo (100 ejemplos) son de 93,69 y en el conjunto Golden6 de 93,51. La relevancia actual del modelo radica en su especializacion en OCR y extraccion documental en vietnamita, un nicho con pocas alternativas open source de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, vision-lenguaje) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (16 bits, merge); no se documentan otras |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,4 GB |
| Modelo base | Qwen/Qwen3.5-2B (revision 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de exportacion | merged |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-2B, un transformer multimodal disenado para tareas de imagen-texto (pipeline image-text-to-text). Al tratarse de un merge de los pesos ajustados, conserva la arquitectura del modelo base: un codificador visual acoplado a un modelo de lenguaje transformer. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas o mecanismo de atencion en la informacion proporcionada.

El entrenamiento consistio en un ajuste fino de 1 epoca sobre el conjunto VI_DocJSON_V2 (train_full_1200), compuesto por 1200 ejemplos de entrenamiento, con un prompt unificado S0 para las dos tareas de extraccion documental. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales. Los resultados reportados por el autor son de 93,69 en el conjunto de desarrollo (100 ejemplos) y 93,51 en el conjunto Golden6, metricas que sugieren una alta fidelidad en la tarea de extraccion estructurada, aunque no se especifica la metrica exacta empleada.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada a partir de imagenes de documentos.
- Conversion de documentos vietnamitas a JSON guiado por esquema (schema-guided JSON extraction).
- Induccion de esquema (schema induction): inferencia de la estructura de datos a partir de un documento sin esquema previo.
- Procesamiento de imagen y texto conjuntamente (image-text-to-text).
- Soporte de conversacion multi-turno (tag conversational).
- Capacidades multilingues limitadas a vietnamita e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo puede recibir la imagen de una factura y devolver un JSON estructurado con los campos relevantes (importes, fechas, emisor), adecuado por su entrenamiento especifico en extraccion guiada por esquema.
- Extraccion de datos de formularios administrativos: conversion de documentos oficiales vietnamitas en registros estructurados para su volcado en bases de datos o sistemas de gestion documental.
- Induccion de esquema en documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura de campos del documento (Part 2), util para exploracion inicial de corpus documentales.
- Automatizacion de procesos de back-office: integracion en pipelines que reciben documentos escaneados y necesitan salida JSON para su validacion posterior, aprovechando el tamano compacto del modelo para despliegue en servidores modestos.
- Procesamiento de documentos en ingles con estructura similar: aunque el foco es el vietnamita, el soporte de ingles permite abordar documentos bilingues o plantillas en ingles.
- Prototipado rapido de soluciones OCR estructuradas: al ser un modelo de 2,2 mil millones de parametros en bf16, puede ejecutarse en GPUs de consumo para pruebas y desarrollo antes de escalar a produccion.
- Asistencia en la conversion de archivos historicos: extraccion de datos de documentos escaneados de baja calidad mediante el codificador visual del modelo base.

## Benchmarks y rendimiento

Los unicos datos de rendimiento proporcionados por el autor son las metricas de evaluacion interna sobre sus propios conjuntos:

| Conjunto | Metrica | Resultado |
|---|---|---|
| Dev (100 ejemplos) | no especificada | 93,69 |
| Golden6 | no especificada | 93,51 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparaciones con modelos similares en estos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,4 GB solo para los pesos, mas el overhead del codificador visual y las activaciones; se recomienda al menos 8 GB de VRAM para inferencia comoda.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100, H100; tambien es viable en GPUs de consumo como RTX 3060 (12 GB) o superiores.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en bf16; con cuantizacion a 8 bits o 4 bits (si se generan pesos GGUF/AWQ, no documentados) cabria en GPUs de 6 GB.
- Opciones de despliegue: transformers (libreria documentada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo transformers con safetensors es probable que sea convertible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-merged | 2,21 B | no disponible | no disponible | OCR y extraccion JSON en vietnamita |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | no disponible | VLM generalista |
| Otros VLM de ~2 B (p. ej. Qwen2-VL-2B) | ~2 B | no disponible | no disponible | VLM generalista |

No se dispone de datos de rendimiento comparativos con alternativas en la informacion proporcionada. La comparativa se limita a parametros y especializacion; los datos de contexto y licencia de los modelos alternativos no estan disponibles en la informacion facilitada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para extraccion documental en vietnamita; su rendimiento en otras tareas o idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en el JSON de salida, especialmente con documentos de baja calidad o esquemas ambiguos.
- Idiomas limitados a vietnamita e ingles; no se garantiza soporte de otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3.5-2B y del repositorio antes de usarlo en produccion.
- Entrenamiento de solo 1 epoca sobre 1200 ejemplos: el ajuste es ligero, lo que puede limitar la robustez ante dominios documentales no representados en el conjunto de entrenamiento.
- Sin datos publicos de benchmarks estandar ni de evaluacion independiente; las metricas reportadas son internas del autor.
- No se documenta la longitud de contexto, lo que impide planificar el procesamiento de documentos muy extensos o multiples paginas.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Configuracion de envio: submission_config.json (incluido en el repositorio)
