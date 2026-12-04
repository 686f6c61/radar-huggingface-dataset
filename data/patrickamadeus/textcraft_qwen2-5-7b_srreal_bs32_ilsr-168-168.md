# patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.168.168

## Resumen

textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.168.168 es un ajuste fino completo (full fine-tune) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para el entorno TextCraft, un benchmark de crafting basado en texto donde el agente debe combinar objetos siguiendo recetas para conseguir un objetivo. El ajuste se ha realizado con la metodología "Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con reflexiones autogeneradas por el propio modelo base.

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general, sino de un checkpoint de investigación para una tarea concreta de agentes. Conserva la arquitectura transformer decoder-only de Qwen2.5-7B, con 7.615.616.512 parámetros totales y licencia Apache 2.0. El autor reporta una tasa de éxito del 39,4% en 170 objetivos de test reservados, sin conjunto de validación separado, por lo que la cifra es optimista.

El modelo se distribuye únicamente como pesos (sin estado del optimizador), en formato safetensors, con un tamaño de repositorio de 15,2 GB. No incluye pipeline declarado ni idiomas especificados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Qwen2.5-7B no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parámetros. El ajuste fino es completo (todos los parámetros), en bf16, con gradient checkpointing, usando LlamaFactory para supervisión. El entrenamiento se ejecutó sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 5e-06, schedule coseno con 3% de warmup, semilla 0 y batch de 32 filas por actualización (8 por GPU). La pérdida se calcula sobre cada turno del asistente en filas multi-turno.

Los datos de entrenamiento combinan 2.992 pasos expertos liberados del conjunto TextCraft (osunlp/early-experience, 374 trayectorias expertas de AgentTraj-L de AgentGym) con 2.377 filas de reflexión generadas por el propio modelo base. Para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecutó en el entorno y el modelo escribió 5 reflexiones con el prompt del artículo (sección 4.3); se conservó la primera reflexión completa, sin palabras prohibidas y que llevaba al modelo a la acción experta. El entrenamiento cubre 5.369 filas en 1,00 época y 168 actualizaciones; este checkpoint corresponde a la actualización 168 (schedule completado).

## Capacidades

- Generación de texto y razonamiento multi-turno en el entorno TextCraft.
- Planificación de acciones secuenciales para combinar objetos según recetas.
- Aprendizaje por experiencia temprana: uso de reflexiones autogeneradas sobre resultados reales de acciones alternativas.
- Ejecución de episodios de hasta 20 rondas con temperatura 0,4 y top-p 1,0.
- Herencia de las capacidades generales de Qwen2.5-7B-Instruct (generación, código, matemáticas), aunque no evaluadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en aprendizaje de agentes: el modelo sirve como checkpoint de referencia para reproducir el método Early Experience en TextCraft y comparar variantes de reflexión.
- Evaluación de agentes en entornos de crafting: permite medir tasas de éxito en los 170 objetivos reservados y analizar trayectorias de hasta 20 rondas.
- Estudio de auto-reflexión: las 2.377 filas de reflexión permiten analizar cómo influye la calidad de las reflexiones en la tasa de éxito final.
- Baseline para ajustes finos posteriores: al ser un full fine-tune de Qwen2.5-7B-Instruct, puede servir como punto de partida para otras tareas de agentes con datos de TextCraft.
- Análisis de robustez en entornos textuales: útil para estudiar fallos de planificación cuando el agente debe encadenar recetas con objetos intermedios.
- Reproducibilidad de experimentos: el nombre codifica batch, etiqueta de datos y actualización, lo que facilita comparar checkpoints intermedios (cada 50 actualizaciones).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft (170 objetivos reservados) | Tasa de éxito | 39,4% | Checkpoint 168; temperatura 0,4, top-p 1,0, máx. 20 rondas |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que no hay conjunto de validación separado y que los checkpoints se comparan sobre el mismo test, por lo que la cifra del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto y 40 GB para contexto de 4.096 tokens con batch moderado.
- GPU recomendadas: A100 40GB (usada en entrenamiento), H100, o GPUs consumer de 24 GB o más (RTX 3090, RTX 4090) para inferencia en bf16 o cuantizada.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con cuantización a 8 bits o 4 bits; en bf16 requiere 24 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión). No se proporcionan artefactos GGUF en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.168.168 | 7,6B | 4.096 (entrenamiento) | 39,4% | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | no especificado | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints TextCraft del mismo autor | 7,6B | 4.096 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en TextCraft; su rendimiento en tareas generales no ha sido evaluado y puede degradarse respecto al base.
- Sin conjunto de validación separado: la tasa de éxito del 39,4% es optimista y no debe interpretarse como estimación insesgada.
- Tasa de éxito moderada (39,4%): no apto para producción en tareas que requieran alta fiabilidad.
- Riesgo de alucinación inherente a Qwen2.5-7B-Instruct, no mitigado específicamente en este ajuste.
- Idiomas soportados no declarados; el entrenamiento se realizó sobre datos en inglés de TextCraft.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios términos que deben respetarse.
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento desde este checkpoint.
- Contexto limitado a 4.096 tokens en entrenamiento; no se garantiza comportamiento correcto con secuencias más largas.
- Sin pipeline declarado ni demos; la integración requiere configuración manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.168.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Artículo Early Experience (Zhang et al.): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- AgentGym (AgentTraj-L): no disponible en la información proporcionada
- LlamaFactory: no disponible en la información proporcionada
