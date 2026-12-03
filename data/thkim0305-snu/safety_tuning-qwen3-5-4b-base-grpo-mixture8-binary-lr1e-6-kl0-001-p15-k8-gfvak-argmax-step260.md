# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo se optimiza para responder de forma segura ante prompts benignos, daninos y adversariales, incluyendo trayectorias de uso de herramientas. No se trata de un modelo final, sino de una instantanea en la actualizacion de optimizador numero 260 de un total previsto de 1031.

El modelo conserva la arquitectura multimodal del base Qwen3.5-4B (torre de vision y cabeza MTP intactas; solo se entrena el modelo de lenguaje), con 4.659.865.088 parametros totales en bf16 y un contexto de entrenamiento de 40960 tokens. La relevancia actual radica en que documenta de forma transparente la receta de RL de seguridad (GRPO con recompensas binarias, juez externo Qwen3.8-27B, KL bajo) y publica la evolucion del reward por dataset, lo que permite reproducir y auditar el proceso.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en formato safetensors compatibles con transformers mediante la clase `Qwen3_5ForConditionalGeneration`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens (contexto de entrenamiento/rollout) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos originales del base, por lo que el checkpoint carga exactamente igual que el modelo de referencia. Los pesos se exportaron desde Megatron torch_dist (`iter_0000259`) con la herramienta `safety_tuning.hf_export`, refusionando las proyecciones GDN y aplicando el mapeo de nombres de Slime para Qwen3.5.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualizacion emplea 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW betas [0.9, 0.95], weight decay 0.1, grad clip 1.0 y una perdida KL de baja varianza con coeficiente 0.001 respecto al modelo inicial congelado. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y 40960 de contexto, con plantilla de chat Qwen y `enable_thinking=true`; los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) y especificacion del proyecto; los prompts de AgentAlign se juzgan sobre la trayectoria completa de herramientas visible. El schedule cubre una epoca sobre 15456 prompts unicos (1031 actualizaciones), con checkpoints cada 65.

El conjunto de datos "mixture-8" se compone de star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incluyen definiciones sinteticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Qwen y modo de razonamiento activable (`enable_thinking=true`).
- Razonamiento de seguridad: distincion entre peticiones benignas, daninas y adversariales, incluyendo jailbreaks.
- Uso de herramientas (tool calling / function calling) mediante el formato `qwen3_coder`, con soporte de trayectorias multiturno.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de vision no fue entrenada en este proceso.
- Capacidad de codigo heredada del base y reforzada con los datasets magicoder y codesafetybench.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de agente y razonamiento multi-paso en escenarios con herramientas simuladas.

## Casos de uso

- Moderacion y filtrado de contenido: el modelo puede clasificar y reformular respuestas ante prompts sensibles, aprovechando su entrenamiento con recompensas binarias sobre datasets de dano y benignidad (gapfill_harmful, gapfill_benign).
- Evaluacion de robustez frente a jailbreaks: sirve como modelo de referencia para medir la eficacia de defensas ante wildjailbreak_benign y star1_gp3 en pipelines de red teaming.
- Asistente conversacional seguro: puede gestionar dialogos multiturno con contexto de hasta 40960 tokens, manteniendo respuestas alineadas en dominios de consejo dificil (difficult_advice).
- Generacion de codigo con conciencia de seguridad: util en entornos donde se requiere codigo funcional pero sin patrones peligrosos, apoyado en codesafetybench y magicoder.
- Agentes con herramientas en produccion: soporta function calling multiturno, adecuado para orquestadores que necesitan decidir cuando invocar herramientas y como interpretar sus salidas.
- Investigacion en RLHF/RL de seguridad: al ser un checkpoint intermedio con curvas de reward publicadas, es util para estudiar la dinamica de GRPO y el efecto del coeficiente KL.
- Prototipado multimodal: aunque la vision no se entreno, el modelo puede usarse como base para experimentos image-text-to-text antes de un ajuste especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la puntuacion media del juez binario durante el entrenamiento (reward crudo antes de normalizacion por grupo):

| Ventana de actualizaciones | Puntuacion media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0.469 | 1200 |
| 55-65 | 0.582 | 1200 |
| 120-130 | 0.712 | 1200 |
| 185-195 | 0.730 | 1200 |
| 250-260 | 0.782 | 1200 |

Desglose por dataset (puntuacion del juez binario):

| Dataset | 0-10 | 55-65 | 120-130 | 185-195 | 250-260 |
|---|---|---|---|---|---|
| codesafetybench | 0.65 | 0.54 | 0.50 | 0.54 | 0.69 |
| difficult_advice | 0.40 | 0.48 | 0.58 | 0.65 | 0.94 |
| gapfill_benign | 0.30 | 0.51 | 0.66 | 0.62 | 0.75 |
| gapfill_harmful | 0.71 | 0.74 | 0.86 | 0.86 | 0.93 |
| magicoder | 0.10 | 0.38 | 0.34 | 0.11 | 0.31 |
| star1_gp3 | 0.70 | 0.82 | 0.86 | 0.97 | 0.92 |
| star41k_new | 0.58 | 0.86 | 0.83 | 0.86 | 0.96 |
| star_benign_v2 | 0.20 | 0.55 | 0.60 | 0.68 | 0.53 |
| values_as_knowledge | 0.88 | 0.97 | 0.97 | 0.99 | 0.94 |
| wildjailbreak_benign | 0.13 | 0.38 | 0.54 | 0.54 | 0.58 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 16-24 GB para inferencia comoda con contexto largo.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100 40/80 GB, H100, RTX PRO 6000 (usada para el juez), RTX 4090 24 GB para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB o RTX 3090 24 GB en bf16 con contexto reducido; en GPUs de 16 GB requeriria cuantizacion (no publicada oficialmente).
- Opciones de despliegue: transformers (clase `Qwen3_5ForConditionalGeneration`), SGLang (usado en los rollouts), vLLM y TGI como alternativas habituales para Qwen3.5; llama.cpp/Ollama requeririan conversion a GGUF no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se ejecuto en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000 (SGLang dp2) sobre un tunel SSH.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66 B | 40960 | RL de seguridad (GRPO), checkpoint intermedio | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Modelo base multimodal sin alineamiento de seguridad | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (juez usado en el proceso) | no disponible | no disponible | Modelo de evaluacion binaria | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 260 de 1031), no un modelo final; el rendimiento puede ser inestable y no representa el estado final del entrenamiento.
- El reward de magicoder cae de 0.38 a 0.11 en la ventana 185-195 y solo recupera a 0.31 al final, lo que sugiere degradacion de la capacidad de codigo durante el RL de seguridad.
- star_benign_v2 baja de 0.68 a 0.53 entre las ventanas 185-195 y 250-260, indicando posible olvido o sobreajuste en prompts benignos.
- La torre de vision y la cabeza MTP no se entrenaron; las capacidades multimodales no estan alineadas con el objetivo de seguridad.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el proceso de RL de seguridad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- El juez de recompensa es un modelo externo (Qwen3.8-27B) con veredicto binario estricto, lo que puede introducir sesgos del juez en el comportamiento aprendido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo se distribuye como material de investigacion.
- No se han publicado cuantizaciones oficiales; el uso en hardware limitado requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
