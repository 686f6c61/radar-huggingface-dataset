# rl-rollouts/Qwen3-1.7B-Base-KnK-GRPO

## Resumen

Qwen3-1.7B-Base-KnK-GRPO es el checkpoint final (step 1000) de una política entrenada con GRPO online sobre el modelo base Qwen/Qwen3-1.7B-Base en el escenario "Knights and Knaves" del artículo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*, publicado por el autor rl-rollouts. El modelo tiene 1.720.574.976 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, heredada del modelo base.

Su relevancia no reside en una mejora general de capacidades, sino en ser un artefacto reproducible de investigación: el export de `global_step_1000/actor/huggingface` de un entrenamiento con verl, acompañado del dataset público de rollouts de esa misma ejecución. Esto lo convierte en material útil para estudiar dinámicas de RL sobre razonamiento lógico y para comparar políticas antes y después del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B-Base; detalles finos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo distribuye pesos safetensors en precisión completa |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de 1,72 mil millones de parámetros. Sobre esa base se aplica un ajuste con GRPO online (Group Relative Policy Optimization) durante 1000 pasos en el entorno "Knights and Knaves", un problema clásico de lógica donde el modelo debe identificar qué personajes mienten y cuáles dicen la verdad a partir de afirmaciones encadenadas.

El checkpoint es el export `global_step_1000/actor/huggingface` del entrenamiento con verl. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO adicional, recompensas empleadas ni innovaciones técnicas concretas más allá del propio algoritmo GRPO. Los rollouts generados durante la ejecución se publican por separado en el dataset `rl-rollouts/Qwen3-1.7B-Base-KnK-GRPO-rollouts`.

## Capacidades

- Generación de texto autorregresiva heredada de Qwen3-1.7B-Base.
- Razonamiento lógico en el dominio específico de Knights and Knaves, reforzado mediante GRPO.
- Razonamiento de múltiples pasos orientado a la resolución de acertijos con restricciones de veracidad.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles explícitamente; el entrenamiento con GRPO implica generación de trayectorias, pero no se documenta un modo agente.
- Capacidades multilingües: no disponibles (los idiomas no se declaran en el Hub).
- Modo de razonamiento especial (thinking mode), visión o audio: no disponibles.

## Casos de uso

- Investigación en RL para LLM: usar el checkpoint y el dataset de rollouts asociado para reproducir o analizar el efecto de GRPO sobre la política inicial y estudiar cómo evoluciona la distribución de respuestas a lo largo de 1000 pasos.
- Evaluación de razonamiento lógico restringido: servir como línea base entrenada específicamente para Knights and Knaves y comparar con Qwen3-1.7B-Base sin ajuste en esa tarea.
- Estudio de recuperación de información desde rollouts propios: el artículo del que forma parte el modelo plantea que el RL puede recuperarse a partir de sus propios rollouts, por lo que el checkpoint es un objeto experimental directo para validar esa hipótesis.
- Análisis de colapso o deriva de política: comparar la perplejidad, diversidad de respuestas y longitud de salida frente al modelo base para detectar efectos secundarios del entrenamiento con GRPO.
- Docencia y formación en RL aplicado a LLM: ejemplo reproducible de un pipeline completo (verl + GRPO + export a Hugging Face) con pesos y rollouts públicos.
- Punto de partida para fine-tuning posterior en dominios de lógica o puzzles similares, aprovechando que la licencia Apache 2.0 permite uso comercial y modificación.
- Replicación de experimentos: integrar el checkpoint en scripts de evaluación de verl o de frameworks de RLHF para validar resultados del artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de precisión específica en Knights and Knaves para este checkpoint.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, aproximadamente 3,4 GB solo para pesos (1,72 mil millones de parámetros), más el overhead de activaciones y KV cache; en torno a 5-6 GB para inferencia con contexto moderado.
- En cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB. No obstante, la model card no distribuye variantes GGUF ni quantizadas.
- GPU recomendadas: cabe con holgura en RTX 4090, RTX 3090, A100 40GB, H100 80GB; en consumer GPU, cualquier tarjeta con al menos 8 GB de VRAM puede ejecutar el modelo en bf16 con contexto limitado.
- Opciones de despliegue: transformers (como indica la model card), vLLM, TGI y llama.cpp tras conversión a GGUF. Ollama requeriría crear el paquete a partir de safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rl-rollouts/Qwen3-1.7B-Base-KnK-GRPO | 1,72 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible en la información disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible en la información disponible | Apache 2.0 | Hugging Face |

No se conocen en la información proporcionada otros checkpoints de RL con GRPO sobre Qwen3-1.7B-Base orientados a Knights and Knaves para comparar resultados. El modelo debe considerarse una variante especializada del modelo base, no un sustituto generalista.

## Limitaciones y advertencias

- Es un modelo ajustado para una única tarea (Knights and Knaves); su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación: como cualquier LLM de 1,7 B sin entrenamiento de alineamiento documentado, puede producir respuestas plausibles pero incorrectas.
- No se documentan sesgos, idiomas soportados ni longitud de contexto; conviene validar estos extremos antes de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías ni soporte por parte del autor.
- La política resultante de un entrenamiento con GRPO sobre recompensas específicas puede presentar sobreajuste a la plantilla de evaluación del entorno original; usarla fuera de ese formato puede degradar el rendimiento.
- El autor figura como "TBD" y el arXiv ID está pendiente, por lo que la documentación experimental asociada puede ser incompleta o inestable.
- No hay variantes cuantizadas oficiales ni benchmarks publicados, lo que complica la comparación fetén con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-KnK-GRPO
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-KnK-GRPO-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
