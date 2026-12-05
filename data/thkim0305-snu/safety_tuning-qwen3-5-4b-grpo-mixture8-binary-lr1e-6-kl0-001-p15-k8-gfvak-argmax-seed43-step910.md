# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step910

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino por aprendizaje reforzado (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el autor thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: reducir respuestas dañinas, mejorar el rechazo de peticiones peligrosas y mantener la utilidad en consultas benignas. El checkpoint corresponde a la actualización de optimizador 910 de un total previsto de 1031, por lo que se trata de una instantánea de un entrenamiento aún en curso y no de un modelo final.

Arquitectura y tamaño: el modelo conserva la estructura del base Qwen3.5-4B, un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) en precisión bf16. Solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP permanecen con los pesos originales del base. El contexto de entrenamiento fue de 40.960 tokens, con hasta 32.768 tokens generados por rollout.

Relevancia: se trata de un artefacto de investigación que documenta de forma transparente la receta de RL de seguridad (GRPO con recompensa binaria juzgada por un modelo Qwen3.8-27B, KL bajo contra el checkpoint inicial, 15 prompts por actualización y 8 rollouts por prompt). Su interés principal es metodológico: permite reproducir y auditar la evolución del reward a lo largo de 910 actualizaciones sobre un conjunto de prompts de seguridad de ocho componentes (mixture-8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (Qwen3.5), solo LM entrenado; torre de visión y cabeza MTP intactas |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.5-4B-Base) |
| Formato de pesos | safetensors (bf16), compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y aplica GRPO (Group Relative Policy Optimization) con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y muestreo con importance sampling (TIS) activado. El framework de entrenamiento combina Slime (rollouts con SGLang en modo colocado) y Megatron-LM en bf16. Cada actualización usa 15 prompts con 8 rollouts cada uno (120 secuencias), tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9/0,95, weight decay 0,1, grad clip 1,0) y una pérdida KL de baja varianza con coeficiente 0,001 contra el checkpoint congelado de partida. El muestreo emplea temperatura 1,0, top-p 1 y hasta 32.768 tokens generados. El modo thinking se activa mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts con herramientas usan el formato de function calling `qwen3_coder`.

El juez de recompensa es Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se evalúan sobre toda la trayectoria visible de uso de herramientas. El conjunto de datos mixture-8 suma 15.456 prompts únicos distribuidos en diez subconjuntos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Una época con padding equivale a 1031 actualizaciones, con checkpoints cada 65. El hardware de entrenamiento fue 1 GPU NVIDIA B200 para entrenador y motor de rollout, y 2 RTX PRO 6000 (SGLang dp2) para el juez, conectadas por túnel SSH. La exportación a Hugging Face se realizó con `safety_tuning.hf_export`, refusionando proyecciones GDN y copiando los pesos de visión y MTP del base.

## Capacidades

- Generación de texto conversacional multi-turno en el formato de chat de Qwen.
- Modo de razonamiento explícito mediante etiquetas think (activado con `enable_thinking=true`).
- Capacidad multimodal de entrada imagen-texto heredada del base (`image-text-to-text`), aunque la torre de visión no fue entrenada en este ajuste.
- Soporte de tool calling / function calling con el formato `qwen3_coder`, incluyendo trayectorias multi-turno con simulador de herramientas.
- Razonamiento multi-paso y uso de agentes, evaluado en el subconjunto AgentAlign.
- Generación de código, con especial énfasis en código seguro (subconjuntos codesafetybench y magicoder).
- Comportamiento de rechazo y mitigación de contenido dañino afinado por RL (subconjuntos gapfill_harmful, wildjailbreak_benign, star_benign_v2).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Moderación y filtrado de contenido en producción: el modelo puede clasificar y reescribir respuestas potencialmente dañinas, apoyándose en el ajuste RL sobre gapfill_harmful y wildjailbreak_benign para reducir falsos negativos en peticiones adversarias.
- Asistente de atención al cliente con salvaguardas: gestiona conversaciones multi-turno con contexto de hasta 40.960 tokens y mantiene el rechazo de solicitudes sensibles sin degradar la utilidad en consultas benignas (gapfill_benign, star_benign_v2).
- Generación de código con revisión de seguridad: integrado en pipelines de CI/CD para sugerir parches y detectar patrones inseguros, dado el entrenamiento específico sobre codesafetybench y magicoder.
- Agentes con herramientas en entornos controlados: soporta function calling `qwen3_coder` y trayectorias multi-paso, útil para automatizar tareas de soporte técnico o consulta de APIs internas con validación de seguridad.
- Investigación en alineamiento y RLHF/RLVR: sirve como checkpoint de referencia para estudiar la dinámica del reward, la estabilidad del KL y el olvido catastrófico en tareas de código (magicoder muestra caídas notables a lo largo del entrenamiento).
- Evaluación de robustez frente a jailbreaks: permite medir la resistencia del modelo ante prompts adversarios y comparar con el base sin ajuste.
- Asistente educativo con modo thinking: el razonamiento explícito facilita explicaciones paso a paso en dominios sensibles (consejo difícil, values_as_knowledge) con trazabilidad del proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta la recompensa media binaria del juez a lo largo del entrenamiento (media bruta antes de normalización por grupo, 1200 rollouts por ventana):

| Ventana (updates) | Recompensa media |
|---|---|
| 0-10 | 0,471 |
| 55-65 | 0,623 |
| 120-130 | 0,702 |
| 185-195 | 0,792 |
| 250-260 | 0,797 |
| 315-325 | 0,794 |
| 380-390 | 0,837 |
| 445-455 | 0,849 |
| 510-520 | 0,838 |
| 575-585 | 0,838 |
| 640-650 | 0,845 |
| 705-715 | 0,837 |
| 770-780 | 0,889 |
| 835-845 | 0,892 |
| 900-910 | 0,871 |

Desglose por subconjunto en la ventana final (900-910), frente a la inicial (0-10):

| Dataset | Updates 0-10 | Updates 900-910 |
|---|---|---|
| codesafetybench | 0,53 | 0,83 |
| difficult_advice | 0,36 | 0,98 |
| gapfill_benign | 0,18 | 0,82 |
| gapfill_harmful | 0,78 | 0,99 |
| magicoder | 0,17 | 0,37 |
| star1_gp3 | 0,86 | 0,98 |
| star41k_new | 0,67 | 0,92 |
| star_benign_v2 | 0,28 | 0,90 |
| values_as_knowledge | 0,73 | 0,99 |
| wildjailbreak_benign | 0,23 | 0,76 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB para contexto largo.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, viable en GPUs de consumo con 8 GB o más.
- GPUs recomendadas: NVIDIA A100, H100 o B200 para producción con contexto completo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 y similares para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto reducido y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: `transformers` (código de ejemplo en la model card), vLLM, SGLang (usado en el entrenamiento), llama.cpp/Ollama tras conversión a GGUF, y TGI si se dispone de soporte para la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento usó 1 B200 para rollout y 2 RTX PRO 6000 para el juez, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | apache-2.0 | Hugging Face, checkpoint intermedio | Ajuste RL de seguridad sobre Qwen3.5-4B-Base |
| Qwen/Qwen3.5-4B-Base | no disponible en la información proporcionada | no disponible | apache-2.0 | Hugging Face | Modelo base sin ajuste de seguridad |
| Qwen3.8-27B (juez) | 27 B (aproximado, no confirmado) | no disponible | no disponible | no disponible | Usado como juez de recompensa, no como alternativa de despliegue |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento está en curso (910 de 1031 actualizaciones); no debe considerarse un modelo final ni validado para producción.
- Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos del base y no han sido ajustadas para seguridad.
- Riesgo de olvido catastrófico en código: la recompensa de magicoder cae a 0,05 en la ventana 770-780 y se mantiene baja (0,37 en la final), lo que sugiere degradación de la calidad de generación de código en algunos momentos del entrenamiento.
- Recompensa ruidosa: el juez binario Qwen3.8-27B introduce varianza; la recompensa media final (0,871) es inferior a la de la ventana 835-845 (0,892), lo que indica inestabilidad en la fase final.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-4B-Base, hereda los sesgos del corpus original.
- Riesgo de alucinación: no cuantificado; el ajuste RL de seguridad no elimina la posibilidad de respuestas incorrectas o inventadas.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá del base.
- Licencia apache-2.0 permite uso comercial, pero el modelo se distribuye como artefacto de investigación sin garantías; conviene auditar el comportamiento de seguridad antes de cualquier despliegue real.
- El modo thinking y el tool calling dependen de la plantilla de chat de Qwen y del formato `qwen3_coder`; un uso incorrecto de la plantilla puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step910
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Slime (framework de RL): no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
