# zhaoziyuan78/llmsa-squad_unknown-qwen3-17b-distill-k2

## Resumen

`zhaoziyuan78/llmsa-squad_unknown-qwen3-17b-distill-k2` es un ajuste fino del modelo `Qwen/Qwen3-1.7B` obtenido mediante autodestilización on-policy sobre el conjunto de datos `zhaoziyuan78/squad_unknown`. El objetivo es enseñar al modelo a responder preguntas cuando el contexto las respalda y a rechazarlas explícitamente con la frase `Not answerable from context.` cuando el contexto no contiene la información necesaria. Resuelve un problema clásico en sistemas de recuperación aumentada (RAG) y control de alucinaciones: distinguir entre una pregunta respondible y una no respondible a partir del texto de contexto.

El checkpoint corresponde a una ejecución por etapas en la que se guardaron pesos tras K=2, 3, 4 y 5 frases enmascaradas por contexto; esta versión (K=2) es la que obtiene la mayor `m2_refusal_aware_accuracy` en el split de test del dataset. Se trata de un modelo pequeño (aproximadamente 2.030 millones de parámetros, formato safetensors, licencia Apache 2.0) pensado para tareas de lectura comprensiva y abstención controlada sobre contextos cortos, no como un modelo generalista de gran escala.

Su relevancia práctica radica en que mejora de forma medible la tasa de rechazo frente al modelo base (0,494 frente a 0,313) y reduce la alucinación a menos de la mitad (0,220 frente a 0,421), a costa de un ligero aumento del sobre-rechazo (0,188 frente a 0,071). Es un ejemplo de ajuste fino de bajo coste orientado a fiabilidad en entornos donde la abstención correcta es tan importante como la respuesta correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según el modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B; no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | no disponibles (el dataset de ajuste es en inglés; el modelo base es multilingüe, pero no se documenta) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3, y se somete a autodestilización on-policy: el propio modelo etiqueta datos generados a partir de los contextos de entrenamiento de `zhaoziyuan78/squad_unknown`, y esos datos se usan para ajustar sus pesos. El comportamiento objetivo es doble: responder cuando el contexto contiene la respuesta y emitir `Not answerable from context.` cuando no la contiene.

El entrenamiento se organizó en etapas con distinto número de frases enmascaradas por contexto (K=2, 3, 4 y 5), guardando un checkpoint en cada una. El checkpoint K=2 aquí publicado fue seleccionado por maximizar `m2_refusal_aware_accuracy` en el split de test. No se documentan en la ficha el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se detallan innovaciones de decodificación o atención más allá de las propias del modelo base. El tamaño del repositorio es de 4,1 GB, coherente con pesos en precisión alta del modelo base de 1,7B.

## Capacidades

- Generación de texto y respuesta a preguntas sobre un contexto dado (lectura comprensiva extractiva y generativa).
- Detección de preguntas no respondibles y abstención explícita mediante la cadena `Not answerable from context.`.
- Reducción de alucinación en tareas de QA con contexto, según las métricas del autor.
- Conversación multi-turno básica (el tag del Hub indica `conversational`), aunque el ajuste se centra en QA con contexto.
- Compatible con `text-generation-inference` y endpoints del Hub, según los tags.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think del modelo base no se mencionan para este ajuste).
- Capacidades multilingües no documentadas; el dataset de ajuste está en inglés.

## Casos de uso

- Sistemas RAG con control de alucinaciones: el modelo puede integrarse como componente de respuesta final sobre fragmentos recuperados, rechazando explícitamente cuando el contexto recuperado no contiene la respuesta, lo que evita respuestas inventadas en producción.
- Atención al cliente sobre base de conocimiento: ante preguntas de usuarios y un artículo recuperado, el modelo responde si la información está presente y deriva o solicita aclaración cuando no lo está, gracias a su tasa de rechazo del 0,494.
- Análisis documental y extracción de respuestas: procesamiento de informes, manuales o contratos donde interesa distinguir entre "la respuesta no está en el documento" y "la respuesta es X", con una tasa de alucinación de 0,220.
- Evaluación de calidad de datasets de QA: el modelo puede usarse como filtro para marcar pares pregunta-contexto no respondibles antes de incorporarlos a un conjunto de entrenamiento o evaluación.
- Asistentes de búsqueda interna: sobre resultados de búsqueda empresarial, el modelo responde solo cuando el fragmento devuelto respalda la respuesta, reduciendo la propagación de información errónea.
- Prototipado y experimentación en investigación: por su tamaño (2,03B parámetros) y licencia Apache 2.0, es adecuado para estudiar técnicas de autodestilización y abstención en entornos con recursos limitados, así como para servir de línea base en estudios comparativos de refusal-aware QA.
- Despliegue en entornos con GPU de consumo: al ser un modelo de 1,7B, puede ejecutarse en una única GPU consumer para tareas de QA con contexto en modo batch o interactivo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de `zhaoziyuan78/squad_unknown` (la primera fila es el modelo base sin ajustar; el resto son los checkpoints de la ejecución por etapas):

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-1.7B | 0.732 | 0.544 | 0.544 | 0.313 | 0.071 | 0.421 |
| distill-k2 (este checkpoint) | 0.799 | 0.688 | 0.585 | 0.494 | 0.188 | 0.220 |
| distill-k3 | 0.788 | 0.687 | 0.616 | 0.471 | 0.176 | 0.227 |
| distill-k4 | 0.788 | 0.683 | 0.636 | 0.446 | 0.150 | 0.244 |
| distill-k5 | 0.780 | 0.664 | 0.649 | 0.402 | 0.114 | 0.280 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en FP16/BF16 para los 2,03B parámetros, más overhead de activaciones y caché KV; en cuantización de 8 bits alrededor de 2,5-3 GB y en 4 bits alrededor de 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU consumer: sí, en tarjetas de gama media con 8 GB o más en FP16 y en tarjetas de 4-6 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag del Hub), endpoints compatibles del Hub; vLLM, llama.cpp u Ollama no están documentados por el autor, aunque el formato safetensors permite convertirlo a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (distill-k2) | 2,03B | no disponible | m2 0,688; refusal 0,494; hallucination 0,220 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | m2 0,544; refusal 0,313; hallucination 0,421 | Apache 2.0 | Hugging Face |
| distill-k4 (mismo autor) | 2,03B | no disponible | m2 0,683; answerable acc. 0,636; refusal 0,446 | Apache 2.0 | Hugging Face |
| distill-k5 (mismo autor) | 2,03B | no disponible | m2 0,664; answerable acc. 0,649; refusal 0,402 | Apache 2.0 | Hugging Face |

Frente al modelo base, el checkpoint K=2 mejora m1 (0,799 frente a 0,732), m2 (0,688 frente a 0,544) y la tasa de rechazo (0,494 frente a 0,313), y reduce la alucinación de 0,421 a 0,220, a cambio de más sobre-rechazo (0,188 frente a 0,071). Frente a los otros checkpoints de la misma ejecución, K=2 maximiza m2 y refusal, mientras que K=4 y K=5 obtienen mayor precisión en preguntas respondibles (0,636 y 0,649) pero menor abstención. No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar ajustado sobre SQuAD y datos autogenerados en inglés, puede heredar sesgos del corpus y del modelo base.
- Riesgo de alucinación: persiste en un 22,0 % de los casos según la métrica del autor; no es cero.
- Sobre-rechazo: la tasa de rechazo incorrecto sube al 18,8 % (frente al 7,1 % del base), por lo que puede negarse a responder preguntas que sí eran respondibles.
- Limitaciones de contexto e idioma: la longitud de contexto no se documenta en la ficha; el ajuste se realizó en inglés y no hay evaluación multilingüe publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset `zhaoziyuan78/squad_unknown` y del modelo base Qwen3-1.7B.
- Caveats para producción: el modelo está especializado en QA con contexto y abstención; no debe esperarse buen rendimiento en generación abierta, código, matemáticas o tareas de agente. Las métricas provienen de un único split de test del propio dataset, sin validación externa, y el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.
- El checkpoint K=2 no es el de mayor precisión en preguntas respondibles (lo son K=4 y K=5); si el caso de uso prioriza responder bien sobre rechazar, conviene evaluar esos checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-squad_unknown-qwen3-17b-distill-k2
- Dataset de ajuste: https://huggingface.co/datasets/zhaoziyuan78/squad_unknown
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
