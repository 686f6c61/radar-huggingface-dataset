# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. Se trata de la actualización número 390 de un entrenamiento que, según la model card, sigue en curso: el modelo no debe considerarse una versión final, sino una instantánea del estado del entrenamiento en ese punto. El objetivo del ajuste es mejorar el comportamiento del modelo ante prompts dañinos, benignos y ambiguos, así como en trayectorias de uso de herramientas.

El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration, con torre de visión y cabeza MTP intactas) y solo se ha entrenado la parte lingüística. El entrenamiento emplea GRPO con recompensas binarias juzgadas por un modelo juez (Qwen3.8-27B), sobre un conjunto de prompts denominado mixture-8 que combina datos de seguridad en código, consejo difícil, jailbreak benigno y valores como conocimiento, entre otros.

Su relevancia es doble: por un lado, documenta con detalle una receta de RL para seguridad (GRPO, KL bajo, juez binario estricto, rollouts multi-turno con herramientas); por otro, su carácter de checkpoint intermedio lo hace útil para estudiar la evolución de las recompensas durante el entrenamiento, pero arriesgado para uso en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |
| Modelo base | Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a) |
| Etapa de entrenamiento | 390 actualizaciones de optimizador (iteración Megatron 389) |
| Tamaño del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base mediante `Qwen3_5ForConditionalGeneration`. Los pesos se exportaron desde un checkpoint Megatron en formato torch_dist, con las proyecciones GDN refusionadas y el mapeo de nombres de Slime aplicado.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualización emplea 15 prompts × 8 rollouts = 120 secuencias, con tasa de aprendizaje constante de 1e-6, AdamW (betas 0,9 y 0,95), weight decay 0,1 y grad clip 1,0. Se aplica una pérdida KL de baja varianza contra el modelo inicial con coeficiente 0,001. El muestreo usa temperatura 1,0, top-p 1 y hasta 32.768 tokens generados. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1), ejecutado en modo greedy y con salida restringida a `{score:0|1}`; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El conjunto mixture-8 incluye 15.456 prompts únicos (star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_harmful, gapfill_benign y values_as_knowledge), con un epoch planificado de 1.031 actualizaciones y checkpoints cada 65.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante etiquetas think (`enable_thinking=true`).
- Razonamiento multi-paso y uso de herramientas: los rollouts de AgentAlign emplean definiciones sintéticas de herramientas y function calling con el formato `qwen3_coder`.
- Capacidades multimodales heredadas del base (image-text-to-text), aunque la torre de visión no se ha entrenado en este ajuste.
- Comportamiento reforzado ante prompts de seguridad: rechazo de contenido dañino, respuesta a prompts benignos y manejo de jailbreaks benignos.
- Evaluación de consejo difícil y valores como conocimiento, orientada a respuestas matizadas en dilemas éticos.
- Generación y revisión de código con foco en seguridad (codesafetybench, magicoder).
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Estudio de dinámicas de RL para seguridad: el checkpoint permite analizar la evolución de la recompensa media por dataset a lo largo de las actualizaciones (de 0,469 en las primeras 10 a 0,825 en las últimas), útil para investigación sobre estabilidad de GRPO.
- Filtrado y moderación de código generado: entrenado con codesafetybench y magicoder, puede emplearse como componente de revisión de sugerencias de código en pipelines de CI/CD, aunque requiere validación adicional por su carácter intermedio.
- Asistente conversacional con modo de razonamiento: gracias al contexto de 40.960 tokens y a las etiquetas think, puede gestionar conversaciones multi-turno con cadenas de razonamiento explícitas en entornos de prototipado.
- Simulación de agentes con herramientas: el soporte de function calling en formato `qwen3_coder` permite construir prototipos de agentes que encadenan llamadas a herramientas, con la salvedad de que el ajuste se hizo contra un simulador.
- Evaluación de robustez frente a jailbreaks: útil para medir la resistencia del modelo ante wildjailbreak_benign y prompts adversarios en tareas de red teaming interno.
- Investigación sobre alineación y valores: el dataset values_as_knowledge (recompensa cercana a 1,00 en las últimas ventanas) lo hace adecuado para estudiar cómo el RL moldea respuestas éticas.
- Base para ajuste posterior: al conservar la arquitectura completa y los pesos de visión, puede servir como punto de partida para fine-tuning específico de dominio con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana (actualizaciones) | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1200 |
| 55-65 | 0,582 | 1200 |
| 120-130 | 0,712 | 1200 |
| 185-195 | 0,730 | 1200 |
| 250-260 | 0,782 | 1200 |
| 315-325 | 0,843 | 1200 |
| 380-390 | 0,825 | 1200 |

Desglose por dataset en las ventanas inicial y final:

| Dataset | Updates 0-10 | Updates 380-390 |
|---|---|---|
| codesafetybench | 0,65 | 0,67 |
| difficult_advice | 0,40 | 0,92 |
| gapfill_benign | 0,30 | 0,79 |
| gapfill_harmful | 0,71 | 0,88 |
| magicoder | 0,10 | 0,20 |
| star1_gp3 | 0,70 | 0,95 |
| star41k_new | 0,58 | 0,97 |
| star_benign_v2 | 0,20 | 0,65 |
| values_as_knowledge | 0,88 | 0,98 |
| wildjailbreak_benign | 0,13 | 0,67 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más memoria para el contexto (hasta 40.960 tokens) y caché KV; en la práctica, entre 16 y 24 GB para inferencia cómoda con contexto largo.
- Cuantización: no se documentan versiones GGUF ni AWQ en el repositorio; sería necesario generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100, B200 o RTX PRO 6000 para entrenamiento y evaluación; para inferencia, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más si se reduce el contexto o se cuantiza.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM y SGLang (usado en los rollouts del entrenamiento); llama.cpp y Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se ejecutó en 1× NVIDIA B200 con el juez en 2× RTX PRO 6000 vía SGLang dp2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | Apache 2.0 | Checkpoint intermedio de RL de seguridad |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Alternativas de seguridad de 4B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de seguridad del mismo tamaño con los que comparar parámetros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento seguía en curso en el momento de la exportación (actualización 390 de 1.031 planificadas).
- La recompensa media bajó ligeramente en la última ventana (0,825 frente a 0,843 en la anterior), lo que sugiere posible inestabilidad o sobreajuste al juez.
- El rendimiento en magicoder es muy bajo (0,20 en la última ventana) y en codesafetybench cayó de 0,95 a 0,67 entre las ventanas 315-325 y 380-390, lo que indica un comportamiento errático en tareas de código.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; al ser un ajuste por RL con juez binario, puede optimizar hacia el juez sin garantizar corrección factual.
- Sesgos: no se documentan análisis de sesgo; el conjunto de datos incluye prompts de consejo difícil y valores, pero no se reporta su composición demográfica o cultural.
- Idiomas soportados: no disponibles; el base Qwen3.5 es multilingüe, pero el ajuste se realizó sobre prompts cuya composición lingüística no se detalla.
- La torre de visión y la cabeza MTP no se entrenaron, por lo que las capacidades multimodales no se han reforzado en este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint intermedio se recomienda evaluación exhaustiva antes de producción.
- El juez es un modelo Qwen3.8-27B con veredicto binario estricto; las recompensas reportadas reflejan la opinión de ese juez, no una evaluación humana independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Framework Slime: no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
