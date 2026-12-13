# Suraj527/Qwen3.5-9B-StructExtract-v2

## Resumen

Qwen3.5-9B-StructExtract-v2 es un ajuste fino del modelo Qwen/Qwen3.5-9B orientado a la extraccion de datos estructurados a partir de documentos. Lo publica el usuario Suraj527 en Hugging Face y consiste en un export de solo texto del modelo base, con los pesos LoRA ya fusionados en el checkpoint y sin el codificador de vision del modelo original. El resultado es un modelo de 8.953.803.264 parametros (unos 8,95 mil millones) empaquetado en safetensors, con las capas lineales cuantizadas a FP8 por tensor y el resto de tensores en BF16.

El problema que resuelve es concreto: convertir documentos no estructurados en JSON que cumpla un esquema definido. Para ello se entreno mediante SFT con LoRA sobre datos sinteticos etiquetados de forma programatica, lo que permite generar salidas JSON validas contra un schema y validar despues los valores extraidos. Es relevante para pipelines de extraccion documental porque combina la ventana de contexto larga del modelo base (hasta 65.536 tokens segun el ejemplo de despliegue con vLLM) con un modo JSON-object que restringe la generacion al formato esperado.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face; cualquier dato no publicado se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, export de solo texto; sin codificador de vision) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 65536`); limite nativo del modelo base no disponible |
| Tipos de cuantizacion | FP8 por tensor en pesos lineales con activaciones dinamicas; embeddings, cabeza de salida y tensores no cuantizados en BF16; 248 valores de escala de pesos en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (tamano del repo: 11,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5, y conserva su arquitectura de lenguaje. El export elimina el codificador de vision del modelo original, de modo que el checkpoint resultante es de solo texto con 8.953.803.264 parametros antes de cuantizacion. Las capas lineales se almacenan en FP8 nativo por tensor con activaciones dinamicas, mientras que los embeddings, la cabeza de salida y el resto de tensores no cuantizados permanecen en BF16. Ademas se anaden 248 valores de escala de pesos en FP32 (992 bytes) y la configuracion de cuantizacion no introduce parametros adicionales.

El entrenamiento consistio en un SFT con LoRA sobre datos sinteticos de extraccion documento-a-JSON etiquetados de forma programatica, tras lo cual los pesos LoRA se fusionaron en el checkpoint final. La plantilla de chat incluida desactiva el modo de razonamiento (thinking) por defecto y los valores de generacion recomendados son temperatura 0 y top_k 1 para decodificacion greedy en vLLM, con un limite de salida de 2.048 tokens. No se requiere sobrescribir la plantilla ni usar un parser de razonamiento. El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y extraccion de datos estructurados: transforma documentos en JSON que cumple un esquema proporcionado por el usuario.
- Modo JSON-object: restringe la salida al formato JSON mediante `response_format={"type": "json_object"}`.
- Conversacion multi-turno: el pipeline es `text-generation` con etiqueta `conversational`.
- Contexto largo: el ejemplo de despliegue fija `--max-model-len 65536`, lo que permite procesar documentos extensos en una sola peticion.
- Compatibilidad con la API de OpenAI: el modelo se sirve con vLLM y se consume con el cliente estandar de OpenAI.
- Modo de razonamiento desactivado por defecto en la plantilla de chat (etiquetas think no activas salvo configuracion explicita).
- Capacidades de vision: no disponibles; el codificador de vision se omite en este export.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Extraccion de datos de facturas: dado un documento de factura, el modelo devuelve un JSON con campos como `invoice_id` y `total` validados contra un esquema; el modo JSON-object garantiza que la salida sea parseable y el contexto de 65.536 tokens permite incluir el documento completo.
- Procesamiento de contratos y documentos legales: extraccion de partes, fechas, importes y clausulas a un JSON estructurado para su ingesta en bases de datos o sistemas de gestion documental.
- Digitalizacion de formularios y registros: conversion de formularios escaneados (previa OCR) en registros JSON normalizados, con validacion posterior de los valores extraidos.
- Pipelines ETL documentales: integracion como etapa de extraccion dentro de un pipeline que alimente un data warehouse, sirviendose con vLLM y la API compatible con OpenAI.
- Enriquecimiento de tickets y correos: extraccion de entidades y campos clave (remitente, producto, importe, categoria) de comunicaciones de atencion al cliente para su clasificacion automatica.
- Generacion de datasets sinteticos etiquetados: al estar entrenado sobre datos sinteticos programaticamente etiquetados, puede emplearse para producir pares documento-JSON que sirvan de base a otros procesos de anotacion o evaluacion.
- Extraccion en entornos con requisitos de formato estricto: cuando el consumidor downstream exige JSON valido contra un schema, el modo JSON-object y la decodificacion greedy reducen la variabilidad de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 11,0 GB en disco; con pesos lineales en FP8 y el resto en BF16, la huella en memoria es del orden de 11-12 GB para los pesos, mas la cache KV que crece con la longitud de contexto.
- GPU recomendadas: para el contexto maximo de 65.536 tokens se recomienda una GPU con 24 GB o mas (RTX 4090, L40S, A100, H100); para contextos cortos, una GPU de 16-24 GB puede ser suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM para contextos moderados; con 24 GB (RTX 4090) se dispone de margen para contextos mas largos.
- Opciones de despliegue: vLLM (probado con la version 0.35.0), con el comando `vllm serve Suraj527/Qwen3.5-9B-StructExtract-v2 --max-model-len 65536`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Suraj527/Qwen3.5-9B-StructExtract-v2 | ~8,95 mil millones | Hasta 65.536 tokens (segun despliegue) | FP8 + BF16 | Apache-2.0 | Extraccion documento-a-JSON con LoRA fusionado |
| Qwen/Qwen3.5-9B (modelo base) | ~9 mil millones (no confirmado en la informacion) | No disponible | No disponible | Apache-2.0 | Modelo generalista multimodal (incluye vision) |
| Alternativas de extraccion estructurada de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos especializados en extraccion estructurada no puede completarse con la informacion proporcionada; solo se dispone de los datos del modelo base y de este derivado.

## Limitaciones y advertencias

- Riesgo de extraccion incorrecta: el propio autor advierte que, aunque el modo JSON-object restringe la salida al formato JSON, los valores extraidos pueden ser incorrectos y deben validarse para el uso previsto.
- Alucinacion: al ser un modelo generativo, puede producir valores plausibles pero no presentes en el documento; la validacion contra el documento original es imprescindible en produccion.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingue.
- Vision: el codificador de vision se ha eliminado, por lo que el modelo no procesa imagenes directamente; requiere OCR previo para documentos escaneados.
- Licencia: Apache-2.0 permite uso comercial, pero el derivado modifica los pesos del modelo base mediante LoRA fusionado, cambia el comportamiento por defecto del modo thinking y cuantiza a FP8; conviene revisar la licencia del modelo base antes de redistribuir.
- Modo thinking: la plantilla desactiva el razonamiento por defecto; si se activa manualmente, el comportamiento no esta documentado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni validacion externa conocida.
- Formato de salida: el limite de salida recomendado es de 2.048 tokens, lo que puede ser insuficiente para documentos que generen JSON muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/Qwen3.5-9B-StructExtract-v2
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE
- Repositorio de vLLM (referenciado para el despliegue): no se proporciona enlace en la informacion disponible
- Paper, blog o demo: no disponibles
