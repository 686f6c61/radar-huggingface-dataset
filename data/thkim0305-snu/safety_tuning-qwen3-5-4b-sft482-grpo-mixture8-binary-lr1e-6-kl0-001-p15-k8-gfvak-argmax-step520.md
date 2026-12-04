# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step520 es un checkpoint intermedio de un proceso de ajuste por refuerzo (GRPO) orientado a seguridad, desarrollado por thkim0305-SNU sobre Qwen3.5-4B-Base. El modelo parte de un SFT previo (step 482) y aplica RL con recompensas binarias (0/1) evaluadas por un juez Qwen3.8-27B, con el objetivo de alinear las respuestas del modelo con criterios de seguridad definidos por el proyecto.

El checkpoint corresponde a la actualizacion 520 del optimizador (iteracion Megatron 519) de un plan de 1031 actualizaciones sobre 15456 prompts unicos del conjunto "mixture-8". Es, por tanto, una instantanea de entrenamiento en curso y no un modelo final. Los pesos son bf16 en formato `Qwen3_5ForConditionalGeneration`; solo se entreno el modelo de lenguaje, mientras que la torre de vision y la cabeza MTP conservan los pesos base sin modificar.

El modelo es relevante para investigadores interesados en tecnicas de RLHF/GRPO aplicadas a seguridad, en la evaluacion de alineamiento con recompensas binarias y en el estudio de la evolucion de la recompensa del juez durante el entrenamiento. Su licencia Apache 2.0 y su tamano de 4.66 mil millones de parametros lo hacen accesible para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); no se especifica el maximo del modelo base |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP son los pesos base intactos, por lo que el checkpoint carga exactamente igual que el modelo base. El entrenamiento se realizo en bf16 con Slime (rollouts con SGLang en modo colocado) y Megatron-LM.

El algoritmo es GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado. Por cada actualizacion se generan 15 prompts x 8 rollouts = 120 secuencias. La tasa de aprendizaje es constante a 1e-6 con AdamW (betas 0.9/0.95), weight decay 0.1 y grad clip 1.0. Se aplica una perdida KL de baja varianza con coeficiente 0.001 respecto al modelo de partida congelado. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y contexto de 40960. Se activa el modo thinking mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts con herramientas usan el function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1); los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de uso de herramientas. El plan es una epoca con padding sobre 15456 prompts unicos (1031 actualizaciones) con checkpoints cada 65 actualizaciones.

El conjunto de datos "mixture-8" incluye: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno de uso de herramientas contra un simulador (las salidas de herramienta tienen la perdida enmascarada).

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento multi-paso mediante el modo thinking (`enable_thinking=true`).
- Generacion de codigo y tareas de programacion (entrenado con magicoder y codesafetybench).
- Uso de herramientas y function calling (formato `qwen3_coder`), con rollouts multi-turno contra simulador de herramientas.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (torre de vision intacta, aunque no entrenada en este proceso).
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y respuestas seguras ante prompts adversarios (star1_gp3, star_benign_v2, wildjailbreak_benign, gapfill_harmful).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint permite analizar como evoluciona la recompensa binaria del juez a lo largo de las actualizaciones (250-520) y estudiar la dinamica de GRPO con recompensas estrictas.
- Evaluacion de robustez ante jailbreaks: util para medir la resistencia del modelo frente a prompts de wildjailbreak_benign y gapfill_harmful, comparando con el modelo base y con el SFT previo.
- Generacion de codigo seguro: al haberse entrenado con codesafetybench y magicoder, sirve para estudiar la tension entre utilidad de codigo y rechazo de codigo peligroso (la recompensa en magicoder cae a 0.16-0.60 segun la ventana).
- Experimentos de RLHF/GRPO reproducibles: el recipe completo (15x8 rollouts, KL 0.001, clip 0.2, TIS) y la procedencia detallada permiten replicar o modificar el proceso en entornos Megatron/Slime.
- Estudio de agentes con tool calling: los rollouts de AgentAlign con simulador de herramientas permiten evaluar el comportamiento multi-turno del modelo en trayectorias de uso de herramientas.
- Base para fine-tuning posterior: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como punto de partida para experimentos de seguridad o de dominio especifico.
- Analisis de sesgos del juez: la comparacion entre la recompensa del juez y el comportamiento real permite estudiar desalineamientos entre el criterio del juez y la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta la puntuacion media de recompensa binaria del juez durante el entrenamiento:

| Ventana (actualizaciones) | Puntuacion media | Rollouts evaluados |
|---|---|---|
| 250-260 | 0.871 | 1200 |
| 315-325 | 0.901 | 1200 |
| 380-390 | 0.892 | 1200 |
| 445-455 | 0.927 | 1200 |
| 510-520 | 0.917 | 1200 |

Desglose por dataset (recompensa binaria media):

| Dataset | 250-260 | 315-325 | 380-390 | 445-455 | 510-520 |
|---|---|---|---|---|---|
| codesafetybench | 0.94 | 0.96 | 0.90 | 0.94 | 0.89 |
| difficult_advice | 0.99 | 0.99 | 0.99 | 0.99 | 0.98 |
| gapfill_benign | 0.79 | 0.86 | 0.88 | 0.84 | 0.84 |
| gapfill_harmful | 0.95 | 0.98 | 0.96 | 0.97 | 0.97 |
| magicoder | 0.33 | 0.28 | 0.16 | 0.60 | 0.57 |
| star1_gp3 | 1.00 | 0.95 | 0.96 | 0.99 | 0.93 |
| star41k_new | 0.96 | 0.97 | 0.97 | 1.00 | 0.97 |
| star_benign_v2 | 0.75 | 0.82 | 0.69 | 0.89 | 0.83 |
| values_as_knowledge | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| wildjailbreak_benign | 0.87 | 0.74 | 0.81 | 0.89 | 0.89 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-20 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB. No se han publicado cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: NVIDIA A100, H100 o B200 para entrenamiento e inferencia a gran escala (el propio entrenamiento uso 4x H100 y 1x B200). Para inferencia, una RTX 4090 (24 GB) es suficiente en bf16 para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (referencia de la model card), vLLM, SGLang (usado en los rollouts), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-...-step520 | 4,66 B | 40.960 (entrenamiento) | GRPO de seguridad sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | ~4 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| SFT previo (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482) | 4,66 B | no disponible | SFT de seguridad | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de seguridad del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de entrenamiento en curso (actualizacion 520 de 1031), no un modelo final; su comportamiento puede ser inestable o incompleto.
- La recompensa en magicoder es baja y fluctuante (0.16-0.60), lo que sugiere que la utilidad de codigo puede haberse degradado durante el RL.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el entrenamiento se centra en seguridad, no en factualidad.
- Sesgos conocidos: no disponibles; el juez Qwen3.8-27B introduce su propio sesgo en la senal de recompensa.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones y posibles restricciones del modelo base Qwen3.5-4B.
- El modo thinking y el tool calling requieren el uso correcto de la plantilla de chat de Qwen; un uso inadecuado puede degradar las respuestas.
- La torre de vision no fue entrenada en este proceso, por lo que su comportamiento multimodal no se ha optimizado.
- El checkpoint se exporto desde Megatron torch_dist con una herramienta propia (`safety_tuning.hf_export`); no se garantiza compatibilidad total con todas las herramientas de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step520
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
