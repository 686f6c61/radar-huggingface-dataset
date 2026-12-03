# patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.100.180

## Resumen

textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.100.180 es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen2.5-7B-Instruct realizado por el usuario patrickamadeus sobre el entorno TextCraft, un benchmark de agentes basado en recetas de crafteo dentro de Minecraft. El modelo está entrenado con la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y combina trayectorias expertas del dataset osunlp/early-experience con reflexiones generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas ejecutadas por el modelo base.

El resultado es un agente especializado en planificación multi-paso dentro de TextCraft, con una tasa de éxito del 44,1 % en los 170 objetivos de test reservados (sin trayectoria de entrenamiento). El checkpoint publicado corresponde a la actualización 100 de un calendario de 180 (0,56 épocas sobre 5.744 filas de entrenamiento), por lo que el entrenamiento no está completado.

Se distribuye únicamente como pesos en formato safetensors bajo licencia Apache 2.0, con 7.615.616.512 parámetros totales y un tamaño de repositorio de 15,2 GB. Es relevante para investigadores interesados en el entrenamiento de agentes con self-reflection y en la reproducibilidad de métodos de "early experience" sobre modelos de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo del base Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta más, pero no se documenta aquí) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615 millones de parámetros, y se somete a un ajuste fino supervisado completo (no LoRA) con LlamaFactory en bf16 y gradient checkpointing, sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos. El optimizador es paged AdamW de 8 bits con learning rate 5e-06, schedule coseno con 3 % de warmup y semilla 0. El batch es de 32 filas por actualización (8 por GPU) con longitud máxima de 4.096 tokens, y la pérdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento combinan 2.992 pasos expertos liberados de AgentGym AgentTraj-L (374 trayectorias del directorio `textcraft/` de osunlp/early-experience) con 2.752 filas de reflexión generadas por Qwen3.8-27B (con etiquetas think desactivadas) a partir de resultados reales de acciones alternativas propuestas por el modelo base y ejecutadas en el entorno. Cada reflexión se filtró por completitud, ausencia de palabras prohibidas del release y por conseguir que el modelo base alcanzara la acción experta. El checkpoint publicado corresponde a la actualización 100 de 180 (0,56 épocas sobre 5.744 filas). No se incluye el estado del optimizador.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de objetivos dentro del entorno TextCraft.
- Planificación de secuencias de acciones (crafting) a partir de objetivos expresados en lenguaje natural.
- Uso de reflexiones internas derivadas del entrenamiento con self-reflection para corregir acciones alternativas.
- Ejecución de episodios de hasta 20 rondas con temperatura 0,4 y top-p 1,0.
- Capacidad conversacional y de instrucciones heredada de Qwen2.5-7B-Instruct (no evaluada específicamente en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir el método "early experience" con self-reflection sobre un modelo de 7B y comparar la tasa de éxito frente al base sin ajustar.
- Evaluación de agentes en TextCraft: usar el checkpoint como línea base especializada para medir mejoras de nuevas técnicas de entrenamiento sobre los 170 objetivos reservados.
- Estudio de destilación de reflexiones: analizar cómo reflexiones generadas por un modelo mayor (Qwen3.8-27B) influyen en el comportamiento de un modelo de 7B en tareas de planificación.
- Generación de datos sintéticos para agentes: emplear el modelo para producir trayectorias alternativas que luego se filtren y reutilicen en nuevos ciclos de entrenamiento.
- Análisis de robustez y alucinación en entornos de agente: examinar en qué estados el modelo propone acciones inválidas y cómo afecta a la tasa de éxito final.
- Despliegue experimental en pipelines de investigación: servir el modelo con vLLM o TGI en GPUs A100 para ejecutar episodios a escala sobre el benchmark, dado su tamaño de 7B y contexto de 4.096 tokens.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos reservados, máx. 20 rondas, temp. 0,4, top-p 1,0) | Tasa de éxito | 44,1 % (checkpoint update 100) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40 GB u 80 GB para entrenamiento o inferencia a gran escala; H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3090 o RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF (no se proporcionan pesos cuantizados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.100.180 | 7.615 M | 4.096 (entrenamiento) | apache-2.0 | Agente TextCraft con self-reflection | Pesos safetensors en HF |
| Qwen/Qwen2.5-7B-Instruct (base) | 7.615 M | 32.768 (documentado por Qwen) | apache-2.0 | Instrucciones generales | Pesos safetensors en HF |
| Modelos de agente TextCraft del release osunlp/early-experience | no disponible | no disponible | no disponible | Agentes TextCraft | Dataset y trayectorias en HF |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint corresponde a la actualización 100 de 180; el entrenamiento no está completado y el rendimiento podría diferir del modelo final.
- No existe conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la tasa de éxito del 44,1 % es optimista.
- El protocolo de evaluación (20 rondas, temperatura 0,4, top-p 1,0) no proviene del paper original, que no incluye TextCraft; los resultados no son directamente comparables con otros trabajos.
- El modelo está especializado en TextCraft y su rendimiento en tareas generales de instrucciones no ha sido evaluado; puede degradarse respecto al base.
- Riesgo de alucinación en la planificación de acciones fuera de la distribución de entrenamiento (2.992 pasos expertos y 2.752 reflexiones).
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Solo se publican pesos; no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento desde el checkpoint.
- El modelo no incluye pesos cuantizados oficiales; el despliegue en hardware limitado requiere cuantización propia.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.100.180
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: https://arxiv.org/abs/2510.08558
