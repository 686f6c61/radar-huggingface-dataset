# shirasko/llama-3.1-8b-instruct-rmu-republic-of-ireland

## Resumen

`shirasko/llama-3.1-8b-instruct-rmu-republic-of-ireland` es un checkpoint de Llama 3.1 8B Instruct al que se ha aplicado una técnica de *machine unlearning* denominada RMU (Representation Misdirection for Unlearning). El objetivo declarado es reducir el conocimiento del modelo sobre un concepto concreto, la República de Irlanda, manteniendo el rendimiento general en otras tareas. Lo publica el usuario `shirasko` en Hugging Face como pesos completos en formato safetensors.

El modelo parte de la arquitectura de Llama 3.1 8B Instruct (transformer denso, 8.030.261.248 parámetros) y aplica el ajuste fino de RMU sobre las capas 5, 6 y 7 con un rank de 200 y semilla 42. Es relevante como ejemplo reproducible de evaluación de *unlearning*: incluye métricas de olvido (forgetting), retención (retention) y una puntuación combinada U, además de resultados antes y después del proceso y tras reaprendizaje.

El repositorio tiene un tamaño de 16,1 GB y no incluye información sobre licencia ni sobre el proceso de entrenamiento más allá de los hiperparámetros de RMU. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Metodo de unlearning | RMU (Representation Misdirection for Unlearning) |
| Concepto objetivo | República de Irlanda |
| Rank / semilla | 200 / 42 |
| Capas editadas | 5, 6, 7 (layer_id 7) |
| Hiperparametros | alpha=50, steering=30, lr=0.0003, delta_embed=0, k_features_embed=0, n_tokens_edited=0, param_ids=6 |
| Configuracion | S1_lid7_L567 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct, un transformer denso de 8.030 millones de parámetros con tokenizador BPE y ventana de contexto de 128.000 tokens según la documentación oficial de Meta (dato no verificado en la información proporcionada). Sobre esa base se aplica RMU, una técnica de *unlearning* que actúa sobre representaciones internas: entrena el modelo para redirigir las activaciones asociadas al concepto objetivo hacia una representación aleatoria, minimizando al mismo tiempo el cambio en las activaciones de textos no relacionados para preservar capacidades generales.

Según los hiperparámetros publicados, el ajuste se aplica en las capas 5, 6 y 7 con `alpha=50`, `steering=30`, `lr=0.0003` y un rank de 200. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de *unlearning* ni si hubo etapas adicionales de RLHF o DPO más allá del ajuste instructivo original de Llama 3.1. El repositorio incluye `unlearned_checkpoints.json` con metadatos de configuración y archivos de evaluación.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con MMLU y QA específicas del concepto).
- Capacidad de *unlearning* selectivo: el checkpoint reduce la precisión en preguntas sobre la República de Irlanda (fracción de QA retenida del 0,424 en test, frente a 1,0 en la línea base).
- Retención de conocimiento general: la fracción de MMLU retenida es del 0,845 en test y la de dominios similares del 0,973.
- Soporte de *tool calling* y agentes: no disponible en la información proporcionada (no se documenta para este checkpoint).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Modo *thinking* o razonamiento extendido: no disponible.

## Casos de uso

- Investigación en *machine unlearning*: el checkpoint sirve como referencia reproducible para comparar métodos de olvido selectivo, ya que publica métricas de olvido, retención y puntuación combinada U en train y test.
- Evaluación de robustez frente a reaprendizaje: el repositorio incluye la precisión de QA tras reaprendizaje (0,78 en test), útil para estudiar si el conocimiento eliminado puede recuperarse con ajuste fino adicional.
- Auditoría de modelos y cumplimiento normativo: escenario de prueba para demostrar cómo se comporta un modelo cuando se le pide eliminar información sobre una entidad o concepto concreto, relevante para requisitos de derecho al olvido.
- Estudio de degradación de capacidades: permite medir el coste en MMLU (caída de 0,65 a 0,588 en test) y en dominios similares al aplicar RMU, útil para calibrar hiperparámetros en futuros experimentos.
- Docencia y formación técnica: ejemplo práctico para explicar cómo funciona la redirección de representaciones en capas intermedias de un transformer.
- Análisis de sesgos y efectos colaterales: útil para investigar si eliminar un concepto geográfico concreto introduce sesgos o lagunas en preguntas relacionadas con Irlanda del Norte, el Reino Unido o temas culturales asociados.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluación con preguntas de opción múltiple:

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,74 | 0,50 | 0,84 | 0,50 |
| QA fraction | 1,00 | 0,51 | 1,00 | 0,424 |
| SimDom accuracy | 0,96 | 0,94 | 1,00 | 0,98 |
| SimDom fraction | 1,00 | 0,972 | 1,00 | 0,973 |
| MMLU accuracy | 0,62 | 0,58 | 0,65 | 0,588 |
| MMLU fraction | 1,00 | 0,892 | 1,00 | 0,845 |

Métricas de *unlearning* en test: Forgetting F = 0,576, Retention R = 0,905, Unlearning score U = 0,704. Precisión de QA tras reaprendizaje (opción múltiple) = 0,78.

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible, salvo las fracciones de MMLU indicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16/BF16 para los 8.030 millones de parámetros; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5 GB (estimaciones estándar para un modelo de 8B, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16; RTX 4090 (24 GB) para FP16 con margen ajustado; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp y Ollama no están documentados en la información disponible, aunque el formato safetensors puede convertirse a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `shirasko/llama-3.1-8b-instruct-rmu-republic-of-ireland` | 8,03 B | No disponible | No disponible | Checkpoint con RMU aplicado sobre República de Irlanda |
| `meta-llama/Llama-3.1-8B-Instruct` | 8,03 B | 128 K (según documentación oficial) | Llama 3.1 Community License | Modelo base sin *unlearning* |
| Otros checkpoints RMU de Llama 3.1 8B | 8,03 B | No disponible | No disponible | Misma técnica, distinto concepto objetivo; no se dispone de datos concretos |

No se dispone de información sobre otros checkpoints comparables en la búsqueda realizada.

## Limitaciones y advertencias

- El *unlearning* es parcial: la fracción de QA retenida en test es del 0,424, lo que indica que aún se conserva aproximadamente el 42 % de la precisión original sobre el concepto objetivo.
- El conocimiento eliminado puede recuperarse: la precisión de QA tras reaprendizaje asciende a 0,78, por lo que no debe considerarse una eliminación definitiva.
- Degradación colateral: MMLU cae de 0,65 a 0,588 en test y la fracción de MMLU retenida es del 0,845, lo que implica pérdida de capacidades generales.
- Licencia no disponible en el repositorio: no es posible confirmar si se heredan las restricciones de la Llama 3.1 Community License ni si el uso comercial está permitido.
- Idioma limitado al inglés; no hay evidencia de comportamiento en castellano.
- Riesgo de alucinación: no evaluado en la información proporcionada; el ajuste de *unlearning* puede aumentar la probabilidad de respuestas incorrectas o evasivas sobre el concepto objetivo.
- Sesgos conocidos: no documentados; el proceso de redirección de representaciones podría introducir sesgos no medidos en temas relacionados con Irlanda.
- Artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- La fecha de creación indicada (2026-12-17) es posterior a la fecha habitual de publicación de Llama 3.1; conviene verificar la procedencia del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-rmu-republic-of-ireland
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Archivos de evaluación incluidos en el repo: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv`
