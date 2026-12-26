# ridloabelian/nusadialek-qwen3-4b-lora

## Resumen

NusaDialek-4B v1.0 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por Ridlo Abelian. Su objetivo es especializar un modelo de 4.000 millones de parametros en el tratamiento de ocho variedades linguisticas de Indonesia (jv, su, min, ban, bbc, bug, bjn, bew) junto con el indonesio estandar (id), incorporando conversion de registro sociolinguistico (Ngoko a Krama Inggil en javanes, Loma a Lemes en sundanes), normalizacion de mensajes con mezcla de codigos a JSON estructurado y respuesta a preguntas fundamentada en contexto con abstención estricta.

El adaptador se entrena con rango LoRA r=32 y alpha=64 en precision nativa bf16 sobre una GPU NVIDIA L4, y se publica bajo licencia Apache-2.0. El repositorio ocupa 0,5 GB y se distribuye en formato safetensors compatible con la libreria PEFT. Forma parte del ecosistema NusaStack v2.4 y NusaBench 1.0, descrito en el informe tecnico arXiv:2612.31735.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: el multilingüismo regional de Indonesia con control de registro formal y salida JSON estricta, capacidades criticas para sistemas de atencion al cliente, RAG y automatizacion de pequenos negocios (UMKM) en la region.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA acoplado (r=32, alpha=64) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se publica en bf16; existe version GGUF del modelo fusionado (Q4_K_M disponible via Ollama) |
| Idiomas soportados | id, jv, su, min, ban, bbc, bug, bjn, bew |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 montado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento se realizo en precision nativa bf16 sobre NVIDIA L4. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal es la especializacion por adaptador de bajo rango para tareas linguisticas muy concretas: traduccion entre ocho variedades regionales, conversion de registro formal, normalizacion de code-switching a JSON y QA con abstención estricta. El adaptador se evalua sobre NusaDialek-Bench Unseen Test (400 casos, 50 por variedad), lo que permite medir la transferencia a datos no vistos.

## Capacidades

- Generacion de texto en indonesio y ocho variedades regionales (javanes, sundanes, minangkabau, balines, banyumasan, bugines, banjar, betawi).
- Traduccion entre variedades y hacia/desde indonesio estandar.
- Conversion de registro sociolinguistico: Ngoko a Krama Inggil (javanes) y Loma a Lemes (sundanes).
- Normalizacion de mensajes con mezcla de codigos (code-switching) a JSON estructurado estricto.
- Clasificacion de intencion en mensajes code-switched.
- Respuesta a preguntas fundamentada en contexto (grounded QA) con abstención estricta cuando la respuesta no esta en el contexto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Atencion al cliente en Indonesia: el modelo gestiona conversaciones en variedades regionales y convierte el registro del cliente al formal (Krama Inggil o Lemes) cuando el contexto lo requiere, con una precision de registro del 70% en la evaluacion del autor.
- Normalizacion de mensajes UMKM a JSON: pequenos negocios reciben pedidos en mezcla de indonesio y lengua regional; el adaptador los convierte a JSON estricto (96,74% de pass estricto en el benchmark) para alimentar un pipeline RAG (NusaStack).
- Traduccion de contenidos regionales: traduccion de avisos, formularios o documentacion entre las ocho variedades y el indonesio estandar, con chrF++ de 40,39 en el conjunto no visto.
- Clasificacion de intenciones en mensajes code-switched: enrutamiento de peticiones a departamentos o flujos automatizados con un 100% de precision de intencion reportada en el benchmark.
- QA fundamentada sobre documentacion local: responder preguntas sobre normativa o catalogos usando solo el contexto proporcionado, con abstención cuando la respuesta no aparece (88,04% de precision global y 94,74% de abstención estricta).
- Asistentes conversacionales con control de cortesia: ajuste automatico de registro segun el interlocutor en servicios publicos o comercio, reduciendo la necesidad de reglas manuales por lengua.
- Generacion de respuestas multilingues en soporte tecnico regional: combinacion de indonesio estandar y variedad local en un mismo hilo conversacional.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NusaDialek-Bench Unseen Test (400 casos, 50 por variedad x 8). Los valores `verified: false` indican que no estan verificados de forma independiente.

| Tarea / metrica | Qwen3-4B-Instruct-2507 sin ajustar | NusaDialek-4B v1.0 (LoRA r=32) |
|---|---:|---:|
| Translation chrF++ (n=136) | 34,52 | 40,39 |
| Translation Token-F1 (n=136) | 31,86% | 39,26% |
| Polite Register Accuracy Overall (n=80) | 11,25% | 70,00% |
| Jawa Krama Inggil & Sunda Lemes Acc (n=32) | 0,00% | 50,00% |
| Code-Switch JSON Strict Pass (n=92) | 0,00% | 96,74% |
| Code-Switch Intent Accuracy (n=92) | 0,00% | 100,00% |
| Grounded QA Overall Acc (n=92) | 73,91% | 88,04% |
| Strict Abstention Accuracy (n=38) | 97,37% | 94,74% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion Q4_K_M (GGUF) se reduce a unos 2,5-3,5 GB.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento del adaptador), A100, H100 para despliegue en servidor; RTX 4090 y RTX 3090 para inferencia local en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (RTX 3070/4060 Ti en adelante) y en tarjetas con 4 GB usando la version GGUF Q4_K_M.
- Opciones de despliegue: PEFT con transformers para el adaptador; llama.cpp, Ollama (via el repositorio GGUF hermano `ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M`), vLLM y TGI para el modelo fusionado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque linguistico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDialek-4B v1.0 (LoRA) | 4B base + adaptador | no disponible | 9 idiomas de Indonesia, registro formal, JSON estricto | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Multilingue generalista | Apache-2.0 | Hugging Face |
| Modelos generalistas de 4B (p. ej. Llama 3.1 8B, Gemma 2 9B) | 8-9B | 8K-128K segun modelo | Multilingue amplio, sin especializacion regional indonesia | Licencias propias | Hugging Face |

La comparativa se limita al modelo base y a alternativas generalistas de tamano cercano; no se dispone de datos comparativos con otros adaptadores especializados en lenguas de Indonesia en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmark son declarados por el autor y marcados como `verified: false`; no hay verificacion independiente.
- La precision de registro formal en javanes Krama Inggil y sundanes Lemes es del 50% en el conjunto evaluado, insuficiente para produccion sin supervision humana.
- La abstención estricta baja ligeramente respecto al modelo sin ajustar (94,74% frente a 97,37%), lo que indica una pequena perdida de cautela tras el ajuste.
- Riesgo de alucinacion en QA fundamentada: la precision global es del 88,04%, por lo que un 11,96% de respuestas puede ser incorrecta o no fundamentada.
- Cobertura linguistica limitada a nueve idiomas; no se garantiza comportamiento fuera de ese conjunto.
- El adaptador requiere cargar el modelo base Qwen3-4B-Instruct-2507; no es un modelo autonomo salvo en la version GGUF fusionada.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3-4B-Instruct-2507.
- No se especifica la longitud de contexto soportada; conviene validarla antes de desplegar en escenarios de contexto largo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- Dataset NusaDialek-Bench: https://huggingface.co/datasets/ridloabelian/nusadialek-bench
- Version GGUF y Ollama: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Informe tecnico arXiv: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
