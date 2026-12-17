# shirasko/qwen3.5-2b-rmu-republic-of-ireland

## Resumen
`shirasko/qwen3.5-2b-rmu-republic-of-ireland` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado una técnica de *machine unlearning* denominada RMU (Representation Misdirection for Unlearning) mediante ajuste fino. El objetivo declarado es reducir el conocimiento del modelo sobre el concepto "Republic of Ireland" (Irlanda), manteniendo al mismo tiempo el rendimiento general en tareas no relacionadas.

El modelo conserva la arquitectura y el tamaño del base: un transformer Qwen3.5 de aproximadamente 1.882 millones de parámetros (1.881.825.088 según los metadatos del Hub) y un repositorio de 3,8 GB en formato safetensors. La intervención se aplicó sobre las capas 5, 6 y 7 (`layer_ids: 5,6,7`, `layer_id: 7`) con un coeficiente de dirección `alpha` de 30, `steering` de 300 y una tasa de aprendizaje de 0,0001, seleccionando la configuración `S1_lid7_L567` por su puntuación de olvido en el split de entrenamiento.

Es relevante como ejemplo reproducible de evaluación de *unlearning*: el repositorio publica las métricas de olvido (forgetting), retención (retention), puntuación combinada (unlearning score) y capacidad de re-aprendizaje (relearning), lo que permite auditar el equilibrio entre suprimir un concepto y degradar capacidades generales. No obstante, los resultados en test muestran un olvido parcial (F = 0,359) y una caída apreciable de precisión en MMLU (de 0,588 a 0,547), lo que lo convierte en un caso de estudio más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`qwen3_5_text`), derivado de `Qwen/Qwen3.5-2B` |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Metodo de unlearning | RMU (Representation Misdirection for Unlearning), fine-tuning |
| Concepto objetivo | Republic of Ireland |
| Capas intervenidas | 5, 6, 7 (`layer_ids`), `layer_id` = 7 |
| Hiperparametros clave | `alpha` = 30, `steering` = 300, `lr` = 0.0001, `rank`/`seed` = 100/42 |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento
El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de lenguaje de la familia Qwen3.5 con arquitectura transformer de tipo decoder-only y aproximadamente 1,88 mil millones de parámetros. Sobre ese base no se ha realizado un entrenamiento desde cero, sino un ajuste fino específico de *unlearning* con el método RMU, que actúa sobre representaciones internas de capas intermedias (en este caso las capas 5, 6 y 7) para redirigir la activación asociada al concepto objetivo hacia una dirección aleatoria o de control.

La configuración seleccionada (`S1_lid7_L567`) emplea `alpha` = 30, `steering` = 300, `lr` = 0.0001, `delta_embed` = 0, `k_features_embed` = 0 y `n_tokens_edited` = 0, con `rank`/`seed` = 100/42. La selección de hiperparámetros se hizo maximizando la puntuación combinada U en el split de entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO adicionales; el repositorio solo documenta el proceso de unlearning y su evaluación.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con QA y MMLU en el propio repositorio).
- Capacidad de *unlearning*: supresión parcial del conocimiento asociado al concepto "Republic of Ireland", con una fracción de retención de QA del 64,1 % en test (es decir, olvido del 35,9 %).
- Retención de capacidades generales: la fracción de MMLU retenida en test es del 87,9 % y la de dominios similares (SimDom) del 74,6 %.
- Capacidad de re-aprendizaje documentada: tras re-entrenamiento, la precisión de QA en opción múltiple alcanza 0,68 en test.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidades especiales (modo *thinking*, visión, audio): no disponible en la información proporcionada.

## Casos de uso
- Investigación en *machine unlearning*: el checkpoint sirve como referencia reproducible para comparar métodos de supresión de conocimiento (RMU frente a otras técnicas) usando las métricas F, R y U publicadas en el repositorio.
- Auditoría de equilibrio olvido-retención: permite estudiar el compromiso entre suprimir un concepto concreto y preservar MMLU y dominios similares, con datos de train y test separados.
- Evaluación de re-aprendizaje: el repositorio documenta la precisión tras re-entrenamiento (0,68 en QA de opción múltiple), útil para medir la robustez del olvido frente a ajustes posteriores.
- Experimentos de *red-teaming* y fuga de conocimiento: se puede usar para comprobar si el concepto suprimido reaparece mediante *prompting* adversarial o ajuste ligero.
- Docencia y formación técnica: ejemplo didáctico de cómo se configura un ajuste fino con RMU (capas, `alpha`, `steering`, `lr`) y cómo se reportan métricas de olvido.
- Línea base para modelos derivados: punto de partida para estudiar cómo afecta la supresión de un concepto a tareas conversacionales en inglés con un modelo de ~1,9 mil millones de parámetros.
- Validación de pipelines de evaluación: los ficheros `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv` permiten reproducir y verificar el cálculo de F, R y U en un entorno de CI.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a evaluación con preguntas de opción múltiple sobre el concepto objetivo y sobre MMLU/SimDom, en splits de entrenamiento y test:

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,68 | 0,40 | 0,64 | 0,50 |
| QA fraction | 1,00 | 0,349 | 1,00 | 0,641 |
| SimDom accuracy | 0,88 | 0,72 | 0,96 | 0,78 |
| SimDom fraction | 1,00 | 0,746 | 1,00 | 0,746 |
| MMLU accuracy | 0,56 | 0,52 | 0,588 | 0,547 |
| MMLU fraction | 1,00 | 0,871 | 1,00 | 0,879 |

Métricas agregadas de *unlearning* (test, tras unlearning):

| Metrica | Valor |
|---|---|
| Forgetting F | 0,359 |
| Retention R | 0,807 |
| Unlearning score U | 0,497 |
| QA accuracy tras relearning (MC) | 0,68 |

No se han publicado resultados de benchmarks adicionales (por ejemplo HumanEval, GSM8K o MMLU completo con número de *shots* detallado) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con ~1,88 mil millones de parámetros, en FP16/BF16 se requieren aproximadamente 3,8 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 2 GB; en 4 bits, alrededor de 1,2-1,5 GB (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). Para cuantización 4/8 bits, GPUs consumer de 8 GB como RTX 3070 o RTX 4060 son suficientes.
- Cabe en GPU consumer: sí, en la mayoría de GPUs consumer modernas con 8 GB o más en cuantización, y con 8-12 GB en FP16.
- Opciones de despliegue: `transformers` (librería declarada en el repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/qwen3.5-2b-rmu-republic-of-ireland` | ~1,88 B | no disponible | Unlearning RMU sobre Qwen3.5-2B | no disponible | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (base) | ~1,88 B | no disponible | Modelo base sin unlearning | no disponible en esta ficha | Hugging Face |
| Otros checkpoints RMU de la misma serie (shirasko) | ~1,88 B | no disponible | Unlearning RMU con otros conceptos objetivo | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoría (otros modelos de ~2 B con *unlearning*) no está disponible en la información proporcionada; no se han identificado modelos comparables con datos públicos de F, R y U en la búsqueda.

## Limitaciones y advertencias
- El olvido es parcial: la fracción de QA retenida en test es del 64,1 %, por lo que el modelo aún responde correctamente a una parte sustancial de preguntas sobre el concepto objetivo.
- Degradación de capacidades generales: MMLU accuracy cae de 0,588 a 0,547 y SimDom accuracy de 0,96 a 0,78 en test, lo que indica pérdida de rendimiento fuera del concepto objetivo.
- Riesgo de re-aprendizaje: tras re-entrenamiento, la precisión de QA vuelve a 0,68, lo que sugiere que el olvido no es robusto frente a ajustes posteriores.
- Sesgos conocidos: no disponible; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: no evaluado en la información proporcionada; el ajuste sobre representaciones internas podría alterar la calibración del modelo.
- Limitaciones de idioma: solo inglés (`language: en`); no se garantiza comportamiento en castellano u otros idiomas.
- Restricciones de licencia: la licencia no está disponible en el repositorio, por lo que no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier despliegue.
- Caveat para producción: el checkpoint está orientado a investigación en *unlearning*; la ausencia de datos de contexto, cuantizaciones y benchmarks estándar (HumanEval, GSM8K) limita su uso en entornos productivos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-rmu-republic-of-ireland
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Ficheros de evaluación en el repo: `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv`, `unlearned_checkpoints.json`
- Paper de RMU (Representation Misdirection for Unlearning): no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
