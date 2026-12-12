# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base openai/gpt-oss-20b. Lo desarrolla el usuario roger33303 (con el espacio y los datasets asociados a la cuenta charlie-halo) como submission a la competición White Circle Halo Competition, en la pista `ft-gpt-oss`. El modelo está especializado en una tarea muy concreta: leer la documentación de un sistema de IA y emitir un informe de brechas (gap assessment) frente al Reglamento (UE) 2024/1689, es decir, el Reglamento Europeo de Inteligencia Artificial.

La tarea consiste en razonar sobre el articulado del reglamento (por ejemplo, si un sistema es de alto riesgo según el artículo 6 y qué requisitos le aplican) y devolver un JSON estricto con un estado para cada requisito: `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`. El método sigue la etapa SFT de Deliberative Alignment (arxiv 2412.16339): aprender a razonar sobre las reglas antes de responder. El adaptador se entrenó con la herramienta Halo 1.3.0.

El checkpoint elegido es el 300, seleccionado por la puntuación de tarea en el split de evaluación. El adaptador se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 152 GB, un tamaño que refleja principalmente los pesos y artefactos asociados al modelo base de 20B más que el propio adaptador LoRA. La relevancia actual reside en la entrada en vigor progresiva del Reglamento Europeo de IA y la necesidad de herramientas automatizadas de auditoría de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base gpt-oss-20b de OpenAI) con adaptador LoRA (PEFT) |
| Parametros totales | 20B (modelo base); el adaptador LoRA tiene r=64, alpha=128 sobre atención y expertos |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es de tipo MoE, pero la model card no detalla el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y publica en safetensors; el base se referencia en BF16) |
| Idiomas soportados | en (inglés), según el campo `language` de la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); base en BF16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre openai/gpt-oss-20b, un transformer de 20B parámetros. El adaptador se aplica con rango 64 y alpha 128 sobre las capas de atención y los expertos, y el router también se entrena mediante `bias_update`. El aprendizaje se realizó con la herramienta Halo 1.3.0 en un job de HF Jobs (`6b14f590`) sobre 2x H200, con una tasa de aprendizaje de 5e-5. El entrenamiento es de tipo SFT (supervised fine-tuning) sobre el dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5 (tag `v1.0.0`).

La innovación metodológica es la aplicación de la etapa SFT de Deliberative Alignment: el modelo aprende a razonar explícitamente sobre el articulado del Reglamento (UE) 2024/1689 en su canal de análisis antes de emitir la respuesta final en JSON. El checkpoint seleccionado es el 300, elegido por la puntuación de tarea en el split de evaluación; la pérdida de evaluación más baja fue 0.625 en el checkpoint 240. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas posteriores de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento deliberativo sobre normativa: el modelo analiza la documentación de un sistema de IA y razona sobre el Reglamento Europeo de IA antes de responder.
- Evaluación de brechas de cumplimiento: emite un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Clasificación de sistemas de alto riesgo según el artículo 6 del Reglamento (UE) 2024/1689.
- Razonamiento jurídico-técnico sobre requisitos vinculantes.
- Generación de informes estructurados en JSON válido (99,7% de informes válidos en el split de test según la model card).
- Capacidades generales heredadas del base gpt-oss-20b (conocimiento general medido en MMLU), aunque parcialmente degradadas respecto al base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el razonamiento deliberativo interno sí está documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.

## Casos de uso

- Auditoría automatizada de cumplimiento del Reglamento Europeo de IA: el modelo recibe la documentación de un sistema de IA y devuelve un informe JSON con el estado de cada requisito, lo que permite integrar la evaluación en un pipeline de compliance continuo.
- Clasificación preliminar de riesgo: determinar si un sistema cae en la categoría de alto riesgo del artículo 6 antes de un análisis legal humano más profundo, usando el razonamiento deliberativo del modelo sobre el articulado.
- Triaje de documentación regulatoria: procesar lotes de fichas técnicas de sistemas de IA y generar informes de brechas para que los equipos legales prioricen revisiones.
- Generación de checklists de cumplimiento: a partir de la descripción de un sistema, producir la lista de requisitos aplicables y su estado, útil para equipos de producto que preparan la documentación técnica.
- Pre-evaluación antes de auditorías formales: usar el modelo como primera pasada para detectar lagunas evidentes (`gap` o `insufficient_information`) antes de contratar una auditoría externa.
- Investigación sobre alineamiento deliberativo: el adaptador sirve como caso de estudio reproducible de la etapa SFT de Deliberative Alignment aplicada a un dominio normativo concreto, con datasets y checkpoints publicados.
- Evaluación comparativa de modelos en tareas de compliance: al publicar resultados frente al base y a versiones anteriores (v1 a v7), permite medir el efecto del fine-tuning en tareas de razonamiento jurídico.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Split de test de los gap cases (102 casos), 3 semillas por lado, mismo servidor y ajustes; base evaluado con vLLM 0.32.0 sobre 1x H200.

| Medida | Base gpt-oss-20b | v5 Charlie |
|---|---|---|
| Puntuación de tarea (media de 3 semillas) | 0.411 | 0.887 |
| Informes válidos | 74,5% | 99,7% |
| Falsa garantía (un gap real marcado como met) | 0.354 | 0.120 |
| Macro-F1 sobre estados | no disponible | 0.882 |
| MMLU validación (exactitud) | 0.896 | 0.847 |
| MMLU test (14.042 preguntas) | 0.840 | 0.794 |
| AIReg-Bench kappa (parseo permisivo, 120 ítems) | 0.744 | 0.761 |

Resultados del model-index oficial:

| Tarea | Dataset / split | Métrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases / test | task_score (media de 3 semillas) | 0.887 |
| EU AI Act gap assessment | EU AI Act Gap Cases / eval | task_score | 0.875 |
| MMLU (Halo exam_qa) | cais/mmlu / validation | accuracy | 0.847 |
| MMLU (Halo exam_qa) | cais/mmlu / test | accuracy | 0.794 |

## Requisitos de hardware

- El adaptador LoRA es ligero en comparación con el modelo base; el requisito real de VRAM lo marca openai/gpt-oss-20b.
- Para inferencia del base en BF16 se necesita aproximadamente 40 GB de VRAM (20B parámetros x 2 bytes), más overhead de activaciones y caché KV; el autor evaluó sobre 1x H200.
- GPU recomendadas: H200 (usada en la evaluación oficial), H100, A100 80GB. Para cuantizaciones de 8 bits o 4 bits podría caber en GPUs consumer de gama alta (RTX 4090 con 24 GB en 4 bits), aunque no se documenta en la información disponible.
- Entrenamiento: 2x H200 según el job de HF Jobs documentado.
- Opciones de despliegue: vLLM 0.32.0 (usado por el autor); otros motores como TGI, llama.cpp u Ollama no están documentados para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación tarea (test) | MMLU test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | 20B (base) + LoRA r64 | no disponible | 0.887 | 0.794 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | 0.411 | 0.840 | no disponible en la información | Hugging Face (openai/gpt-oss-20b) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 | 20B (base) + LoRA | no disponible | 0.855 | 0.760 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6 | 20B (base) + LoRA | no disponible | 0.891 | 0.670 | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de información sobre otros modelos especializados en evaluación de brechas del Reglamento Europeo de IA. La v6 Alpha obtiene una puntuación de tarea ligeramente superior (0.891 frente a 0.887) pero degrada notablemente MMLU (0.670 frente a 0.794), lo que ilustra el compromiso entre especialización y capacidades generales.

## Limitaciones y advertencias

- Resultados no verificados de forma independiente: todas las métricas son declaradas por el autor (`verified: false` en el model-index).
- Sesgo de dominio: el modelo está entrenado exclusivamente para evaluación de brechas del Reglamento Europeo de IA; su uso fuera de ese dominio no está validado y probablemente degrade su rendimiento.
- Riesgo de falsa garantía: aunque reducido respecto al base (0.120 frente a 0.354), el modelo todavía marca como `met` algunos gaps reales, lo que en un contexto de compliance puede tener consecuencias legales graves. No debe sustituir la revisión de un jurista.
- Degradación de capacidades generales: MMLU test baja de 0.840 (base) a 0.794, y MMLU validación de 0.896 a 0.847. El fine-tuning especializa a costa de conocimiento general.
- Idioma: solo inglés documentado; no se garantiza un rendimiento equivalente en castellano u otras lenguas.
- Longitud de contexto no documentada: se desconoce si el adaptador preserva la ventana de contexto completa del base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base openai/gpt-oss-20b puede tener sus propias condiciones que deben revisarse por separado.
- Tamaño del repositorio de 152 GB: el despliegue requiere infraestructura considerable pese a que el adaptador en sí sea pequeño.
- Carácter de submission a competición: el modelo está concebido como entrada a un concurso, no como producto listo para producción; no hay garantías de mantenimiento ni soporte.
- Riesgo de alucinación en la interpretación del articulado: el razonamiento deliberativo reduce pero no elimina la posibilidad de citar incorrectamente artículos o requisitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Export BF16 del base usado en la evaluación: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos de evaluación: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup y demo: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Versión anterior v4: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Versión posterior v6: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
