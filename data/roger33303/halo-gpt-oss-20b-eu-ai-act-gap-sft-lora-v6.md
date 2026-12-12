# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6 es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base openai/gpt-oss-20b. Lo desarrolla el usuario roger33303 (identidad asociada al equipo charlie-halo en la model card) en el marco de la White Circle Halo Competition, track `ft-gpt-oss`. El modelo está especializado en una tarea muy concreta: leer la documentación de un sistema de IA, razonar sobre el Reglamento (UE) 2024/1689 (AI Act) y devolver un informe JSON estricto de brechas de cumplimiento, con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).

La relevancia es doble. Por un lado, demuestra la aplicación de la metodología de Deliberative Alignment (paper arXiv 2412.16339) al dominio regulatorio europeo: el modelo aprende a razonar sobre las reglas antes de responder, usando etiquetas think en su canal de análisis. Por otro lado, es un ejemplo práctico de ajuste fino con LoRA sobre un modelo MoE abierto para una tarea de compliance, un nicho con demanda creciente tras la entrada en vigor escalonada del AI Act.

Se trata de un experimento declarado como "superseded" por el propio autor: es una de las 10 ejecuciones SFT que respaldan su entrada en la competición, y el modelo presentado oficialmente es v5 Charlie. El adaptador tiene un tamaño de repositorio de 153,8 GB, lo que sugiere que incluye pesos completos o checkpoints además del adaptador LoRA. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) con adaptador LoRA; LoRA r 64, alpha 128 sobre atención y expertos, router entrenado con bias_update |
| Parametros totales | No disponible (el adaptador LoRA se aplica sobre gpt-oss-20b; el modelo base declara 20B en su nombre, sin desglose confirmado en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Inglés (en) según la model card; no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en BF16 está referenciado como charlie-halo/gpt-oss-20b-BF16 |

## Arquitectura y entrenamiento

El adaptador se monta sobre openai/gpt-oss-20b, un modelo de mezcla de expertos (MoE) de la familia gpt-oss. El ajuste es un LoRA de rango 64 y alpha 128 aplicado a las capas de atención y a los expertos, con el router también entrenado mediante bias_update. El entrenamiento se realizó con la herramienta Halo (repositorio whitecircle/halo) en su imagen 1.3.0, sobre 2 GPU H200, con un learning rate de 5e-5 y un job de HF Jobs identificado como `6b1525c1`. El checkpoint elegido es el 260, con la pérdida de evaluación más baja (0,6237).

Los datos de entrenamiento son el dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6 (tag v1.0.0), que en esta ejecución combina el mix v5 con 136 filas generales "duras" escritas por Kimi K3.1 Pro para las materias de MMLU en las que v5 Charlie perdía rendimiento. La metodología sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas del AI Act en su canal de análisis (etiquetas think) antes de emitir el informe JSON. Un detalle importante que reporta el autor es que esas 136 filas no estaban en la "voz" propia de gpt-oss y provocaron olvido general: la precisión de MMLU en test cayó a 0,670.

## Capacidades

- Generación de texto conversacional y de análisis en inglés.
- Razonamiento deliberativo sobre normativa: analiza la documentación de un sistema de IA y determina si es de alto riesgo conforme al artículo 6 del Reglamento (UE) 2024/1689 y qué requisitos le aplican.
- Emisión de informes JSON estrictos de brechas de cumplimiento, con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Uso de etiquetas think en el canal de análisis para razonar antes de responder.
- Evaluación de casos de cumplimiento del AI Act (task score determinista sobre el dataset halo-eu-ai-act-gap-cases).
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Auditoría preliminar de cumplimiento del AI Act: el modelo recibe la documentación de un sistema de IA y devuelve un informe JSON con el estado de cada requisito, lo que permite a un equipo legal priorizar brechas antes de una revisión humana.
- Clasificación de riesgo regulatorio: determina si un sistema cae en la categoría de alto riesgo (artículo 6) a partir de su descripción funcional, agilizando el triaje de portfolios de sistemas de IA.
- Generación de checklists de cumplimiento: a partir de un informe de brechas, un pipeline puede transformar los estados `gap` en tareas accionables para equipos de ingeniería y compliance.
- Integración en herramientas de gobernanza de IA: el formato JSON estricto facilita su consumo por sistemas de ticketing o dashboards de compliance, sin necesidad de un juez LLM adicional.
- Formación y concienciación interna: el canal de razonamiento con etiquetas think permite explicar por qué un requisito se marca como brecha, útil para formación de equipos.
- Investigación en alignment regulatorio: sirve como caso de estudio reproducible de Deliberative Alignment aplicado a un dominio normativo concreto, con datasets y métricas públicas.
- Base para ajustes posteriores: el adaptador LoRA puede combinarse o compararse con las otras ejecuciones (v5 Charlie, v6 Bravo, v7 Alpha) para estudiar el efecto del mix de datos en el olvido catastrófico.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Tarea | Dataset / split | Métrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | halo-eu-ai-act-gap-cases, test | Task score | 0,891 |
| EU AI Act gap assessment | halo-eu-ai-act-gap-cases, eval | Task score | 0,885 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0,702 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0,670 |

Comparativa interna de ejecuciones reportada en la model card:

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v5 Charlie | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha (este) | 260 | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |
| v6 Bravo | 260 | 0,865 | 0,875 | 0,834 | 0,785 | 0,780 |
| v7 Alpha | 280 | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 (111/120 parsed) |

El task score es una puntuación determinista del Examiner del autor (JSON válido, estado correcto por requisito, reglas del informe), de 0 a 1, sin juez LLM. Los splits eval y test tienen 102 casos cada uno; el test no se entrenó pero sí se vio durante la selección.

## Requisitos de hardware

- El adaptador LoRA es ligero en sí, pero requiere cargar el modelo base openai/gpt-oss-20b en memoria para inferencia.
- VRAM estimada para el modelo base: no disponible en la información; depende de la cuantización elegida (BF16, GGUF, etc.), que no se detalla.
- GPU recomendadas: el entrenamiento se realizó en 2x H200; para inferencia se puede usar cualquier GPU compatible con el modelo base, pero no se especifican modelos concretos.
- No se confirma si cabe en GPU de consumo (RTX 4090, etc.); depende de la cuantización del modelo base, no documentada aquí.
- Opciones de despliegue: no disponibles en la información (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Task score (test) | MMLU test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6 (este) | Adaptador sobre gpt-oss-20b | No disponible | 0,891 | 0,670 | Apache 2.0 | Hugging Face (183 descargas) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | Adaptador sobre gpt-oss-20b | No disponible | 0,887 | 0,794 | Apache 2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | Adaptador sobre gpt-oss-20b | No disponible | 0,881 | 0,795 | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20B (según nombre) | No disponible | 0,411 | 0,840 | No disponible | Hugging Face |

No se dispone de comparación con modelos de compliance de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Modelo declarado como "superseded" por el propio autor: el modelo presentado oficialmente es v5 Charlie, no este v6 Alpha.
- Olvido catastrófico documentado: la inclusión de 136 filas generales generó una caída de MMLU test de 0,794 (v5 Charlie) a 0,670, y de MMLU val de 0,847 a 0,702.
- El test split se vio durante la selección (comparación de prompts, seis finalistas puntuados), por lo que el task score de 0,891 no es una estimación limpia de generalización.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en el razonamiento regulatorio: el modelo puede emitir estados incorrectos o justificaciones plausibles pero erróneas sobre el AI Act; requiere revisión humana en producción.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, el uso en producción para compliance real exige validación legal independiente; el modelo no sustituye asesoramiento jurídico.
- No se detallan requisitos de hardware ni opciones de despliegue, lo que dificulta la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base en BF16 (referenciado): https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Modelo presentado oficialmente (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Ejecución v6 Bravo: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b
- Ejecución v7 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Dataset SFT mix v6: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6
- Dataset de casos de evaluación: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup / demo Space: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
