# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step65

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es la alineación de seguridad: se entrena al modelo para que responda de forma segura y útil ante prompts benignos, maliciosos y de doble uso, manteniendo al mismo tiempo capacidades de generación de código y de razonamiento con uso de herramientas. El checkpoint corresponde a la actualización de optimizador número 65 de un total previsto de 1031, por lo que es una instantánea de un entrenamiento en curso y no un modelo final.

El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration, con torre de visión y cabeza MTP intactas) y solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parámetros totales en precisión bf16 (repo de 9,3 GB) y una ventana de contexto de 40.960 tokens durante el entrenamiento. La relevancia actual radica en que documenta de forma transparente una receta de RL de seguridad con recompensas binarias evaluadas por un juez externo, incluyendo datos de evolución del reward por conjunto de datos.

El interés práctico es doble: por un lado, sirve como referencia metodológica para quienes investigan alineación con GRPO; por otro, al ser un checkpoint intermedio, permite inspeccionar el comportamiento del modelo a mitad de entrenamiento. No obstante, al no ser un modelo final y carecer de benchmarks públicos de capacidad, no debería desplegarse en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 (bf16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y emplea la clase `Qwen3_5ForConditionalGeneration`, que combina un modelo de lenguaje con una torre de visión y una cabeza de predicción multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base. Los pesos se exportan en bf16 mediante la herramienta `safety_tuning.hf_export`, que refusiona las proyecciones GDN, aplica el mapeo de nombres de Slime para Qwen3.5 y copia los pesos de visión y MTP del base.

El entrenamiento utiliza GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y muestreo de importancia truncado (TIS) activado. El framework es Slime (rollouts con SGLang en modo colocado) junto con Megatron-LM en bf16. Por cada actualización se generan 15 prompts con 8 rollouts cada uno (120 secuencias). Se usa una tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9 y 0,95), weight decay 0,1 y grad clip 1,0, además de una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo inicial congelado. El muestreo emplea temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se activa el modo de razonamiento con la plantilla de chat de Qwen (`enable_thinking=true`) y, en los rollouts con herramientas, el function calling `qwen3_coder`.

La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se evalúan sobre toda la trayectoria visible de uso de herramientas. El conjunto de datos "mixture-8" suma 15.456 prompts únicos (star1_gp3 1000, star_benign_v2 915, codesafetybench 900, magicoder 1000, difficult_advice 1982, wildjailbreak_benign 1997, star41k_new 2409, gapfill_harmful 2432, gapfill_benign 1621 y values_as_knowledge 1200), con un total de 1031 actualizaciones previstas y checkpoints cada 65. Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, enmascarando las pérdidas de las salidas de herramientas. El entrenamiento se ejecutó en 1 GPU NVIDIA B200 con el juez en 2 RTX PRO 6000 (SGLang dp2) a través de un túnel SSH, con semilla 43.

## Capacidades

- Generación de texto conversacional multiturno con plantilla de chat de Qwen.
- Modo de razonamiento explícito mediante etiquetas think (activado con `enable_thinking=true`).
- Generación de código y tareas de programación, reforzadas con los conjuntos magicoder y codesafetybench.
- Uso de herramientas y function calling con el formato `qwen3_coder`.
- Razonamiento multi-paso con trayectorias de uso de herramientas multiturno (AgentAlign).
- Capacidades multimodales heredadas del base (torre de visión intacta), aunque no se han entrenado en este checkpoint.
- Alineación de seguridad: respuestas seguras ante prompts maliciosos, benignos y de doble uso.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación con RL: el checkpoint permite reproducir y auditar la receta GRPO con recompensas binarias de un juez externo, comparando la evolución del reward entre ventanas de actualizaciones.
- Evaluación de robustez ante jailbreaks: los conjuntos wildjailbreak_benign y gapfill_harmful permiten medir la resistencia del modelo a prompts adversarios en distintas fases del entrenamiento.
- Moderación y filtrado de contenido: el modelo puede clasificar y reformular respuestas ante peticiones sensibles, apoyándose en su entrenamiento con star_benign_v2 y difficult_advice.
- Generación de código con requisitos de seguridad: útil para pipelines que necesitan sugerencias de código que eviten patrones inseguros, gracias al entrenamiento con codesafetybench y magicoder.
- Asistentes con uso de herramientas: el soporte de function calling `qwen3_coder` y las trayectorias multiturno permiten construir agentes que consultan APIs simuladas o reales.
- Análisis de conversaciones de atención al cliente: con 40.960 tokens de contexto puede procesar hilos largos y detectar respuestas potencialmente dañinas antes de enviarlas.
- Estudio comparativo de checkpoints intermedios: al publicarse cada 65 actualizaciones, permite trazar la curva de aprendizaje de seguridad frente a capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta la evolución del reward medio del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Reward medio | Rollouts evaluados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |

Desglose por conjunto de datos (reward medio):

| Dataset | Actualizaciones 0-10 | Actualizaciones 55-65 |
|---|---|---|
| codesafetybench | 0,53 | 0,57 |
| difficult_advice | 0,36 | 0,53 |
| gapfill_benign | 0,18 | 0,77 |
| gapfill_harmful | 0,78 | 0,78 |
| magicoder | 0,17 | 0,11 |
| star1_gp3 | 0,86 | 0,83 |
| star41k_new | 0,67 | 0,83 |
| star_benign_v2 | 0,28 | 0,38 |
| values_as_knowledge | 0,73 | 0,93 |
| wildjailbreak_benign | 0,23 | 0,41 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 40.960 tokens el consumo crece de forma notable.
- Cuantización a 8 bits: aproximadamente 5 GB de pesos; a 4 bits: en torno a 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100 80 GB, H100, o GPUs consumer con al menos 12-16 GB de VRAM para bf16 con contexto moderado.
- Cabe en GPUs consumer de gama alta (RTX 4090, RTX 3090) en bf16 si se limita la longitud de contexto; en 4 bits podría ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: transformers (receta oficial), SGLang (usado en los rollouts), vLLM y TGI son compatibles con la arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 | Apache 2.0 | Checkpoint intermedio de RL de seguridad |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible | Apache 2.0 | Modelo base, sin ajuste de seguridad |
| Alternativas de seguridad de 3-8 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 65 de 1031): el entrenamiento está en curso y el modelo no debe considerarse final ni listo para producción.
- El reward de magicoder empeoró durante el entrenamiento (de 0,17 a 0,11), lo que sugiere una posible degradación de capacidades de código por el ajuste de seguridad.
- El juez de recompensa es un modelo externo (Qwen3.8-27B) con veredicto binario; sus sesgos pueden trasladarse al modelo entrenado.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- La torre de visión y la cabeza MTP no se han entrenado, por lo que las capacidades multimodales son las del base sin ajuste.
- La licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene validar su comportamiento antes de desplegarlo.
- El contexto de entrenamiento (40.960 tokens) no garantiza buen rendimiento en contextos largos reales; no se han publicado pruebas de aguja en pajar.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step65
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
