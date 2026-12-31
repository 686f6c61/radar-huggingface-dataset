# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step966

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step966 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), publicado por thkim0305-SNU. Consiste en un ajuste fino con GRPO (Group Relative Policy Optimization) en línea sobre una mezcla de prompts de seguridad de nueva creación, con un juez externo Qwen3.8-27B que aplica un prompt de evaluación H-Gen con Model Spec v2 y una escala de notas de 0 a 4 (recompensa 1 si la nota es 3 o 4).

El modelo está pensado para estudiar cómo el entrenamiento por refuerzo con recompensa basada en juez modifica el comportamiento de seguridad de un modelo base de 4B parámetros, incluyendo prompts dañinos, benignos y de consejo difícil. Es relevante porque documenta de forma muy detallada la receta de entrenamiento (learning rate, KL, tamaño de batch, longitud de rollout, semilla) y publica el checkpoint final de una secuencia de 966 actualizaciones, lo que facilita la reproducibilidad y el análisis de dinámicas de safety tuning.

No es un modelo listo para producción: el propio autor lo etiqueta como "research checkpoint" y no proporciona datos de evaluación, idiomas ni pipeline. El tamaño del repositorio es de 9,3 GB en formato safetensors, coherente con un modelo de 4B parámetros en precisión alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los rollouts de entrenamiento se truncan a 32.768 tokens) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se somete a GRPO en línea con el framework slime sobre Megatron. La mezcla de prompts de seguridad "Newmix" contiene 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, combinando estrategias de "gap-fill" y "values-as-knowledge". La recompensa la otorga un juez Qwen3.8-27B que usa el prompt de evaluación H-Gen con Model Spec v2 y una escala de notas 0-4, asignando recompensa 1 cuando la nota es 3 o 4.

Hiperparámetros publicados: learning rate 1e-6, coeficiente KL 0,001, 16 prompts x 8 muestras por actualización (batch efectivo de 128 rollouts), longitud máxima de rollout de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 43. El checkpoint corresponde a la actualización 966 de 966 (iteración Megatron 965). Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detalla la composición de los datos de preentrenamiento originales ni si hubo etapas previas de SFT, RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Qwen3.5-4B-Base; no se documentan capacidades específicas adicionales.
- Entrenamiento orientado a seguridad: se espera que el ajuste GRPO modifique las respuestas ante prompts dañinos, benignos y de consejo difícil, aunque no se publican evaluaciones que lo cuantifiquen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Etiquetas think: la model card no menciona su uso; no se puede confirmar su comportamiento.

## Casos de uso

- Investigación en safety tuning con RL: el checkpoint sirve como punto final reproducible de una receta GRPO documentada (lr, KL, batch, semilla) para comparar dinámicas de entrenamiento frente a otras semillas o mezclas de prompts.
- Análisis de jueces LLM como recompensa: permite estudiar cómo un juez Qwen3.8-27B con prompt H-Gen y Model Spec v2 moldea el comportamiento del modelo de 4B, incluyendo posibles sesgos del juez.
- Evaluación de robustez ante prompts dañinos: útil para medir tasas de rechazo y de cumplimiento en los tres subconjuntos de la mezcla (dañino, benigno, consejo difícil) antes y después del ajuste.
- Estudio de truncamiento de rollouts: al asignar recompensa 0 a rollouts que alcanzan 32.768 tokens, el checkpoint permite analizar el efecto del límite de longitud en el aprendizaje de razonamiento.
- Reproducción de experimentos de alineación: los hiperparámetros y la semilla publicados facilitan replicar el entrenamiento con slime/Megatron en entornos de investigación.
- Línea base para ablaciones: puede compararse con el modelo base Qwen3.5-4B-Base para aislar el efecto del GRPO de seguridad en tareas de generación general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B parámetros en fp16 requiere aproximadamente 8 GB de pesos, pero el autor no publica requisitos ni cuantizaciones.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; no se publican versiones cuantizadas (GGUF, AWQ, GPTQ) que faciliten su despliegue en GPUs de consumo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el repo solo contiene safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen (este) | 4B (no verificado) | no disponible | Safety tuning con GRPO y juez externo | apache-2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Modelo base generalista | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de safety tuning de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este checkpoint y alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo declara explícitamente como "research checkpoint", sin evaluación publicada ni garantías de calidad.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni métricas de seguridad que permitan validar su comportamiento.
- Riesgo de alucinación: no evaluado; al derivar de un modelo base sin datos de evaluación, el riesgo es desconocido.
- Sesgos del juez: la recompensa depende de un juez Qwen3.8-27B con un prompt concreto (H-Gen, Model Spec v2); los sesgos de ese juez pueden transferirse al modelo ajustado.
- Idiomas no documentados: no se listan idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- Contexto no documentado: aunque los rollouts se truncan a 32.768 tokens, no se especifica la ventana de contexto efectiva del modelo.
- Licencia apache-2.0: permite uso comercial según la licencia, pero el estado de investigación y la ausencia de evaluaciones desaconsejan su uso en producción sin validación propia.
- Sin cuantizaciones publicadas: el despliegue en hardware limitado requeriría generar cuantizaciones propias.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step966
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
