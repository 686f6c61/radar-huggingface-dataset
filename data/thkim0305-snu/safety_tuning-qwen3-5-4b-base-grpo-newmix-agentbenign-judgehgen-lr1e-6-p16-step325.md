# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step325

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step325 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), afinado mediante GRPO (Group Relative Policy Optimization) en línea para alinear el modelo en seguridad. Lo publica el usuario thkim0305-SNU en Hugging Face con licencia Apache 2.0 y un tamaño de repositorio de 9,3 GB.

El ajuste emplea una mezcla de 17.456 prompts de seguridad que combina 6.741 prompts dañinos, 7.533 benignos y 3.182 de consejo difícil, incluyendo 2.000 prompts de llamada a herramientas del conjunto AgentAlign-benign. Las respuestas se puntúan con un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, otorgando recompensa 1 cuando la calificación (escala 0-4) es 3 o 4.

El checkpoint corresponde a la actualización 325 (iteración 324 de Megatron) de un total de 1091, con hiperparámetros de lr 1e-6, KL 0,001, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y semilla 42, sobre el framework slime con Megatron. Se trata de un checkpoint intermedio de investigación, no de un modelo final listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B-Base; detalles de atención y capas no disponibles) |
| Parametros totales | 4B (según el nombre del modelo y el base model; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; los rollouts de entrenamiento usan 32.768 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se indican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta con GRPO en línea (online GRPO) sobre una mezcla de prompts de seguridad denominada "new safety prompt mixture" (gap-fill + values-as-knowledge). Al conjunto se añadieron 2.000 prompts de llamada a herramientas benignas de AgentAlign, para un total de 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil.

La señal de recompensa la genera un modelo juez Qwen3.8-27B que utiliza el prompt de evaluación H-Gen con Model Spec v2, con escala de calificación 0-4 y recompensa 1 para calificaciones 3 o 4. El entrenamiento se ejecuta con slime y Megatron, con lr 1e-6, coeficiente KL 0,001, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado al límite recibe recompensa 0) y semilla 42. El checkpoint publicado es la actualización 325 (iteración 324 de Megatron) de 1091; los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto en el marco del ajuste de seguridad del modelo base Qwen3.5-4B-Base.
- Comportamiento afinado de seguridad: respuestas calibradas frente a prompts dañinos, benignos y de consejo difícil según el juez H-Gen.
- Razonamiento (etiquetado como "reasoning" en las tags del modelo; etiquetas think según la arquitectura Qwen3.5, no verificable con la información disponible).
- Llamada a herramientas (tool calling): el entrenamiento incluye 2.000 prompts de llamada a herramientas benignas del conjunto AgentAlign.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluación comparativa de técnicas de alineación de seguridad: el checkpoint sirve como punto intermedio (paso 325 de 1091) para estudiar el efecto del GRPO y del juez H-Gen durante el entrenamiento, comparándolo con checkpoints de otros pasos.
- Investigación en robustez frente a prompts dañinos: permite medir con el mismo juez Qwen3.8-27B la tasa de calificaciones 3-4 en prompts dañinos, benignos y de consejo difícil.
- Estudio de la interacción seguridad-tool calling: al incluir 2.000 prompts AgentAlign-benign, permite analizar si el ajuste de seguridad degrada la capacidad de invocar herramientas correctamente.
- Desarrollo de jueces automáticos: el pipeline de recompensa (H-Gen + Model Spec v2 con escala 0-4) puede reutilizarse para replicar evaluaciones y calibrar jueces propios.
- Experimentos de entrenamiento con GRPO en frameworks Megatron/slime: su configuración documentada (lr, KL, tamaño de grupo, longitud de rollout) sirve como receta reproducible con semilla 42.
- Análisis de fallos por truncamiento: al asignar recompensa 0 a rollouts cortados en 32.768 tokens, permite estudiar la relación entre longitud de razonamiento y calidad en seguridad.
- Base para experimentos posteriores de fine-tuning de seguridad sobre Qwen3.5-4B en entornos con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 9,3 GB en safetensors, sin desglose confirmado del número de tensores ni de la precisión de los pesos; la inferencia en caso de usar pesos de 16 bits para un modelo de 4B requeriría aproximadamente 8-9 GB de VRAM, pero este dato no está verificado.
- Cuantizaciones GGUF/AWQ/GPTQ no disponibles: no se puede confirmar cuánta VRAM exigiría una versión cuantizada.
- GPU adecuadas para investigación: no disponible en la información proporcionada; el contexto de entrenamiento (rollouts de 32.768 tokens) sugiere que la evaluación requiere VRAM considerable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles ni validadas para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step325 | 4B (no verificado) | No disponible | GRPO en línea sobre mezcla de seguridad de 17.456 prompts, juez Qwen3.8-27B, paso 325/1091 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible en la información | Base preentrenado | No disponible en la información | Hugging Face (modelo base) |

No se dispone de datos comparativos con otros modelos afinados en seguridad de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: es la actualización 325 de 1091, por lo que el proceso de entrenamiento está incompleto y su comportamiento final puede diferir.
- No es un modelo listo para producción: el autor lo etiqueta explícitamente como "Research checkpoint".
- No se han publicado métricas de benchmarks ni de seguridad que permitan validar su rendimiento.
- Riesgo de alucinación inherente a los modelos base de 4B; no hay evaluación específica disponible.
- Los tensores fuera del modelo de texto entrenado se copian del base, por lo que componentes auxiliares mantienen el estado original.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el conjunto de prompts de entrenamiento no documenta su distribución lingüística.
- El entrenamiento con prompts de seguridad utiliza un juez externo (Qwen3.8-27B); posibles sesgos del juez pueden transferirse al checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la falta de validación desaconsejan su despliegue sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step325
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
