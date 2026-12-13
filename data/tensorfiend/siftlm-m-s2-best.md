# tensorfiend/SiftLM-M-S2-best

## Resumen

SiftLM-M-S2-best es un ajuste fino (post-entrenamiento) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario tensorfiend y publicado bajo licencia Apache 2.0. Se trata de un checkpoint fusionado en BF16, sin cuantizacion, orientado especificamente a la extraccion estructurada de informacion (structured extraction) y a la generacion de salidas JSON conformes a esquema. El modelo fue preparado para el System One Extraction Challenge celebrado en Bengaluru en diciembre de 2026.

El modelo parte de la revision fijada `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen3.5-4B y cuenta con 4.539.265.536 parametros unicos. Su entrenamiento se centra en el modo "system one": generacion directa de JSON sin cadenas de razonamiento largas, con la etiqueta think desactivada por defecto, de forma que las respuestas se produzcan por debajo del limite de 30 segundos por peticion que imponia el desafio.

La relevancia del modelo reside en su especializacion: no es un modelo generalista, sino un extractor de datos estructurados entrenado sobre dominios sinteticos con agregaciones exactas en Decimal (extractos bancarios, facturas, hilos de correo de compras, transcripciones de llamadas, actas de reuniones, informes de laboratorio, manifiestos de envio y documentos web). Es una pieza pensada para pipelines de extraccion de datos, no para conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3.5-4B la define; no se especifica en la model card) |
| Tipos de cuantizacion | Checkpoint publicado en BF16 sin cuantizar; cuantizaciones posteriores (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3.5-4B y se ha obtenido fusionando un adaptador (identificado en la model card como `/runs/SiftLM-M-S2/best`) sobre el checkpoint base. El post-entrenamiento se realizo en BF16 completo con perdida de entropia cruzada restringida a la completion (completion-only cross-entropy), es decir, solo se calcula el error sobre los tokens de salida y no sobre el prompt.

Los datos de entrenamiento combinan dos fuentes: por un lado, el dataset Apache 2.0 `LiquidAI/structured-extraction`, limitado a 1.000 filas; por otro, "mundos sinteticos" generados de forma determinista con verdad de referencia primero (ground-truth-first) en diez dominios, con agregaciones calculadas exactamente en Decimal. Los dominios cubiertos incluyen extractos bancarios, facturas GST, hilos de correo de compras B2B, llamadas de pedido y soporte transcritas por ASR, reuniones multiponente, informes de laboratorio, manifiestos de envio, documentos web y de administracion, y escenarios de distraccion multi-documento de entre 4K y 16K tokens. El autor declara explicitamente cero entrenamiento sobre `interfaze-ai/sob` en cualquier split, y mantiene las 130 filas de `interfaze-ai/system-one-extraction` como conjunto de evaluacion reservado durante la iteracion.

La innovacion tecnica principal es la supervision en modo dual sin razonamiento (zero-thinking dual-mode supervision): se entrena con `enable_thinking=False` y con un cierre inmediato y vacio de la etiqueta think bajo la plantilla por defecto, de modo que el modelo emite JSON directo sin pasos intermedios de razonamiento. Esto reduce la latencia y encaja con el limite de 30 segundos por peticion del desafio.

## Capacidades

- Generacion de texto orientada a extraccion de datos estructurados.
- Salida JSON conforme a esquema (json-schema) para extraccion de campos.
- Extraccion en modo "system one": respuesta directa sin cadena de razonamiento, con la etiqueta think desactivada por defecto.
- Procesamiento de documentos largos y multi-documento con distractores de 4K a 16K tokens.
- Agregaciones numericas exactas en Decimal sobre los datos extraidos.
- Manejo de dominios especializados: financiero (extractos, facturas), comercial (correos B2B), transcripciones ASR (llamadas de pedido y soporte), reuniones multiponente, informes de laboratorio, manifiestos de envio y documentos web.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno apunta en direccion contraria (extraccion directa).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible (el modelo es de texto; las transcripciones ASR se tratan como texto de entrada).

## Casos de uso

- Extraccion de datos de extractos bancarios: el modelo recibe el texto de un extracto y devuelve un JSON con movimientos, fechas, importes y saldos, con agregaciones calculadas en Decimal para evitar errores de redondeo en sumas y totales.
- Procesamiento de facturas y documentos fiscales: extraccion de campos como numero de factura, base imponible, impuestos y total a partir de facturas GST, adecuado por su entrenamiento especifico en este dominio y su salida conforme a esquema.
- Enriquecimiento de hilos de correo de compras B2B: a partir de cadenas de correos, el modelo extrae lineas de pedido, cantidades, precios y condiciones, devolviendo una estructura lista para insertar en un ERP.
- Transcripcion y estructuracion de llamadas de pedido o soporte: dado el texto transcrito por ASR, el modelo identifica entidades del pedido o incidencias y las devuelve en JSON, lo que permite automatizar la entrada de datos en sistemas de atencion al cliente.
- Actas y resumenes estructurados de reuniones multiponente: extraccion de acuerdos, responsables y acciones a partir de transcripciones con varios hablantes.
- Extraccion de resultados de informes de laboratorio: conversion de informes en texto a estructuras con analitos, valores y unidades, con agregaciones exactas para totales o medias.
- Procesamiento de manifiestos de envio y documentos logisticos: extraccion de remitente, destinatario, bultos y pesos para integrarse en sistemas de trazabilidad.
- Pipelines de documentos con distractores: al estar entrenado con escenarios multi-documento de 4K a 16K tokens, puede seleccionar la informacion relevante entre varios documentos y descartar el ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluacion sobre `interfaze-ai/system-one-extraction`, aunque menciona que esas 130 filas se reservaron para evaluacion durante la iteracion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para los pesos (4.539 millones de parametros x 2 bytes), mas memoria para activaciones y cache KV; en la practica se recomienda reservar 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, en torno a 3 GB de pesos. No se han publicado cuantizaciones oficiales del checkpoint.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para inferencia en BF16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 (RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); en 8 GB seria necesario cuantizar.
- Opciones de despliegue: vLLM y TGI para servidores con GPU; llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas); transformers con safetensors como opcion directa.
- Latencia y throughput: no disponibles. El autor indica que el diseno zero-thinking busca respuestas por debajo de 30 segundos por peticion, pero no aporta cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiftLM-M-S2-best | 4.539 M | no disponible | Extraccion estructurada / JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Modelos de extraccion estructurada de 3-7B (genericos) | 3-7B | variable | Extraccion / JSON | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible: no se han publicado benchmarks del modelo ni se dispone de cifras del base Qwen3.5-4B en la informacion proporcionada. La principal diferencia frente al base es la especializacion en extraccion estructurada con salida JSON directa y agregaciones exactas en Decimal.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta post-entrenado para extraccion estructurada; su rendimiento en conversacion abierta, codigo general o matematicas no esta documentado y probablemente sea inferior al del base.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores cuando el esquema o el documento de entrada son ambiguos; en produccion conviene validar la salida contra el JSON schema y contra reglas de negocio.
- Sesgos conocidos: no disponibles. El entrenamiento con datos sinteticos deterministas puede introducir un sesgo hacia los formatos y dominios cubiertos (diez dominios concretos), con posible degradacion en documentos fuera de ese reparto.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva y los idiomas soportados no se especifican; el entrenamiento se describe en ingles y sobre documentos de dominios concretos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones; conviene revisar la licencia del base antes de desplegar en produccion.
- Checkpoint unico en BF16: no hay cuantizaciones oficiales ni versiones GGUF, lo que limita el despliegue en hardware modesto sin trabajo adicional de conversion.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni evaluaciones independientes.
- El modelo se entreno sin datos de `interfaze-ai/sob` y con las 130 filas de `interfaze-ai/system-one-extraction` reservadas para evaluacion, por lo que su comportamiento en ese conjunto no se ha publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/SiftLM-M-S2-best
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de extraccion estructurada: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Dataset de evaluacion reservado: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Dataset no utilizado en entrenamiento: https://huggingface.co/datasets/interfaze-ai/sob
