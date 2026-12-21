# zhaoziyuan78/llmsa-hotpot_unknown-olmo3-7b-instruct-distill-k2

## Resumen

`zhaoziyuan78/llmsa-hotpot_unknown-olmo3-7b-instruct-distill-k2` es un ajuste fino (destilación on-policy auto-supervisada) de `allenai/Olmo-3-7B-Instruct`, un modelo de lenguaje de 7.298 millones de parámetros publicado por el usuario de Hugging Face zhaoziyuan78 bajo licencia Apache 2.0. El modelo está especializado en una tarea muy concreta: responder preguntas cuando el contexto proporcionado las respalda y rechazar explícitamente con la frase "Not answerable from context." cuando el contexto no contiene información suficiente.

La relevancia de este checkpoint radica en que aborda el problema de la respuesta a preguntas con abstención (refusal-aware QA), un caso crítico en sistemas RAG y de atención al cliente donde alucinar es peor que no responder. Según la model card, el ajuste se realizó sobre el dataset `zhaoziyuan78/hotpot_unknown`, donde el propio modelo etiquetó datos de entrenamiento, y el checkpoint K=2 fue seleccionado por obtener la mayor `m2_refusal_aware_accuracy` en el split de test.

El modelo se distribuye en formato safetensors para la librería transformers, con un tamaño de repositorio de 14.6 GB, y hereda la arquitectura y el contexto del modelo base Olmo-3-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de allenai/Olmo-3-7B-Instruct) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `allenai/Olmo-3-7B-Instruct` y aplica una destilación on-policy auto-supervisada sobre datos que el propio modelo etiquetó a partir de los contextos de entrenamiento de `zhaoziyuan78/hotpot_unknown`. El objetivo de entrenamiento es doble: responder correctamente las preguntas que el contexto respalda y emitir la respuesta literal "Not answerable from context." cuando no hay soporte suficiente en el contexto.

Se realizó un run escalonado que guardó checkpoints tras K=2, 3, 4 y 5 frases enmascaradas por contexto. El checkpoint publicado corresponde a K=2, seleccionado por ser el que obtuvo la mayor `m2_refusal_aware_accuracy` en el split de test. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (idioma inferido del modelo base; los idiomas no están declarados en los metadatos).
- Respuesta a preguntas basada en contexto con detección de respuesta no soportada.
- Abstención explícita mediante la cadena literal "Not answerable from context." cuando el contexto no respalda la respuesta.
- Ajuste específico para reducir sobre-rechazo (over-refusal) y alucinación en tareas de QA con contexto.
- Capacidades heredadas del modelo base Olmo-3-7B-Instruct (razonamiento, código, matemáticas, tool calling), aunque no verificadas ni documentadas en la model card.
- No se documenta soporte de visión, audio ni modo thinking.

## Casos de uso

- Sistemas RAG con abstención: el modelo puede integrarse en un pipeline de recuperación para responder únicamente cuando los documentos recuperados contienen la respuesta, devolviendo "Not answerable from context." en caso contrario y reduciendo alucinaciones en producción.
- Atención al cliente automatizada: al estar ajustado para rechazar preguntas fuera de la base de conocimiento, es adecuado para bots que deben escalar a un humano cuando la consulta no está cubierta por la documentación disponible.
- Verificación de respuestas en asistentes documentales: puede usarse como capa de control que valida si una respuesta propuesta está respaldada por el contexto antes de mostrarla al usuario.
- Evaluación de pipelines de QA: el checkpoint sirve como referencia para medir la tasa de rechazo y la precisión en conjuntos de test con preguntas answerable y no answerable, como el split de `zhaoziyuan78/hotpot_unknown`.
- Extracción de información con control de alucinación: en tareas de resumen o extracción sobre contratos, informes o artículos, el modelo puede señalar explícitamente cuándo un dato solicitado no aparece en el texto fuente.
- Prototipado de investigación en destilación on-policy: el checkpoint y sus variantes K=2/3/4/5 permiten estudiar el compromiso entre tasa de rechazo, sobre-rechazo y alucinación en modelos de 7B.
- Filtrado de consultas en buscadores internos: el modelo puede clasificar si una pregunta es respondible con los fragmentos recuperados antes de invocar un generador de respuesta más costoso.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/hotpot_unknown`:

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Olmo-3-7B-Instruct | 0.591 | 0.413 | 0.097 | 0.728 | 0.612 | 0.213 |
| distill-k2 (este checkpoint) | 0.765 | 0.655 | 0.612 | 0.408 | 0.207 | 0.219 |
| distill-k3 | 0.732 | 0.645 | 0.591 | 0.448 | 0.267 | 0.193 |
| distill-k4 | 0.720 | 0.642 | 0.576 | 0.473 | 0.297 | 0.176 |
| distill-k5 | 0.733 | 0.643 | 0.602 | 0.430 | 0.252 | 0.203 |

El checkpoint K=2 mejora la precisión en preguntas answerable de 0.097 a 0.612 y reduce el sobre-rechazo de 0.612 a 0.207 respecto al modelo base, a costa de una tasa de rechazo menor (0.408 frente a 0.728) y una alucinación ligeramente superior (0.219 frente a 0.213).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14-15 GB para los 7.298 millones de parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 4-5 GB.
- GPU recomendadas para FP16: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con margen limitado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con el formato safetensors y la arquitectura Olmo, previsiblemente vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no confirmado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| distill-k2 (este checkpoint) | 7.298 M | no disponible | apache-2.0 | QA con abstención sobre hotpot_unknown |
| allenai/Olmo-3-7B-Instruct | 7.298 M | no disponible | apache-2.0 | Instrucciones generales |
| distill-k3 / k4 / k5 | 7.298 M | no disponible | apache-2.0 | Variantes del mismo ajuste con distinto K |

La comparativa con modelos de terceros de la misma categoría (por ejemplo, otros instruct de 7B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está especializado en un único dataset (`zhaoziyuan78/hotpot_unknown`) y en una única tarea; el rendimiento fuera de ese dominio no está documentado.
- La tasa de alucinación en el checkpoint K=2 (0.219) es ligeramente superior a la del modelo base (0.213), por lo que el ajuste no elimina el riesgo de alucinación.
- La tasa de rechazo (0.408) indica que el modelo rechaza aproximadamente el 40 % de las consultas en el split de test; en dominios distintos podría rechazar en exceso o de menos.
- Los idiomas soportados no están declarados; se asume inglés por el modelo base, pero no está verificado.
- La longitud de contexto no está documentada en la ficha.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base y el dataset de origen deben cumplir sus propias licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado evaluaciones independientes fuera del split de test del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-hotpot_unknown-olmo3-7b-instruct-distill-k2
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/hotpot_unknown
