# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.75_p0.3_s44

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.75_p0.3_s44 es un checkpoint de política (policy) resultante de los experimentos SA-MRPO, un método de aprendizaje por refuerzo con múltiples recompensas (multi-reward) aplicado sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo publica el usuario noMushroom en Hugging Face y su propósito es reproducir un punto concreto del estudio: la figura 4, dedicada al análisis del efecto de corromper la recompensa de longitud. No es un modelo de propósito general, sino un artefacto de investigación que documenta cómo se comporta el entrenamiento cuando parte de la señal de recompensa de longitud es ruidosa.

El modelo hereda la arquitectura transformer densa de Qwen2.5-3B-Instruct, con 3.397.103.616 parámetros, y se ha afinado mediante RL sobre el dataset DeepScaleR-Preview durante una época (149 pasos), con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. La recompensa combina corrección y una recompensa de longitud cuadrática con rango (1000, 4000) tokens, corrompida con probabilidad 0,3 y ponderada con γ = 0,75. La semilla de entrenamiento es 44.

Su relevancia es metodológica: sirve para estudiar la robustez del algoritmo SA-MRPO frente a señales de recompensa imperfectas, un problema habitual cuando se quiere controlar la verbosidad de modelos de razonamiento. Los pesos se distribuyen en float32 y están pensados para evaluarse con el código de `samrpo.evaluate`, no como un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento limita la respuesta a 4096 tokens) |
| Tipos de cuantizacion | no disponible; el repositorio publica pesos en float32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. Sobre esa base se aplica un proceso de RL con múltiples recompensas (SA-MRPO) cuyo objetivo combina una recompensa de corrección con una recompensa de longitud de forma cuadrática entre 1000 y 4000 tokens. En este checkpoint concreto, la recompensa de longitud se corrompe con probabilidad 0,3, lo que introduce ruido deliberado en la señal para medir la tolerancia del algoritmo.

El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt y 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de generación de 4096 tokens. El factor γ = 0.75 modula la contribución relativa de las recompensas. El resultado se guarda como política final en float32. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada del ajuste instructivo de Qwen2.5-3B-Instruct.
- Razonamiento matemático reforzado mediante RL sobre DeepScaleR-Preview, orientado a problemas con solución verificable.
- Control de longitud de respuesta entrenado explícitamente con recompensa de longitud (rango 1000-4000 tokens), aunque con ruido del 30 % en la señal.
- Soporte de conversaciones multi-turno (formato chat de Qwen2.5-Instruct).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente.
- No dispone de visión, audio ni modo thinking explícito documentado.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `samrpo.evaluate` para replicar la figura 4 del estudio y verificar el comportamiento bajo recompensa de longitud corrompida. Es su uso principal y previsto por el autor.
- Estudio de robustez de algoritmos multi-reward: comparar este checkpoint (p = 0,3 de corrupción) con variantes del mismo experimento para medir cómo degrada el ruido en la señal la calidad de las respuestas.
- Análisis de verbosidad en modelos de razonamiento: examinar si el modelo respeta el rango de 1000-4000 tokens pese al ruido, útil para investigar control de longitud en producción.
- Investigación sobre recompensas de longitud cuadráticas: usar los pesos como referencia para diseñar funciones de recompensa que penalicen respuestas demasiado cortas o largas en tareas matemáticas.
- Evaluación comparativa de checkpoints intermedios: servir como punto de comparación frente a otros checkpoints SA-MRPO (distintos γ, semillas o niveles de corrupción) en un mismo pipeline de evaluación.
- Docencia y divulgación: ejemplo reproducible de cómo se aplica RL con múltiples recompensas sobre un modelo de 3B, adecuado para talleres que trabajen con transformers y datasets matemáticos.
- Fine-tuning posterior controlado: partir de estos pesos para estudiar la transferencia de políticas entrenadas con recompensa ruidosa a otras tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13,6 GB solo para pesos (3,397 mil millones de parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en bfloat16: alrededor de 6,8 GB para pesos; en cuantización de 8 bits, unos 3,4 GB; en 4 bits, unos 1,7-2 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para float32 completo; RTX 4090 (24 GB) o A6000 (48 GB) para float32 o bf16 con margen.
- Cabe en GPU de consumo: sí en bf16 o cuantizado en RTX 3090/4090 (24 GB); en float32 completo requiere al menos 16-24 GB y puede quedar justo en tarjetas de 16 GB.
- Opciones de despliegue: `transformers` (uso documentado por el autor), `text-generation-inference` (el modelo está etiquetado como compatible con endpoints), y potencialmente vLLM o llama.cpp si se generan conversiones, aunque no están documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length (este) | 3,4 B | no disponible | RL multi-reward con recompensa de longitud corrompida | qwen-research | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3,1 B | 32 768 tokens (según model card del base) | Instruct generalista | qwen-research | Hugging Face, ampliamente usado |
| Otros checkpoints SA-MRPO del mismo autor | 3,4 B | no disponible | Variantes de γ, semilla y corrupción | qwen-research | Hugging Face |

La comparación con el base es la más informativa: este checkpoint parte de Qwen2.5-3B-Instruct y añade un ajuste por RL orientado a matemáticas y control de longitud, a costa de un propósito mucho más estrecho y de una licencia de investigación. No se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo listo para producción; su uso previsto es la reproducción de experimentos.
- El entrenamiento introduce corrupción deliberada en la recompensa de longitud (probabilidad 0,3), por lo que el control de longitud puede ser menos fiable que en otras variantes.
- Riesgo de alucinación inherente a los modelos de 3B y acentuado en tareas matemáticas fuera de la distribución de DeepScaleR-Preview.
- Sesgos: no documentados en la información disponible; hereda los del modelo base Qwen2.5-3B-Instruct.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingüe más allá del base.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los términos de la Qwen Research License antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; la reproducibilidad depende del código `samrpo` del autor.
- Pesos en float32: mayor coste de almacenamiento y VRAM que una distribución en bf16.
- No hay benchmarks publicados que permitan estimar su calidad absoluta o relativa.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.75_p0.3_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
