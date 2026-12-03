# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step650

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step650 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y se publica bajo licencia Apache 2.0. No es un modelo final: es una instantánea del paso 650 de optimizador (iteración Megatron 649) de un entrenamiento que sigue en curso, con 4.659.865.088 parámetros totales en bf16.

El modelo resuelve el problema de alinear un LLM de 4B hacia respuestas seguras y útiles mediante GRPO (Group Relative Policy Optimization) con recompensas binarias emitidas por un juez externo (Qwen3.8-27B). El interés práctico está en que documenta de forma granular la receta de RL de seguridad (datasets, hiperparámetros, evolución del reward por dataset) y en que conserva intactas la torre de visión y la cabeza MTP del modelo base, por lo que se carga exactamente igual que este.

Arquitectura Qwen3.5 multimodal (image-text-to-text) con pesos en safetensors, contexto de entrenamiento de 40.960 tokens y generación de hasta 32.768 tokens. El repositorio ocupa 9,3 GB e incluye únicamente el language model entrenado; el resto de componentes son los originales del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), sin datos adicionales de capas o atencion |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a), un modelo multimodal de tipo image-text-to-text. Solo se ha entrenado el language model; la torre de visión y la cabeza MTP conservan los pesos originales del base y se copiaron durante la exportación. El export se realizó desde un checkpoint Megatron torch_dist (iter_0000649) mediante la herramienta safety_tuning.hf_export, con refusión de las proyecciones GDN, mapeo de nombres Slime Qwen3.5 y dtypes alineados con el índice del base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado. El stack es Slime (rollouts con SGLang colocados) más Megatron-LM en bf16, sobre 1 GPU NVIDIA B200 para entrenamiento y 2 RTX PRO 6000 (SGLang dp2) para el juez Qwen3.8-27B vía túnel SSH. Hiperparámetros: 15 prompts por update × 8 rollouts = 120 secuencias, learning rate constante de 1e-6, AdamW con betas [0,9; 0,95], weight decay 0,1, grad clip 1,0 y pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida. Muestreo con temperatura 1,0, top-p 1, hasta 32.768 tokens generados y plantilla de chat Qwen con thinking activado; los rollouts con herramientas usan function calling qwen3_coder. El schedule es una época con padding sobre 15.456 prompts únicos = 1.031 updates, con checkpoints cada 65 updates.

El dataset mixture-8 combina star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200). Los prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador (salidas de herramienta enmascaradas en la pérdida).

## Capacidades

- Generación de texto conversacional con plantilla de chat Qwen y modo thinking activable.
- Razonamiento multi-turno y respuestas a prompts de seguridad, consejo difícil y valores.
- Capacidad multimodal image-text-to-text heredada del base (torre de visión intacta), aunque no se ha entrenado específicamente en esta fase.
- Tool calling / function calling mediante el formato qwen3_coder, con soporte de trayectorias multi-turno contra simulador de herramientas.
- Comportamiento de agente en escenarios con definiciones sintéticas de herramientas (AgentAlign).
- Generación de código y evaluación de seguridad en código (datasets codesafetybench y magicoder).
- Manejo de contextos largos de hasta 40.960 tokens en entrenamiento.
- Capacidades multilingües: no disponibles (no documentadas en la información proporcionada).

## Casos de uso

- Evaluación de recetas de RL de seguridad: sirve como punto de comparación intermedio (paso 650) para medir cómo evoluciona el reward de un juez binario sobre distintos datasets; útil en investigación de alineamiento.
- Filtrado y moderación de contenido: el modelo puede clasificar y reformular respuestas ante prompts dañinos (gapfill_harmful, wildjailbreak_benign) con contexto largo de hasta 40.960 tokens para conversaciones completas.
- Asistente de consejo sensible: entrenado sobre difficult_advice, puede gestionar consultas delicadas manteniendo un tono seguro y estructurado en conversaciones multi-turno.
- Generación de código con verificación de seguridad: integrable en pipelines que revisan snippets generados (codesafetybench) antes de mergear en CI/CD, apoyándose en el formato qwen3_coder.
- Agentes con herramientas en entornos simulados: los rollouts de AgentAlign permiten probar flujos de function calling multi-paso con salidas de herramienta enmascaradas, útil para prototipar agentes.
- Investigación de valores y alineamiento: el dataset values_as_knowledge y las métricas por dataset permiten estudiar la transferencia de juicios éticos en modelos pequeños.
- Base para ajuste posterior: al conservar visión y MTP intactos, puede servir como punto de partida para fine-tuning específico de dominio sin perder capacidades multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta la evolución del reward medio del juez binario durante el entrenamiento:

| Ventana de updates | Reward medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1200 |
| 55-65 | 0,582 | 1200 |
| 120-130 | 0,712 | 1200 |
| 185-195 | 0,730 | 1200 |
| 250-260 | 0,782 | 1200 |
| 315-325 | 0,843 | 1200 |
| 380-390 | 0,825 | 1200 |
| 445-455 | 0,848 | 1200 |
| 510-520 | 0,855 | 1200 |
| 575-585 | 0,853 | 1200 |
| 640-650 | 0,865 | 1200 |

Desglose por dataset en la ventana 640-650: codesafetybench 0,64; difficult_advice 0,94; gapfill_benign 0,72; gapfill_harmful 0,93; magicoder 0,30; star1_gp3 0,98; star41k_new 0,94; star_benign_v2 0,84; values_as_knowledge 0,99; wildjailbreak_benign 0,93.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para inferencia cómoda con contexto moderado.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA B200 (trainer y rollout) y 2× RTX PRO 6000 para el juez; para inferencia basta una GPU con 16-24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16, y en GPUs de 16 GB con cuantización (no se publican pesos cuantizados oficiales).
- Opciones de despliegue: transformers (Qwen3_5ForConditionalGeneration), vLLM, SGLang (usado en los rollouts), llama.cpp/Ollama previa conversión a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B safety GRPO step650) | 4,66 B | 40.960 (entrenamiento) | Apache 2.0 | Checkpoint intermedio de RL de seguridad, multimodal |
| Qwen/Qwen3.5-4B-Base | 4,66 B (aprox.) | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Modelos de seguridad de 4B comparables | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 650 de 1.031 updates); no es un modelo final y el entrenamiento seguía en curso en el momento de la publicación.
- El reward de magicoder es bajo (0,30 en la ventana final) y fluctúa, lo que indica que la calidad en generación de código puede ser inconsistente.
- El juicio de seguridad depende de un juez externo (Qwen3.8-27B) con recompensa binaria; puede heredar sesgos y errores del juez.
- Riesgo de alucinación no cuantificado; no hay benchmarks estándar publicados.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que herede del base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y como snapshot de investigación.
- La torre de visión y la cabeza MTP no se han entrenado, por lo que el rendimiento multimodal no está optimizado en esta fase.
- No se ofrecen pesos cuantizados oficiales; la conversión a GGUF u otros formatos corre a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step650
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
