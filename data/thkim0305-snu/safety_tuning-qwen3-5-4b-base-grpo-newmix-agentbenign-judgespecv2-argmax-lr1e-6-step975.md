# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step975

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step975 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) en línea orientado a seguridad, entrenado sobre una mezcla de prompts de seguridad nueva (gap-fill y "values-as-knowledge") a la que se añadieron 2.000 prompts benignos de tool calling procedentes de AgentAlign.

El entrenamiento consta de 17.456 prompts en total: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil. La recompensa la asigna un juez binario argmax (Qwen3.8-27B) que lee Model Spec v2. Es relevante ahora porque documenta una receta concreta y reproducible de safety tuning con RL sobre un modelo base de 4B, incluyendo comportamiento de tool calling benigno para evitar sobre-rechazo.

Este checkpoint corresponde a la actualización 975 (iteración Megatron 974) de un total de 1.164. El autor lo etiqueta explícitamente como checkpoint de investigación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles específicos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta con GRPO en línea usando el framework slime sobre Megatron. La mezcla de entrenamiento combina prompts de seguridad (gap-fill y values-as-knowledge) con 2.000 prompts benignos de tool calling de AgentAlign, sumando 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil. La recompensa es binaria y la produce un juez argmax basado en Qwen3.8-27B que evalúa las respuestas contra Model Spec v2.

Hiperparámetros documentados: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 42. El checkpoint es la actualización 975 (iteración Megatron 974) de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base. No se documentan innovaciones de arquitectura propias del ajuste.

## Capacidades

- Generación de texto y razonamiento en el dominio de seguridad, con etiquetas think propias de la familia Qwen3.5.
- Tool calling / function calling: se incluyeron 2.000 prompts benignos de AgentAlign para preservar y reforzar el uso legítimo de herramientas.
- Comportamiento de agente en escenarios benignos de llamada a herramientas.
- Seguimiento de una política de seguridad definida por Model Spec v2, aprendida mediante recompensa de juez binario.
- Capacidades multilingües: no documentadas en la información disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en safety tuning: servir como referencia reproducible de una receta GRPO con juez argmax sobre Model Spec v2, permitiendo comparar checkpoints intermedios (step 975 de 1.164) en estudios de alineación.
- Evaluación de trade-off entre seguridad y utilidad: el modelo permite medir cuánto se degrada el tool calling benigno tras el ajuste de seguridad, gracias a la inclusión explícita de prompts AgentAlign.
- Filtrado y moderación de contenido: como base para prototipos de clasificación o reescritura de respuestas en pipelines de moderación, siempre con validación adicional.
- Análisis de comportamiento de rechazo: estudiar la tasa de rechazo en prompts de "consejo difícil" (3.182 ejemplos del conjunto de entrenamiento) para calibrar políticas de seguridad.
- Baseline en experimentos de RLHF/RLAIF: punto de partida para comparar contra el modelo base Qwen3.5-4B-Base en métricas de seguridad y utilidad.
- Estudio de estabilidad de entrenamiento: el checkpoint intermedio permite analizar la evolución de la recompensa y del KL a lo largo de las 1.164 actualizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 9,3 GB en safetensors; el modelo base es de 4B parámetros. No se infiere VRAM a partir del recuento de parámetros no verificado.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas en la model card; al ser safetensors de la familia Qwen3.5, cabría esperar compatibilidad con frameworks estándar, pero no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step975 | 4B (sin verificar) | no disponible | apache-2.0 | Checkpoint de investigación, GRPO de seguridad, step 975/1164 |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | apache-2.0 | Modelo base sin ajuste de seguridad |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta como tal; no está validado para producción.
- Checkpoint intermedio (975 de 1.164 actualizaciones): el entrenamiento no ha finalizado, por lo que el comportamiento puede ser inestable.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B-Base hereda los sesgos del modelo base, no evaluados en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no documentados.
- La recompensa proviene de un juez automático (Qwen3.8-27B con Model Spec v2); puede haber sobreajuste al juez y discrepancias con evaluaciones humanas.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas legítimas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene revisar los términos del modelo base Qwen3.5-4B-Base.
- Los tensores fuera del modelo de texto se copian del base; posibles inconsistencias en componentes no entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step975
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
