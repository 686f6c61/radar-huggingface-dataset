# patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.150.177

## Resumen

`textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.150.177` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en actuar como agente en el entorno TextCraft, un benchmark de tareas basadas en crafting de objetos descritas en lenguaje natural dentro del ecosistema AgentGym. El objetivo es que el modelo aprenda a resolver episodios multi-turno de TextCraft mediante razonamiento paso a paso y reflexión sobre experiencias previas.

El entrenamiento sigue la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas liberadas con reflexiones generadas por un modelo profesor (Qwen3.8-27B) a partir de los resultados reales de acciones alternativas del modelo base. El checkpoint publicado corresponde a la actualización 150 de un schedule de 177 actualizaciones, es decir, aproximadamente 0,85 épocas sobre 5.649 filas de entrenamiento. El resultado declarado es una tasa de éxito del 42,9% en el conjunto de test de 170 objetivos de TextCraft.

Se trata de un modelo de nicho, orientado a investigación en agentes y aprendizaje por experiencia temprana, no a uso general. Su relevancia radica en demostrar que un modelo de 3B parámetros puede adquirir habilidades de agente en entornos específicos mediante SFT con datos de reflexión curados, y sirve como referencia reproducible para estudiar la metodología de early experience en entornos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; el modelo base soporta hasta 128K) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors bf16 se puede cuantizar a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | No disponible (hereda los del modelo base, principalmente inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3,6B parámetros, idéntico en arquitectura a `Llama-3.2-3B-Instruct` (atención con RoPE, GQA, activación SwiGLU). El ajuste fino es completo (todos los parámetros), en bf16, con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB en paralelo de datos. El optimizador es paged AdamW 8-bit con learning rate 5e-06, schedule coseno con 3% de warmup, semilla 0, batch de 32 filas (8 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre cada turno del asistente en filas multi-turno.

Los datos de entrenamiento combinan 2.992 pasos expertos liberados de AgentGym (AgentTraj-L, 374 trayectorias) con 2.657 filas de reflexión generadas por Qwen3.8-27B (thinking off) a partir de resultados reales de acciones alternativas del modelo base ejecutadas en el entorno. Las reflexiones se filtraron para que fueran completas, evitaran palabras prohibidas y llevaran al modelo base a la acción experta. El conjunto de test son 170 objetivos de TextCraft sin trayectoria de entrenamiento, evaluados en episodios de hasta 20 rondas con temperatura 0,4 y top-p 1,0. No hay conjunto de validación separado, por lo que la métrica del mejor checkpoint es optimista.

## Capacidades

- Generación de texto y razonamiento paso a paso en el dominio de TextCraft (crafting de objetos en lenguaje natural).
- Ejecución de episodios multi-turno como agente: observa el estado del entorno, propone acciones y recibe feedback.
- Razonamiento reflexivo: el entrenamiento incluye filas de reflexión que modelan la evaluación de acciones alternativas.
- Soporte de tool calling / function calling: heredado del modelo base Llama-3.2-3B-Instruct.
- Capacidades multilingües: heredadas del modelo base, principalmente inglés.
- No dispone de visión, audio ni modo thinking explícito más allá del prompt.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir y extender la metodología de early experience evaluando el checkpoint en TextCraft y entornos similares de AgentGym.
- Baseline para comparativas de SFT con reflexión: usar este modelo como referencia frente a variantes con distintos profesores (Qwen, Llama) o distintas políticas de filtrado de reflexiones.
- Estudio de currículos de datos: analizar el efecto de mezclar pasos expertos con reflexiones sintéticas en la tasa de éxito de un agente de 3B.
- Generación de trayectorias sintéticas: emplear el modelo para producir episodios de TextCraft que sirvan como datos de entrenamiento para modelos mayores.
- Evaluación de robustez en entornos de texto: medir la degradación del modelo al cambiar el formato de observación o el conjunto de recetas.
- Prototipado de agentes de bajo coste: desplegar el modelo en una GPU consumer para experimentar con pipelines de agente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| TextCraft (170 objetivos held-out) | 42,9% tasa de éxito | Checkpoint 150/177, temp 0,4, top-p 1,0, máx. 20 rondas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos; con overhead de inferencia, entre 8 y 10 GB.
- VRAM estimada en cuantización 8-bit: aproximadamente 4 GB; en 4-bit: aproximadamente 2,5 GB.
- GPU recomendadas: A100 40GB (usada en entrenamiento), H100, RTX 4090 (24 GB) para bf16; RTX 3090/4080 para cuantización.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superior con cuantización, y en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.150.177 | 3,6B | 4.096 (entrenamiento) | Agente TextCraft | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Uso general | llama3.2 | Hugging Face |
| osunlp/early-experience (referencia) | No disponible | No disponible | Metodología de early experience | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para TextCraft; su rendimiento fuera de ese dominio no está caracterizado y probablemente sea inferior al del modelo base.
- Sin conjunto de validación: la métrica del 42,9% es optimista porque el checkpoint se seleccionó sobre el mismo test set.
- Contexto de entrenamiento limitado a 4.096 tokens, aunque el modelo base soporte 128K; el comportamiento más allá de esa longitud no está validado.
- Riesgo de alucinación y de acciones inválidas en el entorno, especialmente en estados no vistos durante el entrenamiento.
- Sesgos heredados del modelo base Llama-3.2-3B-Instruct y de los datos de AgentGym.
- Licencia llama3.2: permite uso comercial con condiciones (atribución, política de uso aceptable de Meta); revisar los términos antes de producción.
- Solo se publican pesos; no se incluye el estado del optimizador, lo que dificulta reanudar el entrenamiento.
- El nombre del modelo y la model card asumen familiaridad con la nomenclatura del autor; la reproducibilidad depende de los datasets referenciados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.150.177
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de early experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper de la metodología: https://arxiv.org/abs/2510.08558
- AgentGym: https://github.com/WooooDyy/AgentGym
