# patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.50.180

## Resumen

textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.50.180 es un ajuste fino completo (full fine-tune) del modelo Qwen2.5-7B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para TextCraft, un entorno de texto orientado a la fabricación de objetos a partir de recetas y recursos, y se entrenó siguiendo la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558). No es un modelo de propósito general: es un checkpoint intermedio de un experimento de investigación sobre aprendizaje de agentes.

El entrenamiento combina trayectorias expertas del conjunto osunlp/early-experience con filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas ejecutadas por el modelo base. El checkpoint publicado corresponde a la actualización 50 de un calendario de 180, es decir, aproximadamente 0,28 épocas sobre 5.744 filas de entrenamiento. El autor reporta una tasa de éxito del 35,9% en un conjunto de test de 170 objetivos de TextCraft sin trayectoria de entrenamiento publicada.

Se trata de un artefacto de investigación con 40 descargas y sin pipeline declarado, orientado a reproducir y evaluar experimentos de agentes con reflexión, no a un despliegue de producción generalista. La relevancia actual radica en que documenta de forma transparente un protocolo de entrenamiento de agentes con datos sintéticos de auto-reflexión sobre un modelo base abierto de 7B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de longitud máxima de entrenamiento; ventana nativa de Qwen2.5-7B-Instruct no confirmada en la información proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 15,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Checkpoint | Actualización 50 de 180 (≈0,28 épocas sobre 5.744 filas) |
| Framework de entrenamiento | LlamaFactory, full parameters, bf16, gradient checkpointing |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-7B-Instruct original: un transformer decoder-only denso de 7.615.616.512 parámetros. El ajuste es completo (no LoRA ni QLoRA), en bf16 con gradient checkpointing, ejecutado con LlamaFactory sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos. El optimizador es paged AdamW de 8 bits con tasa de aprendizaje 5e-06, calendario coseno con 3% de warmup y semilla 0. El lote es de 32 filas por actualización (8 por GPU) con longitud máxima de 4.096 tokens, y la pérdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento provienen de dos fuentes: 2.992 pasos expertos liberados del conjunto osunlp/early-experience (374 trayectorias expertas de AgentTraj-L de AgentGym, una fila por paso) y 2.752 filas de reflexión escritas por Qwen3.8-27B a partir de resultados reales de acciones alternativas propuestas y ejecutadas por el modelo base. Las reflexiones se filtraron con el modelo base: se conservaban si eran completas, evitaban las palabras prohibidas de la release y llevaban al modelo base a la acción experta; se usó la primera válida y se descartaron los estados sin ninguna. El conjunto de datos de reflexiones está publicado en patrickamadeus/early-experience-srr_Qwen3.8-27B.

## Capacidades

- Ejecución de tareas de agente en el entorno TextCraft: interpretar el estado del entorno, seleccionar acciones y encadenar pasos hacia un objetivo de fabricación.
- Razonamiento multi-paso dentro de episodios de hasta 20 rondas.
- Generación de texto y diálogo multiturno heredada del modelo base Qwen2.5-7B-Instruct.
- Aprendizaje por experiencia temprana: el modelo fue entrenado para aprovechar reflexiones sobre consecuencias de acciones alternativas, lo que puede mejorar la selección de acciones en estados ambiguos.
- Capacidades de código, matemáticas y tool calling del modelo base: no verificadas específicamente en este checkpoint y potencialmente degradadas por el ajuste especializado.
- Capacidades multilingües: no documentadas para este checkpoint.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir el experimento de "early experience" sobre TextCraft y comparar la tasa de éxito del checkpoint 50 con otros checkpoints del mismo calendario (100, 150, 180).
- Evaluación de datos sintéticos de reflexión: analizar si las reflexiones generadas por un modelo mayor (Qwen3.8-27B) y filtradas por el modelo base mejoran la política del agente en comparación con el entrenamiento solo con trayectorias expertas.
- Baseline para entornos de texto con recetas: usar el modelo como punto de partida para tareas de planificación con dependencias entre objetos, donde el estado se representa en lenguaje natural.
- Estudio de degradación por especialización: medir cuánto pierde un modelo instruct de 7B en capacidades generales tras un ajuste fino completo orientado a un único entorno.
- Generación de trayectorias sintéticas: emplear el agente para producir episodios adicionales que alimenten experimentos posteriores de imitación o filtrado.
- Docencia y divulgación: ejemplo reproducible y abierto (Apache 2.0) de un pipeline completo de ajuste fino de agentes con LlamaFactory, DeepSpeed ZeRO-3 y datos de reflexión.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| TextCraft (170 objetivos retenidos) | 35,9% de tasa de éxito | 1 episodio por objetivo, máx. 20 rondas, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que no existe conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista. El protocolo de test no proviene del paper de referencia, que no incluye TextCraft.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB de pesos, más overhead de activaciones y caché KV; viable en una GPU de 24 GB (RTX 3090/4090) con contexto moderado.
- Cuantización a 8 bits: aproximadamente 8 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40GB u H100 para evaluación por lotes a contexto completo (4.096 tokens); RTX 4090 para inferencia interactiva.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 24 GB o más en bf16; en 16 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF (no se proporcionan conversiones); transformers con safetensors para uso directo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.50.180 | 7,6B | 4.096 (entrenamiento) | Agente TextCraft | Apache 2.0 | Hugging Face (40 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 (nativo, no confirmado en la información) | Propósito general, instruct | Apache 2.0 | Hugging Face (ampliamente usado) |
| Checkpoints posteriores del mismo experimento (updates 100/150/180) | 7,6B | 4.096 | Agente TextCraft | Apache 2.0 | No confirmados en la información |

La comparación con otros agentes especializados en TextCraft no está disponible en la información proporcionada. Frente al modelo base, este checkpoint sacrifica generalidad por especialización en un único entorno y no publica métricas de capacidades generales.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 50 de 180; no es el modelo final del calendario y su rendimiento no representa el máximo del experimento.
- Evaluación optimista: sin conjunto de validación separado, la tasa de éxito del 35,9% está sesgada al alza al seleccionar sobre el mismo test.
- Especialización estrecha: el ajuste fino completo sobre TextCraft puede degradar capacidades generales del Qwen2.5-7B-Instruct (código, matemáticas, diálogo abierto, tool calling), no evaluadas aquí.
- Riesgo de alucinación en la selección de acciones: el agente puede proponer acciones inválidas o recetas inexistentes; el filtrado de reflexiones redujo este riesgo en entrenamiento, pero no lo elimina en inferencia.
- Idiomas no declarados: no se documenta el comportamiento multilingüe del checkpoint.
- Sin estado del optimizador: el repo contiene solo pesos, por lo que no es posible reanudar el entrenamiento desde este punto sin reconstruir el estado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones del modelo base y está pensado para investigación; no hay garantías de idoneidad para producción.
- Sin datos de sesgo: no se publica ninguna evaluación de sesgos ni de seguridad.
- Advertencia de etiquetas: la model card no menciona etiquetas think; el modelo base Qwen2.5 no emplea modo de razonamiento explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.50.180
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Framework de ajuste: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno de agentes: AgentGym / AgentTraj-L, https://github.com/WooooDyy/AgentGym
