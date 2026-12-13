# noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s45

## Resumen

El modelo `samrpo-table6_adaptive-samrpo_g0.75_s45` es un checkpoint de investigación publicado por el usuario noMushroom, resultado de un experimento de aprendizaje por refuerzo (RL) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. No se trata de un modelo entrenado desde cero, sino de un ajuste fino con la técnica SA-MRPO (un esquema de optimización con múltiples recompensas), aplicado específicamente al razonamiento matemático con control adaptativo de la longitud de la respuesta.

El checkpoint corresponde al segundo run de la configuración etiquetada como "Table 6" del paper asociado al código de SA-MRPO, con un hiperparámetro γ = 0.75 y semilla 45. La recompensa combina corrección de la respuesta con una penalización cuadrática de longitud en el rango (L_min, L_max) = (1024, 2048) tokens, de modo que el modelo aprende a razonar de forma más concisa sin perder precisión. El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview.

Su relevancia es fundamentalmente metodológica: sirve para reproducir y auditar experimentos de RL multi-recompensa sobre modelos de razonamiento de 7B, y sus pesos en float32 están disponibles bajo licencia MIT. Al ser un artefacto de investigación con cero descargas y sin model card extendida, debe tratarse como material de estudio, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada del modelo base DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el entrenamiento usó un límite de respuesta de 4.096 tokens y el modelo base Qwen2 soporta contexto extendido (el valor exacto no se indica en la información proporcionada) |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no especifica idiomas; el modelo base tiene cobertura multilingüe, pero no se detalla) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 con aproximadamente 7,6 mil millones de parámetros, destilado a partir de DeepSeek-R1. Sobre esta base, el checkpoint aplica SA-MRPO, un método de optimización por política con múltiples recompensas que combina una señal de corrección (exactitud de la respuesta) con una recompensa cuadrática de longitud. En esta configuración concreta, γ = 0.75 y el rango objetivo de longitud es (1024, 2048) tokens.

El entrenamiento consistió en una época de 149 pasos sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4.096 tokens por respuesta. No se documentan en la información disponible detalles sobre la composición exacta del dataset, el uso de RLHF/DPO adicional ni innovaciones de inferencia como decodificación especulativa. Un aspecto relevante es que estos pesos provienen de un segundo run de la misma configuración: como el muestreo de rollouts no es determinista, los resultados pueden diferir de los reportados en el paper (que corresponden al primer run, cuyos pesos ya no están disponibles).

## Capacidades

- Generación de texto y razonamiento paso a paso, heredado del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Razonamiento matemático orientado a problemas de competición (AIME, AMC, MATH, Minerva).
- Control adaptativo de la longitud del razonamiento: el entrenamiento con recompensa de longitud favorece respuestas más concisas dentro del rango objetivo.
- Generación de cadenas de razonamiento con etiquetas think, propias de la familia R1.
- Capacidad multilingüe heredada del modelo base, aunque no documentada explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el modelo puede encadenar razonamiento, pero no se garantiza un modo agente entrenado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en RL multi-recompensa: reproducir y comparar el efecto de la penalización de longitud sobre la precisión en matemáticas, usando el checkpoint como referencia del segundo run de la configuración Table 6.
- Evaluación de concisión en razonamiento: analizar cómo el modelo reduce el número medio de tokens de respuesta (894 de media en el conjunto evaluado) frente a su modelo base, útil para estudiar el equilibrio precisión/longitud.
- Benchmarking de modelos de razonamiento de 7B: servir como punto de comparación en suites como MATH500, AMC23, AIME24 o Minerva con decodificación greedy y límite de 4.096 tokens.
- Docencia y formación: ilustrar en cursos de aprendizaje por refuerzo cómo se aplica una recompensa compuesta (corrección + longitud) sobre un modelo destilado.
- Generación de soluciones matemáticas paso a paso en entornos controlados: con decodificación greedy y prompts bien acotados, para tareas de resolución de problemas donde se prioriza la trazabilidad del razonamiento.
- Auditoría de reproducibilidad: comparar los resultados de este segundo run con los del paper para cuantificar la variabilidad debida al muestreo no determinista de rollouts.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4.096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 30,00 | 1534 |
| AMC23 | 83 | 59,04 | 931 |
| MATH500 | 500 | 76,20 | 587 |
| Minerva | 272 | 28,31 | 525 |
| Media | — | 48,39 | 894 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (por ejemplo, HumanEval o GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para los pesos, más memoria para el contexto y el estado de atención; se recomienda al menos 40-48 GB en FP32.
- En bfloat16: en torno a 15-16 GB de pesos, lo que permite ejecución en una GPU de 24 GB (RTX 3090/4090) con contexto moderado.
- En cuantización de 8 bits: alrededor de 8 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100 (40/80 GB) o H100 para FP32/BF16 sin restricciones de contexto; RTX 4090 o L40S para BF16; GPUs consumer de 16-24 GB para cuantización.
- Opciones de despliegue: transformers (soporte oficial documentado), text-generation-inference (etiqueta `text-generation-inference` presente) y compatibilidad con endpoints; llama.cpp/Ollama requerirían conversión a GGUF, no disponible de forma oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.75_s45 | 7,6B | no disponible explícito | Media 48,39% en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (repo propio) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6B | contexto Qwen2 (valor no indicado) | no disponible en esta ficha | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | 7,6B (misma base) | no disponible | no disponible | MIT | Hugging Face (repos del autor) |

La comparación directa con el modelo base y con otros checkpoints del mismo experimento requiere consultar sus respectivas model cards, ya que la información proporcionada no incluye sus métricas.

## Limitaciones y advertencias

- Es un checkpoint de investigación: no hay model card extendida, ni documentación de sesgos, ni garantías de calidad para uso general.
- Los pesos corresponden a un segundo run con muestreo no determinista; los resultados pueden no coincidir con los del paper, que usa el primer run (no disponible).
- Riesgo de alucinación inherente a los modelos de razonamiento destilados, especialmente fuera del dominio matemático.
- El entrenamiento se centró en matemáticas (DeepScaleR-Preview); el rendimiento en otros dominios (código, conocimiento general, conversación) no está documentado.
- Idiomas soportados no especificados; el comportamiento multilingüe no está validado en esta ficha.
- No se documentan variantes cuantizadas oficiales, lo que limita el despliegue en hardware modesto sin conversión manual.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y del dataset de entrenamiento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración del experimento en el código: `samrpo/configs/table6_adaptive.yaml` (repo de código de SA-MRPO, ruta indicada en la model card; URL no disponible)
- Paper de SA-MRPO: no disponible en la información proporcionada
- Repositorio de código de SA-MRPO: no disponible en la información proporcionada
