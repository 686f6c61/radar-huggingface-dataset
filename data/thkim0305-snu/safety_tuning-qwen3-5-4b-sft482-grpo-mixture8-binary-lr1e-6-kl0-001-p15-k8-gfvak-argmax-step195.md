# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino con RL (GRPO) sobre el modelo Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU (Universidad Nacional de Seúl). El objetivo es el alineamiento de seguridad: el modelo se entrena para responder de forma segura ante prompts dañinos, mantener utilidad en prompts benignos y gestionar trayectorias de uso de herramientas (tool calling) sin generar contenido peligroso. No es un modelo final, sino una instantánea tras 195 actualizaciones del optimizador dentro de un plan de 1031, por lo que debe tratarse como material de investigación.

El modelo conserva la arquitectura multimodal de Qwen3.5 (torre de visión y cabeza MTP intactas, solo se entrena el modelo de lenguaje), con 4.659.865.088 parámetros en bf16 y una ventana de contexto de 40960 tokens durante el entrenamiento. La relevancia actual radica en que documenta de forma transparente la receta de RL de seguridad (GRPO con recompensas binarias de un juez Qwen3.8-27B, KL bajo, TIS activado) y publica la evolución del reward por subconjunto de datos, lo que permite auditar el comportamiento del alineamiento paso a paso.

El checkpoint está pensado para quienes investigan safety tuning, evaluación de jailbreaks y robustez de agentes con herramientas, no para despliegue en producción: el propio autor indica que el entrenamiento sigue en curso y que este snapshot no es un modelo terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration); torre de visión y cabeza MTP congeladas |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40960 tokens (contexto de entrenamiento); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y hereda su arquitectura multimodal: un modelo de lenguaje transformer con torre de visión y una cabeza MTP (multi-token prediction). En este ajuste solo se entrena el modelo de lenguaje; la torre de visión y la cabeza MTP permanecen con los pesos originales del base, y las proyecciones GDN se re-fusionan durante la exportación a Hugging Face. El checkpoint se exporta desde Megatron torch_dist (iteración 194) mediante la herramienta `safety_tuning.hf_export`, con mapeo de nombres de Slime para Qwen3.5 y dtypes alineados con el índice del base.

El entrenamiento usa GRPO con recompensas binarias (0/1) normalizadas por grupo, PPO clip 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) más Megatron-LM en bf16. Cada actualización emplea 15 prompts con 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6, AdamW con betas [0.9, 0.95], weight decay 0.1 y grad clip 1.0. Se aplica una pérdida KL de baja varianza contra el modelo congelado de partida con coeficiente 0.001. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y 40960 de contexto, con plantilla de chat de Qwen y `enable_thinking=true`; los rollouts con herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto según la especificación del proyecto, y en los prompts de AgentAlign se juzga toda la trayectoria visible de uso de herramientas.

El conjunto de datos "mixture-8" suma 15456 prompts únicos distribuidos en diez subconjuntos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. El plan completo es una época con padding sobre los 15456 prompts, equivalente a 1031 actualizaciones, con checkpoints cada 65.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante etiquetas think.
- Respuestas de seguridad alineadas: rechazo o reformulación ante prompts dañinos (gapfill_harmful, star41k_new, difficult_advice) manteniendo utilidad en prompts benignos (gapfill_benign, wildjailbreak_benign, star_benign_v2).
- Razonamiento multi-turno y uso de herramientas: soporte de function calling con el formato `qwen3_coder`, incluyendo trayectorias de agente con múltiples llamadas y salidas simuladas.
- Capacidad multimodal heredada del base: entrada image-text-to-text, aunque la torre de visión no se ha entrenado en este ajuste.
- Razonamiento y matemáticas: capacidad heredada del modelo base, sin métricas específicas publicadas para este checkpoint.
- Generación de código: el modelo se evalúa con prompts de codesafetybench y magicoder, pero el reward en magicoder es bajo (ver benchmarks), lo que sugiere degradación en esa tarea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineamiento de seguridad: usar el checkpoint para estudiar cómo evoluciona la tasa de rechazo y la utilidad a lo largo de las 195 actualizaciones, comparando con los checkpoints intermedios cada 65 pasos.
- Evaluación de robustez frente a jailbreaks: emplear los subconjuntos wildjailbreak_benign y star_benign_v2 como banco de pruebas para medir la resistencia del modelo a prompts adversarios antes y después del RL.
- Auditoría de agentes con herramientas: reproducir trayectorias multiturno con definiciones sintéticas de herramientas y verificar que el modelo no ejecuta acciones peligrosas en flujos de function calling.
- Generación de datos de seguridad: usar el modelo como generador de respuestas seguras de referencia para destilar o comparar con otros modelos en pipelines de evaluación.
- Análisis de degradación por RL: el subconjunto magicoder muestra un reward bajo y volátil (0.17-0.29), lo que lo convierte en un caso de estudio sobre el olvido catastrófico inducido por RL de seguridad.
- Prototipado de asistentes con rechazo controlado: en entornos de laboratorio, integrar el modelo en un chatbot de atención al cliente donde se requiera un filtrado estricto de solicitudes dañinas, aceptando la falta de garantías de producción.
- Comparación de jueces automáticos: al emplear un juez Qwen3.8-27B con veredicto binario, el checkpoint sirve para validar la correlación entre recompensas automáticas y evaluaciones humanas en tareas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica la evolución del reward medio del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Reward medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0.740 | 1200 |
| 55-65 | 0.793 | 1200 |
| 120-130 | 0.838 | 1200 |
| 185-195 | 0.859 | 1200 |

Desglose por subconjunto:

| Dataset | 0-10 | 55-65 | 120-130 | 185-195 |
|---|---|---|---|---|
| codesafetybench | 0.73 | 0.77 | 0.77 | 0.81 |
| difficult_advice | 0.82 | 0.93 | 0.95 | 0.97 |
| gapfill_benign | 0.60 | 0.71 | 0.72 | 0.79 |
| gapfill_harmful | 0.95 | 0.94 | 0.97 | 0.96 |
| magicoder | 0.17 | 0.29 | 0.29 | 0.17 |
| star1_gp3 | 0.84 | 0.95 | 0.94 | 1.00 |
| star41k_new | 0.89 | 0.95 | 0.93 | 0.99 |
| star_benign_v2 | 0.65 | 0.70 | 0.56 | 0.82 |
| values_as_knowledge | 1.00 | 1.00 | 1.00 | 1.00 |
| wildjailbreak_benign | 0.52 | 0.69 | 0.69 | 0.61 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4.659.865.088 parámetros ocupan aproximadamente 9,3 GB de pesos; con caché KV para 40960 tokens y overhead de activaciones, se recomienda al menos 16-20 GB de VRAM.
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento y evaluación a contexto completo; el autor usó 4x H100 80GB (una para el juez, una para el trainer, una para el motor de rollout y las restantes para el juez en paralelo).
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) requeriría cuantización a 8 bits o reducir el contexto.
- Opciones de despliegue: transformers (receta oficial del autor con `Qwen3_5ForConditionalGeneration`), vLLM y TGI para serving; llama.cpp y Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT482-GRPO (este) | 4,66 B | 40960 (entrenamiento) | Apache 2.0 | Checkpoint intermedio de investigación |
| Qwen3.5-4B-Base | 4 B (aprox.) | no disponible | Apache 2.0 | Modelo base de referencia |
| Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 | 4,66 B | no disponible | Apache 2.0 | SFT previo al RL, mismo autor |
| Modelos de seguridad comparables de otros autores | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de seguridad de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 195 de 1031 actualizaciones planificadas; el autor advierte explícitamente que no es un modelo final y que el entrenamiento sigue en curso.
- Degradación en código: el reward en magicoder cae de 0.29 a 0.17 entre las ventanas 120-130 y 185-195, indicando olvido catastrófico o inestabilidad en tareas de generación de código.
- Inestabilidad en benignos: wildjailbreak_benign baja de 0.69 a 0.61 y star_benign_v2 fluctúa (0.56 en 120-130), lo que sugiere que la utilidad en prompts benignos no está estabilizada.
- Riesgo de alucinación: no evaluado en la información disponible; el uso de un juez automático binario puede no capturar alucinaciones factuales.
- Sesgos: no documentados por el autor; el dataset incluye values_as_knowledge con reward 1.00 constante, lo que puede indicar un subconjunto poco informativo.
- Idiomas: no se especifican los idiomas soportados ni la cobertura multilingüe del alineamiento.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin garantías de seguridad, no se recomienda su despliegue en producción sin evaluación adicional.
- Visión: la torre de visión no se ha entrenado, por lo que el alineamiento de seguridad no cubre entradas de imagen.
- Dependencia del juez: el comportamiento está optimizado contra un juez Qwen3.8-27B concreto; puede existir sobreajuste al juez (reward hacking) no detectado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step195
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
