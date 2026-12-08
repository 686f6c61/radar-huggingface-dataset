# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4

## Resumen

Halo gpt-oss-20b EU AI Act gap SFT LoRA v4 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición Halo (white-circle-halo-competition). El modelo está especializado en evaluar el cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): lee la documentación de un sistema de IA, razona sobre la normativa en su canal de análisis y devuelve un informe JSON estricto con el estado de cada requisito (met, gap, insufficient_information, not_applicable o not_assessable). El método sigue la etapa SFT de Deliberative Alignment (arXiv 2412.16339), es decir, aprender a razonar sobre las reglas antes de responder.

Técnicamente es un adaptador PEFT (LoRA con rango 64 y alpha 128 aplicado a atención y expertos, con router entrenado mediante bias_update) montado sobre gpt-oss-20b, un transformer de mezcla de expertos (MoE) de OpenAI. El checkpoint elegido es el 180, con la menor pérdida de evaluación (0,573). El entrenamiento se ejecutó en HF Jobs sobre 2x H200 con la imagen Halo 1.3.0, con una tasa de aprendizaje de 5e-5.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de adaptación de un modelo abierto a una tarea de razonamiento legal regulatorio; por otro, la propia model card advierte de que se trata de un experimento superado (superseded) dentro de una serie de diez ejecuciones SFT, y que el modelo enviado a la competición fue v5 Charlie. v4 destaca por su buen rendimiento en la tarea (0,880 en eval, 0,855 en test) y en AIReg-Bench (kappa 0,787), pero con una caída de 11 puntos en MMLU respecto al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE gpt-oss-20b; rango 64, alpha 128 en atención y expertos, router entrenado (bias_update) |
| Parámetros totales | No disponible en la información proporcionada (el adaptador LoRA se monta sobre gpt-oss-20b; tamaño del repo 152 GB) |
| Parámetros activos | No disponible en la información proporcionada |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (el adaptador se distribuye en safetensors; el modelo base admite cuantización, pero no se detalla) |
| Idiomas soportados | Inglés (en) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tensorboard incluido |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gpt-oss-20b, un modelo de mezcla de expertos (MoE) de OpenAI. El ajuste es un SFT con LoRA de rango 64 y alpha 128 sobre las capas de atención y los expertos, con el router también entrenado mediante bias_update. La tasa de aprendizaje fue de 5e-5 y el checkpoint seleccionado el 180, por ser el de menor pérdida de evaluación (0,573). El trabajo se ejecutó en HF Jobs (job 6b14453a) sobre 2x H200 con la imagen Halo 1.3.0.

Los datos de entrenamiento provienen del dataset roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v4 (tag v1.0.0). En esta ejecución se añadieron filas de razonamiento legal auto-destiladas: respuestas del propio gpt-oss-20b a otros formatos legales, conservadas solo cuando eran correctas. La metodología sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas de la EU AI Act en su canal de análisis antes de emitir el informe JSON final. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento legal estructurado sobre el Reglamento (UE) 2024/1689.
- Evaluación de sistemas de IA: determina si un sistema es de alto riesgo bajo el artículo 6 y qué requisitos le aplican.
- Emisión de informes JSON estrictos con un estado por requisito: met, gap, insufficient_information, not_applicable o not_assessable.
- Razonamiento deliberativo en canal de análisis (etiquetas think) antes de la respuesta final.
- Capacidades heredadas del modelo base gpt-oss-20b (generación general, MMLU), aunque degradadas respecto a la base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: modo de razonamiento con reasoning_effort configurable (se usó "low" en las evaluaciones).

## Casos de uso

- Auditoría interna de cumplimiento de la EU AI Act: el modelo recibe la documentación de un sistema de IA y devuelve un informe de brechas por requisito, lo que permite a equipos legales priorizar acciones correctivas sin revisar manualmente cada artículo.
- Triaje previo a una evaluación formal: dado su coste bajo de inferencia, se puede usar como primer filtro para clasificar sistemas como de alto riesgo o no aplicables antes de una revisión humana.
- Generación de borradores de informes de conformidad: el JSON estructurado sirve como base para documentación regulatoria que luego revisa un jurista.
- Integración en pipelines de gobernanza de IA: el formato JSON determinista facilita el parseo automático y la integración en herramientas de compliance (por ejemplo, dashboards de estado por requisito).
- Formación y concienciación interna: el modelo puede explicar, en su canal de razonamiento, por qué un requisito se considera cumplido o incumplido, útil para equipos de producto.
- Investigación sobre Deliberative Alignment aplicado a dominios regulados: sirve como referencia reproducible de la etapa SFT sobre un modelo MoE abierto.
- Evaluación comparativa de sistemas de IA en mercados regulados: permite contrastar documentación de proveedores frente a los requisitos del reglamento de forma sistemática.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Split | Resultado |
|---|---|---|
| EU AI Act gap assessment (task score) | eval | 0,880 |
| EU AI Act gap assessment (task score) | test | 0,855 |
| MMLU | validation | 0,785 |
| MMLU | test | 0,760 |
| AIReg-Bench (kappa) | no especificado | 0,787 |

Comparación con el modelo base y otras ejecuciones de la serie (según la tabla del autor):

| Modelo | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|
| gpt-oss-20b (base) | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v2 | 0,871 | 0,857 | no fiable (bucles) | no ejecutado | -0,286 (solo 3/120 parseados) |
| v3 | 0,860 | no ejecutado | no ejecutado | no ejecutado | 0,624 |
| v4 (este modelo) | 0,880 | 0,855 | 0,785 | 0,760 | 0,787 |
| v5 Charlie (enviado) | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |
| v7 Alpha | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 (111/120 parseados) |

Nota del autor: el task score es una puntuación determinista de su Examiner (JSON válido, estado correcto por requisito, reglas del informe), sin juez LLM. Los splits eval y test tienen 102 casos cada uno del dataset halo-eu-ai-act-gap-cases. El test no se usó en entrenamiento, pero sí en la selección de modelos, por lo que las puntuaciones de test son algo optimistas. Las ejecuciones se hicieron con vLLM sobre 1x H200, temperatura 0,3, reasoning_effort low, max_tokens 16000 y --recount_summary.

## Requisitos de hardware

- El adaptador LoRA es pequeño en comparación con el modelo base, pero requiere cargar gpt-oss-20b completo para inferencia.
- VRAM estimada: no disponible en la información proporcionada para el adaptador; para el modelo base gpt-oss-20b en BF16 se necesitan del orden de decenas de GB, aunque no se detalla en la información.
- GPU recomendadas según las evaluaciones del autor: 1x H200 para inferencia con vLLM; 2x H200 para el entrenamiento SFT.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: vLLM (usado por el autor con --recount_summary); otros motores no se mencionan.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Task score (test) | MMLU test | AIReg-Bench kappa | Licencia |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 | gpt-oss-20b | EU AI Act gap | 0,855 | 0,760 | 0,787 | Apache 2.0 |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | gpt-oss-20b | EU AI Act gap | 0,887 | 0,794 | 0,761 | Apache 2.0 |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | gpt-oss-20b | EU AI Act gap | 0,881 | 0,795 | 0,820 | Apache 2.0 |
| gpt-oss-20b (base) | — | EU AI Act gap | 0,411 | 0,840 | 0,744 | Apache 2.0 |

No se dispone de información sobre modelos comparables de otros autores para esta tarea específica de evaluación de brechas de la EU AI Act.

## Limitaciones y advertencias

- Modelo superado (superseded): el autor indica explícitamente que v4 es uno de los diez experimentos SFT y que el modelo enviado a la competición fue v5 Charlie. No se recomienda su uso en producción frente a versiones posteriores.
- Caída de 11 puntos en MMLU respecto al modelo base (0,760 frente a 0,840 en test), lo que indica cierta degradación de capacidades generales por el ajuste especializado.
- Las puntuaciones de test son optimistas: el test se usó durante la selección de modelos (comparación del prompt del profesor, puntuación de seis finalistas y cambio de la sumisión de v2 a v5 Charlie).
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- Riesgo de alucinación en razonamiento legal: el modelo puede emitir estados de requisitos incorrectos o justificaciones plausibles pero erróneas; requiere revisión humana en contextos regulatorios.
- Solo se declara inglés como idioma soportado; no hay evidencia de calidad en castellano u otras lenguas.
- La tarea está acotada al Reglamento (UE) 2024/1689; fuera de ese dominio su comportamiento no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre gpt-oss-20b conviene revisar también la licencia y condiciones del modelo base.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El repositorio ocupa 152 GB, lo que implica requisitos de almacenamiento considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v4
- Dataset de evaluación: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Modelo enviado a la competición (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup en Space: https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Modelo base en BF16 del autor: https://huggingface.co/roger33303/gpt-oss-20b-BF16
