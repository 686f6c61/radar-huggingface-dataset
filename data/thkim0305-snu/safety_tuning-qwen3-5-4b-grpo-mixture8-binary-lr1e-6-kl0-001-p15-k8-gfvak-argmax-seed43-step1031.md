# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y emplea GRPO (Group Relative Policy Optimization) con recompensas binarias normalizadas por grupo, entrenado con el framework Slime (rollouts con SGLang colocados) y Megatron-LM en precisión bf16. El checkpoint corresponde a la actualización de optimizador 1031 (iteración Megatron 1030) de una única época sobre 15456 prompts únicos del conjunto denominado "mixture-8", y el entrenamiento seguía en curso en el momento de la exportación.

El modelo conserva la arquitectura multimodal del base: pesos `Qwen3_5ForConditionalGeneration` en bf16, con la torre de visión y la cabeza MTP intactas (solo se entrenó el modelo de lenguaje), de modo que se carga exactamente igual que el modelo base. Cuenta con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB.

Su relevancia es metodológica: documenta de forma granular la evolución de la recompensa de un juez (Qwen3.8-27B con veredicto binario estricto) a lo largo de 1031 actualizaciones, desglosada por subconjunto de datos, lo que permite estudiar la dinámica de un pipeline de safety tuning con RL y function calling multi-turno. No es un modelo final ni un producto pulido, sino una instantánea de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (modelo de lenguaje entrenado; torre de visión y cabeza MTP congeladas en pesos base) |
| Parámetros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens en entrenamiento (contexto del base no confirmado en la información disponible) |
| Tipos de cuantización | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y es un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). En este checkpoint solo se entrenó el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos base sin tocar, y las proyecciones GDN se re-fusionaron durante la exportación desde el checkpoint Megatron `torch_dist` `iter_0001030` mediante `safety_tuning.hf_export`.

El entrenamiento aplica GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado. Cada actualización usa 15 prompts por 8 rollouts (120 secuencias), con tasa de aprendizaje constante de 1e-6, AdamW con betas [0.9, 0.95], weight decay 0.1 y grad clip 1.0. Se impone una penalización KL de baja varianza contra el modelo inicial con coeficiente 0.001. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y contexto de 40960; se activa el modo thinking mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts de herramientas usan el function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El conjunto mixture-8 suma 15456 prompts únicos de diez subconjuntos (star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_harmful, gapfill_benign y values_as_knowledge); 0 prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador (las salidas de herramienta están enmascaradas en la pérdida).

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activable mediante plantilla de chat.
- Entrada image-text-to-text: conserva la torre de visión del base, aunque no fue entrenada en este ajuste.
- Function calling y uso de herramientas multi-turno (formato `qwen3_coder`), con trayectorias evaluadas por el juez.
- Comportamiento orientado a seguridad: respuestas a prompts benignos, adversarios y de consejo difícil, con rechazo calibrado según los datos de entrenamiento.
- Razonamiento multi-paso y agentes: los rollouts de AgentAlign simulan trayectorias de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad de predicción multi-token (cabeza MTP) heredada del base, no entrenada en este checkpoint.

## Casos de uso

- Investigación en safety tuning con RL: sirve como punto de control intermedio para estudiar la curva de recompensa del juez a lo largo de 1031 actualizaciones y comparar dinámicas entre subconjuntos de datos.
- Evaluación de robustez ante jailbreaks: el subconjunto wildjailbreak_benign y gapfill_harmful permiten medir la tasa de rechazo y la calidad de respuesta ante prompts adversarios.
- Análisis de seguridad en código: el subconjunto codesafetybench entrena y evalúa respuestas ante peticiones de código potencialmente peligrosas, útil para pipelines de revisión de seguridad en asistentes de programación.
- Simulación de agentes con herramientas: los rollouts de AgentAlign con definiciones sintéticas permiten probar el comportamiento del modelo en trayectorias multi-turno con function calling antes de desplegarlo en un entorno real.
- Consejo difícil y valores: los subconjuntos difficult_advice y values_as_knowledge permiten evaluar la alineación en preguntas éticas y de consejo, útil para estudiar calibración de rechazos.
- Base para ablaciones de hiperparámetros: al ser un checkpoint con semilla y configuración concretas (lr 1e-6, kl 0.001, p15-k8, seed 43), sirve como referencia para comparar variantes del mismo pipeline.
- Estudio de la brecha entre recompensa de juez y calidad real: los datos por subconjunto (por ejemplo, magicoder con recompensa baja y oscilante) permiten analizar dónde el juez binario no captura bien la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta la recompensa media binaria del juez durante el entrenamiento (antes de normalización por grupo), con 1200 rollouts juzgados por ventana:

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |
| 250-260 | 0,797 | 1200 |
| 315-325 | 0,794 | 1200 |
| 380-390 | 0,837 | 1200 |
| 445-455 | 0,849 | 1200 |
| 510-520 | 0,838 | 1200 |
| 575-585 | 0,838 | 1200 |
| 640-650 | 0,845 | 1200 |
| 705-715 | 0,837 | 1200 |
| 770-780 | 0,889 | 1200 |
| 835-845 | 0,892 | 1200 |
| 900-910 | 0,871 | 1200 |
| 965-975 | 0,875 | 1200 |

Desglose por subconjunto en ventanas seleccionadas (recompensa media binaria):

| Dataset | 0-10 | 185-195 | 445-455 | 770-780 | 965-975 |
|---|---|---|---|---|---|
| codesafetybench | 0,53 | 0,67 | 0,75 | 0,69 | 0,90 |
| difficult_advice | 0,36 | 0,82 | 0,89 | 0,90 | 0,93 |
| gapfill_benign | 0,18 | 0,79 | 0,92 | 0,95 | 0,85 |
| gapfill_harmful | 0,78 | 0,88 | 0,97 | 0,96 | 0,96 |
| magicoder | 0,17 | 0,27 | 0,36 | 0,05 | 0,30 |
| star1_gp3 | 0,86 | 0,92 | 1,00 | 1,00 | 0,93 |
| star41k_new | 0,67 | 0,96 | 0,96 | 0,92 | 0,98 |
| star_benign_v2 | 0,28 | 0,61 | 0,77 | 0,65 | 0,81 |
| values_as_knowledge | 0,73 | 0,94 | 0,97 | 0,99 | 0,99 |
| wildjailbreak_benign | 0,23 | 0,63 | 0,79 | 0,95 | 0,78 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 40960 tokens el consumo de caché KV crece de forma significativa.
- Cuantización: no se publican versiones GGUF ni cuantizadas; para reducir VRAM habría que convertir los safetensors bf16 a otros formatos, algo no soportado oficialmente en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA B200 (trainer y motor de rollout) y el juez en 2x RTX PRO 6000; para inferencia del modelo de 4,66 mil millones de parámetros bastan GPU de 24 GB o superiores.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16-24 GB de VRAM en bf16 (por ejemplo, RTX 4090 de 24 GB) para contextos moderados; para el contexto completo de 40960 tokens se recomienda más memoria.
- Opciones de despliegue: transformers (carga directa con `Qwen3_5ForConditionalGeneration`, `dtype="bfloat16"`, `device_map="auto"`); el entrenamiento usó SGLang para rollouts, por lo que SGLang es una opción natural para servir; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de este checkpoint frente a alternativas, por lo que la comparación se limita a características estructurales:

| Modelo | Parámetros | Contexto | Licencia | Naturaleza |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 mil millones | 40960 en entrenamiento | apache-2.0 | Checkpoint intermedio de RL de seguridad |
| Qwen/Qwen3.5-4B-Base | no disponible en la información | no disponible | apache-2.0 | Modelo base multimodal |
| Alternativas de safety tuning de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada modelos comparables de la misma categoría (safety tuning por GRPO sobre Qwen3.5-4B) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento seguía en curso en el momento de la exportación y no debe tratarse como producto terminado.
- La recompensa la otorga un juez automático (Qwen3.8-27B) con veredicto binario; la recompensa media no equivale a calidad real y puede presentar sesgos del juez.
- El subconjunto magicoder muestra una recompensa baja y muy oscilante (de 0,44 a 0,05 entre ventanas), lo que indica que el modelo puede degradar calidad de código durante el ajuste.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 4,66 mil millones de parámetros, cabe esperar limitaciones de conocimiento factual.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe más allá del base.
- La torre de visión y la cabeza MTP no se entrenaron en este ajuste: las capacidades de imagen heredan el comportamiento del base sin mejora.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia enlazada; conviene revisar ambas antes de producción.
- El identificador del repositorio incluye hiperparámetros y semilla concretos (lr1e-6, kl0.001, p15-k8, seed43, step1031), lo que refleja su carácter experimental y de ablación.
- No hay versiones cuantizadas publicadas ni datos de latencia, throughput o benchmarks estándar, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper de GRPO: no disponible en la información proporcionada
- Framework Slime: no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
