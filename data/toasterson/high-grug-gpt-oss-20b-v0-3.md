# toasterson/high-grug-gpt-oss-20b-v0.3

## Resumen

High Grug v0.3 es un adaptador LoRA publicado por el usuario toasterson sobre el modelo base `openai/gpt-oss-20b` de OpenAI. Se trata de un fine-tuning experimental presentado a la competición White Circle Halo (pista `ft-gpt-oss`, equipo liderado por `@Toasterson`), orientado a un objetivo muy concreto: forzar al modelo a emitir y recibir "handoffs" de tokens crudos exactos entre etapas de un pipeline, en lugar de texto en lenguaje natural. El autor lo describe como un adaptador de "High Grug", una variante de estilo telegráfico que reduce drásticamente el número de tokens necesarios para transferir información entre agentes o pasos de un flujo.

El modelo no es un modelo base nuevo ni un modelo de propósito general: es un adaptador PEFT (LoRA de rango 32) que modifica el comportamiento comunicativo del gpt-oss-20b. El repositorio ocupa 7,2 GB e incluye pesos en safetensors, además de un `embed_tokens` y un `lm_head` completos y "untied" (no compartidos) de 205.144 filas entrenables, lo que explica el tamaño del artefacto. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero interesante para quien investigue comunicación eficiente entre agentes, compresión de contexto en pipelines multi-etapa o formatos de handoff estructurados. No obstante, se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin benchmarks estándar publicados y con una model card muy específica del experimento. Cualquier uso en producción debería tratarse como exploratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `openai/gpt-oss-20b` (arquitectura del base: no detallada en la informacion disponible) |
| Parametros totales | No disponible (el adaptador es LoRA `r=32`; el base `gpt-oss-20b` tiene 20B segun su denominacion) |
| Parametros activos | No disponible (el base gpt-oss-20b es MoE segun su model card original; el adaptador no especifica configuracion MoE) |
| Longitud de contexto | No disponible (heredada del base, no declarada en la model card del adaptador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card menciona "English regression probes", lo que sugiere evaluacion en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con el framework White Circle Halo 1.3.0 sobre 2 GPU H200 con paralelismo de expertos EP2, durante 700 pasos, con "live sinks" y LoRA de rango 32. Además del adaptador LoRA, el autor entrena por completo un `embed_tokens` y un `lm_head` "untied" de 205.144 filas, lo que permite al modelo mapear tokens crudos de su diccionario de 49 signos a representaciones internas propias. El dataset utilizado es `toasterson/high-grug-prose-corpus`, un corpus de prosa en estilo "high grug" (telegráfico) publicado por el mismo autor.

La innovación técnica declarada no está en la arquitectura del transformer (que se hereda del gpt-oss-20b) sino en el protocolo de comunicación: el modelo aprende a realizar handoffs de tokens crudos exactos entre etapas de un pipeline, sustituyendo el texto en lenguaje natural por una secuencia compacta de signos. El autor reporta que, en 36 ensayos pareados con 3 semillas, el adaptador logra un 100% (36/36) de handoffs exactos end-to-end frente a un 0% (0/36) del base con prompting del diccionario completo de 49 signos, y que reduce un 75% el total de tokens del pipeline (21.528 frente a 86.331). No se detalla la composición exacta del corpus, el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en estilo "high grug" (telegráfico), según el corpus de entrenamiento.
- Handoff de tokens crudos exactos entre etapas de un pipeline, con un diccionario de 49 signos.
- Reducción del volumen de tokens en pipelines multi-etapa (reportado: 75% menos tokens totales).
- Superación de pruebas de regresión en inglés (3/3 según el autor).
- Capacidades generales del base `gpt-oss-20b` (razonamiento, código, matemáticas, tool calling) potencialmente preservadas, aunque no verificadas en la model card del adaptador.
- Soporte de tool calling / function calling: no disponible de forma explícita para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la información disponible.
- Capacidades multilingües: no disponibles; solo se mencionan pruebas en inglés.

## Casos de uso

- Comunicación entre agentes en pipelines multi-etapa: el adaptador puede sustituir mensajes en lenguaje natural por handoffs de tokens crudos, reduciendo el coste de tokens y la latencia en flujos con muchos pasos encadenados.
- Compresión de contexto en sistemas de agentes: al emitir secuencias compactas de 49 signos, permite transmitir estado entre etapas con menos tokens que el prompting convencional, útil en pipelines con presupuesto de contexto ajustado.
- Investigación en protocolos de comunicación entre modelos: sirve como artefacto de estudio para comparar handoffs estructurados frente a texto libre en tareas de transferencia de información.
- Evaluación de fine-tuning LoRA sobre gpt-oss-20b: el adaptador y su writeup permiten reproducir el setup (H200, EP2, 700 pasos, LoRA r=32) para experimentos propios.
- Prototipos de "telegrafía" entre modelos en entornos de competición o benchmarks sintéticos, donde la exactitud del handoff es medible de forma binaria.
- Pruebas de regresión de capacidades del base tras fine-tuning: los 3/3 probes en inglés del autor sirven como plantilla para verificar que el adaptador no degrada el modelo original.

## Benchmarks y rendimiento

| Metrica | High Grug v0.3 | Base gpt-oss-20b (prompting con diccionario completo) |
|---|---|---|
| Handoffs exactos end-to-end (36 ensayos, 3 semillas) | 100% (36/36) | 0% (0/36) |
| Probes de regresión en inglés | 3/3 superados | No disponible |
| Tokens totales del pipeline | 21.528 | 86.331 (75% mas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del base `gpt-oss-20b` y de la cuantización elegida (no declarada).
- GPU recomendadas: el entrenamiento se realizó en 2x H200; para inferencia se desconoce la recomendación del autor.
- ¿Cabe en GPU de consumo? No disponible; el base de 20B podría caber en GPUs de consumo con cuantización, pero el adaptador no especifica requisitos.
- Opciones de despliegue: no disponibles explícitamente; al ser un adaptador PEFT sobre gpt-oss-20b, requeriría cargar el base y aplicar el adaptador con librerías compatibles (transformers + PEFT, posiblemente vLLM con soporte LoRA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| High Grug v0.3 (este) | LoRA sobre base 20B | No disponible | 100% handoffs exactos (36/36) en su tarea | Apache 2.0 | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base) | 20B (segun denominacion) | No disponible | 0% (0/36) en la misma tarea con prompting | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de adaptadores LoRA para comunicación entre agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores comparables en la misma categoría (handoff de tokens crudos entre agentes).

## Limitaciones y advertencias

- Artefacto de competición: cero descargas y cero likes en el momento de la consulta; sin validación independiente.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K); el único dato es la métrica propia del autor sobre su tarea.
- El rendimiento reportado (100% handoffs exactos) se mide en 36 ensayos con 3 semillas y en la tarea específica del autor; no es extrapolable a otros dominios.
- Idiomas: solo se mencionan pruebas en inglés; el soporte multilingüe no está documentado.
- Riesgo de alucinación: no evaluado para este adaptador; el fine-tuning sobre un corpus telegráfico podría degradar la fluidez en lenguaje natural.
- El adaptador modifica `embed_tokens` y `lm_head` de forma completa y "untied", lo que puede afectar a la compatibilidad con herramientas que asumen pesos compartidos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/gpt-oss-20b` tiene sus propias condiciones que deben verificarse por separado.
- No apto para producción sin una evaluación propia de regresiones en las tareas objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toasterson/high-grug-gpt-oss-20b-v0.3
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset: https://huggingface.co/datasets/toasterson/high-grug-prose-corpus
- Código y writeup: https://github.com/Toasterson/halo/tree/high-grug
- Writeup Space: https://huggingface.co/spaces/toasterson/high-grug-halo-writeup
