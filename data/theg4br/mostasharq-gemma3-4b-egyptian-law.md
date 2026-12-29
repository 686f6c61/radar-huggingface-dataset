# theg4br/MostasharQ-Gemma3-4B-Egyptian-Law

## Resumen

MostasharQ Gemma 3 4B Egyptian Law es un ajuste fino (SFT) del modelo `unsloth/gemma-3-4b-it` de Google, desarrollado por el usuario theg4br, especializado en responder preguntas sobre derecho egipcio tanto en arabe estandar moderno (MSA) como en arabe coloquial egipcio. El modelo cubre la Constitucion egipcia, mas de 20 estatutos y jurisprudencia del Tribunal de Casacion y del Tribunal Constitucional Supremo, y esta disenado para integrarse en flujos de generacion aumentada por recuperacion (RAG) donde las respuestas deben fundamentarse exclusivamente en articulos legales aportados como contexto.

El repositorio contiene los pesos fusionados completos en 16 bits (safetensors, ~8,6 GB en dos shards), lo que permite su uso directo con Transformers, vLLM, TGI o endpoints de Hugging Face Inference sin necesidad de aplicar el adaptador LoRA. El ajuste se realizo sobre un conjunto de 2.562 ejemplos ChatML repartidos en 12 categorias, con enfasis declarado en la extraccion exacta de penas y en la rechazo de premisas falsas (articulos inexistentes).

Es relevante porque demuestra que un modelo base pequeno (4.300 millones de parametros) puede especializarse en un dominio juridico muy localizado manteniendo la licencia Apache-2.0, con mejoras sustanciales respecto al baseline anterior del mismo autor basado en Qwen2.5-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), heredada de `unsloth/gemma-3-4b-it`; pipeline declarado `image-text-to-text` |
| Parametros totales | 4.300.079.472 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (Gemma 3 4B soporta hasta 128K en su configuracion original; el ejemplo de despliegue con vLLM usa `--max-model-len 4096`) |
| Tipos de cuantizacion | Repositorio principal en bfloat16 (16 bits); existe un repo separado de GGUF (`theg4br/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF`) |
| Idiomas soportados | Arabe estandar moderno (`ar`) y arabe egipcio (`arz`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, ~8,6 GB), biblioteca `transformers` |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 4B IT, una arquitectura transformer con capacidad multimodal (entrada de imagen y texto). El ajuste se realizo mediante SFT (supervised fine-tuning), probablemente con LoRA/QLoRA utilizando las herramientas de Unsloth, segun las etiquetas del repo (`unsloth`, `sft`), y posteriormente se fusionaron los adaptadores para generar los pesos en 16 bits. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal especificas.

El conjunto de entrenamiento es `theg4br/mostasharq-egyptian-law-chatml`, con 2.562 ejemplos en formato ChatML repartidos en 12 categorias, frente a los ~2.200 ejemplos de una sola plantilla de la version anterior. El dominio abarca la Constitucion egipcia, mas de 20 estatutos y sentencias del Tribunal de Casacion y del Tribunal Constitucional Supremo. La model card indica que Gemma 3 fusiona la instruccion `system` en el primer turno `user`, detalle relevante para construir plantillas de prompt correctas en produccion.

## Capacidades

- Generacion de texto conversacional en arabe estandar y arabe coloquial egipcio.
- Respuesta a preguntas juridicas fundamentadas en articulos legales proporcionados en el contexto (patron RAG).
- Extraccion exacta de penas, terminos de prision y rangos de multas minimos y maximos.
- Rechazo de premisas falsas: detecta articulos inexistentes y rechaza responder, segun las evaluaciones declaradas.
- Honestidad ante evidencia parcial: responde la parte fundamentada y se niega a inventar datos ausentes (por ejemplo, cuantias de tasas no presentes en el contexto).
- Comparacion y sintesis de multiples articulos.
- Capacidad multimodal heredada del modelo base (entrada de imagen), aunque la model card no documenta evaluaciones de vision en el ajuste.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Asistencia juridica en atencion al ciudadano: el modelo responde en arabe egipcio coloquial a preguntas sobre derechos laborales o penales, usando como contexto los articulos recuperados de una base legal, lo que reduce la barrera linguistica para usuarios no expertos.
- Sistemas RAG legales internos de despachos: se inserta en un pipeline donde un retriever obtiene articulos relevantes y el modelo sintetiza la respuesta con citas, aprovechando su tendencia declarada a no inventar articulos ausentes.
- Extraccion estructurada de penas para bases de datos juridicas: dada una consulta sobre un articulo concreto, el modelo devuelve terminos exactos de prision y rangos de multa, util para poblar fichas normativas automatizadas.
- Deteccion de premisas falsas en consultas de usuarios: el modelo rechaza preguntas que citan articulos inexistentes (como la "Materia 999" en las pruebas del autor), funcion util en chatbots que deben evitar confirmar bulos legales.
- Formacion y simulacion para estudiantes de Derecho: permite plantear preguntas en dialogo multi-turno sobre comparativas entre articulos (por ejemplo, 53 frente a 97) con respuestas estructuradas.
- Validacion previa de contratos y clausulas: el modelo puede contrastar numeros o porcentajes de penalizacion de un contrato con el texto legal aportado, aunque las evaluaciones muestran una precision del 6/10 en preguntas de dos partes, por lo que requiere supervision humana.
- Traduccion y explicacion de texto legal a lenguaje llano: conversion de articulos en MSA a explicaciones en arabe coloquial egipcio para comunicacion con clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una evaluacion cualitativa propia sobre tareas de derecho egipcio en RAG:

| Tarea | Resultado declarado |
|---|---|
| Extraccion de pena (articulo 281) | 10 / 10 |
| Trampa de premisa falsa (articulo 999) | 10 / 10 |
| Honestidad ante evidencia parcial (articulo 163 + tasas) | 10 / 10 |
| Comparacion y sintesis (53 frente a 97) | 8 / 10 |
| Numeros de contrato (pregunta de dos partes) | 6 / 10 |
| Distractor multitdocumento (3 citas) | 5 / 10 |

Comparativa cualitativa declarada frente al modelo anterior `Qwen2.5-3B` del mismo autor:

| Dimension | Qwen2.5-3B (anterior) | Gemma 3 4B (actual) |
|---|---|---|
| Fluidez en arabe y egipcio | Ocasionalmente torpe, eco de plantillas | MSA y egipcio naturales |
| Anti-alucinacion en articulos vacios o falsos | Inconsistente | 10 / 10 |
| Extraccion exacta de penas | Derivas o truncamientos | 10 / 10 |
| Comparacion multiarticulo | Plantillas rigidas y repetitivas | 8 / 10 |
| Conjunto de entrenamiento | v1 (~2.200 filas, una plantilla) | v2 (2.562 filas, 12 categorias) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,6 GB solo de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB de VRAM para longitudes de contexto moderadas.
- Cuantizacion GGUF disponible en el repositorio `theg4br/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF`: permite ejecucion en GPUs consumer de 8 GB con cuantizaciones de 4-5 bits, aunque los tamanos exactos no estan detallados en la informacion proporcionada.
- GPU recomendadas: A100, H100 o L40S para servicio en produccion con vLLM o TGI en 16 bits; RTX 4090 (24 GB) o RTX 3090 (24 GB) aptas para inferencia single-GPU.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB).
- Opciones de despliegue: Transformers, vLLM (la model card incluye ejemplo `vllm serve ... --dtype bfloat16 --max-model-len 4096`), TGI, Hugging Face Inference Endpoints y llama.cpp/Ollama mediante los GGUF del repo hermano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MostasharQ Gemma 3 4B Egyptian Law | 4,30 B | No disponible (ejemplo vLLM a 4.096) | Evaluacion propia: 10/10 en extraccion de penas y anti-alucinacion, 8/10 en sintesis | Apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de crear la ficha |
| MostasharQ Qwen2.5-3B Egyptian Law (GGUF) | ~3 B | No disponible | Inconsistente en premisas falsas y drift en penas segun su comparativa | No disponible en la informacion | Hugging Face (legacy) |
| Gemma 3 4B IT (`unsloth/gemma-3-4b-it`) | 4,30 B | Hasta 128K en la configuracion original | Modelo generalista; sin especializacion legal egipcia | Apache-2.0 | Hugging Face, ampliamente usado |
| Otros modelos legales arabes del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un asistente de investigacion juridica basado en IA, no un abogado licenciado ni un sustituto de asesoria legal profesional, segun su propio descargo de responsabilidad.
- La legislacion egipcia se modifica periodicamente; las citas deben verificarse siempre en las publicaciones oficiales.
- Riesgo de alucinacion en articulos, tasas o cuantias no presentes en el contexto: las pruebas del autor muestran 6/10 en preguntas de dos partes y 5/10 con distractores multitdocumento.
- Cobertura linguistica limitada a arabe estandar y arabe egipcio; no se declara soporte para otros dialectos ni otros idiomas.
- La longitud de contexto efectiva del ajuste no esta documentada; el ejemplo de vLLM sugiere 4.096 tokens como maximo practico.
- Puntos fuertes de la evaluacion son pruebas internas del autor, no benchmarks independientes ni conjunto de validacion publico.
- La licencia Apache-2.0 permite uso comercial, pero la precision juridica del modelo en produccion requiere revision por profesionales humanos.
- Estado del repositorio en el momento de crear la ficha: 0 descargas y 0 likes, lo que implica ausencia de validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theg4br/MostasharQ-Gemma3-4B-Egyptian-Law
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/theg4br/mostasharq-egyptian-law-chatml
- Repositorio GGUF y adaptador LoRA: https://huggingface.co/theg4br/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF
- Modelo anterior (legacy) basado en Qwen2.5-3B: https://huggingface.co/theg4br/MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF
