# nirantk/interflash-9B-scratchpad-fp8

## Resumen

Interflash-9B-scratchpad-fp8 es un modelo de extraccion estructurada de informacion derivado de Qwen/Qwen3.5-9B, publicado por el usuario nirantk en Hugging Face. Se trata de un ajuste fino mediante un adaptador LoRA de rango 16 fusionado en los pesos base, entrenado especificamente para la System One Extraction Challenge: dado un texto de documento, una pregunta y un esquema JSON, el modelo devuelve directamente el objeto JSON de respuesta.

El modelo es exclusivamente de texto: se han eliminado el torre de vision y la cabeza de prediccion multi-token del modelo original, quedando una arquitectura Qwen3_5ForCausalLM de 32 capas en BF16 con 9.197.093.888 parametros totales. El repositorio ocupa 11,5 GB y los pesos se distribuyen en formato safetensors con cuantizacion FP8, lo que reduce los requisitos de memoria frente a la version BF16.

Su relevancia radica en el enfoque: en lugar de pedir al modelo que razone antes de responder, la plantilla de chat fuerza un bloque de pensamiento vacio, de modo que la generacion produce unicamente el JSON de salida. Esto lo hace adecuado para pipelines de extraccion de datos a gran escala donde la latencia y la previsibilidad del formato importan mas que el razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), 32 capas, sin torre de vision ni cabeza de prediccion multi-token |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de uso con max_model_len=32768) |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8); el modelo base es BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 32 capas. Sobre esa base se entreno un adaptador LoRA de rango 16 con ejemplos de extraccion compuestos por texto de documento, pregunta, esquema JSON y respuesta JSON de referencia, en el formato plano de peticion del harness SOB (system prompt y mensaje de usuario), con la respuesta escrita unicamente como objeto JSON. Posteriormente el adaptador se fusiono en los pesos base. Durante la conversion se elimino la torre de vision y la cabeza de prediccion multi-token, dejando el modelo como Qwen3_5ForCausalLM puro en BF16 antes de la cuantizacion a FP8.

La innovacion principal esta en la plantilla de chat: se mantiene la plantilla estandar de Qwen3.5 salvo que el prompt de generacion escribe siempre un bloque de pensamiento vacio (etiquetas think), de forma que el modelo responde sin razonamiento intermedio independientemente de si la peticion activa enable_thinking. La configuracion de generacion fija temperatura 0 y un maximo de 2.048 tokens nuevos, lo que refuerza la determinacion y la brevedad de las salidas. No se especifican en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y extraccion estructurada de informacion a partir de documentos, transcripciones y texto OCR.
- Salida en JSON conforme a un esquema proporcionado por el usuario.
- Soporte de response_format en la API de chat-completions de vLLM, ademas de funcionar sin el.
- Modo de respuesta sin razonamiento: el bloque de pensamiento se emite vacio de forma forzada.
- Procesamiento de entradas de texto de hasta 32.768 tokens.
- Integracion con transformers y con vLLM mediante trust_remote_code.
- Capacidades de tool calling, agentes o vision: no disponibles en esta variante (la torre de vision fue eliminada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de campos en documentos escaneados: se alimenta el texto OCR junto con la pregunta y el esquema JSON, y el modelo devuelve el objeto estructurado listo para insertar en base de datos.
- Procesamiento de transcripciones de llamadas y reuniones: a partir del texto de la transcripcion se extraen entidades, acciones o acuerdos en un formato JSON fijo, aprovechando la ventana de 32.768 tokens para conversaciones largas.
- Pipelines de ingesta documental a gran escala: con temperatura 0 y salida limitada a 2.048 tokens, la generacion es determinista y acotada, lo que facilita el procesamiento por lotes con vLLM.
- Enriquecimiento de datos para busqueda o analitica: se extraen atributos estructurados de textos no estructurados para poblar indices o tablas analiticas.
- Automatizacion de back office: extraccion de datos de facturas, contratos o formularios en texto plano hacia esquemas JSON validables aguas abajo.
- Servicio de extraccion via API: despliegue con `vllm serve` y la API compatible con OpenAI, exponiendo un endpoint de chat-completions que acepta response_format para garantizar el esquema de salida.
- Normalizacion de registros: conversion de texto libre en campos canonicos definidos por un esquema, util en procesos de deduplicacion y limpieza de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 suman aproximadamente 9,2 GB (9.197.093.888 parametros a 1 byte por parametro), a los que hay que anadir la cache KV para contextos de hasta 32.768 tokens; el repo completo ocupa 11,5 GB.
- GPU recomendadas: A100 (40 u 80 GB) o H100 para despliegues con contexto completo y concurrencia; una RTX 4090 (24 GB) permite cargar los pesos FP8 con margen para cache KV moderada.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM para contextos cortos, y en 24 GB para contextos mas largos.
- Opciones de despliegue: vLLM (recomendado por el autor, con `vllm serve` y API compatible con OpenAI) y transformers; no se mencionan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| interflash-9B-scratchpad-fp8 | 9,2 B | 32.768 tokens | Extraccion estructurada, sin razonamiento | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | Modelo generalista multimodal con cabeza multi-token | Apache-2.0 | Hugging Face |
| Alternativas de extraccion estructurada de 7-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es con su modelo base: interflash elimina vision y prediccion multi-token, fuerza respuestas sin bloque de pensamiento y anade el ajuste LoRA para extraccion, a costa de perder generalidad y capacidades multimodales. No se dispone de datos de benchmarks que permitan comparar su rendimiento en extraccion con otras alternativas.

## Limitaciones y advertencias

- Modelo especializado: el ajuste LoRA esta orientado a extraccion estructurada; su rendimiento en tareas generales de conversacion o codigo puede degradarse respecto al base.
- Sin vision: la torre de vision fue eliminada, por lo que no procesa imagenes; requiere texto OCR previo para documentos escaneados.
- Razonamiento desactivado de forma forzada: la plantilla escribe siempre un bloque de pensamiento vacio, lo que impide usar el modo de razonamiento aunque se solicite enable_thinking.
- Riesgo de alucinacion y de JSON invalido si el esquema o la pregunta son ambiguos; se recomienda validar la salida contra el esquema en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados; conviene validar el comportamiento en castellano antes de desplegarlo.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-9B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Requiere trust_remote_code en vLLM y transformers, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirantk/interflash-9B-scratchpad-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- System One Extraction Challenge: no disponible
- Paper, blog o repositorio adicionales: no disponibles
