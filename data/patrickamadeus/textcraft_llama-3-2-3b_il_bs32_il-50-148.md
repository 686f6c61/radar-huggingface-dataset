# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.50.148

## Resumen

textcraft_Llama-3.2-3B_IL_bs32_IL.50.148 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea de agente TextCraft, un entorno de manipulación de recetas en Minecraft basado en texto. El modelo aprende por imitación (imitation learning) a partir de trayectorias expertas liberadas en el dataset osunlp/early-experience, y se publica como un checkpoint intermedio del entrenamiento (actualización 50 de 148) con el objetivo de servir como referencia reproducible para investigación en agentes.

El modelo no es un asistente conversacional de propósito general: es un artefacto de investigación que demuestra el uso de la metodología "early experience" (Zhang et al., arXiv 2510.08558) sobre un transformer decoder-only de 3.600 millones de parámetros. Se distribuye únicamente como pesos (sin estado del optimizador), en formato safetensors, y conserva la licencia Llama 3.2 del modelo base.

Su relevancia es acotada: sirve para estudiar cómo un modelo pequeño (3B) se comporta como agente multi-paso en un dominio estructurado, con una tasa de éxito reportada del 46,5% sobre 170 objetivos de test reservados. No está pensado para producción ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; el modelo base soporta 128K, no confirmado en este ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base; no declarados por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.600 millones de parámetros. El ajuste es un fine-tune completo de todos los parámetros en bf16 con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-2 sobre 2 x A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 5e-06, schedule coseno con 3% de warmup y semilla 0. El batch es de 32 filas por actualización (16 por GPU) y la longitud máxima de secuencia es de 4.096 tokens.

Los datos de entrenamiento son las 374 trayectorias expertas de TextCraft del dataset osunlp/early-experience (derivadas de AgentTraj-L de AgentGym), descompuestas en una fila por paso, lo que da 2.992 filas de entrenamiento. La pérdida se calcula sobre todos los turnos del asistente de cada fila, incluyendo filas multi-turno. El checkpoint publicado corresponde a la actualización 50 de un schedule de 148 (0,53 épocas). No hay conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista. La innovación metodológica es la aplicación de "early experience" (aprendizaje por experiencia temprana) sobre un agente textual.

## Capacidades

- Generación de texto y razonamiento multi-paso en el dominio de TextCraft (manipulación de recetas de Minecraft en formato textual).
- Ejecución de acciones de agente en un entorno estructurado, con hasta 20 rondas por episodio.
- Aprendizaje por imitación de trayectorias expertas; no se reporta entrenamiento con RLHF ni DPO.
- Soporte de tool calling / function calling: no disponible explícitamente; el modelo hereda el formato de chat de Llama 3.2 Instruct, pero no se documenta soporte de herramientas.
- Capacidades multilingües: no documentadas en este ajuste.
- Modo thinking, visión o audio: no disponibles.
- Capacidad especial: agente especializado en el benchmark TextCraft, no un asistente general.

## Casos de uso

- Investigación en agentes textuales: reproducir el experimento de early experience sobre TextCraft y comparar checkpoints intermedios frente al modelo base.
- Estudio de imitation learning en dominios estructurados: analizar cómo un modelo de 3B aprende secuencias de acciones a partir de 2.992 pasos expertos.
- Baseline para comparativas de agentes: usar la tasa de éxito del 46,5% como referencia frente a otros métodos (RL, prompting, modelos mayores) en el mismo entorno.
- Evaluación de robustez multi-paso: medir la degradación del modelo en episodios de hasta 20 rondas y su capacidad de recuperación tras acciones erróneas.
- Análisis de eficiencia de ajuste: comparar el coste de un full fine-tune en 2 x A100 40GB frente a alternativas LoRA en la misma tarea.
- Docencia y formación: ejemplo práctico de pipeline LlamaFactory + DeepSpeed ZeRO-2 para fine-tuning de agentes con pérdida en todos los turnos del asistente.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos reservados, 20 rondas, temp. 0.4, top-p 1.0) | Tasa de éxito | 46,5% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que la puntuación es optimista al no existir conjunto de validación separado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para secuencias de 4K tokens.
- VRAM estimada en cuantización 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (no se publican versiones GGUF oficiales; habría que generarlas).
- GPU recomendadas: A100 40GB u H100 para entrenamiento e inferencia de referencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF), transformers con el formato de chat de Llama 3.2.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32_IL.50.148 | 3,6B | 4.096 (entrenamiento) | Agente TextCraft | llama3.2 | Hugging Face, 39 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente TextCraft del paper early experience | no disponible | no disponible | Agente TextCraft | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas directas en TextCraft dentro de la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de Llama 3.2 Instruct; no se documentan evaluaciones de sesgo específicas.
- Riesgo de alucinación: alto fuera del dominio TextCraft; el modelo está especializado y no debe usarse como asistente general.
- Limitaciones de contexto: entrenado con longitud máxima de 4.096 tokens; no se confirma el comportamiento con contextos mayores aunque el modelo base soporte 128K.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento se realizó sobre datos en inglés de TextCraft.
- Licencia: llama3.2, con las restricciones de uso comercial de la licencia Llama 3.2 (política de uso aceptable, atribución "Built with Llama").
- Checkpoint intermedio: corresponde a la actualización 50 de 148; no es el modelo final del schedule.
- Sin estado del optimizador: no se puede reanudar el entrenamiento desde este checkpoint.
- Evaluación optimista: no hay conjunto de validación separado; la tasa de éxito del 46,5% está sobreestimada.
- Sin versión GGUF ni cuantizaciones publicadas: requiere conversión manual para despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
- Entorno de agente: AgentGym / AgentTraj-L (https://github.com/WooooDyy/AgentGym)
