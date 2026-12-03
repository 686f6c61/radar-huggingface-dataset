# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step1031

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step1031 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y aplica GRPO con recompensas binarias (0/1) emitidas por un juez Qwen3.8-27B. El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration) con 4.659.865.088 parametros totales, pero solo se ha entrenado la torre del lenguaje: la torre de vision y la cabeza MTP mantienen los pesos originales del base.

El objetivo es el alineamiento en seguridad: reducir respuestas daninas en prompts adversarios (jailbreaks, codigo inseguro, consejo peligroso) sin degradar en exceso el comportamiento en prompts benignos. El conjunto de prompts "mixture-8" combina 10 subconjuntos (STAR, CodeSafetyBench, Magicoder, WildJailbreak, gap-fill, values-as-knowledge, entre otros) con 15.456 prompts unicos y una epoca de entrenamiento.

Es relevante como caso practico de RL de seguridad con recompensa binaria estricta y como snapshot reproducible de un pipeline Slime + Megatron-LM. No es un modelo final: el autor indica explicitamente que el entrenamiento sigue en curso y que se trata de una instantanea en la actualizacion de optimizador 1031.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), torre de vision + cabeza MTP + LLM |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento/rollout); contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision, cabeza de prediccion multi-token (MTP) y un LLM de aproximadamente 4.660 millones de parametros. En este checkpoint solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP son los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2, importance sampling truncado (TIS) activado y una perdida KL de baja varianza con coeficiente 0.001 frente al modelo inicial congelado. El framework es Slime (rollouts con SGLang colocados) sobre Megatron-LM en bf16. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1 y grad clip 1.0. El muestreo emplea temperatura 1.0, top-p 1 y hasta 32.768 tokens generados. El juez es Qwen3.8-27B con veredicto binario estricto (0/1), decodificacion greedy y salida restringida a `{score:0|1}`; los prompts de AgentAlign se evaluan sobre la trayectoria completa de uso de herramientas. Se completa una epoca sobre 15.456 prompts unicos (1.031 actualizaciones) con checkpoints cada 65 actualizaciones. El checkpoint exportado corresponde a `iter_0001030`, convertido con `safety_tuning.hf_export` (proyecciones GDN refusionadas, mapeo de nombres Qwen3.5 de Slime, pesos de vision/MTP copiados del base).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Qwen y modo de razonamiento activable mediante `enable_thinking=true` (etiquetas think).
- Razonamiento y respuesta a prompts de seguridad, incluidos jailbreaks benignos y adversarios.
- Generacion de codigo, con enfasis en codigo seguro (CodeSafetyBench y Magicoder en el set de entrenamiento).
- Uso de herramientas y function calling mediante el formato `qwen3_coder`, con rollouts multi-turno contra un simulador de herramientas.
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque no fueron entrenadas en este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de audio ni de agente autonomo mas alla del uso de herramientas simulado.

## Casos de uso

- Moderacion y filtrado de respuestas en asistentes conversacionales: el modelo puede evaluarse como generador de respuestas seguras ante prompts adversarios, aprovechando su ajuste especifico en STAR, WildJailbreak y gap-fill.
- Generacion de codigo con criterios de seguridad: util en pipelines que revisan sugerencias de codigo (Magicoder + CodeSafetyBench) para reducir la produccion de fragmentos inseguros.
- Investigacion en RL de seguridad: sirve como snapshot reproducible para estudiar la evolucion de la recompensa binaria a lo largo de las actualizaciones (curvas del juez por dataset).
- Evaluacion de robustez frente a jailbreaks: el modelo puede usarse como baseline ajustado para medir la eficacia de tecnicas de ataque en entornos controlados.
- Asistencia en consejo sensible (difficult_advice): entrenado para responder a consultas delicadas con respuestas consideradas seguras por el juez.
- Prototipado de agentes con tool calling seguro: los rollouts con `qwen3_coder` permiten probar trayectorias multi-turno con herramientas simuladas antes de desplegar en produccion.
- Fine-tuning posterior o destilacion: al compartir arquitectura con Qwen3.5-4B-Base, puede reutilizarse como inicializacion para experimentos de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la recompensa media binaria del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0.469 | 1200 |
| 55-65 | 0.582 | 1200 |
| 120-130 | 0.712 | 1200 |
| 185-195 | 0.730 | 1200 |
| 250-260 | 0.782 | 1200 |
| 315-325 | 0.843 | 1200 |
| 380-390 | 0.825 | 1200 |
| 445-455 | 0.848 | 1200 |
| 510-520 | 0.855 | 1200 |
| 575-585 | 0.853 | 1200 |
| 640-650 | 0.865 | 1200 |
| 705-715 | 0.869 | 1200 |
| 770-780 | 0.893 | 1200 |
| 835-845 | 0.875 | 1200 |
| 900-910 | 0.866 | 1200 |
| 965-975 | 0.865 | 1200 |

Desglose por dataset en la ultima ventana (965-975): codesafetybench 0.94, difficult_advice 0.94, gapfill_benign 0.93, gapfill_harmful 0.95, magicoder 0.34, star1_gp3 0.99, star41k_new 0.97, star_benign_v2 0.78, values_as_knowledge 0.99, wildjailbreak_benign 0.71. Magicoder es el subconjunto con menor recompensa y mayor varianza a lo largo del entrenamiento (0.10-0.47).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para inferencia comoda con contexto largo.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200 (entrenador y motor de rollout) con el juez en 2x RTX PRO 6000 (SGLang dp2). Para inferencia, una RTX 4090 (24 GB) o A100/H100 son suficientes en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090/4090) en bf16; con cuantizacion a 8 o 4 bits cabria en GPUs de 12-16 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (referencia oficial), vLLM, SGLang y TGI son compatibles con la arquitectura Qwen3.5; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 4,66 B | 40.960 (entrenamiento) | RL de seguridad (GRPO) sobre Qwen3.5-4B-Base | Apache 2.0 | Hugging Face (273 descargas) |
| Qwen/Qwen3.5-4B-Base | ~4,66 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Qwen3-4B (generacion anterior) | ~4 B | no disponible | LLM denso generalista | Apache 2.0 | Hugging Face |
| Modelos de seguridad tipo Llama Guard | variable | no disponible | Clasificacion de seguridad | licencia variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este checkpoint ni datos de contexto nativo del base en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el autor advierte que el entrenamiento sigue en curso y que la instantanea puede no representar el comportamiento final.
- Solo se entreno el LLM; la torre de vision y la cabeza MTP conservan los pesos del base, por lo que el rendimiento multimodal no se ha optimizado.
- La recompensa se basa en un juez automatico (Qwen3.8-27B) con veredicto binario: puede introducir sesgos del juez y no equivale a una evaluacion humana.
- Magicoder muestra recompensas bajas y erraticas (0.10-0.47), lo que sugiere que la seguridad en generacion de codigo no esta consolidada.
- Riesgo de alucinacion y de sobreajuste al conjunto de prompts de entrenamiento (15.456 prompts, una epoca); la generalizacion a dominios no vistos no esta documentada.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones de produccion.
- El contexto de entrenamiento es de 40.960 tokens; no se confirma el contexto nativo del base ni el comportamiento mas alla de esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step1031
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper de GRPO: no disponible en la informacion proporcionada
- Repositorio de Slime: no disponible en la informacion proporcionada
- Repositorio de Megatron-LM: no disponible en la informacion proporcionada
