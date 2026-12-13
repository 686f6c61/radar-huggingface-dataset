# Suraj527/Qwen3.5-9B-StructExtract-bf16

## Resumen

Qwen3.5-9B-StructExtract-bf16 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Suraj527, orientado especificamente a la extraccion de datos estructurados en formato JSON a partir de documentos. Se trata de una exportacion solo de texto del modelo base: el codificador de vision ha sido eliminado y los pesos del modelo de lenguaje incorporan los pesos LoRA ya fusionados, fruto de un entrenamiento supervisado (SFT) sobre datos sinteticos de extraccion documento-a-JSON etiquetados de forma programatica.

El modelo conserva la arquitectura transformer del Qwen3.5-9B original con 8.953.803.264 parametros en BF16 sin cuantizar, y una ventana de contexto que, segun los ejemplos de despliegue de la model card, se sirve con hasta 65.536 tokens (`--max-model-len 65536`). Su propuesta de valor es concreta: convertir documentos en JSON validable contra un esquema, con una plantilla de chat que desactiva el modo de razonamiento (thinking) por defecto y unos valores de generacion deterministas (temperatura 0, top_k 1) pensados para decodificacion greedy en vLLM.

Es relevante para equipos que necesitan un extractor especializado y desplegable en infraestructura propia con licencia Apache-2.0, sin depender de APIs cerradas. No obstante, es un modelo muy reciente y de nicho (publicado en diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta), por lo que su validacion en produccion corre por cuenta del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (segun ejemplo de despliegue con `--max-model-len 65536`) |
| Tipos de cuantizacion | BF16 (bfloat16) sin cuantizar; no se publican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 17,9 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | LoRA SFT con pesos fusionados |
| Salida maxima por defecto | 2.048 tokens |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros, del que se conserva unicamente la torre de texto (el codificador de vision se omite en esta exportacion). Sobre esa base se aplico un ajuste fino con LoRA mediante SFT supervisado, usando datos sinteticos de extraccion documento-a-JSON generados y etiquetados de forma programatica. Posteriormente, los pesos LoRA se fusionaron en los pesos del modelo de lenguaje, dando lugar a un checkpoint unico en BF16 sin cuantizacion, almacenado integramente en safetensors.

Una modificacion tecnica destacable respecto al modelo base es la plantilla de chat: desactiva el modo de razonamiento (thinking) por defecto, de modo que no requiere anulacion de plantilla ni parser de razonamiento en el servidor. Los valores de generacion por defecto son temperatura 0 y top_k 1 (decodificacion greedy), con un limite de 2.048 tokens de salida, lo que encaja con el modo JSON-object de la API compatible con OpenAI. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset sintetico ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Extraccion de datos estructurados: convierte documentos en JSON conforme a un esquema proporcionado por el usuario.
- Generacion de texto conversacional en formato chat multi-turno.
- Salida restringida a JSON mediante `response_format={"type": "json_object"}` en la API compatible con OpenAI.
- Generacion determinista por defecto (temperatura 0, top_k 1), adecuada para tareas de extraccion reproducible.
- Modo de razonamiento (thinking) desactivado por defecto en la plantilla de chat.
- Solo texto: no procesa imagenes ni audio (el codificador de vision fue eliminado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking esta desactivado por defecto.

## Casos de uso

- Extraccion de datos de facturas: a partir del texto de una factura, el modelo devuelve JSON con campos como `invoice_id` y `total` validados contra un esquema, tal como ilustra la model card; el determinismo (temperatura 0) facilita la reproducibilidad.
- Procesamiento de formularios y documentos administrativos: conversion de campos clave a JSON para su carga en bases de datos o ERP, con validacion posterior contra el esquema.
- Enriquecimiento de pipelines ETL: integracion como paso de normalizacion documento-a-registro estructurado antes de almacenar en un data warehouse.
- Digitalizacion de contratos y documentos legales: extraccion de partes, fechas y clausulas a un JSON tipado que alimente un sistema de gestion documental.
- Automatizacion de back office: conversion de correos o textos no estructurados en registros JSON para tickets, pedidos o reclamaciones.
- Servicio interno de extraccion via API: despliegue con vLLM y cliente compatible con OpenAI para exponer un endpoint de extraccion JSON a otras aplicaciones internas.
- Preprocesado para RAG estructurado: transformar documentos en registros JSON normalizados antes de indexarlos en un sistema de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8.953.803.264 parametros x 2 bytes), mas memoria para KV cache y overhead del runtime; en la practica se recomienda reservar bastante mas, especialmente con contexto largo.
- Contexto largo: servir con `--max-model-len 65536` incrementa significativamente el consumo de KV cache; conviene dimensionar la GPU en funcion del numero de secuencias concurrentes.
- GPU recomendadas: A100 (40/80 GB) o H100 para produccion con contexto largo y concurrencia; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: el modelo en BF16 no cabe comodamente en GPUs de consumo de 24 GB (RTX 4090) sin cuantizacion; no se publican variantes cuantizadas (GGUF, AWQ, GPTQ) en la informacion disponible.
- Opciones de despliegue: vLLM es el runtime documentado en la model card; tambien es compatible con la libreria transformers. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-StructExtract-bf16 | 8,95 B | 65.536 | Extraccion documento-a-JSON (LoRA fusionado) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista multimodal (incluye vision) | Apache-2.0 | Hugging Face |
| Otros extractores JSON especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste frente al modelo base ni frente a alternativas especializadas.

## Limitaciones y advertencias

- Los valores extraidos pueden ser incorrectos aunque la salida sea JSON valido: la propia model card advierte de que deben validarse para el uso previsto.
- Riesgo de alucinacion en campos ausentes o ambiguos del documento; el modo JSON solo restringe el formato, no la veracidad del contenido.
- Entrenado sobre datos sinteticos etiquetados programaticamente: puede no generalizar bien a dominios documentales reales alejados de la distribucion de entrenamiento.
- Solo texto: no procesa documentos escaneados como imagen; requiere un paso OCR previo.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Modo de razonamiento desactivado por defecto; no esta pensado para tareas de razonamiento complejo o multi-paso.
- Modelo de nicho y muy reciente, sin descargas ni validacion comunitaria registrada; su robustez en produccion no esta contrastada.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado que modifica los pesos del modelo base conviene revisar las condiciones heredadas del modelo original.
- No se publican variantes cuantizadas, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/Qwen3.5-9B-StructExtract-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE
