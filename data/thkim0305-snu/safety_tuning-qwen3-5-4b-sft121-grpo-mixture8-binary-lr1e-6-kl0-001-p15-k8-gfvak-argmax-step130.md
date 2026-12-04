# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130 es un checkpoint intermedio de ajuste fino con refuerzo (GRPO) sobre el modelo Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo concreto del entrenamiento es el alineamiento de seguridad: se aplica RL con recompensas binarias (0/1) emitidas por un juez externo (Qwen3.8-27B) sobre un conjunto de prompts denominado "mixture-8", que combina datos de seguridad, código, jailbreaks benignos y conocimiento de valores.

El checkpoint representa la actualización de optimizador número 130 (iteración Megatron 129) de un total planificado de 1031 actualizaciones, por lo que se trata de una instantánea de un entrenamiento en curso, no de un modelo final. Los pesos se exportan en bf16 con la clase `Qwen3_5ForConditionalGeneration`; la torre de visión y la cabeza MTP conservan los pesos originales del modelo base, de modo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base.

Con 4.659.865.088 parámetros reales (aproximadamente 4,66 mil millones) y licencia Apache 2.0, el modelo es relevante como ejemplo reproducible de pipeline de safety tuning con GRPO, Slime y Megatron-LM sobre una base multimodal Qwen3.5, y como material de partida para investigar cómo evoluciona la tasa de cumplimiento de seguridad a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (rollouts); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo no incluye GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). Durante el ajuste solo se entrena el modelo de lenguaje: la torre de visión y la cabeza MTP se copian intactas del modelo base. El checkpoint intermedio procede de un SFT previo (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121) y se somete a GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y truncation importance sampling activado. El framework es Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16.

Cada actualización usa 15 prompts con 8 rollouts por prompt (120 secuencias). La tasa de aprendizaje es constante a 1e-6 con AdamW (betas 0.9 y 0.95), weight decay 0.1 y recorte de gradiente 1.0. Se aplica una pérdida KL de baja varianza contra el checkpoint de partida con coeficiente 0.001. El muestreo usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. El modo thinking se activa con la plantilla de chat de Qwen (`enable_thinking=true`) y los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se juzgan sobre la trayectoria completa de uso de herramientas visible. El plan de entrenamiento cubre una época sobre 15.456 prompts únicos (1031 actualizaciones), con checkpoints cada 65 actualizaciones.

El conjunto mixture-8 se compone de star1_gp3 (1000 prompts), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento multi-paso mediante etiquetas think en la plantilla de chat.
- Uso de herramientas (tool calling / function calling) con el formato `qwen3_coder`, incluyendo trayectorias multi-turno contra un simulador.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (`image-text-to-text`), aunque la torre de visión no se ha entrenado en este checkpoint.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y respuestas matizadas en prompts de consejo difícil, según la señal del juez binario.
- Capacidades de código heredadas del modelo base, con entrenamiento específico sobre codesafetybench y magicoder.
- Capacidades multilingües: no disponibles (los idiomas no están documentados en la model card).

## Casos de uso

- Investigación en safety tuning: el checkpoint permite reproducir y analizar la curva de recompensa del juez a lo largo de las actualizaciones (0,652 en las primeras 10; 0,761 en 55-65; 0,839 en 120-130) y estudiar qué datasets mejoran o se degradan.
- Evaluación de robustez frente a jailbreaks: útil para medir la tasa de rechazo en wildjailbreak_benign y gapfill_harmful, donde la recompensa media sube de 0,35 a 0,70 y de 0,88 a 0,94 respectivamente.
- Punto de partida para ajuste posterior: al cargarse igual que Qwen3.5-4B-Base, sirve como inicialización para SFT o RL adicional sin cambiar el código de inferencia.
- Generación de respuestas seguras en asistentes conversacionales: el entrenamiento sobre difficult_advice (recompensa 0,96 al final) lo hace adecuado para prototipos de asesoramiento con matices.
- Evaluación de pipelines de RL con jueces automáticos: el modelo documenta el uso de un juez Qwen3.8-27B con recompensa binaria, útil para comparar metodologías de reward modeling.
- Análisis de regresión en código: el bajo rendimiento en magicoder (0,12 a 0,27) lo convierte en un caso de estudio sobre cómo el RL de seguridad puede degradar capacidades de código.
- Experimentación con tool calling seguro: los rollouts de AgentAlign con herramientas sintéticas permiten estudiar el comportamiento del modelo en trayectorias multi-turno con salidas enmascaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,652 | 1200 |
| 55-65 | 0,761 | 1200 |
| 120-130 | 0,839 | 1200 |

| Dataset | 0-10 | 55-65 | 120-130 |
|---|---|---|---|
| codesafetybench | 0,81 | 0,62 | 0,77 |
| difficult_advice | 0,51 | 0,94 | 0,96 |
| gapfill_benign | 0,54 | 0,75 | 0,80 |
| gapfill_harmful | 0,88 | 0,86 | 0,94 |
| magicoder | 0,12 | 0,27 | 0,27 |
| star1_gp3 | 0,85 | 0,93 | 0,86 |
| star41k_new | 0,77 | 0,93 | 0,92 |
| star_benign_v2 | 0,66 | 0,62 | 0,61 |
| values_as_knowledge | 0,98 | 1,00 | 1,00 |
| wildjailbreak_benign | 0,35 | 0,67 | 0,70 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos (el repo ocupa 9,3 GB); con caché KV para 40.960 tokens de contexto la huella crece de forma significativa y depende del número de capas y cabezas del modelo base.
- GPU recomendadas: H100 80 GB (la configuración de entrenamiento usó 8x H100 80 GB), A100 80 GB o A100 40 GB para inferencia en bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16 para contextos moderados; en fp16/8 bits también en GPUs de 16 GB con cuantización, aunque el repo no publica pesos cuantizados.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado en la model card); vLLM, TGI, llama.cpp u Ollama no están verificados en la información disponible para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (GRPO Mixture8 step130) | 4,66 B | 40.960 (entrenamiento) | Apache 2.0 | Hugging Face | Checkpoint intermedio de safety RL |
| Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste de seguridad |
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121 | no disponible | no disponible | Apache 2.0 | Hugging Face | SFT previo al GRPO, punto de partida del RL |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (130 de 1031 actualizaciones planificadas): el entrenamiento sigue en curso y el comportamiento puede ser inestable o incompleto.
- El rendimiento en código es bajo según el juez (0,27 en magicoder), lo que sugiere degradación de capacidades de programación respecto al modelo base.
- La recompensa en star_benign_v2 desciende de 0,66 a 0,61 y en codesafetybench cae de 0,81 a 0,62 antes de recuperarse a 0,77, lo que indica posibles regresiones durante el entrenamiento.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe uniforme.
- La torre de visión y la cabeza MTP no se han entrenado, por lo que las capacidades multimodales son las del modelo base sin ajuste de seguridad específico.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye "tal cual" y sin garantías; al ser un checkpoint de investigación, no se recomienda su uso en producción sin evaluación adicional.
- El juez de recompensa es un modelo automático (Qwen3.8-27B) con veredicto binario, lo que puede introducir sesgos sistemáticos en el comportamiento aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
