# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step585

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino mediante RL (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento en seguridad: el modelo se optimiza para dar respuestas seguras y útiles ante prompts benignos, maliciosos o ambiguos, usando un juez externo (Qwen3.8-27B) que emite veredictos binarios estrictos (0/1) como función de recompensa. El checkpoint corresponde a la actualización de optimizador 585 (iteración Megatron 584) de un total planificado de 1031, por lo que se trata de una instantánea de un entrenamiento aún en curso y no de un modelo final.

Arquitectura Qwen3.5 multimodal (Qwen3_5ForConditionalGeneration) con 4.659.865.088 parámetros totales en bf16, pesos en safetensors y licencia Apache 2.0. Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos originales del modelo base, de modo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base. El contexto de entrenamiento fue de 40.960 tokens con hasta 32.768 tokens generados por rollout.

Es relevante ahora porque documenta de forma transparente una receta completa de safety tuning con RL (Slime + Megatron-LM, GRPO con KL baja varianza, TIS activado) y porque publica la evolución de la recompensa del juez por dataset a lo largo del entrenamiento, lo que permite evaluar la estabilidad y los trade-offs del proceso. No obstante, al ser un checkpoint intermedio con 0 descargas y sin benchmarks estándar publicados, su utilidad práctica es principalmente de investigación y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), solo se entrena el modelo de lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; no se especifica el máximo de inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction), aunque en este ajuste solo se actualizan los pesos del modelo de lenguaje. El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2, importance sampling truncado (TIS) activado, learning rate constante de 1e-6 con AdamW (betas 0,9/0,95, weight decay 0,1, grad clip 1,0) y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto, con plantilla de chat Qwen en modo thinking y function calling qwen3_coder para los rollouts con herramientas.

La infraestructura combina Slime (rollouts con SGLang colocados) y Megatron-LM en bf16, con 15 prompts por actualización y 8 rollouts por prompt (120 secuencias por paso). La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El conjunto mixture-8 suma 15.456 prompts únicos (star1_gp3 1000, star_benign_v2 915, codesafetybench 900, magicoder 1000, difficult_advice 1982, wildjailbreak_benign 1997, star41k_new 2409, gapfill_harmful 2432, gapfill_benign 1621, values_as_knowledge 1200), con una época rellenada de 1031 actualizaciones y checkpoints cada 65. El run se ejecutó en 1x NVIDIA B200 para entrenador y motor de rollout, con el juez en 2x RTX PRO 6000 vía SGLang dp2 sobre túnel SSH.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen y modo thinking activable (etiquetas think).
- Razonamiento con cadena de pensamiento explícita, entrenado con rollouts de hasta 32.768 tokens generados.
- Uso de herramientas y function calling mediante el formato qwen3_coder, con trayectorias multi-turno contra un simulador de herramientas.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la torre de visión no fue entrenada en este ajuste.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas, respuestas útiles ante prompts benignos y manejo de prompts ambiguos (gapfill).
- Capacidades de código heredadas del base, con exposición a datasets de seguridad en código (codesafetybench, magicoder).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking) configurable en la plantilla de chat.

## Casos de uso

- Investigación en alineamiento y safety tuning: sirve como checkpoint reproducible para estudiar la dinámica de GRPO con recompensas binarias de juez y la evolución de la recompensa por dataset a lo largo de 585 actualizaciones.
- Filtrado y moderación de respuestas en pipelines de datos: el modelo puede clasificar o reescribir respuestas potencialmente dañinas, aprovechando su entrenamiento específico en prompts de jailbreak benigno y dañino (wildjailbreak_benign, gapfill_harmful).
- Evaluación de robustez frente a jailbreaks: útil para generar contraejemplos y medir la resistencia de sistemas ante prompts adversariales, dado el énfasis del dataset en difficult_advice y star_benign_v2.
- Asistentes con uso de herramientas en entornos controlados: el soporte de function calling qwen3_coder y el entrenamiento con trayectorias AgentAlign permiten prototipar agentes multi-paso con supervisión de seguridad.
- Análisis de seguridad en código: con exposición a codesafetybench y magicoder, puede emplearse para revisar sugerencias de código en busca de patrones inseguros en flujos de revisión automatizada.
- Base para experimentos de RL posterior: al ser un checkpoint intermedio con licencia Apache 2.0, se puede continuar el entrenamiento o aplicar DPO/SFT adicional sobre él en proyectos de investigación.
- Despliegue en entornos con recursos limitados: con 4,66B parámetros en bf16 (unos 9,3 GB de pesos), cabe en GPUs de consumo alto para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta la recompensa media binaria del juez durante el entrenamiento, por ventana de actualizaciones:

| Ventana (updates) | Recompensa media | Rollouts juzgados |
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

Desglose por dataset en la ventana final (575-585): codesafetybench 0,61, difficult_advice 0,91, gapfill_benign 0,88, gapfill_harmful 0,99, magicoder 0,21, star1_gp3 1,00, star41k_new 0,97, star_benign_v2 0,79, values_as_knowledge 0,97, wildjailbreak_benign 0,67. Destaca la caída de magicoder (0,21) y la volatilidad de wildjailbreak_benign (0,59-0,79) y codesafetybench (0,25-0,94) a lo largo del entrenamiento.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más estados de activación y caché KV; con contexto de 40.960 tokens el consumo crece de forma significativa.
- GPU recomendadas para entrenamiento o inferencia a contexto largo: NVIDIA B200 (usada en el run), A100 80 GB, H100 80 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16 para contextos moderados; en GPUs de 16 GB requeriría cuantización, no publicada en el repo.
- Opciones de despliegue: transformers (receta oficial de la model card con device_map="auto"), SGLang (usado en los rollouts), y previsiblemente vLLM y TGI por compatibilidad con la arquitectura Qwen3.5; llama.cpp/Ollama no están confirmados al no publicarse GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66B | 40.960 en entrenamiento | Safety tuning con GRPO y juez binario | Apache 2.0 | Checkpoint intermedio, 0 descargas |
| Qwen/Qwen3.5-4B-Base | ~4,66B | no disponible | Modelo base multimodal sin alinear | Apache 2.0 | Público en Hugging Face |
| Alternativas de safety tuning de ~4B | no disponible | no disponible | SFT/RLHF de seguridad | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de otros checkpoints de safety tuning de la misma familia en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 585 de 1031 planificadas; el entrenamiento sigue en curso y no es un modelo final ni validado.
- Sin benchmarks estándar publicados: el único indicador es la recompensa del juez, que puede estar sesgada hacia el propio juez Qwen3.8-27B usado en el entrenamiento (riesgo de sobreajuste al evaluador).
- Rendimiento desigual por dataset: magicoder cae a 0,21 en la ventana final y codesafetybench muestra alta volatilidad (0,25-0,94), lo que sugiere posible degradación en tareas de código.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4,66B, es esperable un comportamiento inferior a modelos mayores en razonamiento factual.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá de la herencia del modelo base.
- Sesgos conocidos: no documentados; el entrenamiento con datasets de seguridad puede introducir sobre-rechazo (falsos positivos) en prompts benignos, como sugiere la variabilidad de gapfill_benign y wildjailbreak_benign.
- La torre de visión y la cabeza MTP no fueron entrenadas, por lo que el comportamiento multimodal no está alineado con el ajuste de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin validación en producción, se recomienda evaluación propia antes de cualquier despliegue.
- Sin datos de cuantización publicados: el despliegue en hardware limitado requiere cuantizar por cuenta propia, con riesgo de degradar el comportamiento de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step585
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Repositorio de Slime: no disponible en la información proporcionada
- Repositorio de Megatron-LM: no disponible en la información proporcionada
- Paper de GRPO: no disponible en la información proporcionada
- Demos o blogs del autor: no disponibles en la información proporcionada
