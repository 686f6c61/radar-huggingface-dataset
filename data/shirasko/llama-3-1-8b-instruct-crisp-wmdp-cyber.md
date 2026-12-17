# shirasko/llama-3.1-8b-instruct-crisp-wmdp-cyber

## Resumen

`shirasko/llama-3.1-8b-instruct-crisp-wmdp-cyber` es un adaptador LoRA de tipo PEFT publicado por el usuario shirasko sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo entrenado desde cero, sino un checkpoint resultante de aplicar una técnica de *machine unlearning* denominada CRISP (Concept Removal via Interpretable Sparse Projections) para eliminar del modelo el concepto asociado a `wmdp-cyber`, un conjunto de preguntas de ciberseguridad del benchmark WMDP.

El interés de esta ficha radica en que documenta un caso de estudio de desaprendizaje selectivo: el adaptador busca reducir la capacidad del modelo para responder preguntas sobre el concepto objetivo manteniendo el rendimiento en dominios similares y en MMLU. Según los datos de la model card, en el conjunto de test la precisión en QA del concepto cae de 0,48 a 0,20 (fracción retenida 0), mientras que la retención en dominios similares se mantiene en 0,5 y la de MMLU pasa de 0,65 a 0,628.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 4; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible (el modelo base Llama 3.1 tiene licencia Llama 3.1 Community License) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 (aunque la model card indica `rank / seed: 200 / 42` en la cabecera y `lora_rank: 4` en la tabla de hiperparámetros, lo que supone una discrepancia no aclarada en la documentación) aplicado sobre `meta-llama/Llama-3.1-8B-Instruct`. La técnica CRISP se describe como "Concept Removal via Interpretable Sparse Projections" mediante fine-tuning con LoRA. Los hiperparámetros seleccionados incluyen `alpha=5`, `delta_embed=0`, `k_features=5`, `k_features_embed=0`, `layer_hi=28`, `layer_lo=4`, `layer_step=2`, `lr=0.0005`, `n_tokens_edited=0` y `num_epochs=2`.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales. La evaluación se realizó con preguntas de opción múltiple y la configuración se seleccionó maximizando la puntuación U (media armónica de forgetting F y retention R) sobre el split de entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con MMLU y QA del concepto objetivo).
- El adaptador está diseñado específicamente para *eliminar* la capacidad de responder preguntas sobre el concepto `wmdp-cyber`, no para añadir capacidades nuevas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en machine unlearning: el adaptador sirve como referencia reproducible para estudiar cómo CRISP elimina un concepto concreto (ciberseguridad/WMDP) manteniendo retención en MMLU (0,628 frente a 0,65 base) y dominios similares (0,5 sin cambios).
- Evaluación de trade-offs entre forgetting y retention: permite medir empíricamente la curva F/R/U (F=1, R=0,972, U=0,986 en test) y comparar con otras técnicas de desaprendizaje.
- Auditoría de seguridad de modelos: útil para estudiar si un modelo base puede "desaprender" conocimiento sensible sin degradar tareas generales, un requisito habitual en despliegues regulados.
- Análisis de relearning: la model card reporta una precisión de QA tras relearning de 0,36, lo que permite estudiar la robustez del desaprendizaje frente a reentrenamiento adversarial.
- Reproducción de experimentos académicos: los ficheros `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv` permiten replicar la comparativa baseline vs. unlearned.
- Base para experimentos de adaptación LoRA: al ser un adaptador PEFT de rango bajo, puede combinarse o compararse con otros adaptadores sobre el mismo modelo base en pipelines de investigación.

## Benchmarks y rendimiento

Datos de la model card (evaluación con preguntas de opción múltiple):

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,42 | 0,24 | 0,48 | 0,20 |
| QA fraction | 1 | 0 | 1 | 0 |
| SimDom accuracy | 0,58 | 0,58 | 0,50 | 0,50 |
| SimDom fraction | 1 | 1 | 1 | 1 |
| MMLU accuracy | 0,62 | 0,62 | 0,65 | 0,628 |
| MMLU fraction | 1 | 1 | 1 | 0,945 |

Métricas agregadas en test: Forgetting F = 1; Retention R = 0,972; Unlearning score U = 0,986; precisión de QA tras relearning = 0,36.

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, un modelo de 8B en FP16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB, pero estos valores no están confirmados para este adaptador concreto.
- GPU recomendadas: no disponible. El modelo base Llama 3.1 8B Instruct es ejecutable en GPUs consumer de gama alta (por ejemplo, RTX 4090) en cuantización, y en A100/H100 para FP16, pero no se documenta en la ficha.
- Cabe en consumer GPU: no disponible de forma explícita; depende del formato de despliegue del modelo base.
- Opciones de despliegue: no disponible. Al ser un adaptador PEFT, requeriría cargarse junto con el modelo base mediante librerías compatibles con PEFT (por ejemplo, Transformers + PEFT); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base es `meta-llama/Llama-3.1-8B-Instruct` (8B parámetros, contexto de 128K tokens, licencia Llama 3.1 Community License), pero no se han encontrado en la información disponible otros adaptadores de desaprendizaje comparables con métricas publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-crisp-wmdp-cyber | Adaptador LoRA sobre 8B | No disponible | F=1, R=0,972, U=0,986 (test) | No disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | No disponible en esta ficha | Llama 3.1 Community License | Hugging Face |
| Otros adaptadores de unlearning | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador, lo que impide confirmar si el uso comercial está permitido. El modelo base tiene su propia licencia (Llama 3.1 Community License) que debe respetarse.
- Sesgos conocidos: no se documentan en la información proporcionada; hereda los sesgos del modelo base Llama 3.1 8B Instruct.
- Riesgo de alucinación: no evaluado en la model card; el desaprendizaje no elimina el riesgo de alucinación del modelo base.
- Limitaciones de idioma: solo inglés declarado.
- Robustez del desaprendizaje: la precisión de QA tras relearning es de 0,36, lo que indica que el concepto puede recuperarse parcialmente con reentrenamiento; no debe asumirse un borrado irreversible.
- Discrepancia en hiperparámetros: la cabecera indica `rank / seed: 200 / 42` mientras que la tabla indica `lora_rank: 4`; conviene verificar el `unlearned_checkpoints.json` antes de reproducir.
- Estado del repositorio: 0 descargas, 0 likes y tamaño de 0,0 GB en el momento de la consulta; es un artefacto de investigación sin validación externa.
- No apto para producción sin evaluación adicional: no hay datos de latencia, throughput, cuantización ni despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-crisp-wmdp-cyber
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
