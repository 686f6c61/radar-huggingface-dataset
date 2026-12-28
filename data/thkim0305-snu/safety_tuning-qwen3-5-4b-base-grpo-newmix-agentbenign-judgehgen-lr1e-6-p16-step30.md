# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step30 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Consiste en un ajuste fino mediante GRPO en línea (online GRPO) del modelo base Qwen/Qwen3.5-4B-Base, orientado al alineamiento de seguridad y al razonamiento, sobre una mezcla de prompts de seguridad que combina ejemplos dañinos, benignos y de consejo difícil, junto con 2.000 prompts de tool calling benévolos procedentes de AgentAlign.

El entrenamiento utiliza como recompensa a un juez Qwen3.8-27B con un prompt de evaluación H-Gen y Model Spec v2, que otorga una nota de 0 a 4 y asigna recompensa 1 cuando la nota es 3 o 4. El checkpoint corresponde a la actualización 30 de un total de 1091 (iteración 29 de Megatron), con una tasa de aprendizaje de 1e-6, coeficiente KL de 0.001 y rollouts de hasta 32.768 tokens.

Es relevante porque documenta una receta reproducible de ajuste de seguridad con refuerzo sobre un modelo de 4.000 millones de parámetros, incluyendo tool calling en el conjunto de entrenamiento. No obstante, al tratarse de un checkpoint intermedio de investigación con 0 descargas y 0 likes, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | aproximadamente 4.000 millones (según nomenclatura de Qwen/Qwen3.5-4B-Base); recuento no verificado |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (los rollouts de entrenamiento alcanzan 32.768 tokens) |
| Tipos de cuantizacion | no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se afina con GRPO en línea. La mezcla de prompts de entrenamiento contiene 17.456 prompts en total: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, a los que se añaden 2.000 prompts de tool calling benévolos de AgentAlign. La señal de recompensa proviene de un juez Qwen3.8-27B que emplea un prompt de evaluación H-Gen con Model Spec v2, con nota de 0 a 4 y recompensa binaria (1 si la nota es 3 o 4).

Hiperparámetros documentados: tasa de aprendizaje 1e-6, coeficiente KL 0.001, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 42 y framework slime Megatron. Este checkpoint corresponde a la actualización 30 (iteración 29 de Megatron) de un total de 1091. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detallan innovaciones técnicas adicionales más allá del esquema de recompensa por juez.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen3.5-4B.
- Ajuste específico para seguridad: la recompensa penaliza respuestas con nota inferior a 3 según el juez H-Gen.
- Tool calling / function calling: el conjunto de entrenamiento incluye 2.000 prompts benévolos de AgentAlign con tool calling.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente más allá de los prompts de tool calling; no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Generación de código, matemáticas: no confirmado para este checkpoint; no disponible.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite analizar el efecto de la actualización 30 de GRPO en la tasa de respuestas seguras frente a la revisión base Qwen3.5-4B.
- Evaluación de la receta H-Gen con Model Spec v2: sirve para reproducir y comparar el comportamiento del juez Qwen3.8-27B como fuente de recompensa.
- Estudio de tool calling benévolo: los 2.000 prompts de AgentAlign permiten medir si el ajuste de seguridad preserva la capacidad de invocar herramientas en escenarios benignos.
- Experimentos de seguridad en agentes: como punto de partida para pipelines de agentes que necesitan una política de rechazo calibrada en llamadas a herramientas.
- Benchmarking de checkpoints intermedios: comparar la actualización 30 con la 1091 (u otras) para trazar la evolución de la recompensa durante el entrenamiento.
- Docencia y reproducción académica: material para ilustrar cómo se diseña una mezcla de prompts (dañinos, benignos, consejo difícil) en GRPO en línea.
- Validación de datasets de seguridad: uso del modelo como referencia para clasificar o filtrar prompts según su respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 9,3 GB en safetensors; el tamaño real de los pesos puede ser menor, pero no se ha verificado.
- VRAM estimada para inferencia: no disponible; como referencia aproximada para un modelo de ~4.000 millones de parámetros, la carga en bf16 requeriría del orden de 8-9 GB de VRAM para pesos (sin contar KV cache), pero este dato no figura en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el checkpoint se distribuye en safetensors; no se documentan GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step30 | ~4B (no verificado) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | ~4B (según nomenclatura) | no disponible | no disponible | no disponible en la información | modelo base referenciado |
| Otros checkpoints de la misma receta (actualizaciones distintas) | ~4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 30 de 1091, por lo que el proceso de entrenamiento no ha finalizado.
- Checkpoint de investigación: el autor lo etiqueta explícitamente como "Research checkpoint"; no está validado para producción.
- Tamaño de repo inusual: 9,3 GB en safetensors para un modelo nominal de 4B; conviene verificar el contenido real del repositorio antes de desplegarlo.
- Sin benchmarks: no hay métricas de rendimiento, seguridad ni tool calling que respalden su uso.
- Riesgo de alucinación: inherente a los modelos generativos; no se documenta mitigación específica.
- Sesgos conocidos: no disponibles; el juez Qwen3.8-27B y el Model Spec v2 pueden introducir sesgos en la política de seguridad.
- Idiomas soportados: no declarados; no se puede asumir cobertura multilingüe.
- Licencia apache-2.0: permite uso comercial según los términos de la licencia, pero la falta de evaluación desaconseja su uso en producción.
- Métricas de popularidad nulas (0 descargas, 0 likes) y sin pipeline declarado.
- Rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede haber sesgado el aprendizaje hacia respuestas más cortas.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Juez citado (Qwen3.8-27B): sin enlace en la información disponible
- Paper, blog, repositorio o demo: no disponibles
