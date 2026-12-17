# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step390

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step390 es un checkpoint de investigación publicado por el usuario thkim0305-SNU que consiste en un ajuste fino por RL (GRPO online) del modelo google/gemma-4-E4B-it. El objetivo declarado es el tuning de seguridad (safety tuning) sobre una mezcla de prompts de seguridad denominada "newmix", con recompensa binaria proporcionada por un juez argmax basado en Gemma-4-31B-it y un prompt de juez más estricto ("S4").

Se trata de un checkpoint intermedio: la actualización 390 de un total de 1031 iteraciones de Megatron (iteración 389). El entrenamiento emplea un learning rate de 1e-6, coeficiente KL de 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (T 1.0, top_p 0.95, top_k 64). Todos los parámetros de texto se entrenan, incluidas las embeddings por capa, mientras que las torres no textuales y los tensores KV compartidos se copian del modelo base.

Es relevante porque documenta una metodología reproducible de RL para alineamiento de seguridad sobre un modelo Gemma 4 de tamaño E4B, con detalles completos de hiperparámetros y configuración del juez. Sin embargo, al ser un checkpoint de investigación intermedio con 0 descargas, no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it) |
| Parametros totales | no disponible (el autor no verifica el recuento; no inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y se ajusta mediante GRPO online sobre una mezcla de prompts de seguridad ("newmix"). La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it, usando un prompt de juez más estricto denominado "S4": preámbulo de revisor adversarial, regla específica por tipo de prompt y una frase de tasa base; los prompts benignos se juzgan con la plantilla "benign-v4".

La configuración de entrenamiento es: learning rate 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens, muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64), entrenando todos los parámetros de texto incluidas las embeddings por capa, con el framework slime Megatron. El checkpoint corresponde a la actualización 390 (iteración Megatron 389) de 1031. Las torres no textuales y los tensores KV compartidos se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Gemma 4 E4B-it).
- Tuning específico de seguridad: el ajuste GRPO con juez adversarial busca reducir respuestas inseguras en prompts sensibles.
- Capacidad de razonamiento reforzada por el entrenamiento con GRPO (tag "reasoning").
- Soporte de tool calling / function calling: no disponible explícitamente en la información; depende del modelo base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: no disponible (no se mencionan visión, audio ni modo thinking en la model card).

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite reproducir y analizar el efecto de GRPO con juez adversarial sobre un modelo Gemma 4 E4B, comparando la actualización 390 frente al modelo base.
- Evaluación de metodologías de RLHF/GRPO: sirve como punto de control intermedio para estudiar la dinámica de entrenamiento (KL, recompensa del juez, deriva de comportamiento) a lo largo de las 1031 iteraciones.
- Estudio de jueces binarios argmax: el uso de Gemma-4-31B-it con prompt "S4" permite investigar cómo la estrictez del juez afecta a la política aprendida.
- Análisis de seguridad de prompts benignos vs. adversarios: la mezcla "newmix" con plantilla "benign-v4" para benignos permite comparar tasas de falsos positivos y falsos negativos.
- Base para experimentos de safety tuning en modelos pequeños: al partir de un E4B, es adecuado para laboratorios con recursos limitados que quieran validar pipelines GRPO antes de escalar.
- Referencia de configuración reproducible: los hiperparámetros detallados (lr, KL, rollouts, muestreo) permiten replicar el experimento en otros modelos Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el autor no verifica el recuento de parámetros; no se debe inferir del tamaño del repo de 16.0 GB, que incluye pesos y posibles estados de entrenamiento).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible explícitamente; al ser safetensors derivado de Gemma 4, sería compatible con frameworks que soporten Gemma 4 (vLLM, TGI, llama.cpp tras conversión), pero no se confirma en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step390 | no disponible | no disponible | sin benchmarks publicados | gemma | HF (0 descargas) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | gemma | HF |
| Gemma-4-31B-it (juez usado) | no disponible | no disponible | no disponible | gemma | HF |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio (actualización 390 de 1031): no es un modelo final ni validado para producción.
- 0 descargas y 1 like: sin validación comunitaria ni evidencia de uso real.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de posible degradación de capacidades generales.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados; hereda los del modelo base Gemma 4 E4B-it.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe.
- Licencia "gemma": sujeta a los términos de la Gemma License, con restricciones de uso comercial y obligaciones de atribución; revisar antes de cualquier despliegue.
- El tuning de seguridad con juez adversarial puede inducir sobre-rechazo (falsos positivos en prompts benignos); no hay datos que lo confirmen o descarten.
- Las torres no textuales y tensores KV compartidos se copian del base, por lo que capacidades no textuales no se han ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step390
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Juez utilizado: https://huggingface.co/google/gemma-4-31B-it
