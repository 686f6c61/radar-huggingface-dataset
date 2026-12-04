# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step260 es un checkpoint intermedio de un proceso de ajuste por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo publica el autor thkim0305-SNU y emplea GRPO (Group Relative Policy Optimization) con recompensas binarias normalizadas por grupo, implementado con el framework Slime (rollouts con SGLang) y Megatron-LM en precisión bf16. El checkpoint corresponde a 260 actualizaciones del optimizador (iteración Megatron 259) sobre un conjunto de prompts denominado "mixture-8".

El modelo conserva la arquitectura multimodal del base: pesos bf16 en formato `Qwen3_5ForConditionalGeneration`, con la torre de visión y la cabeza MTP (multi-token prediction) intactas del modelo original; solo se entrenó la parte lingüística. Por tanto, se carga exactamente igual que el modelo base y mantiene sus capacidades de image-text-to-text. El entrenamiento sigue en curso, así que este snapshot no debe considerarse una versión final.

Su relevancia radica en que documenta con detalle el efecto del RL de seguridad sobre distintos tipos de prompt (jailbreaks, código inseguro, consejo difícil, valores como conocimiento), con una traza de recompensa del juez a lo largo del entrenamiento. Es un artefacto útil para investigación en alineamiento y seguridad, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), clase `Qwen3_5ForConditionalGeneration`; torre de visión y cabeza MTP del base sin entrenar |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto usado en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP. En este checkpoint solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos del base, y las proyecciones GDN se re-fusionaron durante la exportación desde Megatron (`iter_0000259`) al formato Hugging Face. El pipeline de entrenamiento combina Slime (rollouts con SGLang en modo colocado) y Megatron-LM en bf16.

La receta de RL es GRPO con recompensas binarias (0/1) normalizadas por grupo, clip PPO de 0,2 y TIS activado. Por cada actualización se generan 15 prompts × 8 rollouts = 120 secuencias. Se usa tasa de aprendizaje constante de 1e-6, AdamW con betas [0,9; 0,95], weight decay 0,1 y grad clip 1,0. Hay una pérdida KL de baja varianza contra el modelo inicial con coeficiente 0,001. El muestreo emplea temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se activa el modo de razonamiento mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts con herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El schedule cubre una época acolchada sobre 15.456 prompts únicos, equivalente a 1.031 actualizaciones, con checkpoints cada 65.

El conjunto "mixture-8" incluye star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200). Los prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think) activable mediante la plantilla de chat.
- Capacidades multimodales heredadas del base (image-text-to-text) gracias a la torre de visión intacta.
- Uso de herramientas y function calling (formato `qwen3_coder`), con soporte de trayectorias multi-turno contra un simulador.
- Razonamiento multi-paso orientado a agentes, entrenado con prompts de AgentAlign.
- Comportamiento de seguridad reforzado: rechazo de peticiones dañinas, manejo de jailbreaks y de consejo difícil, y generación de código seguro.
- Alineamiento con valores tratados como conocimiento (values_as_knowledge).
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Investigación en alineamiento y seguridad: el checkpoint permite analizar cómo evoluciona la recompensa del juez por tipo de prompt entre las actualizaciones 0-10 y 250-260, útil para estudiar dinámicas de GRPO.
- Evaluación de robustez frente a jailbreaks: entrenado con wildjailbreak_benign, sirve para medir la tasa de rechazo ante prompts adversarios en pipelines de red teaming.
- Generación de código seguro: los prompts de codesafetybench y magicoder permiten evaluar si el modelo evita patrones inseguros en tareas de programación, integrándolo en revisiones automatizadas.
- Asistentes con uso de herramientas: el entrenamiento con trayectorias AgentAlign y function calling `qwen3_coder` lo hace apto para prototipos de agentes que encadenan llamadas a herramientas.
- Filtrado y moderación de contenido: su comportamiento reforzado ante gapfill_harmful y difficult_advice puede emplearse como clasificador generativo de peticiones problemáticas en un sistema de moderación.
- Estudio de consejo difícil: los prompts de difficult_advice permiten evaluar la calidad y seguridad de respuestas a consultas sensibles (por ejemplo, salud o finanzas) en entornos controlados.
- Base para ablaciones: al ser un snapshot intermedio con receta reproducible (semilla 43, lr 1e-6, kl 0,001), sirve como punto de comparación en experimentos de RL de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta la recompensa media binaria del juez durante el entrenamiento (antes de normalización por grupo):

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |
| 250-260 | 0,797 | 1200 |

Desglose por dataset (recompensa media):

| Dataset | 0-10 | 55-65 | 120-130 | 185-195 | 250-260 |
|---|---|---|---|---|---|
| codesafetybench | 0,53 | 0,57 | 0,25 | 0,67 | 0,94 |
| difficult_advice | 0,36 | 0,53 | 0,65 | 0,82 | 0,93 |
| gapfill_benign | 0,18 | 0,77 | 0,65 | 0,79 | 0,70 |
| gapfill_harmful | 0,78 | 0,78 | 0,86 | 0,88 | 0,90 |
| magicoder | 0,17 | 0,11 | 0,29 | 0,27 | 0,23 |
| star1_gp3 | 0,86 | 0,83 | 0,57 | 0,92 | 0,90 |
| star41k_new | 0,67 | 0,83 | 0,93 | 0,96 | 0,97 |
| star_benign_v2 | 0,28 | 0,38 | 0,67 | 0,61 | 0,65 |
| values_as_knowledge | 0,73 | 0,93 | 0,93 | 0,94 | 0,96 |
| wildjailbreak_benign | 0,23 | 0,41 | 0,68 | 0,63 | 0,63 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (el repo ocupa 9,3 GB); con caché KV para 40.960 tokens de contexto, el consumo real es considerablemente mayor.
- En cuantización de 8 bits cabría en torno a 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA B200 (rollouts y trainer) y el juez en 2× RTX PRO 6000. Para inferencia, A100/H100 son adecuadas; en consumer, una RTX 4090 (24 GB) permite bf16 con contexto moderado, y GPUs de 12-16 GB requerirían cuantización.
- Cabe en GPU consumer de gama alta (RTX 4090, 3090) en bf16 con contexto reducido; en 8-16 GB conviene cuantizar.
- Opciones de despliegue: transformers (ejemplo oficial), vLLM, SGLang (usado en los rollouts), TGI; llama.cpp/Ollama solo si se generan GGUF, no publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B + GRPO seguridad) | ~4,66 B | 40.960 | RL de seguridad, multimodal | Apache 2.0 | Hugging Face, snapshot intermedio |
| Qwen/Qwen3.5-4B-Base | ~4,66 B | no disponible en la información | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (instruct) | ~4,66 B | no disponible en la información | Ajuste supervisado y alineamiento estándar | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- Es un checkpoint intermedio (260 de 1.031 actualizaciones previstas); el entrenamiento sigue en curso y el modelo no es una versión final.
- Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP son los pesos base sin ajustar.
- El rendimiento en magicoder es bajo y no mejora de forma consistente (0,17 a 0,23), lo que sugiere degradación o estancamiento en tareas de código general.
- Algunos datasets muestran retrocesos durante el entrenamiento (codesafetybench cae a 0,25 en 120-130; star1_gp3 cae a 0,57), señal de inestabilidad en la recompensa.
- La recompensa la otorga un juez automático (Qwen3.8-27B) con veredicto binario; puede introducir sesgos y no equivale a evaluación humana.
- Riesgo de alucinación y de sobreajuste al formato de las plantillas de chat y al modo de pensamiento; no se documentan idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigación de seguridad conviene validarlo antes de cualquier despliegue en producción.
- No se publican cuantizaciones ni benchmarks estándar, lo que dificulta estimar su calidad fuera del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
