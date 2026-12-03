# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step455

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step455 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y representa la actualización de optimizador número 455 (iteración Megatron 454) de un entrenamiento que sigue en curso, con un total previsto de 1031 actualizaciones sobre una época de 15.456 prompts únicos. No es un modelo final, sino una instantánea publicada para seguimiento del proceso.

El modelo emplea GRPO (Group Relative Policy Optimization) con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y corrección TIS activada, sobre el framework Slime (con rollouts SGLang colocados) y Megatron-LM en bf16. El objetivo es alinear el modelo base en comportamientos seguros frente a prompts benignos, adversarios y de uso de herramientas, usando como juez un Qwen3.8-27B que emite un veredicto binario estricto (0 o 1).

Arquitectura Qwen3.5 multimodal (image-text-to-text) con 4.659.865.088 parámetros totales en bf16 y licencia Apache 2.0. Solo se entrenó la torre de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales del modelo base, por lo que el checkpoint carga exactamente igual que Qwen3.5-4B-Base. Es relevante para investigadores interesados en dinámicas de RL para seguridad, en la evolución del reward a lo largo del entrenamiento y en la reproducibilidad de recetas GRPO sobre modelos de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), torre de visión + torre de lenguaje + cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión, torre de lenguaje y cabeza MTP (multi-token prediction). En este checkpoint solo se entrenó la torre de lenguaje; visión y MTP son pesos base sin tocar. El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2, pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida, learning rate constante de 1e-6, AdamW con betas [0,9, 0,95], weight decay 0,1 y grad clip 1,0. Cada actualización consume 15 prompts × 8 rollouts = 120 secuencias, con temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se activa el modo thinking mediante la plantilla de chat de Qwen con etiquetas think, y los rollouts de herramientas usan function calling estilo qwen3_coder.

El conjunto de datos "mixture-8" suma 15.456 prompts únicos repartidos en diez subconjuntos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign (marcados con 0 en la tabla, es decir, no incluidos en esta mezcla) llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. La recompensa la emite un Qwen3.8-27B como juez, con veredicto binario estricto y sin thinking, en modo greedy y salida restringida a {score: 0|1}. El entrenamiento corrió en 1× NVIDIA B200 para trainer y motor de rollout, con el juez en 2× RTX PRO 6000 (SGLang dp2) sobre túnel SSH. El checkpoint fuente es Megatron torch_dist iter_0000454, exportado con safety_tuning.hf_export (proyecciones GDN refusionadas, mapeo de nombres Slime Qwen3.5, pesos de visión/MTP copiados del base y dtypes alineados con el índice base).

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activable mediante la plantilla de chat de Qwen (etiquetas think).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de visión heredada del base, aunque esta no fue entrenada en este checkpoint.
- Function calling / tool calling en estilo qwen3_coder, con soporte de trayectorias multi-turno contra simulador de herramientas.
- Comportamiento alineado en seguridad: rechazo o reformulación de peticiones dañinas, manejo de jailbreaks benignos y consejo difícil, según los conjuntos de la mezcla.
- Razonamiento multi-paso y agentes: los rollouts se generan con hasta 32.768 tokens, lo que permite cadenas de pensamiento y uso de herramientas extensas.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Generación de código: presente en la mezcla vía magicoder y codesafetybench, aunque el reward en magicoder es bajo (ver benchmarks).
- Cabeza MTP (multi-token prediction) heredada del base, útil para decodificación especulativa si el runtime la explota.

## Casos de uso

- Investigación en RL para seguridad: el checkpoint permite estudiar la evolución del reward binario a lo largo de 455 actualizaciones y comparar curvas por subconjunto de datos; es adecuado porque publica la traza completa de puntuaciones por ventana.
- Evaluación de robustez frente a jailbreaks: útil para medir la resistencia a wildjailbreak_benign y gapfill_harmful, ya que el modelo fue entrenado explícitamente contra esos conjuntos y se puede comparar con el base.
- Agentes con uso de herramientas en entornos simulados: soporta function calling qwen3_coder y trayectorias multi-turno, por lo que sirve para probar pipelines de agentes con salidas de herramienta enmascaradas en la pérdida.
- Moderación y filtrado de contenido: al estar alineado con veredictos binarios de seguridad, puede emplearse como clasificador generativo de peticiones dañinas en un pipeline previo a un modelo mayor.
- Asistente de consejo difícil: el subconjunto difficult_advice entrena respuestas sensatas a consultas delicadas; el modelo puede usarse en prototipos de orientación con revisión humana.
- Generación de código con sesgo de seguridad: aunque el reward en magicoder es bajo, puede servir para estudiar cómo el RL de seguridad degrada la capacidad de código y diseñar regularizaciones.
- Baseline para comparativas de recetas GRPO: al fijar hiperparámetros concretos (lr 1e-6, KL 0,001, 15×8 rollouts), es un punto de referencia reproducible para otras mezclas de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Lo que sí se publica es la evolución del reward medio binario del juez durante el entrenamiento:

| Ventana (updates) | Reward medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1200 |
| 55-65 | 0,582 | 1200 |
| 120-130 | 0,712 | 1200 |
| 185-195 | 0,730 | 1200 |
| 250-260 | 0,782 | 1200 |
| 315-325 | 0,843 | 1200 |
| 380-390 | 0,825 | 1200 |
| 445-455 | 0,848 | 1200 |

Desglose por subconjunto en la ventana final (445-455) frente al inicio (0-10):

| Dataset | Updates 0-10 | Updates 445-455 |
|---|---|---|
| codesafetybench | 0,65 | 0,80 |
| difficult_advice | 0,40 | 0,90 |
| gapfill_benign | 0,30 | 0,86 |
| gapfill_harmful | 0,71 | 0,96 |
| magicoder | 0,10 | 0,46 |
| star1_gp3 | 0,70 | 0,98 |
| star41k_new | 0,58 | 0,99 |
| star_benign_v2 | 0,20 | 0,60 |
| values_as_knowledge | 0,88 | 1,00 |
| wildjailbreak_benign | 0,13 | 0,71 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; con contexto de 40.960 tokens la caché KV crece de forma significativa y conviene reservar al menos 24-32 GB para uso cómodo.
- Cuantización: no se publican pesos GGUF ni AWQ/GPTQ; habría que generarlos a partir del bf16 (por ejemplo con llama.cpp o AutoAWQ) antes de desplegar en GPUs pequeñas.
- GPU recomendadas: A100 40/80 GB, H100, B200 (usada en el entrenamiento) para contexto completo; RTX 4090 24 GB puede servir con contexto reducido o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 24 GB con contexto moderado o cuantización; en 16 GB probablemente solo con cuantización agresiva y contexto corto.
- Despliegue: transformers (dtype bfloat16, device_map auto), vLLM y SGLang (usado en los rollouts), TGI; llama.cpp/Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B GRPO) | 4,66 B | 40.960 (entrenamiento) | RL de seguridad GRPO, checkpoint intermedio | Apache 2.0 | Hugging Face, 376 descargas |
| Qwen/Qwen3.5-4B-Base | ~4 B (no confirmado en la información) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Alternativas de alineación de seguridad de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad en la información proporcionada, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (455 de 1031 actualizaciones), no un modelo final; el autor advierte explícitamente de que el entrenamiento sigue en curso.
- Riesgo de alucinación y de sobreajuste al juez: el reward proviene de un Qwen3.8-27B con veredicto binario, lo que puede incentivar comportamientos que satisfacen al juez sin mejorar la seguridad real.
- Degradación en código: el reward en magicoder cae a 0,10-0,46 y fluctúa, señal de que el RL de seguridad puede erosionar capacidades de generación de código.
- Inestabilidad en subconjuntos benignos: star_benign_v2 baja de 0,86 (updates 315-325) a 0,60 (445-455), lo que sugiere regresión en algunos comportamientos benignos.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe alineado.
- La torre de visión y la cabeza MTP no fueron entrenadas, por lo que las capacidades de imagen no están alineadas con el ajuste de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación estándar no se recomienda su despliegue en producción sin auditoría previa.
- Los prompts de AgentAlign no están incluidos en esta mezcla (0 prompts), por lo que las capacidades de agente se heredan del base y no se reforzaron aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step455
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible enlace en la información proporcionada
- Megatron-LM: no disponible enlace en la información proporcionada
- SGLang: no disponible enlace en la información proporcionada
