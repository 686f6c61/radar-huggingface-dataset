# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus y publicado en Hugging Face. El modelo está especializado en la tarea TextCraft, un entorno de razonamiento multi-paso orientado a objetivos donde el modelo debe generar secuencias de acciones a partir de estados textuales. No se trata de un modelo de propósito general, sino de un artefacto de investigación entrenado mediante imitación de trayectorias expertas (imitation learning).

El entrenamiento se realizó con LlamaFactory mediante SFT (supervised fine-tuning) sobre 2.992 trayectorias expertas liberadas del conjunto osunlp/early-experience, con un batch efectivo de 32 filas por paso y una longitud máxima de 4.096 tokens. El checkpoint publicado corresponde al paso 350 de un schedule de 515 pasos (aproximadamente 3,74 épocas), por lo que los pesos representan una instantánea intermedia del entrenamiento y no el modelo final.

El modelo reporta una tasa de éxito del 56,5 % en TextCraft sobre los 170 objetivos sin trayectoria liberada, evaluados con 20 rondas por episodio y temperatura 0,4. Su relevancia es acotada: sirve como referencia reproducible para investigación en imitación de agentes sobre entornos textuales, no como modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128K tokens segun el modelo base |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion publicada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de entrenamiento | SFT full fine-tune (LlamaFactory) |
| Dataset | osunlp/early-experience, textcraft/expert_sft.jsonl (2.992 trayectorias) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención agrupada (GQA). No se introducen modificaciones estructurales; el ajuste es un full fine-tune que actualiza todos los parámetros del modelo base.

El entrenamiento emplea SFT con LlamaFactory, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. Los datos son pares estado-acción derivados de 2.992 trayectorias expertas del entorno TextCraft, con una fila por paso. El checkpoint publicado corresponde al paso 350 de 515, es decir, una instantánea a mitad del schedule (no el modelo convergido). No se documenta RLHF, DPO ni ninguna innovación de decodificación (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento multi-paso limitado al dominio TextCraft (planificación de secuencias de acciones a partir de estados textuales).
- Imitación de políticas expertas: reproduce el estilo de acción de las trayectorias de osunlp/early-experience.
- Ejecución de episodios de hasta 20 rondas en el entorno TextCraft.
- Capacidades generales de instrucción heredadas del Llama 3.2 3B Instruct (conversación, código básico, matemáticas elementales), aunque no se han evaluado tras el ajuste.
- Soporte de tool calling y function calling: no documentado para este checkpoint; el modelo base lo soporta, pero el ajuste puede degradarlo.
- Soporte de agentes: sí, específicamente en el entorno TextCraft; no se documenta soporte de agentes generales.
- Capacidades multilingües: no evaluadas; se heredan del modelo base sin verificación.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en imitation learning: usar el checkpoint como referencia reproducible para comparar métodos de SFT sobre TextCraft, dado que el nombre codifica batch, pasos y épocas.
- Reproducción de experimentos de agentes textuales: cargar los pesos en el paso 350 para replicar la tasa de éxito del 56,5 % reportada por el autor.
- Estudio de checkpoints intermedios: analizar cómo evoluciona la política entre el paso 350 y el 515 comparando snapshots.
- Baseline para entornos de planificación textual: servir como punto de partida para fine-tunes posteriores en tareas de estado-acción similares.
- Evaluación de robustez de Llama 3.2 3B tras SFT de dominio: medir la degradación de capacidades generales (conversación, código) tras el ajuste.
- Docencia y divulgación: ejemplo didáctico de nomenclatura de experimentos y de full fine-tune con LlamaFactory sobre un dataset pequeño (2.992 filas).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| TextCraft | Tasa de exito (%) | 56,5 | 170 objetivos sin trayectoria, 1 episodio cada uno, 20 rondas, temperatura 0,4 (D-86), pesos en update 350 de 515 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,5 GB (requiere cuantizar manualmente, ya que no hay variantes publicadas).
- GPU recomendadas: A100 40 GB, H100, L40S para bf16 sin cuantizar; RTX 4090, RTX 3090, RTX 4080 para bf16 con contexto corto; RTX 3060 12 GB o superior para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), Transformers con accelerate.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515 | 3,6B | 4.096 (entrenamiento) | TextCraft (imitation learning) | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Instruccion general | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (trayectorias) | no aplica | no aplica | Dataset de trayectorias expertas | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 350 de 515, por lo que no representan el modelo convergido ni el mejor checkpoint del schedule.
- Especialización estrecha: el modelo está ajustado para TextCraft; su rendimiento en tareas generales puede haberse degradado respecto al modelo base y no se ha medido.
- Dataset pequeño: 2.992 trayectorias implican unas 3,74 épocas; riesgo de sobreajuste al estilo de las trayectorias expertas.
- Riesgo de alucinación: alto en dominios fuera de TextCraft, ya que no se ha evaluado la retención de capacidades generales.
- Idiomas: no se han evaluado capacidades multilingües tras el ajuste; el modelo base soporta varios idiomas, pero el fine-tune puede haberlas reducido.
- Licencia llama3.2: uso comercial sujeto a la Llama 3.2 Community License (restricciones de escala, atribución "Built with Llama" y políticas de uso aceptable de Meta).
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ en el repo; el despliegue en hardware limitado requiere conversión manual.
- Sin evaluación de sesgos: no se documentan análisis de sesgo, toxicidad ni seguridad.
- Repo con pocas descargas (37) y sin likes: no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.350.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
