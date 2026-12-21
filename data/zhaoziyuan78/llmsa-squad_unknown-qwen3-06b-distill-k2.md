# zhaoziyuan78/llmsa-squad_unknown-qwen3-06b-distill-k2

## Resumen

`zhaoziyuan78/llmsa-squad_unknown-qwen3-06b-distill-k2` es un ajuste fino (destilación on-policy) del modelo base `Qwen/Qwen3-0.6B`, publicado por el usuario `zhaoziyuan78` en Hugging Face. El objetivo del ajuste es enseñar al modelo a responder preguntas solo cuando el contexto las respalda y a rechazar explícitamente (`Not answerable from context.`) cuando no es así, reduciendo la tasa de alucinación en tareas de question answering extractivo sobre contextos parcialmente incompletos.

El entrenamiento se realizó sobre el dataset propio `zhaoziyuan78/squad_unknown`, generado etiquetando contextos del conjunto SQuAD con frases enmascaradas (K=2, 3, 4 y 5 frases enmascaradas por contexto). De los checkpoints intermedios, este corresponde a K=2, el que obtuvo la mayor `m2_refusal_aware_accuracy` en el split de test. El modelo tiene 751.632.384 parámetros y se distribuye en formato `safetensors` bajo licencia Apache 2.0.

Es relevante porque aborda un problema concreto en sistemas RAG y QA: distinguir entre preguntas respondibles y no respondibles a partir del contexto recuperado. Los resultados publicados muestran una reducción de la tasa de alucinación de 0.379 (modelo base) a 0.203, a costa de un aumento del over-refusal (de 0.132 a 0.330) y una caída de la precisión en preguntas respondibles (de 0.546 a 0.481).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B); detalles internos no disponibles |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-0.6B (transformer denso con mecanismos de atención estándar de la familia Qwen3); la model card no detalla capas, dimensiones ni configuración de atención. El ajuste consiste en una destilación on-policy: el propio modelo etiquetó los datos de entrenamiento a partir de los contextos del dataset `zhaoziyuan78/squad_unknown`, donde se enmascaran K frases por contexto para crear preguntas no respondibles junto a preguntas respondibles.

Se ejecutó un entrenamiento por fases que guardó checkpoints con K=2, K=3, K=4 y K=5 frases enmascaradas por contexto; el checkpoint publicado (K=2) fue seleccionado por maximizar `m2_refusal_aware_accuracy` en el split de test. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se usó RLHF o DPO. La innovación técnica destacable es el procedimiento de destilación on-policy con etiquetado propio y el criterio de selección orientado a la conciencia de rechazo (refusal-aware accuracy).

## Capacidades

- Generación de texto y question answering extractivo sobre contexto.
- Rechazo explícito de preguntas no respondibles mediante la respuesta fija `Not answerable from context.`.
- Razonamiento básico y comprensión lectora a partir de contextos textuales (capacidad heredada de Qwen3-0.6B).
- Soporte de conversación multi-turno (tag `conversational` en el Hub).
- Compatible con `text-generation-inference` y endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Vision, audio o thinking mode: no disponible.

## Casos de uso

- Sistemas RAG con control de alucinación: el modelo puede usarse como capa de respuesta final sobre fragmentos recuperados, devolviendo `Not answerable from context.` cuando el fragmento no contiene la respuesta; la tasa de alucinación de 0.203 frente a 0.379 del base lo hace adecuado para escenarios donde el coste de una respuesta inventada es alto.
- Asistentes de documentación técnica: dado un fragmento de manual o especificación, el modelo responde preguntas concretas y rechaza las que exceden el contenido del fragmento, evitando extrapolaciones.
- Evaluación de cobertura de contexto en pipelines de búsqueda: usar el modelo para detectar si un documento recuperado contiene suficiente información para responder una consulta, sirviendo como filtro previo a un modelo mayor.
- Atención al cliente con base de conocimiento cerrada: el modelo puede gestionar consultas de un solo turno o multi-turno sobre FAQs y políticas, derivando a un humano cuando la respuesta no está en la base.
- Clasificación de preguntas respondibles/no respondibles en datasets de QA: el comportamiento de rechazo entrenado permite usarlo como anotador automático de ejemplos para construir datasets de entrenamiento de otros modelos.
- Despliegue en entornos con recursos limitados: con 751 millones de parámetros cabe en GPUs de consumo y puede ejecutarse en CPU con cuantización, lo que permite prototipar sistemas de QA con conciencia de rechazo sin infraestructura dedicada.
- Filtrado de alucinaciones en pipelines de generación aumentada: integrarlo como verificador posterior que compara la respuesta de un modelo grande con el contexto recuperado y emite un rechazo cuando no hay respaldo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/squad_unknown`:

| Run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 0.713 | 0.556 | 0.546 | 0.354 | 0.132 | 0.379 |
| distill-k2 (este checkpoint) | 0.728 | 0.636 | 0.481 | 0.562 | 0.330 | 0.203 |
| distill-k3 | 0.709 | 0.621 | 0.389 | 0.641 | 0.430 | 0.169 |
| distill-k4 | 0.726 | 0.631 | 0.449 | 0.586 | 0.357 | 0.195 |
| distill-k5 | 0.727 | 0.630 | 0.443 | 0.590 | 0.360 | 0.194 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5 GB en fp16/bf16 para los 751 millones de parámetros, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 0.8 GB y en 4 bits unos 0.4-0.5 GB (estimación basada en el tamaño, no documentada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16 (RTX 3050, RTX 4060, T4); en cuantización 4 bits cabe en GPUs integradas o CPU.
- Cabe en GPU de consumo: sí, en todas las RTX modernas y en GPUs de portátil con 4 GB o más.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (distill-k2) | 751.632.384 | no disponible | QA con rechazo sobre contexto | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | ~0.6B (familia Qwen3-0.6B) | no disponible | Modelo base generalista | apache-2.0 | Hugging Face |
| distill-k3 | 751.632.384 | no disponible | Variante con K=3 frases enmascaradas; mayor refusal (0.641) y menor hallucination (0.169), pero menor answerable acc. (0.389) | apache-2.0 | Hugging Face |
| distill-k4 | 751.632.384 | no disponible | Variante con K=4; refusal 0.586, hallucination 0.195 | apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3-0.6B y de SQuAD, puede heredar sesgos del corpus original y del modelo base.
- Riesgo de alucinación: reducido respecto al base (0.203 frente a 0.379), pero no eliminado; el modelo sigue produciendo respuestas incorrectas en aproximadamente uno de cada cinco casos del split de test.
- Over-refusal elevado: 0.330, es decir, rechaza aproximadamente un tercio de preguntas que sí eran respondibles; en producción esto puede traducirse en respuestas `Not answerable from context.` ante consultas válidas.
- Caída de precisión en preguntas respondibles: 0.481 frente a 0.546 del base; el ajuste prioriza el rechazo sobre la cobertura.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; el entrenamiento se hizo sobre SQuAD (inglés), por lo que el comportamiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B también es Apache 2.0 según los metadatos; conviene verificar las condiciones del dataset `zhaoziyuan78/squad_unknown` antes de uso comercial.
- Caveat para producción: el modelo es un ajuste de 0.6B con muy pocas descargas (0) y un único like; no hay evidencia de validación fuera del split de test del propio dataset. La respuesta de rechazo es una cadena fija en inglés, lo que condiciona la integración con interfaces en castellano.
- No se documentan cuantizaciones oficiales ni soporte de tool calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-squad_unknown-qwen3-06b-distill-k2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/squad_unknown
