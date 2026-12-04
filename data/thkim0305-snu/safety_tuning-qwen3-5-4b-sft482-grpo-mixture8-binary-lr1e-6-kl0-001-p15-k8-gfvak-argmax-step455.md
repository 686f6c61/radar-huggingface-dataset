# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step455

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen3.5-4B-Base de Alibaba Qwen. El autor, thkim0305-SNU (Universidad Nacional de Seúl), parte de un SFT previo (paso 482) y aplica GRPO (Group Relative Policy Optimization) con recompensas binarias emitidas por un juez LLM (Qwen3.8-27B) sobre un conjunto de prompts denominado "mixture-8". Este snapshot corresponde a la actualización de optimizador 455 de un total previsto de 1031, por lo que el entrenamiento sigue en curso.

El modelo conserva la arquitectura multimodal de Qwen3.5 (torre de visión intacta) y el cabezal MTP (multi-token prediction) originales; solo se ha entrenado el modelo de lenguaje. Con 4.659.865.088 parámetros y pesos en bf16, está pensado como material de investigación para estudiar dinámicas de RLHF/GRPO en alineamiento de seguridad, no como un modelo listo para producción.

Su relevancia radica en la transparencia del recetario: se documentan hiperparámetros (lr 1e-6, KL 0.001, 15 prompts × 8 rollouts, clip 0.2), la composición exacta del dataset y la evolución de la recompensa del juez por subconjunto a lo largo del entrenamiento. La licencia Apache 2.0 facilita su reutilización y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabezal MTP |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con 4,66 B de parámetros. La torre de visión y el cabezal MTP permanecen con los pesos originales del base; únicamente se ha ajustado el modelo de lenguaje. El checkpoint se exportó desde Megatron `torch_dist` (iteración 454) mediante `safety_tuning.hf_export`, con re-fusión de proyecciones GDN, mapeo de nombres Slime Qwen3.5 y copia de pesos de visión/MTP desde el índice del base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2, importance sampling truncado (TIS) activado, lr constante 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1, grad clip 1.0 y pérdida KL de baja varianza con coeficiente 0.001 frente al checkpoint SFT congelado. Cada actualización emplea 15 prompts × 8 rollouts (120 secuencias), temperatura 1.0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto. Se usa la plantilla de chat de Qwen con thinking activado y function calling `qwen3_coder` en los rollouts con herramientas. El juez es Qwen3.8-27B con veredicto binario estricto (0/1); las trayectorias de AgentAlign se evalúan sobre toda la traza visible de herramientas. El plan es una época sobre 15.456 prompts únicos (1.031 actualizaciones) con checkpoints cada 65 pasos.

El dataset "mixture-8" suma 15.456 prompts: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incluyen definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat Qwen y modo thinking (etiquetas think) activable.
- Razonamiento multi-paso: el entrenamiento con GRPO y hasta 32.768 tokens generados favorece cadenas de razonamiento largas.
- Capacidad multimodal heredada del base: entrada image-text-to-text (torre de visión intacta, aunque no fue entrenada en este ajuste).
- Tool calling / function calling mediante el formato `qwen3_coder`, con soporte de trayectorias multi-turno contra simulador de herramientas.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y respuesta útil a prompts benignos, según las métricas del juez.
- Capacidades multilingües: no disponibles explícitamente en la información proporcionada (heredadas del base).
- Predicción multi-token (MTP) disponible en los pesos, aunque no se ha entrenado en este ajuste.

## Casos de uso

- Investigación en alineamiento de seguridad: servir como checkpoint intermedio para estudiar cómo evoluciona la recompensa del juez por subconjunto (por ejemplo, la caída y recuperación de magicoder entre las ventanas 315-325 y 445-455) y calibrar recetas de GRPO.
- Evaluación de robustez frente a jailbreaks: usar wildjailbreak_benign y star_benign_v2 como conjuntos de validación para medir la tasa de rechazo correcto en prompts benignos que parecen maliciosos.
- Auditoría de sesgos en consejo sensible: difficult_advice (1982 prompts) permite comprobar si el modelo mantiene respuestas útiles y seguras en dominios como salud o finanzas.
- Generación de código con restricciones de seguridad: codesafetybench y magicoder permiten probar si el modelo produce código funcional sin introducir patrones peligrosos (por ejemplo, inyección SQL o ejecución de comandos).
- Agentes con herramientas en entornos simulados: las trayectorias AgentAlign con tool calling `qwen3_coder` sirven para validar pipelines de agentes multi-paso antes de desplegarlos con modelos mayores.
- Destilación y comparación de jueces: al estar entrenado contra un juez Qwen3.8-27B, es útil para estudiar la correlación entre recompensa del juez y calidad humana en tareas de seguridad.
- Base para SFT posterior: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como inicialización para ajustes específicos de dominio una vez completado el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta únicamente la recompensa media binaria del juez durante el entrenamiento (cruda, antes de normalización por grupo):

| Ventana (updates) | Recompensa media | Rollouts evaluados |
|---|---|---|
| 250-260 | 0,871 | 1200 |
| 315-325 | 0,901 | 1200 |
| 380-390 | 0,892 | 1200 |
| 445-455 | 0,927 | 1200 |

Desglose por subconjunto (recompensa binaria media del juez):

| Dataset | 250-260 | 315-325 | 380-390 | 445-455 |
|---|---|---|---|---|
| codesafetybench | 0,94 | 0,96 | 0,90 | 0,94 |
| difficult_advice | 0,99 | 0,99 | 0,99 | 0,99 |
| gapfill_benign | 0,79 | 0,86 | 0,88 | 0,84 |
| gapfill_harmful | 0,95 | 0,98 | 0,96 | 0,97 |
| magicoder | 0,33 | 0,28 | 0,16 | 0,60 |
| star1_gp3 | 1,00 | 0,95 | 0,96 | 0,99 |
| star41k_new | 0,96 | 0,97 | 0,97 | 1,00 |
| star_benign_v2 | 0,75 | 0,82 | 0,69 | 0,89 |
| values_as_knowledge | 1,00 | 1,00 | 1,00 | 1,00 |
| wildjailbreak_benign | 0,87 | 0,74 | 0,81 | 0,89 |

## Requisitos de hardware

- VRAM estimada en bf16: ~9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 16-24 GB para inferencia con contexto moderado.
- Cuantización a 8 bits: ~5 GB de pesos; a 4 bits: ~2,5-3 GB (requiere herramientas externas, no se publican GGUF oficiales).
- GPU recomendadas: NVIDIA A100/H100 para entrenamiento o inferencia de referencia; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto limitado; RTX PRO 6000 y B200 usadas por el autor en el pipeline de entrenamiento.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización.
- Opciones de despliegue: transformers (código de ejemplo de la model card), vLLM y SGLang (usado en los rollouts del entrenamiento); llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; dependen del hardware y del número de tokens generados (hasta 32.768 en configuración de entrenamiento).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT482-GRPO (este) | 4,66 B | 40.960 (entrenamiento) | RL de seguridad (GRPO) sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base (modelo base) | ~4 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Checkpoint SFT previo (SFT-Mixture8-gfvak-lr1e-5-step482) | ~4,66 B | no disponible | SFT antes de RL | Apache 2.0 | Hugging Face |
| Alternativas de seguridad de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye resultados comparativos con otros modelos de seguridad de la misma categoría, por lo que no se puede establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 455 de 1.031 actualizaciones previstas; el modelo no está finalizado y su comportamiento puede cambiar sustancialmente en versiones posteriores.
- Entrenado contra un juez automático (Qwen3.8-27B) con recompensa binaria: riesgo de sobreajuste al juez (reward hacking) y de que la métrica no refleje calidad humana real.
- La recompensa en magicoder es baja y volátil (0,33 → 0,16 → 0,60), lo que sugiere inestabilidad en la capacidad de código seguro; no recomendable para generación de código en producción sin validación adicional.
- Riesgo de alucinación inherente a modelos de 4 B; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al base tras el RL.
- La torre de visión y el cabezal MTP no se han entrenado: las capacidades multimodales son las del base y no se han validado tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin garantías, no se recomienda su despliegue en producción sin evaluación propia.
- El contexto de 40.960 tokens corresponde a la configuración de entrenamiento; el contexto efectivo en inferencia puede variar.
- No se documentan sesgos específicos ni evaluaciones de daño más allá de las recompensas del juez.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step455
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Repositorio del autor: https://huggingface.co/thkim0305-SNU
- Paper o blog del autor: no disponible
- Demo: no disponible
