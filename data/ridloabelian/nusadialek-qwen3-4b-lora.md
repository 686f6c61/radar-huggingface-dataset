# ridloabelian/nusadialek-qwen3-4b-lora

## Resumen

NusaDialek-4B v1.0 es un adaptador LoRA desarrollado por ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (licencia Apache-2.0). Su objetivo es cubrir las necesidades linguisticas de ocho variedades de lenguas regionales de Indonesia (javanes, sondanes, minangkabau, banjar, banyumasan, bugis, banjar-hulu y bajau), incluyendo la conversion de registro sociolinguistico entre niveles de cortesia (Ngoko a Krama Inggil en javanes, Loma a Lemes en sondanes) y la normalizacion de mensajes con mezcla de codigos a JSON estructurado para pipelines de recuperacion aumentada (RAG).

El adaptador se entrena con rango LoRA r=32 y alpha=64 en precision nativa bf16 sobre una NVIDIA L4, y esta pensado para tareas de traduccion, control de registro cortes, extraccion estructurada y respuesta a preguntas ancladas a contexto con abstencion estricta. Es relevante porque aborda un nicho poco cubierto por los modelos generalistas: la diversidad linguistica de Indonesia mas alla del indonesio estandar, con un enfasis explicito en la cortesia sociolinguistica y en la calidad de la salida estructurada.

Al ser un adaptador PEFT sobre un modelo de 4.000 millones de parametros, hereda la ventana de contexto y las capacidades del Qwen3-4B-Instruct-2507, y se distribuye como safetensors con un repositorio de 0,3 GB. Existe ademas una version independiente en GGUF y Ollama publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de 0,3 GB en repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | bf16 nativo para el adaptador; version GGUF Q4_K_M disponible en repositorio separado |
| Idiomas soportados | id, jv, su, min, ban, bbc, bug, bjn, bew (indonesio, javanes, sondanes, minangkabau, banjar, banyumasan, bugis, banjar-hulu, bajau) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en repositorio independiente |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. La adaptacion se realiza mediante LoRA con rango 32 y alpha 64, entrenado en precision nativa bf16 sobre una GPU NVIDIA L4. El entrenamiento se orienta a cuatro tareas: traduccion entre variedades regionales, conversion de registro cortes (Ngoko a Krama Inggil y Loma a Lemes), normalizacion de mensajes con code-switching a JSON estricto para NusaStack RAG, y respuesta a preguntas ancladas a contexto con abstencion estricta.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El dataset de referencia es ridloabelian/nusadialek-bench, que tambien se usa para la evaluacion no vista (n=400, 50 por variedad y 8 variedades). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en indonesio y ocho variedades regionales.
- Traduccion entre variedades linguisticas de Indonesia (chrF++ y Token-F1 evaluados).
- Conversion de registro sociolinguistico: Ngoko a Krama Inggil (javanes) y Loma a Lemes (sondanes).
- Normalizacion de mensajes con mezcla de codigos (code-switching) a JSON estructurado estricto para pipelines RAG.
- Respuesta a preguntas ancladas a contexto (grounded QA) con abstencion estricta ante informacion no presente.
- Clasificacion de intencion en mensajes con code-switching (100% de acierto en el benchmark no visto).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en comercio electronico local: el modelo normaliza mensajes con mezcla de indonesio y lengua regional a JSON estructurado, lo que permite enrutar consultas de UMKM a un pipeline RAG con campos consistentes.
- Traduccion de contenidos institucionales: conversion de textos entre javanes Ngoko y Krama Inggil o entre sondanes Loma y Lemes para comunicaciones oficiales que requieren registro cortes.
- Moderacion y clasificacion de intencion: la precision del 100% en intent accuracy sobre mensajes con code-switching permite clasificar solicitudes de usuarios en centros de mensajeria.
- Sistemas de preguntas y respuestas sobre documentacion local: el grounded QA con abstencion estricta (94,74% en el benchmark) reduce respuestas inventadas cuando la respuesta no esta en el contexto recuperado.
- Digitalizacion de patrimonio linguistico: generacion de pares de traduccion y normalizacion de variantes regionales para corpus y diccionarios.
- Asistentes conversacionales para administracion publica regional: adaptacion del registro segun el nivel de formalidad exigido por el tramite.
- Preprocesado para NusaStack RAG: el adaptador produce JSON estricto (90,22% de pass estricto) que alimenta indices de recuperacion sin postprocesado manual.

## Benchmarks y rendimiento

Evaluacion no vista sobre n=400 (50 por variedad, 8 variedades), comparando el modelo base sin ajustar con el adaptador LoRA:

| Tarea / Metrica | Qwen3-4B-Instruct-2507 sin ajustar | NusaDialek-4B v1.0 (LoRA r=32) |
|---|---:|---:|
| Translation chrF++ (n=136) | 34,52 | 40,36 |
| Translation Token-F1 (n=136) | 31,86% | 39,37% |
| Polite Register Accuracy global (n=80) | 11,25% | 43,75% |
| Jawa Krama Inggil y Sunda Lemes (n=32) | 0,00% | 37,50% |
| Code-Switch JSON Strict Pass (n=92) | 0,00% | 90,22% |
| Code-Switch Intent Accuracy (n=92) | 0,00% | 100,00% |
| Grounded QA Overall Acc (n=92) | 57,61% | 68,48% |
| Strict Abstention Accuracy (n=38) | 97,37% | 94,74% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en bf16 para el modelo base de 4.000 millones de parametros; el adaptador LoRA anade una huella minima (repositorio de 0,3 GB).
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), A100, H100 o RTX 4090 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16; en cuantizacion Q4_K_M cabe en GPUs con 4-6 GB.
- Opciones de despliegue: PEFT con transformers, vLLM, TGI, llama.cpp y Ollama mediante la version GGUF publicada (ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDialek-4B v1.0 (LoRA) | 4.000 M | no disponible | Lenguas regionales de Indonesia, registro cortes, JSON RAG | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3-4B-Instruct-2507 | 4.000 M | no disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Modelos especializados en lenguas de Indonesia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; la unica comparacion documentada es contra el modelo base sin ajustar.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 para su uso, lo que anade dependencia y peso en el despliegue.
- El benchmark no visto es de tamano reducido (n=400, con subconjuntos de 32 a 136 ejemplos), por lo que las metricas tienen intervalos de confianza amplios.
- La precision en registro cortes es del 43,75% global y del 37,50% en Krama Inggil y Lemes, lo que indica que la conversion de registro aun falla en mas de la mitad de los casos.
- La abstencion estricta empeora ligeramente respecto al modelo base (94,74% frente a 97,37%), lo que sugiere un pequeno incremento del riesgo de responder sin contexto suficiente.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- No se especifica la longitud de contexto efectiva del adaptador; debe asumirse la del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni garantias.
- El modelo esta orientado a variedades linguisticas de Indonesia; su rendimiento en castellano u otras lenguas no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusadialek-bench
- Version GGUF y Ollama: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
