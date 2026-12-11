# XiaofengAlg/Transport-llama3_1_8B_instruct

## Resumen

Transport-llama3_1_8B_instruct es un ajuste fino (fine-tuning) del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, desarrollado por el usuario XiaofengAlg y publicado en Hugging Face. El modelo está especializado en el dominio del transporte (交通运输) y ha sido entrenado mediante la técnica de instruction tuning sobre datasets de instrucciones industriales (BAAI/IndustryInstruction_Transportation y BAAI/IndustryInstruction). Resuelve el problema de adaptar un modelo generalista de 8.000 millones de parámetros a vocabulario, terminología y tareas específicas del sector transporte, manteniendo las capacidades conversacionales del modelo base.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1, con 8.030.261.248 parámetros totales y una ventana de contexto de 128.000 tokens heredada del modelo base. Está pensado para generación de texto conversacional bilingüe (chino e inglés) en contextos de industria del transporte, y es relevante para equipos que necesiten un asistente especializado en este vertical sin recurrir a modelos de mayor tamaño.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo se distribuye bajo la licencia llama3.1 y el repositorio ocupa 16,1 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato original safetensors en bf16/fp16) |
| Idiomas soportados | chino (zh) e ingles (en), segun los tags del repositorio |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre esta base se aplicó un ajuste fino supervisado (SFT) de instruction tuning, presumiblemente mediante Llama-Factory (etiqueta "llama-factory" en el repositorio), utilizando los datasets BAAI/IndustryInstruction_Transportation y BAAI/IndustryInstruction, orientados a instrucciones del dominio industrial y del transporte.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá de la especialización de dominio. El modelo conserva las capacidades del base, incluyendo tool calling y modo conversacional, aunque no hay evidencia publicada de que el fine-tuning las preserve íntegramente.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Respuesta a instrucciones especializadas en terminología y tareas del sector transporte.
- Razonamiento general y respuesta a preguntas, heredados del modelo base Llama 3.1 8B Instruct.
- Soporte de tool calling / function calling (capacidad del modelo base, no verificada tras el fine-tuning).
- Capacidades multilingües limitadas a chino e inglés según los tags del repositorio.
- Modo instructivo (chat) orientado a asistencia en dominios industriales.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de atención al cliente en empresas de transporte: el modelo puede gestionar conversaciones multi-turno sobre incidencias de envíos, tarifas y plazos de entrega, apoyándose en la ventana de 128.000 tokens del modelo base para incorporar documentación de políticas de la empresa.
- Consulta de normativa y documentación del sector: dado su ajuste sobre instrucciones de transporte, puede responder preguntas sobre reglamentación, clasificación de mercancías o procedimientos aduaneros en chino e inglés.
- Generación de respuestas para portales de logística: redacción automática de descripciones de servicios, condiciones de transporte y comunicaciones con clientes en ambos idiomas.
- Soporte interno a operadores: asistencia conversacional para conductores o gestores de flota que necesiten resolver dudas operativas en lenguaje natural.
- Extracción y estructuración de información de documentos de transporte: con tool calling (si se preserva del base) podría integrarse en pipelines que consulten sistemas de seguimiento o bases de datos de envíos.
- Prototipado de asistentes verticales: al ser un modelo de 8B, permite desplegar un chatbot especializado en hardware de gama media sin costes de un modelo mayor, útil para validar productos antes de escalar.
- Traducción técnica chino-inglés en contextos de transporte: aprovechando el bilingüismo del modelo base y la especialización de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB solo para pesos, más overhead de KV cache; se recomienda 24 GB o más para contextos largos.
- VRAM estimada en cuantización 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones según el tamaño de parámetros, no verificadas para este modelo concreto).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto completo; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference, etiqueta presente en el repo), llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transport-llama3_1_8B_instruct | 8,03B | 128.000 | Transporte (fine-tuning) | llama3.1 | Gated en Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 | General | llama3.1 | Gated en Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | 128.000 | General (multilingüe amplio) | Apache 2.0 | Abierto |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.000 | General | Apache 2.0 | Abierto |

La ventaja diferencial del modelo reside en su especialización en transporte y su bilingüismo chino-inglés; frente a alternativas abiertas como Qwen2.5 o Mistral, ofrece menor flexibilidad de licencia y menor comunidad, pero mayor ajuste al vertical. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia en Hugging Face, lo que añade fricción para despliegues automatizados.
- Licencia llama3.1: impone restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales, requisitos de atribución y políticas de uso aceptable) que deben revisarse antes de producción.
- Riesgo de alucinación inherente a los modelos de 8B, potencialmente mayor en terminología especializada si el dataset de instrucciones no cubre todos los subtemas del transporte.
- Idiomas limitados a chino e inglés según los tags; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la mejora frente al modelo base ni de posibles regresiones en capacidades generales tras el fine-tuning.
- Comunidad y soporte muy reducidos (2 descargas, 0 likes en el momento de la consulta): riesgo de falta de mantenimiento y de casos de uso validados.
- No se documenta si el tool calling y las capacidades de agente del modelo base se preservan tras el ajuste.
- Fecha de actualización del repositorio (2026-12-04) posterior a la de creación, sin changelog público que explique los cambios.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/Transport-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset de instrucciones de transporte: https://huggingface.co/datasets/BAAI/IndustryInstruction_Transportation
- Dataset de instrucciones industriales: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Llama 3.1 (Meta): https://ai.meta.com/blog/meta-llama-3-1/
- Llama-Factory (framework de fine-tuning): https://github.com/hiyouga/LLaMA-Factory
