# noorfatima4428/qwen2.5-0.5b-urdu-en-chat-cpt2

## Resumen

`noorfatima4428/qwen2.5-0.5b-urdu-en-chat-cpt2` es un modelo de lenguaje conversacional bilingüe urdu-inglés derivado de Qwen/Qwen2.5-0.5B, desarrollado por el usuario noorfatima4428 como proyecto de semestre de la asignatura CS 417 (NUST SEECS). El modelo parte de los pesos de Qwen2.5-0.5B y aplica un proceso de preentrenamiento continuado (continual pre-training) sobre todos sus parámetros con 250 millones de tokens (187,5 M en urdu y 62,5 M en inglés de replay desde FineWeb), seguido de un ajuste supervisado (SFT) con LoRA sobre 61.926 ejemplos bilingües de conversación.

Resuelve el problema de que el modelo base Qwen2.5-0.5B prácticamente no produce respuestas coherentes en urdu: el modelo fine-tuneado obtiene una perplejidad en urdu de 3,70 frente a 13,21 del modelo base, y responde en el idioma en que se le pregunta. Su relevancia radica en ser un caso reciente y reproducible de adaptación lingüística completa (todos los pesos, no solo adaptadores) de un modelo de 0,5B parámetros para un idioma de bajos recursos como el urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en CPT y SFT) |
| Tipos de cuantizacion | no disponible en la model card; el repositorio solo incluye pesos safetensors en bf16/fp32 |
| Idiomas soportados | urdu (ur) e inglés (en) |
| Licencia | other / research-use-only (uso exclusivamente para investigación) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint Qwen2.5-0.5B (494 millones de parámetros, transformer denso). Sobre ella se aplican dos fases. La primera es un preentrenamiento continuado (CPT) de todos los pesos con predicción de siguiente token sobre 250 M tokens: 187,5 M tokens de urdu procedentes de 395.909 documentos del corpus de la asignatura, más 62,5 M tokens de inglés de replay de HuggingFaceFW/fineweb. Se usó longitud de secuencia 1024, 65.536 tokens por paso durante 3.814 pasos, AdamW con learning rate 5e-05 y scheduler coseno con 115 pasos de warm-up, semilla 1337, autocast en bf16 sobre pesos fp32 y una única RTX 4090 durante 3,9 h. El corpus se reconstruyó desde fuentes públicas y falta el 5,9% correspondiente a un rastreo propio.

La segunda fase es un SFT con LoRA sobre 61.926 ejemplos bilingües (11,75 M tokens, 44% urdu por tokens, 3.510 multiturno) en plantilla ChatML de Qwen, con pérdida solo sobre los turnos del asistente. Los ejemplos incluyen conjuntos abiertos de instrucciones y datos creados para el proyecto: 142 hechos básicos escritos a mano (Pakistán, calendario, números, mundo, ciencia, religión, literatura urdu) repetidos hasta 36 veces en urdu y 8 en inglés, preguntas sobre el propio modelo, saludos y gracias, hechos de Wikidata en ambos idiomas y 1.061 preguntas en urdu respondidas con «I am not sure». El LoRA usa r=64, alpha=128, dropout 0,05 sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, 1 época, lotes de 64 conversaciones (968 pasos), learning rate 0,0002 y longitud máxima 1024 (40 min). También se entrenaron las filas de embedding de las etiquetas think (`<|im_start|>` y `<|im_end|>`) para que el modelo cierre su turno, y el adaptador se fusionó en los pesos en bf16.

## Capacidades

- Generación de texto conversacional en urdu e inglés, respondiendo en el idioma de la pregunta.
- Instrucciones de chat en plantilla ChatML, con soporte de `apply_chat_template` de transformers.
- Respuestas multi-turno (3.510 ejemplos multiturno en el SFT).
- Conocimiento de 142 hechos básicos enseñados explícitamente: el modelo responde 132 en urdu y 135 en inglés con formulaciones nunca vistas en entrenamiento.
- Preguntas sobre sí mismo y saludos: 17 de 22 preguntas de este tipo respondidas según lo previsto en urdu.
- Reconocimiento de incertidumbre: responde «I am not sure» ante 1.061 preguntas de urdu que no sabe contestar.
- Tareas de evaluación cubiertas: preguntas y respuestas, resumen y traducción (72 prompts, 36 en urdu y 36 en inglés).
- Sin capacidades de vision, audio, tool calling ni agentes documentadas: no disponible.

## Casos de uso

- Asistente conversacional en urdu para hablantes nativos: el modelo mantiene conversaciones de hasta 1024 tokens de contexto en ChatML y responde en urdu cuando se le pregunta en urdu (perplejidad de 3,70 en el test en urdu).
- Traducción inglés-urdu y urdu-inglés: la evaluación incluye prompts de traducción y el SFT contempla ejemplos bilingües; el modelo gestiona ambos idiomas en el mismo checkpoint.
- Respuestas a preguntas factuales básicas sobre Pakistán, el calendario, números y literatura urdu: responde 80 de 454 hechos de Wikidata en urdu (frente a 2 del modelo base) gracias a los 142 hechos enseñados repetidamente.
- Resumen de texto corto en urdu e inglés: tarea incluida en la evaluación del modelo; conveniente por su tamaño (0,5B) para entornos con recursos limitados.
- Investigación en adaptación lingüística de modelos pequeños: caso reproducible de CPT completo + SFT LoRA con todos los hiperparámetros y datasets publicados en la model card.
- Punto de partida para fine-tuning posterior en urdu: al ser un modelo de 494 M parámetros cabe en una RTX 4090 en SFT y sirve de base para tareas específicas en urdu.
- Despliegue de bajo coste en CPU/GPU consumer para demos: modelos Qwen2-0.5B se sirven con transformers, llama.cpp, Ollama o TGI, aunque no hay conversión GGUF publicada.

## Benchmarks y rendimiento

Evaluación del autor: perplejidad en test (1 M tokens, fp32), juicio de google/gemma-4-12B-it en 4-bit sobre 72 prompts (1-5) y hechos en urdu sobre 454 hechos de Wikidata (entre paréntesis, lo que obtendría una respuesta aleatoria del tipo correcto). Decodificación greedy, hasta 512 tokens nuevos.

| Modelo | PPL urdu | PPL inglés | Juez urdu (todos / otros) | Juez inglés (todos / otros) | Hechos urdu (azar) |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | 13,21 | 20,79 | 1,27 / 1,36 | 3,21 / 3,23 | 2 (3) |
| Qwen2.5-0.5B-Instruct | 14,20 | 22,15 | 1,40 / 1,53 | 3,93 / 3,80 | 4 (5) |
| Primer chat model (LoRA CPT) | 5,81 | 23,29 | 3,36 / 3,25 | 3,92 / 3,81 | 12 (7) |
| Mismo CPT, SFT sin hechos básicos | 3,58 | 22,86 | 3,73 / 3,70 | 3,87 / 3,73 | 73 (33) |
| Mismos datos SFT, sin CPT | 10,37 | 22,80 | 3,22 / 2,96 | 4,02 / 3,69 | 45 (22) |
| **Este modelo** | 3,70 | 23,27 | 4,02 / 3,73 | 3,96 / 3,62 | 80 (24) |

El efecto del CPT frente al mismo SFT desde el base: diferencia emparejada del juez de +0,73 en urdu (IC 95% +0,45 a +1,05; sign test p < 0,001; 13 victorias, 20 empates, 3 derrotas), +0,69 en prompts no factuales de urdu y −0,06 en inglés; perplejidad en urdu un 64% menor. Sobre 142 hechos enseñados preguntados con formulaciones no vistas: 132 respuestas correctas en urdu y 135 en inglés, frente a 28 y 77 sin esos ejemplos.

## Requisitos de hardware

- VRAM estimada: en bf16 los 494 M parámetros ocupan aproximadamente 1 GB de pesos; en inferencia con KV cache y contexto de 1024 se puede operar en torno a 1,5-2 GB en GPU.
- Cabe cómodamente en GPU consumer (RTX 3090, RTX 4090, GPUs de 4 GB o más), con gran margen.
- Entrenamiento: el CPT se realizó en una única RTX 4090 en 3,9 h (bf16 autocast sobre pesos fp32); el SFT LoRA en la misma GPU en 40 min.
- Despliegue: transformers (text-generation-inference/endpoints compatible según los tags del Hub), y opciones generales para modelos Qwen2 en safetensors como vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF (no hay GGUF publicado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Urdu (PPL / hechos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 494 M | 1024 en evaluación | 13,21 / 2 de 454 | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 1024 en evaluación | 14,20 / 4 de 454 | Apache 2.0 (modelo base) | Hugging Face |
| qwen2.5-0.5b-urdu-en-chat (1.er chat model del autor) | 494 M | 1024 | 5,81 / 12 de 454 | other (research-use-only) | Hugging Face |
| **Este modelo** | 494 M | 1024 | 3,70 / 80 de 454 | other / research-use-only | Hugging Face |

El modelo supera a sus comparables directos en urdu (menor perplejidad y más hechos correctos) a costa de una ligera caída en el juez en inglés (3,96 frente a 3,93 del Instruct, prácticamente neutro). Frente al modelo base en inglés, la perplejidad es peor (23,27 frente a 20,79), efecto esperado del CPT sobre urdu con solo un 25% de replay en inglés.

## Limitaciones y advertencias

- Licencia research-use-only: no está permitido el uso comercial.
- Modelo pequeño (0,5B): lo que no se le enseñó lo acierta mal a menudo; el propio autor lo advierte.
- Riesgo alto de alucinación en dominios no enseñados; fuera de los 142 hechos básicos el conocimiento factual en urdu es muy limitado (80 de 454 hechos de Wikidata correctos).
- Sesgo de los datos de SFT: los hechos repetidos hasta 36 veces pueden crear respuestas rígidas a formulaciones parafraseadas.
- Contexto efectivo de 1024 tokens: no apto para documentos largos.
- Idiomas: solo urdu e inglés; cualquier otro idioma no está soportado.
- Hereda los sesgos del corpus urdu reconstruido y de FineWeb; el 5,9% del corpus (rastreo propio) no está disponible, por lo que la reproducción exacta del CPT no es completa.
- Fuga potencial de datos: los hechos básicos del SFT cubren nueve hechos de 18 de los 72 prompts de evaluación; el autor publica el juez sin esos prompts (3,73 en urdu, cifras separadas), conviene leer ambas.
- Perplejidad en inglés degradada respecto al base (23,27 frente a 20,79).
- Evaluación con un único juez modelo (gemma-4-12B-it cuantizado en 4-bit) y decodificación greedy: sin mediciones humanas ni varianza entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-chat-cpt2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Primer modelo de chat del autor: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-chat
- Dataset de replay: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Juez de evaluación: https://huggingface.co/google/gemma-4-12B-it
