# patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.150.168

## Resumen

`textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.150.168` es un ajuste fino completo (full fine-tune) del modelo `Qwen/Qwen2.5-7B-Instruct` realizado por el usuario patrickamadeus, orientado a tareas de agente en el entorno TextCraft. El modelo no es un modelo base de propósito general, sino un checkpoint experimental de investigación centrado en evaluar la metodología "early experience" para el aprendizaje de agentes: se entrena al modelo con trayectorias expertas y con reflexiones autogeneradas a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El checkpoint liberado corresponde a la actualización 150 de un calendario de 168 actualizaciones (aproximadamente 0,89 épocas sobre 5.369 filas de entrenamiento). Se publican únicamente los pesos, sin el estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta. El tamaño del repositorio es de 15,2 GB y el número de parámetros, según los safetensors, es de 7.615.616.512.

Su relevancia es acotada y fundamentalmente metodológica: sirve como artefacto reproducible para investigar cómo las reflexiones generadas por el propio modelo base, filtradas por criterios de validez y de coincidencia con la acción experta, pueden mezclarse con datos expertos para mejorar la tasa de éxito de un agente en un entorno concreto. No está pensado como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo del modelo base Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de longitud máxima durante el entrenamiento; el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se ha validado para este checkpoint |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se han liberado versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (no se especifica en la model card; hereda los del modelo base, sin validación declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only con atención de múltiples cabezas y las optimizaciones propias de la familia Qwen2 (RoPE, RMSNorm, SwiGLU). El ajuste es completo (todos los parámetros), en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos. Se usó el optimizador paged AdamW de 8 bits, learning rate de 5e-06, schedule coseno con 3 % de warmup, semilla 0, batch de 32 filas por actualización (8 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento combinan 2.992 pasos expertos liberados del conjunto `osunlp/early-experience` (374 trayectorias expertas de AgentTraj-L de AgentGym, una fila por paso) con 2.377 filas de reflexión generadas por el propio modelo base. Para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecutó en el entorno y el modelo escribió cinco reflexiones con el prompt del artículo (sección 4.3). Una reflexión se conservaba si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la acción experta; se usó la primera que cumplía los criterios y se descartó el estado si ninguna lo hacía. La metodología sigue el artículo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

## Capacidades

- Ejecución de tareas de agente en el entorno TextCraft: interpretación de objetivos, planificación de acciones y generación de comandos dentro del juego.
- Razonamiento multi-paso con hasta 20 rondas por episodio en la evaluación declarada.
- Generación de texto y razonamiento general heredados de Qwen2.5-7B-Instruct, aunque no validados específicamente en este checkpoint.
- Capacidad de reflexión sobre resultados de acciones alternativas, aprendida durante el entrenamiento con datos de auto-reflexión filtrados.
- Soporte de conversaciones multiturno, ya que la pérdida se aplica a todos los turnos del asistente.
- No se declara soporte explícito de tool calling, function calling, visión, audio ni modo de pensamiento en la model card; se desconoce si el ajuste preserva estas capacidades del modelo base.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir y analizar el efecto de las reflexiones autogeneradas frente a datos exclusivamente expertos en el entorno TextCraft, usando este checkpoint como referencia del brazo "SRreal".
- Evaluación comparativa de checkpoints: al liberarse varios checkpoints del mismo schedule, permite estudiar la evolución de la tasa de éxito a lo largo del entrenamiento (por ejemplo, comparando la actualización 150 con la 168).
- Estudio de metodologías de early experience: servir como artefacto para replicar el pipeline de generación de reflexiones descrito en la sección 4.3 del artículo de Zhang et al.
- Generación de trayectorias sintéticas para entornos tipo TextCraft: el modelo puede producir secuencias de acciones que luego se filtran o se comparan con trayectorias expertas para aumentar datos de entrenamiento.
- Análisis de robustez y alucinación en agentes: al ser un fine-tune sobre un entorno concreto, permite medir cómo el ajuste afecta a la tendencia del modelo a proponer acciones inválidas o no ejecutables.
- Base para experimentos de destilación o ajuste posterior: al estar bajo licencia Apache 2.0 y en safetensors, puede servir como punto de partida para nuevos ajustes en entornos de agente similares.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos retenidos, 20 rondas, temperatura 0,4, top-p 1,0) | Tasa de éxito | 38,8 % en este checkpoint (actualización 150) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para este checkpoint. El conjunto de test son 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada, y no existe conjunto de validación separado: los checkpoints se comparan sobre el mismo test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB solo para los pesos, más memoria para el contexto y el runtime (aproximadamente 18-22 GB en total según implementación y longitud de contexto).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB para los pesos; en 4 bits, aproximadamente 4-5 GB, aunque no se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: A100 40 GB u H100 para reproducir el entorno de entrenamiento y para inferencia en bf16 con lotes grandes; también válidas A10G, L40S o RTX 4090 para inferencia con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no publicados), y transformers con PyTorch para uso directo en investigación.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito en TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.150.168 | 7,6 B | 4.096 (entrenamiento) | 38,8 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (modelo base, sin ajuste) | 7,6 B | 32.768 | No disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints del mismo autor en el schedule | 7,6 B | 4.096 (entrenamiento) | No disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (agentes ajustados para TextCraft) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint corresponde a la actualización 150 de 168, por lo que no representa el modelo final del schedule.
- Solo se publican los pesos; no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta.
- No existe conjunto de validación separado: los checkpoints se comparan sobre el mismo test, de modo que la tasa de éxito del 38,8 % es optimista.
- El protocolo de evaluación (temperatura 0,4, top-p 1,0, 20 rondas) no procede del artículo original, que no incluye TextCraft, lo que limita la comparabilidad con otros trabajos.
- El ajuste está especializado en el entorno TextCraft; su rendimiento en tareas generales de texto, código o razonamiento no se ha validado y puede haberse degradado.
- No se declaran idiomas soportados ni se ha validado el comportamiento multilingüe tras el ajuste.
- Riesgo de alucinación y de generar acciones no ejecutables en el entorno, inherente a los modelos de agente; no se han publicado análisis de sesgos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo es un artefacto de investigación sin garantías de calidad en producción.
- El nombre del modelo y la model card no documentan el pipeline de inferencia ni los prompts exactos de evaluación, lo que complica la reproducción externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.150.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Artículo de referencia (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio AgentGym (AgentTraj-L): no disponible en la información proporcionada
- LlamaFactory: no disponible en la información proporcionada
