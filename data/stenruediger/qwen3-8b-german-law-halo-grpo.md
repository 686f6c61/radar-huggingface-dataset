# StenRuediger/qwen3-8b-german-law-halo-grpo

## Resumen

El modelo `StenRuediger/qwen3-8b-german-law-halo-grpo` es un adaptador LoRA de atención entrenado sobre `Qwen/Qwen3-8B` para tareas de análisis jurídico en alemán, concretamente la redacción de dictámenes en estilo *Gutachtenstil* sobre derecho penal (Strafrecht) y derecho civil (Zivilrecht). Lo desarrolla el usuario StenRuediger (equipo `@sr-networks`) como participación en la competición White Circle Halo, dentro del track `ft-hf`. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto al modelo base.

La propuesta técnica se apoya en el framework Halo y su `OfflineGRPOTrainer`, una variante de GRPO (Group Relative Policy Optimization) que refresca periódicamente los rollouts de forma iterativa. El adaptador se entrena sobre 120 tareas de análisis de casos jurídicos alemanes y se evalúa sobre 40 casos disjuntos, con tres muestras por caso (N=120). El resultado principal es una mejora del reward de rúbrica de 0,1556 (base Qwen3-8B) a 0,2722, con un 31,2 % de ítems de rúbrica superados frente al 19,1 % del base.

La relevancia del modelo es doble: por un lado, demuestra que un adaptador LoRA de solo 0,1 GB puede mejorar sustancialmente el razonamiento jurídico estructurado de un modelo de 8B sin necesidad de reentrenar pesos completos; por otro, documenta una receta de RL offline (GRPO con refresco iterativo de rollouts) reproducible sobre un dataset pequeño y con licencia Apache 2.0. El modelo base Qwen3-8B aporta la arquitectura transformer densa, el modo thinking y la ventana de contexto de 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA de atención (r=32, alpha=64) sobre q_proj, k_proj, v_proj, o_proj |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base Qwen3-8B tiene 8 200 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen3-8B soporta 32 768 tokens nativos (extensible a 131 072 con YaRN) |
| Tipos de cuantizacion | No disponible para el adaptador; el base admite bf16, fp16, int8, int4 y GGUF (Q4_K_M, Q5_K_M, Q8_0, etc.) |
| Idiomas soportados | Alemán (`de`); el modelo base Qwen3-8B es multilingüe (119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-8B, un transformer denso con atención completa y modo thinking habilitado (`enable_thinking=True`). El entrenamiento usa Halo (`whitecircle/halo`, `OfflineGRPOTrainer`) con la configuración `std_2x2_iterative`: 9 épocas con 5 refrescos de rollout periódicos, 2 pasadas iterativas y 3 600 rollouts totales. La estrategia `std_2x2_iterative` combina rollouts on-policy y off-policy para reducir el coste de generación sin degradar la señal de recompensa.

El objetivo es `reinforce` con `loss_type=dr_grpo`, normalización de ventajas `z_norm`, `kl_beta=0.005` y `min_log_prob=-3.0`. El optimizador es AdamW con `lr=6e-5`, decaimiento `0.90^epoch`, `warmup_ratio=0.1`, `max_grad_norm=0.5` y batch efectivo de 24. El adaptador LoRA tiene r=32, alpha=64, dropout=0,05 y se aplica únicamente a las proyecciones de atención. La recompensa no es un reward model neuronal, sino una rúbrica de evaluación jurídica aplicada sobre las respuestas generadas, lo que permite entrenar con datos escasos (120 casos) y evaluación objetiva por ítems.

## Capacidades

- Generación de texto jurídico en alemán con estructura de dictamen (*Gutachtenstil*): identificación de hechos, subsunción, argumentación y conclusión.
- Razonamiento jurídico multi-paso sobre casos de derecho penal y derecho civil.
- Modo thinking del modelo base, que expone etiquetas think para cadenas de razonamiento internas.
- Razonamiento estructurado por ítems de rúbrica, lo que facilita la evaluación automática y el control de calidad.
- Capacidades heredadas de Qwen3-8B: generación de código, matemáticas, tool calling y function calling, agentes multi-paso y multilingüismo (aunque el adaptador está especializado en alemán).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Redacción asistida de dictámenes jurídicos: el adaptador genera borradores en *Gutachtenstil* para casos de derecho penal y civil, con estructura de subsunción y conclusión, útil para despachos y clínicas jurídicas.
- Formación de estudiantes de derecho: el modelo puede producir soluciones razonadas a casos prácticos y servir como corrector automático por rúbrica, gracias a su entrenamiento con ítems de evaluación explícitos.
- Evaluación automática de exámenes jurídicos: la rúbrica de ítems usada en el entrenamiento permite puntuar respuestas de alumnos de forma consistente y reproducible.
- Pre-análisis de expedientes: el modelo resume hechos, identifica normas aplicables y propone líneas argumentales para que un jurista humano las revise.
- Generación de documentación legal interna: plantillas de memorandos, informes de viabilidad y notas de subsunción adaptadas al ordenamiento alemán.
- Investigación en NLP jurídico: el adaptador y sus datasets de rúbrica sirven como baseline reproducible para experimentos de GRPO offline en dominios especializados con pocos datos.
- Chatbot de orientación legal de primer nivel: con el modelo base de 8B y el adaptador, se puede desplegar un asistente que aclare conceptos de Strafrecht y Zivilrecht, siempre con derivación a un profesional.

## Benchmarks y rendimiento

Evaluación held-out con N=120 (40 casos disjuntos × 3 muestras), calificada por `meta/muse-spark-1.3-contributor` con `reasoning_effort=low`, `holistic_weight=0.0`, `max_tokens=6144`, `temp=0.6`, `top_p=0.95`, `seed=42` sobre el dataset `StenRuediger/german-law-rubric-grpo-eval-40`:

| Modelo | Reward de rúbrica (N=120) | Ítems superados | Palabras medias | t pareada vs base (n=40) |
|---|---:|---:|---:|---:|
| Base `Qwen/Qwen3-8B` | 0,1556 | 19,1 % | 658 | — |
| `qwen/qwen3-30b-a3b` (ref) | 0,1973 | 23,7 % | 633 | — |
| `qwen/qwen3-32b` (ref) | 0,2150 | 25,3 % | 613 | — |
| `standard` 1-pass on-policy ep4 (3 600 rollouts) | 0,2170 | 25,3 % | 635 | +2,61 |
| `off_policy` ep4 (720 rollouts) | 0,2300 | 26,0 % | 655 | +3,81 |
| **Este adaptador (`std_2x2_iterative` ep8, 3 600 rollouts)** | **0,2722** | **31,2 %** | **635** | **+5,19 (31W/1T/8L)** |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un overhead mínimo (0,1 GB) sobre el modelo base. Qwen3-8B en bf16 requiere ~16 GB de VRAM; en int8 ~9 GB; en int4/GGUF Q4_K_M ~5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) para int8; RTX 4060 Ti 16 GB o GPUs con 8 GB para cuantización int4.
- Cabe en GPU de consumo: sí, con cuantización int4 o GGUF en GPUs de 8 GB o más; en bf16 requiere al menos 16 GB.
- Opciones de despliegue: el adaptador PEFT se carga con `transformers` + `peft`; para producción se puede fusionar con el base y servir con vLLM, TGI o llama.cpp (tras conversión a GGUF). Ollama es viable si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia, Qwen3-8B en una RTX 4090 con vLLM suele alcanzar decenas de tokens por segundo en bf16, pero no hay medición publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Reward de rúbrica (N=120) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este adaptador (Qwen3-8B + LoRA) | 8,2 B (base) + LoRA | No disponible (base 32 768) | 0,2722 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-8B base | 8,2 B | 32 768 | 0,1556 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B (ref) | 30 B totales / 3 B activos (MoE) | 32 768 | 0,1973 | Apache 2.0 | Hugging Face |
| Qwen3-32B (ref) | 32 B | 32 768 | 0,2150 | Apache 2.0 | Hugging Face |

El adaptador supera en reward de rúbrica a modelos de referencia mucho mayores (Qwen3-30B-A3B y Qwen3-32B) en esta tarea jurídica específica, lo que ilustra el valor del post-entrenamiento con RL sobre datos de dominio frente al escalado de parámetros. La comparación solo es válida para la tarea y el evaluador descritos; no implica superioridad general.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado solo para derecho penal y civil alemán en estilo *Gutachtenstil*; su rendimiento fuera de ese dominio o idioma puede degradarse respecto al base.
- Dataset pequeño: 120 casos de entrenamiento y 40 de evaluación; el riesgo de sobreajuste a la rúbrica concreta es real y la generalización a otros tipos de casos no está validada.
- Riesgo de alucinación jurídica: como todo LLM, puede citar normas, sentencias o doctrina inexistentes; no debe usarse como fuente de verdad legal sin revisión humana.
- Evaluación limitada: los resultados provienen de un único evaluador automático (`meta/muse-spark-1.3-contributor`) con configuración fija; no hay validación con juristas humanos ni con otros evaluadores.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B también es Apache 2.0, por lo que no hay restricciones adicionales; aun así, el uso en producción legal exige supervisión profesional y cumplimiento normativo.
- No hay datos publicados de benchmarks estándar ni de latencia/throughput; el despliegue en producción requiere medición propia.
- El adaptador solo modifica las proyecciones de atención; no altera las capas MLP ni el tokenizador, lo que limita la magnitud de la especialización.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/StenRuediger/qwen3-8b-german-law-halo-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/StenRuediger/german-law-rubric-grpo-train-120
- Dataset de evaluación: https://huggingface.co/datasets/StenRuediger/german-law-rubric-grpo-eval-40
- Framework Halo: https://github.com/whitecircle/halo (referenciado en la model card como `whitecircle/halo`)
- Evaluador: https://huggingface.co/meta/muse-spark-1.3-contributor (referenciado en la model card)
- Competición White Circle Halo: no disponible URL pública en la información proporcionada.
