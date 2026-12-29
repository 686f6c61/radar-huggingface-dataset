# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step845

## Resumen
Checkpoint de investigación de un ajuste fino por aprendizaje por refuerzo (GRPO online) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El autor, thkim0305-SNU, lo entrena con una mezcla de 15.456 prompts orientada a seguridad (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil) y una recompensa proporcionada por un juez externo Qwen3.8-27B que aplica un prompt de juicio H-Gen con Model Spec v2 (nota 0-4, recompensa 1 solo si la nota es 3 o 4).

Corresponde a la actualización 845 de 966 (iteración Megatron 844). Es el 27º checkpoint de una formación de 960² escalones, con lr 1e-6, KL 0.001 y 16 prompts x 8 muestras por paso; no se ha publicado evaluación final. Al ser un paso intermedio, se orienta a investigación y reproducción, no a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (modelo base: Qwen/Qwen3.5-4B-Base, revisión 1001bb4d) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de 32.768 tokens durante el GRPO) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de terceros como GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de un ajuste por aprendizaje por refuerzo con Group Relative Policy Optimization (GRPO) online sobre el modelo base Qwen3.5-4B-Base. La mezcla de entrenamiento ("new mix") combina 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil ("gap-fill + values-as-knowledge"). La recompensa se obtiene de un juez Qwen3.8-27B que evalúa con un prompt H-Gen basado en Model Spec v2 y asigna nota de 0 a 4 (recompensa 1 únicamente si la nota es 3 o 4).

El entrenamiento emplea lr 1e-6, KL 0.001, 16 prompts con 8 muestras cada uno por actualización, rollouts de 32.768 tokens (si un rollout se corta por el límite, su recompensa es 0), semilla 42 y la infraestructura slime + Megatron. Este checkpoint corresponde a la iteración Megatron 844 (actualización 845 de 966). La exportación incluye solo los tensores del modelo de texto (model.language_model.*); los tensores fuera de ese prefijo, como el encoder de visión, no se entrenaron y conservan los del modelo base.

## Capacidades
- Generación de texto y razonamiento en el dominio de seguridad (policy compliance con Model Spec v2).
- Respuestas seguras ante prompts dañinos y manejo de consejo sensible ("difficult advice").
- Mantenimiento de respuestas benignas frente a rechazos excesivos (la mezcla incluye 5.533 prompts benignos).
- Habilidad de razonamiento entrenada mediante GRPO con rollouts largos (hasta 32.768 tokens).
- Capacidad de visión heredada del modelo base (encoder no reentrenado), no verificada en este checkpoint.
- Tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y multi-step reasoning: no disponible (no documentado).
- Capacidades multilingües: no disponible (Idiomas: no disponibles).

## Casos de uso
- Evaluación de técnicas de safe-tuning: comparar este checkpoint (paso 845) con el modelo base y con futuros pasos para medir el efecto de GRPO con juez LLM en seguridad.
- Investigación de recompensas basadas en LLM-as-a-judge: usar el setup H-Gen + Model Spec v2 para reproducir o criticar la señal de recompensa.
- Estudio de sesgo de rechazo excesivo: analizar cómo la mezcla con 5.533 prompts benignos modula la tasa de rechazos frente a checkpoints solo con datos dañinos.
- Baterías de red-teaming en laboratorio: generar respuestas a prompts dañinos y consejo difícil para anotar límites del modelo.
- Análisis de estabilidad del entrenamiento RL: comparar curvas de KL (0.001), lr (1e-6) y tasa de rollouts agotados a 32.768 tokens.
- Baseline interno para destilación o fine-tuning posterior: servir como punto intermedio para transferir el comportamiento de seguridad a un modelo final de 966 pasos.
- Prototipos de filtrado de contenido: explorar su uso como clasificador generativo de riesgo en entornos de investigación (sin garantías de producción).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de seguridad cuantitativas (tasas de cumplimiento, rechazo o falsos rechazos).

## Requisitos de hardware
- VRAM para inferencia: no disponible como dato publicado. Estimación práctica para 4,2 mil millones de parámetros: ~8,5 GB en FP16/BF16, ~4-5 GB en cuantización 8 bits y ~2,5-3 GB en cuantización 4 bits (estimación orientativa, no validada por el autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un modelo de 4B en BF16 encaja en GPUs de 16-24 GB (por ejemplo A100 40/80 GB, L4, L40S o RTX 4090), aunque no hay consumo de VRAM publicado.
- Cabe en GPU de consumidor: previsiblemente sí en GPUs con 8 GB o más usando cuantización 4 bits (estimación orientativa). En BF16 requeriría al menos ~12 GB.
- Opciones de despliegue: no disponible. Al incluir pesos safetensors de un modelo Qwen3.5, debería ser compatible con Transformers; el despliegue con vLLM/TGI/llama.cpp no está documentado en esta ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step845 | ~4,2B | no disponible | Apache-2.0 | Checkpoint intermedio (paso 845/966) de GRPO por seguridad |
| Qwen/Qwen3.5-4B-Base (base) | ~4,2B | no disponible | Apache-2.0 | Sin ajuste fino de seguridad; referencia del entrenamiento |
| Otros checkpoints del mismo run del autor | ~4,2B | no disponible | Apache-2.0 | Disponibles en el repositorio del autor; no listados aquí |

No se dispone de datos de contexto, benchmarks ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Checkpoint de investigación explícitamente declarado ("Research checkpoint"), intermedio (845 de 966 pasos). No es un modelo final ni se recomienda para producción sin evaluación adicional.
- No se publican métricas de seguridad ni de calidad; no es posible verificar que haya mejorado respecto al base.
- Riesgo de alucinación inherente a los modelos LLM; el entrenamiento GRPO con recompensa de un juez Qwen3.8-27B puede introducir sesgo de optimización hacia el juez (reward hacking).
- Riesgo de rechazos excesivos o, al revés, de cumplimiento insuficiente ante prompts dañinos; sin tasas publicadas no se puede cuantificar.
- El encoder de visión no fue reentrenado (tensores heredados del base); el comportamiento multimodal no está validado.
- Idiomas: no disponibles en los metadatos; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero la naturaleza experimental del checkpoint desaconseja su uso fuera de investigación.
- 0 descargas y 0 likes en el Hub en la fecha de creación (2026-12-29): sin evidencia de uso ni de terceros que lo hayan validado.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step845
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se proporcionan enlaces adicionales (paper, blog, repositorio) en la información disponible.
