# rl-rollouts/Qwen3-1.7B-Base-KnK-RLOO

## Resumen

Qwen3-1.7B-Base-KnK-RLOO es un checkpoint final de ajuste por refuerzo (RL) sobre el modelo base Qwen/Qwen3-1.7B-Base, publicado por el usuario rl-rollouts. Se trata del actor exportado en el paso 1000 de un entrenamiento online con el algoritmo RLOO (REINFORCE leave-one-out) dentro del escenario "Knights and Knaves" (caballeros y escuderos) del trabajo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*. El modelo está destinado a la investigación en aprendizaje por refuerzo aplicado a razonamiento lógico con datos generados por el propio modelo.

El modelo conserva la arquitectura y el tamaño del base: un transformer denso de 1.720.574.976 parámetros (aproximadamente 1,72 mil millones), con pesos en formato safetensors y un tamaño de repositorio de 3,5 GB. No incorpora un cabezal adicional ni cambios de arquitectura: es una política de lenguaje autoregresiva que ha recibido un ajuste de preferencias mediante RLOO sobre un juego de razonamiento.

Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para estudiar si el RL online con rollouts propios mejora tareas de razonamiento (en este caso, acertijos de caballeros y escuderos) en un modelo pequeño, y permite a investigadores y desarrolladores reproducir o comparar el comportamiento de la política resultante frente al modelo base y frente a variantes de RL alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (Qwen3), heredada de Qwen/Qwen3-1.7B-Base |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors; quantization subject to estándar de transformers) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso de aproximadamente 1,72 mil millones de parámetros, sin mezcla de expertos. El checkpoint publicado es el actor `global_step_1000/actor/huggingface` exportado desde un checkpoint de entrenamiento de verl en el paso 1000 de RL. No se ha modificado la arquitectura ni añadido cabezales de recompensa: el modelo final es directamente un modelo de lenguaje causal.

El entrenamiento de RL utilizado ha sido RLOO (REINFORCE leave-one-out) en modalidad online, sobre el escenario Knights and Knaves del trabajo citado. El proceso genera rollouts del propio modelo, los puntúa con una recompensa y actualiza la política con el estimador leave-one-out. El base model es Qwen3-1.7B-Base. La model card no detalla el número de tokens de entrenamiento, la composición del dataset de RL, ni si hubo etapas de preferencias adicionales (DPO/RLHF) más allá del propio procedimiento RLOO. Los rollouts asociados al entrenamiento están publicados en el dataset `rl-rollouts/Qwen3-1.7B-Base-KnK-RLOO-rollouts`.

No se reportan innovaciones técnicas adicionales (por ejemplo, decodificación especulativa, atención lineal o modos de pensamiento) en la información disponible.

## Capacidades

- Generación de texto autoregresiva en el modelo base Qwen3-1.7B-Base.
- Razonamiento lógico limitado al dominio de los acertijos de caballeros y escuderos, que es el escenario de RL utilizado (Knights and Knaves).
- Razonamiento de varios pasos en tareas de lógica proposicional dentro del dominio de entrenamiento de RL.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y planificación multi-paso general: no documentado en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no documentado en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de RL online con rollouts propios: el checkpoint es el actor final del paso 1000 reportado en el paper; se puede cargar con `transformers` para reproducir métricas de recompensa sobre Knights and Knaves y comparar frente a checkpoints intermedios o frente al base.
- Evaluación de RLOO frente a PPO o GRPO en modelos de 1,7B: al ser un artefacto pequeño y con licencia permisiva, sirve como punto de partida barato para comparaciones controladas de algoritmos de RL.
- Estudio de estabilidad y deriva de la política: los rollouts publicados junto con el checkpoint permiten analizar la distribución de salidas en el paso 1000 y su evolución respecto al modelo base.
- Investigación sobre recompensas basadas en verificación: el escenario Knights and Knaves tiene verificación exacta de la solución, por lo que este modelo puede usarse como política de referencia en experimentos con recompensas programáticas.
- Generación de datos sintéticos para entrenamiento destilado en tareas de razonamiento lógico: se pueden muestrear soluciones del actor final para construir datasets de verificación en el dominio de Knights and Knaves.
- Benchmarking ligero en entornos con recursos limitados: al ser un modelo de 1,7B con pesos safetensors y licencia Apache 2.0, es viable ejecutarlo en GPU de consumo para validar pipelines de evaluación o integraciones de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa BF16/FP16: aproximadamente 3,5-4 GB para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 4-5 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2-3 GB. En cuantización de 4 bits: aproximadamente 1,5-2 GB.
- GPU recomendadas: NVIDIA A100 40GB/80GB, H100 80GB, L40S o A10G para servido de producción; RTX 4090/4080, RTX 3090 y similares para uso en single-GPU.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en BF16/FP16; con cuantización 4-8 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (uso indicado por el autor), vLLM, TGI, llama.cpp/Ollama si se convierte a GGUF (no publicado en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento RL (KnK) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-rollouts/Qwen3-1.7B-Base-KnK-RLOO | 1,72B (denso) | No disponible | No documentado en la ficha | Apache 2.0 | Hugging Face (repo) |
| Qwen/Qwen3-1.7B-Base | 1,72B (denso) | No disponible en la ficha | Base sin ajuste de RL | Apache 2.0 | Hugging Face |
| Otros checkpoints RL del mismo experimento (KnK-PPO/GRPO) | No disponible | No disponible | No disponible | No disponible | No disponible en la información disponible |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- El ajuste de RL está especializado en el escenario Knights and Knaves; el rendimiento fuera de ese dominio puede degradarse o no mejorar respecto al base.
- No hay benchmarks publicados en la información disponible; no se puede afirmar mejora cuantitativa frente al base sin evaluaciones adicionales.
- Riesgo de alucinación: como modelo de 1,7B sin RLHF generalista documentado, puede producir razonamientos plausibles pero incorrectos fuera de su dominio de RL.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base Qwen3-1.7B-Base y de los rollouts de RL.
- El idioma y la cobertura multilingüe no están documentados en la información disponible.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usarlo en aplicaciones con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B-Base.
- Es un artefacto de investigación (paso 1000 del entrenamiento del paper), no un modelo ajustado con fine-tuning de instrucciones; no está pensado para uso en producción sin validación adicional.
- El autor del paper aparece como "TBD" y el identificador de arXiv no está añadido en el momento de la publicación de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-KnK-RLOO
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-KnK-RLOO-rollouts
- Paper citado: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (arXiv ID no disponible en la información proporcionada)
