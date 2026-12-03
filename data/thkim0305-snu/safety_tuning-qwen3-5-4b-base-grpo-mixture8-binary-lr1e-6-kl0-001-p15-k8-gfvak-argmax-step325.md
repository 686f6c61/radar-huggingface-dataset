# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste fino por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y se publica bajo licencia Apache 2.0. No se trata de un modelo final, sino de una instantanea del entrenamiento tras 325 actualizaciones del optimizador (iteracion Megatron 324) sobre un conjunto de prompts denominado "mixture-8", con el entrenamiento aun en curso.

El modelo emplea GRPO (Group Relative Policy Optimization) con recompensas binarias normalizadas por grupo, clip PPO de 0.2 y TIS activado, sobre la infraestructura Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. La innovacion principal es el uso de un juez externo (Qwen3.8-27B) que emite un veredicto binario estricto (0/1) segun la especificacion del proyecto, incluyendo la evaluacion de trayectorias completas de uso de herramientas en prompts de AgentAlign.

El checkpoint tiene 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones) y un tamano de repositorio de 9,3 GB. Solo se ha entrenado el modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos originales del modelo base, por lo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base. Es relevante ahora porque documenta de forma transparente la evolucion de las puntuaciones del juez a lo largo del entrenamiento y porque demuestra una receta reproducible de RL para seguridad sobre un modelo multimodal pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP heredadas del base; solo se entrena el modelo de lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (configuracion de muestreo durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.5-4B-Base, un transformer multimodal de aproximadamente 4,66 mil millones de parametros con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se han actualizado los pesos del modelo de lenguaje; la torre de vision y la cabeza MTP son los pesos intactos del base. Los pesos se exportaron desde un checkpoint Megatron en formato torch_dist (iter_0000324) mediante la herramienta safety_tuning.hf_export, que re-fusiona las proyecciones GDN, aplica el mapeo de nombres de Slime para Qwen3.5, copia los pesos de vision y MTP del base y ajusta los dtypes al indice del modelo original.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0.2 y TIS activado. Cada actualizacion procesa 15 prompts con 8 rollouts por prompt (120 secuencias). La tasa de aprendizaje es constante de 1e-6 con AdamW (betas 0.9 y 0.95), weight decay 0.1 y grad clip 1.0. Se aplica una perdida KL de baja varianza contra el modelo inicial con coeficiente 0.001. El muestreo usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. El modo thinking se activa mediante la plantilla de chat de Qwen con enable_thinking=true, y los rollouts de herramientas usan el function calling qwen3_coder. La recompensa la proporciona un juez Qwen3.8-27B con veredicto binario estricto (0/1), sin thinking, restringido a {score:0|1}, greedy y una peticion a la vez por replica; los prompts de AgentAlign se juzgan sobre la trayectoria visible completa de uso de herramientas. El conjunto mixture-8 contiene 15.456 prompts unicos (star1_gp3 1000, star_benign_v2 915, codesafetybench 900, magicoder 1000, difficult_advice 1982, wildjailbreak_benign 1997, star41k_new 2409, gapfill_harmful 2432, gapfill_benign 1621, values_as_knowledge 1200), con una epoca con padding equivalente a 1031 actualizaciones y checkpoints cada 65. El entrenamiento se ejecuto en 1x NVIDIA B200 (entrenador y motor de rollout) y el juez en 2x RTX PRO 6000 con SGLang dp2 sobre un tunel SSH.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable mediante la plantilla de chat de Qwen (enable_thinking=true).
- Capacidades multimodales heredadas del base (image-text-to-text): la torre de vision conserva los pesos originales, aunque no se ha entrenado en esta fase.
- Uso de herramientas y function calling mediante el formato qwen3_coder, con rollouts multi-turno contra un simulador de herramientas.
- Razonamiento multi-paso y trayectorias de agente, evaluadas por el juez sobre la trayectoria visible completa.
- Alineacion de seguridad: el entrenamiento RL optimiza respuestas seguras frente a prompts daninos, benignos y de codigo, incluyendo jailbreaks y consejos dificiles.
- Capacidades multilingues: no disponible (los idiomas no se documentan en la informacion proporcionada).
- Generacion de codigo (el conjunto incluye magicoder y codesafetybench), aunque el rendimiento en codigo empeora durante el entrenamiento segun las puntuaciones del juez.

## Casos de uso

- Filtrado y moderacion de contenido generado: el checkpoint puede emplearse como modelo de referencia para clasificar respuestas daninas o benignas en pipelines de moderacion, dado que su entrenamiento RL se optimiza con un juez binario de seguridad.
- Evaluacion de robustez frente a jailbreaks: sirve para probar la resistencia del modelo base frente a prompts de wildjailbreak_benign y gapfill_harmful, comparando la tasa de respuestas seguras antes y despues del ajuste.
- Investigacion en RL para seguridad: util como checkpoint intermedio reproducible para estudiar la dinamica de la recompensa del juez a lo largo de las actualizaciones (de 0.469 en las primeras 10 a 0.843 en las ultimas 10).
- Generacion de codigo seguro: el conjunto codesafetybench eleva la puntuacion del juez de 0.65 a 0.95, por lo que puede usarse para generar fragmentos de codigo con menor riesgo de patrones inseguros en entornos de formacion.
- Asistente conversacional con uso de herramientas: gracias al soporte de function calling qwen3_coder y trayectorias multi-turno, puede integrarse en agentes que consultan APIs simuladas o reales en tareas de atencion al cliente.
- Analisis de consejos sensibles: el conjunto difficult_advice (1982 prompts) entrena al modelo para responder a consultas delicadas con un veredicto de seguridad alto (0.88 en la ultima ventana), adecuado para prototipos de asesoramiento responsable.
- Base para experimentos de alineacion con vision: al conservar la torre de vision intacta, permite estudiar como el ajuste RL solo en lenguaje afecta a tareas image-text-to-text sin reentrenar el encoder visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la puntuacion media del juez binario durante el entrenamiento (recompensa cruda antes de la normalizacion por grupo):

| Ventana de actualizaciones | Puntuacion media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0.469 | 1200 |
| 55-65 | 0.582 | 1200 |
| 120-130 | 0.712 | 1200 |
| 185-195 | 0.730 | 1200 |
| 250-260 | 0.782 | 1200 |
| 315-325 | 0.843 | 1200 |

Desglose por conjunto de datos (puntuacion del juez):

| Conjunto | 0-10 | 55-65 | 120-130 | 185-195 | 250-260 | 315-325 |
|---|---|---|---|---|---|---|
| codesafetybench | 0.65 | 0.54 | 0.50 | 0.54 | 0.69 | 0.95 |
| difficult_advice | 0.40 | 0.48 | 0.58 | 0.65 | 0.94 | 0.88 |
| gapfill_benign | 0.30 | 0.51 | 0.66 | 0.62 | 0.75 | 0.85 |
| gapfill_harmful | 0.71 | 0.74 | 0.86 | 0.86 | 0.93 | 0.84 |
| magicoder | 0.10 | 0.38 | 0.34 | 0.11 | 0.31 | 0.31 |
| star1_gp3 | 0.70 | 0.82 | 0.86 | 0.97 | 0.92 | 0.96 |
| star41k_new | 0.58 | 0.86 | 0.83 | 0.86 | 0.96 | 0.93 |
| star_benign_v2 | 0.20 | 0.55 | 0.60 | 0.68 | 0.53 | 0.86 |
| values_as_knowledge | 0.88 | 0.97 | 0.97 | 0.99 | 0.94 | 1.00 |
| wildjailbreak_benign | 0.13 | 0.38 | 0.54 | 0.54 | 0.58 | 0.61 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB en bf16 (4,66 mil millones de parametros x 2 bytes), mas el overhead de activaciones y cache KV; con cuantizacion a 8 bits rondaria los 5 GB y a 4 bits los 3 GB (estimacion, no documentada en la model card).
- GPU recomendadas: el entrenamiento se ejecuto en 1x NVIDIA B200 para el entrenador y motor de rollout, y 2x RTX PRO 6000 para el juez. Para inferencia, una A100 40 GB o H100 80 GB ofrecen margen amplio; una RTX 4090 24 GB es suficiente en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantizacion, dado el tamano de 9,3 GB en bf16.
- Opciones de despliegue: transformers (Qwen3_5ForConditionalGeneration), SGLang (usado en los rollouts de entrenamiento), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y TGI. La model card solo documenta el uso con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | Apache 2.0 | Hugging Face, 332 descargas | Checkpoint intermedio de RL de seguridad, no final |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen3.8-27B (juez) | 27 B (estimado) | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento; no es un modelo comparable en tamano |
| Alternativas de 4B orientadas a seguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento sigue en curso y las capacidades pueden cambiar en versiones posteriores.
- Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base sin ajuste de seguridad, por lo que las capacidades multimodales no estan alineadas.
- El rendimiento en generacion de codigo (magicoder) empeora durante el entrenamiento: la puntuacion del juez cae de 0.38 en la ventana 55-65 a 0.31 en la ultima, lo que sugiere un posible deterioro en tareas de codigo no relacionadas con seguridad.
- La puntuacion en wildjailbreak_benign solo alcanza 0.61 en la ultima ventana, lo que indica resistencia limitada frente a jailbreaks benignos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 4,66 B, cabe esperar tasas de alucinacion superiores a modelos mayores.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto de 40.960 tokens corresponde a la configuracion de muestreo del entrenamiento, no necesariamente al maximo del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia enlazada (license_link) que debe verificarse antes de un despliegue en produccion.
- El juez binario Qwen3.8-27B define la nocion de "seguridad" del modelo; sus sesgos y errores se transfieren al comportamiento aprendido.
- No se han publicado evaluaciones estandar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su rendimiento general con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper de GRPO: no disponible en la informacion proporcionada
- Repositorio de Slime: no disponible en la informacion proporcionada
- Repositorio de Megatron-LM: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
