# patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.177.177

## Resumen

textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.177.177 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en actuar como agente en el entorno TextCraft, un benchmark de juego de texto basado en crafteo de objetos, y se entrena siguiendo la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558). El objetivo es que un modelo pequeño de 3B parámetros aprenda a resolver tareas multi-paso mediante experiencias de reflexión generadas a partir de resultados reales de sus propias acciones alternativas.

La innovación principal reside en la generación de datos: para cada estado experto, el modelo base propone acciones alternativas que se ejecutan en el entorno, y un modelo mayor (Qwen3.8-27B, con el modo thinking desactivado) redacta reflexiones sobre los resultados. Estas reflexiones se filtran y se mezclan con las trayectorias expertas originales para el entrenamiento supervisado. El checkpoint publicado corresponde a la actualización 177 de un calendario de 177 actualizaciones (1,00 épocas sobre 5.649 filas de entrenamiento) y reporta una tasa de éxito del 47,1% en el conjunto de test.

El modelo es relevante como ejemplo de destilación de capacidades agénticas desde un modelo grande hacia uno pequeño mediante datos sintéticos de reflexión, y como artefacto de investigación reproducible para estudiar el aprendizaje por experiencia temprana en agentes. Su licencia Llama 3.2 permite uso comercial bajo las condiciones de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta 128K) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización estándar de llama.cpp/vLLM) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, oficialmente 8 idiomas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3.606 millones de parámetros, idéntico en arquitectura al Llama-3.2-3B-Instruct de Meta (atención con RoPE, GQA, activación SwiGLU). El ajuste fino es completo (todos los parámetros), en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usó el optimizador paged AdamW de 8 bits con tasa de aprendizaje 5e-06, calendario coseno con 3% de warmup, semilla 0, batch de 32 filas por actualización (8 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre cada turno del asistente en filas multi-turno.

Los datos de entrenamiento combinan 2.992 pasos expertos liberados del dataset osunlp/early-experience (374 trayectorias expertas de AgentTraj-L de AgentGym, una fila por paso) con 2.657 filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base, filtradas con el propio modelo base. Las reflexiones se generaron con el prompt de la sección 4.3 del paper, con el modo thinking desactivado, y se conservaron solo si eran completas, evitaban las palabras prohibidas del release y llevaban al modelo base a la acción experta. El conjunto de test son 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada, un episodio por objetivo, máximo 20 rondas, temperatura 0,4 y top-p 1,0.

## Capacidades

- Generación de texto y razonamiento multi-paso en entornos de juego de texto (TextCraft).
- Ejecución de acciones de agente con observaciones del entorno y feedback iterativo.
- Aprendizaje por experiencia temprana: el modelo ha sido entrenado con reflexiones sobre consecuencias de acciones alternativas, lo que favorece la corrección de errores en episodios largos.
- Soporte de conversaciones multi-turno dentro de un episodio (cada respuesta es objetivo de pérdida durante el entrenamiento).
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generación de texto, respuesta a instrucciones, razonamiento básico y multilingüismo limitado.
- No se documenta soporte específico de tool calling, function calling ni agentes genéricos fuera del entorno TextCraft.
- No se documenta modo thinking explícito ni capacidades de visión o audio.

## Casos de uso

- Investigación en aprendizaje por experiencia temprana: el modelo sirve como artefacto reproducible para estudiar cómo las reflexiones sintéticas generadas por un modelo mayor mejoran las capacidades agénticas de un modelo pequeño en un entorno controlado.
- Agente de crafteo en TextCraft: se puede desplegar como política de agente para resolver los 170 objetivos de test y comparar la tasa de éxito con la reportada (47,1%) en condiciones idénticas (temperatura 0,4, top-p 1,0, máximo 20 rondas).
- Destilación de políticas agénticas: el pipeline de generación de reflexiones (acciones alternativas ejecutadas, reflexión por Qwen3.8-27B, filtrado por el modelo base) es reutilizable para otros entornos con estados discretos y recompensas verificables.
- Evaluación de robustez en entornos de texto: al ser un modelo de 3B, permite experimentar con cuantizaciones y comparar la degradación de la tasa de éxito frente al modelo en bf16.
- Baseline para ajustes finos posteriores: al ser un full fine-tune sobre Llama-3.2-3B-Instruct, puede servir como punto de partida para RLHF, DPO o ajustes con refuerzo en TextCraft.
- Docencia y divulgación: ejemplo práctico de cómo un modelo de 3B puede adquirir habilidades agénticas específicas con datos sintéticos de reflexión y hardware modesto (4 A100 40 GB para el entrenamiento).
- Estudio de sesgos de reflexión: permite analizar si las reflexiones generadas por un modelo mayor introducen sesgos o artefactos que el modelo pequeño aprende a replicar.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| TextCraft (tasa de éxito) | 47,1% | 170 objetivos held-out, 1 episodio por objetivo, máximo 20 rondas, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que no hay conjunto de validación separado y que los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, aproximadamente 2,5 GB.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia en bf16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y superiores; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un modelo Llama 3.2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de éxito TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.177.177 | 3,6B | 4.096 (entrenamiento) | 47,1% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Qwen3.8-27B (generador de reflexiones) | 27B (no confirmado) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros ajustes finos de TextCraft en la información proporcionada para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El modelo está especializado en TextCraft; su rendimiento fuera de ese entorno no está evaluado y probablemente sea inferior al del modelo base en tareas generales.
- La tasa de éxito del 47,1% es optimista: no hay conjunto de validación separado y los checkpoints se compararon sobre el mismo test.
- El conjunto de test son 170 objetivos held-out, una muestra pequeña; la varianza de la estimación puede ser considerable.
- Las reflexiones de entrenamiento fueron generadas por Qwen3.8-27B y filtradas por el modelo base, lo que puede introducir sesgos del generador y artefactos de filtrado.
- Riesgo de alucinación inherente a los modelos Llama 3.2 de 3B, especialmente en razonamientos largos y contextos de 20 rondas.
- La longitud de contexto usada en entrenamiento es 4.096 tokens, muy inferior a los 128K del modelo base; el rendimiento en contextos más largos no está garantizado.
- Licencia llama3.2: permite uso comercial bajo las condiciones de Meta (incluida la obligación de mostrar "Built with Llama" y restricciones de uso aceptable); es necesario revisar los términos completos antes de producción.
- El repositorio tiene 25 descargas y 0 likes, lo que indica escasa validación comunitaria; no se debe asumir robustez en producción sin evaluación propia.
- No se incluye el estado del optimizador, solo los pesos; no es posible reanudar el entrenamiento desde este checkpoint sin reconstruir el estado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.177.177
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
