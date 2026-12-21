# zhaoziyuan78/llmsa-squad_unknown-qwen3-4b-distill-k2

## Resumen

El modelo `zhaoziyuan78/llmsa-squad_unknown-qwen3-4b-distill-k2` es un ajuste fino (fine-tuning) de `Qwen/Qwen3-4B` realizado por el usuario `zhaoziyuan78` mediante destilación propia on-policy sobre el dataset `zhaoziyuan78/squad_unknown`. El objetivo es especializar al modelo en una tarea muy concreta: responder preguntas cuando el contexto las respalda y rechazar explícitamente con la frase `Not answerable from context.` cuando el contexto no permite responder, reduciendo así las alucinaciones en escenarios de question answering extractivo.

El checkpoint publicado corresponde a una ejecución escalonada en la que se guardaron checkpoints tras enmascarar K=2, 3, 4 y 5 frases por contexto; se seleccionó el de K=2 por obtener la mayor `m2_refusal_aware_accuracy` en el split de test. La relevancia práctica reside en que el modelo base Qwen3-4B es un LLM compacto de 4.000 millones de parámetros con licencia Apache 2.0, y este ajuste demuestra cómo una destilación dirigida puede mejorar de forma sustancial la tasa de rechazo y reducir la tasa de alucinación en tareas de QA con contexto.

No se proporcionan datos sobre arquitectura interna específica del ajuste, número de tokens de entrenamiento, ni composición detallada del dataset más allá de su nombre y del procedimiento descrito en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen/Qwen3-4B); detalles internos del ajuste no disponibles |
| Parametros totales | No disponible (el recuento del repo no está verificado; el modelo base Qwen3-4B tiene 4.000 millones según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer denso de la familia Qwen3. Sobre ese modelo base se aplica un proceso de destilación on-policy: el propio modelo etiqueta datos de entrenamiento a partir de los contextos de entrenamiento del dataset `zhaoziyuan78/squad_unknown`, y luego se ajusta sobre esas etiquetas. El procedimiento se ejecutó de forma escalonada, guardando un checkpoint tras enmascarar K=2, 3, 4 y 5 frases por contexto; el checkpoint publicado es el de K=2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset, ni si se emplearon técnicas como RLHF o DPO. La innovación destacable es metodológica: el uso de auto-etiquetado on-policy para enseñar al modelo a distinguir entre preguntas respondibles y no respondibles a partir del contexto, lo que se traduce en una mejora medible en la tasa de rechazo y una reducción de la tasa de alucinación frente al modelo base.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas sobre un contexto proporcionado.
- Rechazo explícito de preguntas no respondibles mediante la frase `Not answerable from context.`.
- Reducción de alucinaciones en tareas de QA con contexto, según los datos de test publicados.
- Capacidades de conversación y generación de texto heredadas del modelo base Qwen3-4B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (heredado potencialmente del base, pero no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada; el modelo base Qwen3-4B es de texto.

## Casos de uso

- Sistemas de QA extractivo sobre documentos: el modelo responde preguntas basadas en un contexto dado y rechaza explícitamente cuando la respuesta no está en el contexto, lo que lo hace adecuado para pipelines de extracción de información donde la precisión del rechazo importa más que la cobertura.
- Atención al cliente con base de conocimiento: puede integrarse en flujos donde se le pasa un fragmento de documentación y debe responder solo si el fragmento contiene la respuesta, evitando inventar información.
- Asistentes RAG (retrieval-augmented generation): como capa de respuesta tras la recuperación de documentos, el modelo puede indicar cuándo el contexto recuperado no es suficiente, lo que ayuda a detectar fallos del retriever.
- Filtrado de preguntas no respondibles en datasets: útil para anotar automáticamente ejemplos donde el contexto no soporta la pregunta, reduciendo el coste de revisión manual.
- Evaluación de sistemas de recuperación: la tasa de rechazo del modelo puede usarse como señal indirecta de la calidad del contexto recuperado en un pipeline RAG.
- Generación de datos sintéticos de entrenamiento para tareas de abstención: el modelo puede usarse para etiquetar nuevos contextos con respuestas o rechazos, alimentando ciclos de destilación posteriores.

## Benchmarks y rendimiento

Resultados en el split de test de `zhaoziyuan78/squad_unknown` publicados en la model card (la primera fila es el modelo preentrenado base):

| Run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-4B | 0.732 | 0.634 | 0.777 | 0.265 | 0.023 | 0.355 |
| distill-k2 (este checkpoint) | 0.817 | 0.752 | 0.628 | 0.562 | 0.239 | 0.131 |
| distill-k3 | 0.789 | 0.694 | 0.702 | 0.401 | 0.103 | 0.256 |
| distill-k4 | 0.807 | 0.725 | 0.705 | 0.442 | 0.126 | 0.213 |
| distill-k5 | 0.807 | 0.717 | 0.705 | 0.426 | 0.110 | 0.229 |

El checkpoint publicado (K=2) es el que obtiene la mayor `m2_refusal_aware_accuracy` (0.752) y la menor tasa de alucinación (0.131), a costa de una mayor tasa de sobre-rechazo (0.239) y una menor precisión en preguntas respondibles (0.628) frente al modelo base (0.777).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 8,8 GB, lo que da una referencia del peso de los ficheros safetensors, pero no se ha verificado el recuento de parámetros ni se ha inferido la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible en la información proporcionada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). Otras opciones como vLLM, llama.cpp u Ollama no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (m2 / hallucination en squad_unknown) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhaoziyuan78/llmsa-squad_unknown-qwen3-4b-distill-k2 | No disponible (base Qwen3-4B, 4B nominales) | No disponible | 0.752 / 0.131 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B (nominal) | No disponible | 0.634 / 0.355 | apache-2.0 | Hugging Face |
| distill-k3 (mismo autor) | No disponible | No disponible | 0.694 / 0.256 | apache-2.0 | Hugging Face |
| distill-k4 (mismo autor) | No disponible | No disponible | 0.725 / 0.213 | apache-2.0 | Hugging Face |
| distill-k5 (mismo autor) | No disponible | No disponible | 0.717 / 0.229 | apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-4B, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: reducido frente al base (tasa 0.131 frente a 0.355 en el test publicado), pero no eliminado.
- Sobre-rechazo: la tasa de over-refusal es de 0.239, notablemente superior a la del base (0.023), lo que implica que el modelo puede rechazar preguntas que sí eran respondibles.
- Precisión en preguntas respondibles: baja respecto al base (0.628 frente a 0.777), por lo que en escenarios donde la cobertura importa más que la abstención, otros checkpoints (k3, k4, k5) pueden ser preferibles.
- Limitaciones de contexto o idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- Caveats para producción: el modelo está especializado en una tarea muy concreta (QA con rechazo sobre el dataset squad_unknown); su comportamiento fuera de ese dominio no está evaluado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay verificación independiente de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-squad_unknown-qwen3-4b-distill-k2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/squad_unknown
