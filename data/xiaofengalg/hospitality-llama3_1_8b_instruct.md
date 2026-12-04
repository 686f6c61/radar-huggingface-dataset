# XiaofengAlg/Hospitality-llama3_1_8B_instruct

## Resumen

Hospitality-llama3_1_8B_instruct es un ajuste fino (fine-tuning) del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, publicado por el usuario XiaofengAlg en Hugging Face. El modelo está especializado en el dominio de la hostelería y la restauración, tal como indican sus etiquetas ("hotel", "住宿_餐饮_酒店", que se traduce como alojamiento, restauración y hoteles). Se ha entrenado sobre el dataset BAAI/IndustryInstruction_Hospitality-Catering, derivado del conjunto más amplio BAAI/IndustryInstruction, lo que sugiere un enfoque en instrucciones específicas del sector hostelero.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.1 8B Instruct, con 8.030.261.248 parámetros totales según los pesos en safetensors, y hereda las capacidades generales del modelo base (generación de texto, razonamiento, código y soporte multilingüe) mientras añade una capa de especialización vertical para tareas del sector hotelero y de restauración.

Es relevante para desarrolladores que necesiten un asistente conversacional de dominio específico en chino e inglés dentro del ámbito hostelero, aunque su adopción es muy limitada: cero descargas y cero "likes" en el momento de la consulta, y el repositorio está restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de acceder a los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta 128.000 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | chino e ingles (segun las etiquetas "中英文"); no se detalla la cobertura del resto de idiomas |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer decoder-only de Llama 3.1 8B Instruct. No se dispone de informacion detallada sobre hiperparametros, numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. Lo que si se conoce es que el ajuste se realizo sobre el dataset BAAI/IndustryInstruction_Hospitality-Catering, un subconjunto del dataset BAAI/IndustryInstruction orientado a instrucciones del sector de alojamiento y restauración, y que las etiquetas del repositorio indican un enfoque bilingüe chino-ingles.

No se documentan innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, modos de razonamiento extendido, etc.) mas alla de las que ya incorpora el modelo base. La ficha del repositorio no incluye model card detallada con la metodologia de entrenamiento, por lo que cualquier dato sobre la composicion del dataset o el proceso de ajuste debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en chino e ingles, heredada del modelo base Llama 3.1 8B Instruct.
- Especializacion en instrucciones del dominio hostelero y de restauración (reservas, atención al cliente, descripcion de servicios, politicas de hotel, menus y similares), segun el dataset de entrenamiento.
- Razonamiento y respuesta a instrucciones multi-turno, gracias a la base instruct.
- Generacion de codigo y matematicas basicas, como capacidad heredada del modelo base (no se ha verificado su degradacion tras el fine-tuning).
- Soporte de tool calling / function calling: no confirmado para este fine-tuning; el modelo base Llama 3.1 lo soporta, pero no hay evidencia de que se haya preservado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Atencion al cliente hotelera automatizada: el modelo puede gestionar conversaciones multi-turno sobre reservas, politicas de cancelacion y servicios del hotel en chino e ingles, aprovechando su ajuste sobre instrucciones del sector.
- Asistente de reservas y disponibilidad: integrado en un chatbot de recepcion para responder consultas sobre habitaciones, tarifas y extras, con respuestas en el idioma del huesped.
- Generacion de descripciones de servicios y menus: redaccion de fichas de restaurante, descripciones de platos y textos promocionales adaptados al tono del establecimiento.
- Soporte a personal de restauracion: respuestas a preguntas frecuentes sobre alergenos, ingredientes o maridajes, como base de una herramienta interna de consulta.
- Traduccion y localizacion de contenido hostelero: conversion de material promocional y politicas entre chino e ingles para cadenas con clientela internacional.
- Formacion de personal: generacion de escenarios de role-play y preguntas de evaluacion para programas de onboarding en hoteles y restaurantes.
- Clasificacion y enrutado de consultas: uso como componente de un pipeline que categoriza mensajes de clientes (queja, reserva, informacion) antes de derivarlos al equipo adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para los pesos, mas overhead de KV cache y activaciones; en la practica se recomiendan 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB para los pesos; en 4 bits, en torno a 4-5 GB, mas overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4090 o GPUs con 16 GB o mas para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; no se publican pesos GGUF en el repositorio, por lo que habria que generarlos a partir de los safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hospitality-llama3_1_8B_instruct | 8.030 M | no disponible (base: 128.000) | Hosteleria y restauracion (chino/ingles) | llama3.1 | Gated, 0 descargas |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8.030 M | 128.000 | Generalista | llama3.1 | Publico, ampliamente usado |
| Qwen2.5-7B-Instruct | ~7.600 M | 32.768 (hasta 131.072 con RoPE) | Generalista, fuerte en chino | Apache 2.0 (variantes) | Publico |
| Mistral-7B-Instruct-v0.3 | ~7.250 M | 32.768 | Generalista | Apache 2.0 | Publico |

La comparativa se limita a parametros y contexto porque no hay benchmarks publicados para el modelo especializado. Frente al modelo base, la unica diferencia verificable es el ajuste de dominio; frente a alternativas generalistas, ofrece especializacion vertical pero con menor transparencia y adopcion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar del modelo base, puede heredar sesgos de Llama 3.1.
- Riesgo de alucinacion: alto en datos factuales del sector (tarifas, disponibilidad, normativa) si no se ancla con recuperacion externa; el fine-tuning no garantiza veracidad.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva de este fine-tuning no esta confirmada; el soporte se limita a chino e ingles segun las etiquetas, sin datos sobre otros idiomas.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso comercial (politica de uso aceptable, obligaciones de atribucion y limites para empresas con mas de 700 millones de usuarios mensuales); debe revisarse antes de un despliegue en produccion.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion a la automatizacion de descargas.
- Madurez: cero descargas y cero "likes" en el momento de la consulta, sin model card detallada ni benchmarks; no se recomienda para produccion sin una evaluacion propia exhaustiva.
- Falta de formatos cuantizados oficiales: no se publican pesos GGUF ni AWQ/GPTQ, lo que obliga a generarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XiaofengAlg/Hospitality-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset de instrucciones del sector: https://huggingface.co/datasets/BAAI/IndustryInstruction_Hospitality-Catering
- Dataset general de industria: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
