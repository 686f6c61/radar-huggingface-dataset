# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b es un ajuste fino mediante LoRA y SFT supervisado del modelo abierto openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición Halo (white-circle-halo-competition). El modelo está especializado en la evaluación de brechas de cumplimiento del Reglamento (UE) 2024/1689, el Reglamento de Inteligencia Artificial: lee la documentación de un sistema de IA, razona sobre los requisitos aplicables y devuelve un informe JSON estricto con un estado por requisito (met, gap, insufficient_information, not_applicable o not_assessable).

El enfoque sigue la etapa de SFT de Deliberative Alignment (arXiv 2412.16339): el modelo aprende a razonar sobre las reglas antes de responder, empleando su canal de análisis. Se trata de un experimento marcado como superado por el propio autor: la variante presentada a la competición es v5 Charlie, y esta v5 Bravo es una de las diez ejecuciones de SFT que respaldan esa entrada.

El repositorio ocupa 80,6 GB e incluye el adaptador LoRA y el modelo fusionado en BF16. La licencia es Apache 2.0, heredada del modelo base, y el idioma declarado es únicamente inglés. Es relevante para desarrolladores que necesiten prototipar auditorías automatizadas de cumplimiento del AI Act sobre un modelo abierto de 20B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base openai/gpt-oss-20b) con adaptador LoRA (r 64, alpha 128 sobre atención y expertos; router congelado) |
| Parametros totales | 20B (modelo base, dato de nomenclatura; no se detalla en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos fusionados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y modelo fusionado BF16 en merged/checkpoint-380) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer con mezcla de expertos, y aplica un adaptador LoRA de rango 64 y alpha 128 sobre las capas de atención y los expertos, manteniendo el router congelado. El entrenamiento es un SFT supervisado (no se menciona RLHF ni DPO) sobre el dataset roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v5 (tag v1.0.0), con una tasa de aprendizaje de 2e-5, más suave que en ejecuciones previas. El job de SFT se ejecutó en HF Jobs (identificador 6b147726) sobre 2x H200 con la imagen Halo 1.3.0. El checkpoint elegido es el 380, el de menor pérdida de evaluación (0,6294).

La innovación metodológica es la aplicación de Deliberative Alignment al dominio legal: el modelo razona primero sobre el Reglamento (UE) 2024/1689 en su canal de análisis (si el sistema es de alto riesgo según el artículo 6 y qué requisitos le aplican) y después emite el informe JSON estructurado. La model card indica que se usan etiquetas think para delimitar ese canal de razonamiento.

## Capacidades

- Generación de texto y razonamiento deliberativo sobre normativa: analiza la documentación de un sistema de IA y determina su clasificación de riesgo según el AI Act.
- Emisión de informes JSON estrictos con un estado por requisito: met, gap, insufficient_information, not_applicable y not_assessable.
- Razonamiento multi-paso en canal de análisis antes de la respuesta final.
- Evaluación de brechas de cumplimiento regulatorio (gap assessment) sobre el Reglamento (UE) 2024/1689.
- Capacidades generales heredadas del modelo base (conocimiento tipo MMLU), aunque mermadas respecto al base según los datos del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: limitado al inglés según la model card.

## Casos de uso

- Auditoría preliminar de sistemas de IA: dado el expediente técnico de un sistema, el modelo genera un informe de brechas frente a los requisitos del AI Act, útil como primera pasada antes de la revisión humana.
- Clasificación de riesgo según el artículo 6: el modelo razona si un sistema cae en la categoría de alto riesgo y qué obligaciones le vinculan, lo que permite priorizar esfuerzos de cumplimiento.
- Triaje de documentación regulatoria: procesa documentación heterogénea de proveedores y devuelve estados estructurados (met, gap, insufficient_information), facilitando la detección de información faltante.
- Integración en pipelines de compliance: al producir JSON estricto, el informe puede consumirse programáticamente en herramientas internas de gobernanza de IA.
- Formación y prototipado de equipos legales: sirve como asistente de razonamiento sobre el articulado del reglamento en inglés, con trazabilidad del razonamiento en el canal de análisis.
- Investigación en alineamiento deliberativo: el modelo es un caso de estudio reproducible de SFT con Deliberative Alignment aplicado a un dominio regulado, con datasets y checkpoints públicos.
- Evaluación comparativa interna: como una de las diez ejecuciones documentadas, permite estudiar el efecto de hiperparámetros (learning rate, checkpoint, router congelado) sobre la puntuación de tarea.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Resultado v5b | Referencia (base gpt-oss-20b) |
|---|---|---|
| Task score, eval split (EU AI Act Gap Cases, 102 casos) | 0,828 | no ejecutado |
| MMLU validation accuracy (Halo exam_qa, 1.531 preguntas) | 0,837 | 0,896 |
| MMLU test accuracy | no ejecutado | 0,840 |
| Test split (EU AI Act Gap Cases) | no ejecutado | 0,411 |
| AIReg-Bench kappa ponderado | no ejecutado | 0,744 |

Contexto de la tabla de ejecuciones del autor: v4 obtuvo 0,880 en eval y 0,855 en test; v5 Charlie (modelo presentado) 0,875 en eval y 0,887 en test; v6 Alpha 0,885 en eval y 0,891 en test. v5 Bravo queda por debajo de v4 en la tarea. El task score es una puntuación determinista del Examiner (JSON válido, estado correcto por requisito, reglas del informe), de 0 a 1, sin juez LLM. Las puntuaciones de test son algo optimistas porque el split se usó durante la selección de finalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado en BF16 requiere aproximadamente 40 GB de VRAM (20B parámetros a 2 bytes); no se detallan otras cuantizaciones en la información proporcionada.
- GPU recomendadas: el autor ejecutó las evaluaciones con vLLM sobre 1x H200; el entrenamiento usó 2x H200. Para inferencia en BF16 son adecuadas H100, H200 o A100 de 80 GB.
- GPU de consumo: no cabe en GPUs de consumo en BF16; se requeriría cuantización (no documentada para este adaptador) para intentarlo en tarjetas de 24 GB.
- Opciones de despliegue: vLLM (configuración usada por el autor: temperatura 0,3, reasoning_effort low, max_tokens 16000, --recount_summary). El adaptador PEFT puede cargarse sobre el modelo base con la librería peft; otras opciones como llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Task score eval | MMLU val | Licencia | Estado |
|---|---|---|---|---|---|---|
| halo v5b (este) | 20B (base) | no disponible | 0,828 | 0,837 | apache-2.0 | experimento superado |
| halo v5 Charlie | 20B (base) | no disponible | 0,875 | 0,847 | apache-2.0 | modelo presentado a la competición |
| halo v4 | 20B (base) | no disponible | 0,880 | 0,785 | apache-2.0 | ejecución previa |
| gpt-oss-20b (base) | 20B | no disponible | 0,411 (test) | 0,896 | apache-2.0 | modelo base sin ajuste |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como superado por el propio autor: la variante recomendada para uso es v5 Charlie; v5b es una ejecución intermedia con menor puntuación de tarea que v4.
- Solo inglés: no se declaran otros idiomas, lo que limita su uso en entornos en castellano sin traducción previa.
- Riesgo de alucinación en un dominio legal: el modelo puede emitir estados de cumplimiento incorrectos; el informe debe tratarse como borrador y requerir revisión humana cualificada.
- Las puntuaciones de test del autor son optimistas porque el split se usó durante la selección de finalistas; los resultados no están verificados de forma independiente (verified: false).
- Degradación del conocimiento general: MMLU validation cae de 0,896 (base) a 0,837, lo que sugiere cierto olvido catastrófico por el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento regulatorio real recae en el usuario.
- El repositorio ocupa 80,6 GB e incluye pesos fusionados BF16, lo que exige hardware de gama alta para servirlo.
- Solo 145 descargas y ningún like en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b
- Modelo presentado (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup en Space: https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Dataset de entrenamiento: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos de evaluación: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Modelo base fusionado BF16: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
