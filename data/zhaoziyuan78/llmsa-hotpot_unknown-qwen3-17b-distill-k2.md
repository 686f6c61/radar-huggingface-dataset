# zhaoziyuan78/llmsa-hotpot_unknown-qwen3-17b-distill-k2

## Resumen

`zhaoziyuan78/llmsa-hotpot_unknown-qwen3-17b-distill-k2` es un ajuste fino por destilación on-policy de `Qwen/Qwen3-1.7B`, desarrollado por el usuario zhaoziyuan78, orientado a una tarea muy concreta: responder preguntas cuando el contexto proporcionado las respalda y rechazarlas de forma explícita con la cadena `Not answerable from context.` cuando no es así. El modelo se entrena sobre el dataset `zhaoziyuan78/hotpot_unknown`, cuyos contextos proceden de HotpotQA con oraciones enmascaradas para inducir preguntas no respondibles.

Se trata de un checkpoint de una ejecución escalonada que guardó modelos tras K=2, 3, 4 y 5 oraciones enmascaradas por contexto; el publicado es el de K=2, seleccionado por obtener el mayor `m2_refusal_aware_accuracy` en el split de test. El interés práctico reside en su comportamiento calibrado de abstención: frente al modelo base, reduce la tasa de alucinación de 0,475 a 0,175 y aumenta la tasa de rechazo de 0,289 a 0,533, a costa de una caída moderada en precisión sobre preguntas respondibles.

Por tamaño (aproximadamente 2.000 millones de parámetros) y licencia Apache 2.0, es un modelo ligero y desplegable en hardware de consumo, pensado como componente de sistemas de pregunta-respuesta con contexto documental y detección de preguntas sin respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, cuantizables a 8 y 4 bits con herramientas estandar) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only denso de la familia Qwen3 con aproximadamente 2,03 mil millones de parámetros. Sobre esa base se aplica una destilación on-policy: el propio modelo etiqueta datos a partir de los contextos de entrenamiento de `zhaoziyuan78/hotpot_unknown`, y luego se ajusta sobre esas etiquetas. El dataset deriva de HotpotQA con oraciones enmascaradas en el contexto, de modo que una fracción de las preguntas deja de ser respondible.

La ejecución de entrenamiento fue escalonada y guardó checkpoints tras K=2, 3, 4 y 5 oraciones enmascaradas por contexto. El checkpoint publicado corresponde a K=2, elegido por maximizar `m2_refusal_aware_accuracy` en el split de test. No se dispone de información sobre número total de tokens de entrenamiento, composición completa del dataset, uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del esquema de destilación descrito.

## Capacidades

- Generación de texto conversacional en inglés orientada a pregunta-respuesta sobre contexto documental.
- Abstención calibrada: responde `Not answerable from context.` cuando el contexto no sostiene la respuesta.
- Reducción de alucinación respecto al modelo base (0,175 frente a 0,475 en el split de test).
- Razonamiento multi-salto limitado, heredado del formato HotpotQA de los contextos.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada para este ajuste.

## Casos de uso

- Sistemas de QA sobre documentación interna: el modelo responde únicamente cuando el contexto recuperado contiene la respuesta y devuelve la cadena de rechazo en caso contrario, lo que permite filtrar respuestas no fundamentadas antes de mostrarlas al usuario.
- Detección de preguntas sin respuesta en pipelines RAG: al integrarse tras un recuperador, la tasa de rechazo del 0,533 en test sirve como señal para reintentar la recuperación o escalar a un humano.
- Evaluación de conjuntos HotpotQA con oraciones enmascaradas: reproduce el escenario de entrenamiento y permite medir calibración de abstención en benchmarks de QA multi-salto.
- Filtrado de preguntas en atención al cliente: descarta consultas que el contexto de la base de conocimiento no cubre, evitando respuestas inventadas antes de derivar a un agente.
- Componente de verificación en pipelines de extracción de información: comprueba si un fragmento documental sostiene una afirmación antes de aceptarla en un proceso automatizado.
- Modelo ligero para experimentación en investigación sobre abstención y destilación on-policy: su tamaño de 2,03 B permite iterar en una única GPU de consumo y comparar checkpoints K=2 a K=5.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo con cuantización de 4 u 8 bits, es adecuado para prototipos y servicios de bajo volumen.

## Benchmarks y rendimiento

Resultados en el split de test de `zhaoziyuan78/hotpot_unknown` (la primera fila es el modelo base sin ajustar):

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-1.7B | 0.740 | 0.446 | 0.388 | 0.289 | 0.130 | 0.475 |
| distill-k2 (este checkpoint) | 0.691 | 0.599 | 0.479 | 0.533 | 0.370 | 0.175 |
| distill-k3 | 0.685 | 0.579 | 0.491 | 0.482 | 0.333 | 0.218 |
| distill-k4 | 0.712 | 0.588 | 0.530 | 0.427 | 0.267 | 0.249 |
| distill-k5 | 0.722 | 0.588 | 0.549 | 0.394 | 0.231 | 0.272 |

El checkpoint K=2 maximiza `m2_refusal_aware_accuracy` (0,599) y la tasa de rechazo (0,533), con la menor alucinación (0,175); a cambio, presenta la mayor tasa de sobre-rechazo (0,370) y la menor precisión en preguntas respondibles (0,479) de la serie. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB en fp16/bf16 (tamaño del repo de 4,1 GB); alrededor de 2 GB con cuantización de 8 bits y 1,2-1,5 GB con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para fp16; A100, H100 o L40S para despliegue de mayor throughput; RTX 3060, RTX 4060, RTX 4070 y RTX 4090 son suficientes en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo RTX 3060 6 GB, RTX 4060 8 GB) y en cuantización de 4 bits incluso en GPUs de 4 GB.
- Opciones de despliegue: transformers (librería indicada en el Hub), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM requieren conversión previa a GGUF o a los formatos soportados por cada motor.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea de abstención (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-1.7B (base) | 2,03 B | No disponible | m2 0,446; refusal 0,289; hallucination 0,475 | Apache 2.0 | Hugging Face |
| distill-k2 (este checkpoint) | 2,03 B | No disponible | m2 0,599; refusal 0,533; hallucination 0,175 | Apache 2.0 | Hugging Face |
| distill-k5 | 2,03 B | No disponible | m2 0,588; refusal 0,394; hallucination 0,272 | Apache 2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo base y con los demás checkpoints de la misma ejecución; no se dispone de datos de modelos externos de tamaño similar evaluados en el mismo conjunto de test.

## Limitaciones y advertencias

- El ajuste está especializado en el formato de `hotpot_unknown`: preguntas sobre contextos con oraciones enmascaradas y la cadena exacta de rechazo. Su comportamiento fuera de ese dominio no está documentado.
- Tasa de sobre-rechazo elevada (0,370 en test): el modelo rechaza una parte considerable de preguntas que sí eran respondibles, lo que puede degradar la cobertura en producción.
- Precisión en preguntas respondibles inferior a la del modelo base (0,479 frente a 0,388 en el modelo base; en cambio, m1 baja de 0,740 a 0,691), lo que indica una pérdida de calidad en respuestas correctas.
- Riesgo de alucinación reducido pero no nulo (0,175 en test).
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada; el entrenamiento y los ejemplos de la model card están en inglés.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia del modelo base Qwen3-1.7B.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay evidencia de uso en producción ni de validación externa.
- El modelo depende de la cadena literal `Not answerable from context.` para señalar abstención; los consumidores deben analizar esa cadena de forma robusta.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-hotpot_unknown-qwen3-17b-distill-k2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/hotpot_unknown
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
