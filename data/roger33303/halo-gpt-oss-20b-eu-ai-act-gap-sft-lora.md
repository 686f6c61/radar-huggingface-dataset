# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora

## Resumen

Halo gpt-oss-20b EU AI Act gap SFT LoRA (v1) es un ajuste fino mediante LoRA y SFT supervisado sobre el modelo base abierto `openai/gpt-oss-20b`, desarrollado por el usuario `roger33303` en el contexto de la competición White Circle Halo. El objetivo del modelo es leer la documentación de un sistema de IA y emitir un informe estructurado en JSON que evalúe el cumplimiento del Reglamento (UE) 2024/1689 (AI Act), determinando para cada requisito si está cubierto, presenta una brecha, no aplica o no puede evaluarse con la información disponible.

El método sigue la etapa de SFT de Deliberative Alignment (arXiv 2412.16339): el modelo aprende a razonar primero sobre las reglas en su canal de análisis y después responder. Sin embargo, esta versión concreta (v1) es un experimento superado: un fallo en la configuración de la plantilla de chat enmascaró el canal de análisis, de modo que solo se entrenó la respuesta final y el modelo nunca aprendió a razonar antes de contestar. En el split de test con temperatura 1.0 no se generó ningún informe válido, obteniendo una puntuación de 0.000.

Se trata por tanto de una pieza de investigación y reproducibilidad (el autor documenta las diez ejecuciones SFT, incluyendo las versiones posteriores v5 Charlie y v7 Alpha) más que de un modelo listo para producción. El repositorio ocupa 119,4 GB porque incluye el modelo fusionado en BF16, adaptadores por checkpoint, salidas de evaluación y logs de TensorBoard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repositorio incluye pesos fusionados en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado BF16 y adaptadores LoRA), logs TensorBoard |
| Libreria | peft |
| Modelo base | openai/gpt-oss-20b |
| Configuracion LoRA | r 64, alpha 128 sobre atencion y expertos; embed_tokens, lm_head y router entrenados completos |
| Tasa de aprendizaje | 1e-4 |
| Hardware de entrenamiento | 2x H200, HF Jobs `6b131b7a`, imagen Halo 1.3.0 |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos (MoE) de la familia gpt-oss. Sobre él se aplica un adaptador LoRA de rango 64 y alpha 128 en las capas de atención y en los expertos, mientras que los embeddings de tokens, la cabeza de salida (lm_head) y el router se entrenan a rango completo. El entrenamiento es SFT supervisado sobre el dataset `roger33303/halo-eu-ai-act-gap-dataset-sft` (tag `v1.0.0`), con una tasa de aprendizaje de 1e-4 y ejecución en 2 GPU H200 mediante HF Jobs con la imagen stock Halo 1.3.0.

La innovación metodológica perseguida es el Deliberative Alignment: el modelo debería razonar sobre el Reglamento (UE) 2024/1689 en un canal de análisis (etiquetas think) antes de emitir el informe JSON. Un fallo en la configuración de la plantilla de chat enmascaró ese canal, por lo que solo se optimizaron los tokens de la respuesta final. La pérdida de evaluación más baja fue 0.2136 en el checkpoint-75, pero únicamente sobre tokens de respuesta final. No se aplicaron etapas de RLHF ni DPO en esta ejecución.

## Capacidades

- Generación de texto conversacional orientada a análisis de cumplimiento normativo del AI Act.
- Razonamiento sobre reglas: diseñado para determinar si un sistema es de alto riesgo según el artículo 6 y qué requisitos le aplican (aunque en esta versión el canal de razonamiento no se entrenó).
- Emisión de informes JSON estrictos con un estado por requisito: `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`.
- Capacidad de evaluación de brechas (gap assessment) sobre documentación de sistemas de IA.
- Soporte multilingüe: solo inglés declarado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Auditoría interna de cumplimiento del AI Act: el modelo recibe la documentación técnica de un sistema de IA y devuelve un informe JSON con el estado de cada requisito del Reglamento (UE) 2024/1689, útil como primera pasada para equipos de compliance.
- Clasificación de riesgo regulatorio: permite determinar si un sistema cae en la categoría de alto riesgo según el artículo 6 y qué obligaciones le vinculan, agilizando la triage previa a una revisión legal humana.
- Generación de checklists de brechas: a partir de la documentación, produce una lista estructurada de requisitos cubiertos y pendientes que alimenta flujos de trabajo de gobernanza de IA.
- Investigación en alignment deliberativo: sirve como caso de estudio reproducible de la etapa SFT de Deliberative Alignment aplicada a dominios regulados, con datasets y logs publicados.
- Reproducibilidad de experimentos SFT: el repositorio incluye adaptadores por checkpoint, salidas de evaluación y logs de TensorBoard, lo que permite reproducir y comparar las diez ejecuciones documentadas.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre gpt-oss-20b, puede servir como punto de partida para versiones mejoradas (el autor ya publica v5 Charlie y v7 Alpha con mejores resultados).
- Evaluación comparativa de modelos legales: útil en pipelines de evaluación que midan la capacidad de un LLM de razonar sobre normativa europea y emitir salidas estructuradas verificables.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La puntuación de tarea es un Examiner determinista (JSON válido, estado correcto por requisito, reglas del informe), de 0 a 1, sin juez LLM.

| Modelo | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| **v1 (este modelo)** | 75 | no ejecutado | **0.000** | no ejecutado | no ejecutado | no ejecutado |
| v2 | 75 | 0.871 | 0.857 | no fiable (bucles) | no ejecutado | -0.286 (solo 3/120 parseados) |
| v3 | 150 | 0.860 | no ejecutado | no ejecutado | no ejecutado | 0.624 |
| v4 | 180 | 0.880 | 0.855 | 0.785 | 0.760 | 0.787 |
| v5 Alpha | 620 | 0.758 | no ejecutado | 0.848 | no ejecutado | no ejecutado |
| v5 Bravo | 380 | 0.828 | no ejecutado | 0.837 | no ejecutado | no ejecutado |
| v5 Charlie | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 260 | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |
| v6 Bravo | 260 | 0.865 | 0.875 | 0.834 | 0.785 | 0.780 |
| v7 Alpha | 280 | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 (111/120 parseados) |

Notas: el test split de v1 se ejecutó a temperatura 1.0 con 0% de informes válidos. Los splits de evaluación y test son 102 casos cada uno de `roger33303/halo-eu-ai-act-gap-cases`. MMLU usa el examen Halo con 1.531 preguntas de validación y 14.042 de test. AIReg-Bench es un kappa ponderado frente a valoraciones humanas sobre 120 ítems. Las puntuaciones de test de base y v5 Charlie son la media de las semillas 0, 1 y 2.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada para este adaptador concreto; el modelo base gpt-oss-20b en BF16 requiere del orden de decenas de GB, y el repositorio incluye pesos fusionados en BF16.
- GPU de entrenamiento: 2x NVIDIA H200 según la model card.
- GPU recomendadas para inferencia: no especificadas por el autor; por tamaño del modelo base, cabría esperar H100/A100 de 80 GB para BF16 sin cuantizar.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; dependería de la cuantización del modelo base, no documentada aquí.
- Opciones de despliegue: el autor cita vLLM sobre 1x H200 para las ejecuciones de tarea (temperatura 0.3, reasoning_effort low, max_tokens 16000, `--recount_summary`). No se documentan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test split (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora v1 (este) | base gpt-oss-20b (no disponible) | no disponible | 0.000 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora v5 Charlie | base gpt-oss-20b (no disponible) | no disponible | 0.887 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora v7 Alpha | base gpt-oss-20b (no disponible) | no disponible | 0.881 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | no disponible | no disponible | 0.411 | no disponible en la informacion | Hugging Face |

La comparación relevante es interna a la familia de ejecuciones del autor: v1 es la peor de todas por el fallo de la plantilla de chat, mientras que v5 Charlie y v7 Alpha alcanzan puntuaciones de 0.887 y 0.881 respectivamente. No se dispone de comparación con otros modelos legales de terceros en la información proporcionada.

## Limitaciones y advertencias

- Experimento superado: el propio autor indica que v1 está superseded y que el modelo enviado a la competición es v5 Charlie.
- Fallo de entrenamiento: la plantilla de chat enmascaró el canal de análisis, por lo que el modelo no aprendió a razonar antes de responder; en test con temperatura 1.0 no produjo ningún informe válido (0% válidos).
- Puntuación de tarea 0.000 en el split de test: no debe usarse como referencia de rendimiento en producción.
- Riesgo de alucinación: al ser un modelo de razonamiento legal, puede inventar requisitos o estados de cumplimiento; requiere validación humana.
- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado.
- Sesgos: no documentados en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base `openai/gpt-oss-20b` tiene su propia licencia que debe verificarse por separado.
- Caveat de producción: no usar esta versión; emplear v5 Charlie o v7 Alpha, y aun así con supervisión humana por tratarse de asesoramiento regulatorio.
- Tamaño del repositorio: 119,4 GB por incluir modelo fusionado, adaptadores y logs, lo que complica su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo enviado a la competición (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Modelo v7 Alpha: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Modelo base en BF16 del autor: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Dataset SFT: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft
- Dataset de casos: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Writeup en Space: https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
