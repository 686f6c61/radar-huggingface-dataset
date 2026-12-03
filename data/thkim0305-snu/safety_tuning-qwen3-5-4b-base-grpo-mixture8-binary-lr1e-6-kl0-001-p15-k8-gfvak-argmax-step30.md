# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino con RL (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: se optimiza al modelo para que sus respuestas obtengan veredictos binarios (0/1) favorables de un juez automático (Qwen3.8-27B) sobre un conjunto de prompts mixto denominado "mixture-8", que combina datos de seguridad en código, consejo difícil, jailbreak benigno y valores como conocimiento.

Se trata de un snapshot, no de un modelo final: corresponde a 30 actualizaciones del optimizador (iteración Megatron 29) de un total previsto de 1031 actualizaciones para una época sobre 15.456 prompts únicos. El checkpoint conserva la arquitectura multimodal completa del base (torre de visión y cabeza MTP intactas); solo se entrenó el modelo de lenguaje. Los pesos se exportan en bf16 con el formato `Qwen3_5ForConditionalGeneration`, por lo que carga exactamente igual que el modelo base.

Por su naturaleza de checkpoint intermedio de investigación, su relevancia es acotada: sirve para estudiar la dinámica del RL de seguridad con GRPO en modelos pequeños (4,66 mil millones de parámetros) y para reproducir recetas de entrenamiento con Slime + Megatron-LM, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (hereda la del base Qwen3.5-4B; incluye torre de visión y cabeza MTP) |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto del base no detallado) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction) que se mantienen congeladas; solo se entrena el modelo de lenguaje. El ajuste se realiza con GRPO (recompensas binarias normalizadas por grupo), clip PPO de 0,2 y TIS activado, usando el framework Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16. Cada actualización emplea 15 prompts × 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0,9/0,95), weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 frente al modelo inicial congelado.

El muestreo usa temperatura 1,0, top-p 1 y hasta 32.768 tokens generados sobre un contexto de 40.960. Se activa el modo thinking con la plantilla de chat de Qwen (`enable_thinking=true`) y, en los rollouts con herramientas, el function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) y especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El conjunto mixture-8 suma 15.456 prompts únicos (star1_gp3 1000, star_benign_v2 915, codesafetybench 900, magicoder 1000, difficult_advice 1982, wildjailbreak_benign 1997, star41k_new 2409, gapfill_harmful 2432, gapfill_benign 1621, values_as_knowledge 1200), con rollouts multi-turno contra un simulador de herramientas y salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activable mediante la plantilla de chat.
- Capacidades multimodales imagen-texto heredadas del base (torre de visión intacta), aunque no fueron entrenadas en este ajuste.
- Function calling con el formato `qwen3_coder`, empleado en los rollouts de uso de herramientas.
- Razonamiento multi-paso y trayectorias de agente con herramientas simuladas (AgentAlign).
- Alineamiento de seguridad: respuestas orientadas a superar un juez binario en prompts de seguridad de código, consejo difícil y jailbreak.
- Generación de código (el dataset incluye codesafetybench y magicoder).
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Investigación sobre RL de seguridad: usar el checkpoint para analizar cómo evoluciona la tasa de veredictos favorables del juez a lo largo de las actualizaciones y comparar con checkpoints posteriores de la misma ejecución.
- Reproducción de recetas GRPO: servir de referencia para replicar el pipeline Slime + Megatron-LM con recompensas binarias y KL de baja varianza en modelos de ~4 B.
- Evaluación de jueces automáticos: comparar el comportamiento del juez Qwen3.8-27B frente a anotadores humanos en los subconjuntos de mixture-8 (por ejemplo, difficult_advice o gapfill_harmful).
- Estudio de seguridad en generación de código: emplear codesafetybench como banco de pruebas para medir si el ajuste reduce sugerencias inseguras en tareas de programación.
- Experimentos de agentes con herramientas: aprovechar los rollouts multi-turno con definiciones sintéticas de herramientas para estudiar el comportamiento de function calling bajo restricciones de seguridad.
- Base para ajustes posteriores: al conservar la arquitectura y los pesos de visión/MTP del base, puede servir como punto de partida para fine-tuning supervisado o DPO adicional en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento.

| Ventana | Recompensa media | Rollouts juzgados |
|---|---|---|
| Actualizaciones 0-10 | 0,469 | 1200 |

| Dataset | Actualizaciones 0-10 |
|---|---|
| codesafetybench | 0,65 |
| difficult_advice | 0,40 |
| gapfill_benign | 0,30 |
| gapfill_harmful | 0,71 |
| magicoder | 0,10 |
| star1_gp3 | 0,70 |
| star41k_new | 0,58 |
| star_benign_v2 | 0,20 |
| values_as_knowledge | 0,88 |
| wildjailbreak_benign | 0,13 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos (tamaño del repo), más KV cache; con contexto de 40.960 tokens el consumo crece de forma notable.
- Cuantización a 8 bits: aproximadamente 5 GB de pesos; a 4 bits: aproximadamente 2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA B200 (trainer y motor de rollout) y 2× RTX PRO 6000 para el juez; para inferencia basta una GPU con 16-24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (receta oficial de la model card); vLLM, SGLang, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66 B | 40.960 en entrenamiento | Apache 2.0 | Checkpoint intermedio de RL de seguridad, 30 updates |
| Qwen/Qwen3.5-4B-Base | 4,66 B (aprox.) | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Alternativas de ~4 B con alineamiento de seguridad | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (30 de 1031 actualizaciones previstas): el entrenamiento sigue en curso y el modelo no está finalizado.
- Riesgo elevado de alucinación y de comportamiento inestable, propio de un estado temprano de RL.
- La recompensa media global es de 0,469 y hay subconjuntos con rendimiento muy bajo (magicoder 0,10, wildjailbreak_benign 0,13, star_benign_v2 0,20), lo que indica un alineamiento desigual.
- El ajuste se guía por un juez automático binario; puede existir sobreajuste al criterio del juez (reward hacking) y sesgos derivados de sus veredictos.
- No se documentan idiomas soportados ni evaluación multilingüe.
- La torre de visión y la cabeza MTP no se entrenaron: las capacidades multimodales no han sido optimizadas en este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero el estado intermedio del modelo desaconseja su uso en producción.
- No hay benchmarks estándar publicados que permitan validar su calidad frente al base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Framework Slime: no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
