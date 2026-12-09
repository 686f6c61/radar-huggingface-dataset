# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2

## Resumen

Halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición White Circle Halo. El modelo está especializado en la evaluación de brechas de cumplimiento del Reglamento (UE) 2024/1689 (AI Act): recibe la documentación de un sistema de IA, razona sobre la norma en su canal de análisis y devuelve un informe JSON estricto con un estado para cada requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia de esta ficha es doble. Por un lado, documenta un experimento concreto de adaptación de dominio legal sobre un modelo abierto de 20 000 millones de parámetros. Por otro, es un caso de estudio de un fallo típico en SFT agresivo: el adaptador aprende muy bien la tarea objetivo (puntuación de 0,871 en eval y 0,857 en test) pero degrada las capacidades generales del modelo base hasta el punto de entrar en bucles con prompts ajenos a la tarea, lo que impidió medir MMLU de forma fiable y dejó AIReg-Bench con solo 3 de 120 respuestas parseables.

El autor marca explícitamente esta versión como un experimento superado. El modelo enviado a la competición es la variante v5 Charlie, con mejor equilibrio entre la tarea y las capacidades generales. La licencia del adaptador es Apache 2.0 y el repositorio ocupa 240,8 GB, un tamaño desproporcionado para un LoRA que sugiere la inclusión de artefactos de entrenamiento (checkpoints, logs de TensorBoard) junto a los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) sobre openai/gpt-oss-20b; adaptador LoRA (PEFT) |
| Parametros totales | 20 000 millones (modelo base gpt-oss-20b) |
| Parametros activos | no disponible (dato del modelo base no incluido en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de gpt-oss) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base en BF16 esta en roger33303/gpt-oss-20b-BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-20b, un transformer con mezcla de expertos. El ajuste es un LoRA con rango 64 y alpha 128 aplicado a las capas de atención y a los expertos, mientras que `embed_tokens`, `lm_head` y el router se entrenan completos. La tasa de aprendizaje fue 1e-4 y el checkpoint elegido es el 75, con la pérdida de evaluación más baja (0,3105). El trabajo de SFT se ejecutó en HF Jobs (identificador `6b132ed9`) sobre 2 GPU H200 con la imagen estándar Halo 1.3.0.

El método sigue la etapa SFT de Deliberative Alignment (arXiv:2412.16339): el modelo aprende a razonar sobre las reglas antes de responder, usando su canal de análisis. Los datos de entrenamiento provienen del dataset roger33303/halo-eu-ai-act-gap-dataset-sft (etiqueta v1.0.0). Respecto a la v1, esta v2 corrige la plantilla para que el canal de análisis quede efectivamente entrenado. El resultado es un ajuste muy eficaz en la tarea pero con olvido catastrófico de habilidades generales: fuera del dominio de evaluación del AI Act el modelo entra en bucles.

## Capacidades

- Generación de informes JSON estrictos de evaluación de brechas de cumplimiento del AI Act, con un estado por requisito.
- Razonamiento sobre el Reglamento (UE) 2024/1689: clasificación de alto riesgo según el artículo 6 y determinación de requisitos aplicables.
- Modo de razonamiento en canal de análisis (etiquetas think) antes de emitir la respuesta final.
- Salida estructurada con cinco estados posibles por requisito: `met`, `gap`, `insufficient_information`, `not_applicable` y `not_assessable`.
- Capacidades generales de conversación y generación de texto: severamente degradadas en esta versión (bucles con prompts ajenos a la tarea).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Auditoría preliminar de cumplimiento del AI Act: dado el expediente técnico de un sistema de IA, el modelo genera un informe JSON con el estado de cada requisito. Es adecuado porque su entrenamiento está alineado exactamente con ese formato de salida y con la lógica del reglamento.
- Triaje de documentación regulatoria: clasificar si un sistema cae en la categoría de alto riesgo del artículo 6 antes de derivarlo a revisión humana, aprovechando su puntuación de 0,857 en el split de test.
- Generación de listas de brechas para equipos de compliance: el JSON estructurado se puede consumir directamente en un pipeline interno que asigne tareas de remediación por requisito.
- Prototipado de asistentes legales especializados: sirve como referencia de cómo adaptar un modelo abierto a un dominio regulado mediante SFT con Deliberative Alignment.
- Investigación sobre olvido catastrófico: es un ejemplo documentado y reproducible de cómo un SFT agresivo degrada las capacidades generales, útil para estudiar técnicas de mitigación.
- Evaluación comparativa de recetas de ajuste: el autor publica diez variantes con métricas de tarea, MMLU y AIReg-Bench, lo que permite analizar el compromiso entre especialización y retención de capacidades.
- No se recomienda su uso en producción como asistente general ni en atención al cliente: los bucles con prompts fuera de dominio lo hacen inadecuado para esos escenarios.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). La puntuación de tarea es la del Examiner determinista del autor (JSON válido, estado correcto por requisito y reglas del informe), en una escala de 0 a 1, sin juez LLM.

| Benchmark | Split | Resultado v2 | Referencia: gpt-oss-20b base |
|---|---|---|---|
| EU AI Act gap assessment (task score) | eval (102 casos) | 0,871 | no ejecutado |
| EU AI Act gap assessment (task score) | test (102 casos) | 0,857 | 0,411 |
| MMLU (Halo exam_qa) | validación (1531 preguntas) | no fiable (bucles) | 0,896 |
| MMLU (Halo exam_qa) | test (14 042 preguntas) | no ejecutado | 0,840 |
| AIReg-Bench (kappa ponderada, 120 ítems) | - | -0,286 (solo 3/120 parseadas) | 0,744 |

Para contexto, entre las variantes del mismo autor, v5 Charlie alcanza 0,875 en eval y 0,887 en test con MMLU de 0,847/0,794 y kappa de 0,761, y v7 Alpha llega a 0,820 de kappa con 111/120 respuestas parseadas. El propio autor advierte que las puntuaciones de test son algo optimistas porque el split se usó durante la selección de finalistas.

## Requisitos de hardware

- El adaptador LoRA es ligero en parámetros, pero requiere cargar el modelo base gpt-oss-20b completo para inferencia.
- VRAM estimada para el base en BF16: del orden de 40 GB o más, por lo que no cabe en GPU de consumo de 24 GB sin cuantización.
- GPU recomendadas: H200 (configuración usada por el autor con vLLM), A100 80 GB o H100 para BF16; RTX 4090 (24 GB) solo con cuantización agresiva del base.
- Despliegue: vLLM es la opción validada por el autor (1x H200, temperatura 0,3, reasoning_effort low, max_tokens 16000, flag `--recount_summary`). llama.cpp u Ollama requerirían convertir el base a GGUF y aplicar el adaptador por separado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Task score (test) | MMLU test | Licencia | Estado |
|---|---|---|---|---|---|---|
| halo-...-lora-v2 (este) | 20B (base MoE) | no disponible | 0,857 | no medible (bucles) | Apache 2.0 | Experimento superado |
| halo-...-lora-v5c (Charlie) | 20B (base MoE) | no disponible | 0,887 | 0,794 | Apache 2.0 | Enviado a competición |
| halo-...-lora-v7 | 20B (base MoE) | no disponible | 0,881 | 0,795 | Apache 2.0 | Variante posterior |
| gpt-oss-20b (base) | 20B (MoE) | no disponible | 0,411 | 0,840 | Apache 2.0 | Modelo base |

No se dispone de comparación con adaptadores legales de terceros en la información proporcionada.

## Limitaciones y advertencias

- Olvido catastrófico: el modelo entra en bucles con prompts fuera de la tarea de evaluación del AI Act; AIReg-Bench solo pudo parsear 3 de 120 respuestas y MMLU no se pudo medir de forma fiable.
- No apto para uso general ni para producción como asistente conversacional en esta versión; el autor recomienda la v5 Charlie.
- Riesgo de alucinación en materia legal: aunque la tarea es estructurada, las conclusiones sobre aplicabilidad de requisitos deben revisarse por un profesional cualificado.
- Idiomas: solo inglés declarado; no se garantiza un comportamiento correcto en castellano ni en otras lenguas.
- Sesgos: no documentados en la información proporcionada; al derivar del base gpt-oss-20b, hereda los sesgos de este.
- Puntuaciones de test potencialmente optimistas: el split de test se usó durante la selección de variantes y del prompt profesor.
- Licencia Apache 2.0 permite uso comercial, pero la calidad fuera de dominio hace desaconsejable ese uso sin validación previa.
- El repositorio de 240,8 GB incluye artefactos de entrenamiento; conviene descargar solo los ficheros del adaptador necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base en BF16 del autor: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Versión enviada a la competición (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup en Space: https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Dataset de SFT: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft
- Dataset de casos de evaluación: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Reglamento (UE) 2024/1689 (AI Act): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
