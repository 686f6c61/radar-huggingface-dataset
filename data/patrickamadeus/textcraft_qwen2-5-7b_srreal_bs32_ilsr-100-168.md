# patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.100.168

## Resumen

textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.100.168 es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen2.5-7B-Instruct realizado por el usuario patrickamadeus para la tarea TextCraft, un entorno de agente basado en texto que requiere manipular objetos mediante comandos de crafteo. El modelo forma parte de la línea de trabajo "early experience" (Zhang et al., arXiv 2510.08558) y se entrena sobre las filas expertas publicadas por osunlp/early-experience, complementadas con filas de autorreflexión generadas por el propio modelo base a partir de resultados reales de acciones alternativas.

Se trata de un transformer denso de 7.615.616.512 parámetros (7,6 mil millones), derivado de la arquitectura Qwen2, con licencia Apache 2.0 y pesos en formato safetensors. El checkpoint liberado corresponde a la actualización 100 de un total de 168 (aproximadamente 0,60 épocas sobre 5.369 filas de entrenamiento), por lo que no es el modelo final de la programación sino una instantánea intermedia.

Su relevancia es acotada y experimental: no es un modelo de propósito general, sino un artefacto de investigación para evaluar si el aprendizaje por experiencia temprana con autorreflexión mejora la capacidad de un agente de 7B en tareas de planificación y manipulación simbólica. El autor reporta una tasa de éxito del 35,9% en el conjunto de prueba de 170 objetivos TextCraft retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino completo |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Qwen2.5 no confirmado en la información disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (heredados presumiblemente de Qwen2.5-7B-Instruct, pero no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repositorio | 15,2 GB |
| Epocas de entrenamiento | 0,60 sobre 5.369 filas (checkpoint 100 de 168) |
| Framework de entrenamiento | LlamaFactory (supervised fine-tuning, full parameters, bf16, gradient checkpointing) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-7B-Instruct: un transformer denso decoder-only con atención completa, sin mezcla de expertos ni mecanismos híbridos SSM. El ajuste fino es completo (todos los parámetros), no LoRA ni adaptadores, realizado con LlamaFactory en bf16 con gradient checkpointing, distribuido en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos. Se usa el optimizador paged AdamW de 8 bits con tasa de aprendizaje 5e-06, programación coseno con 3% de warmup y semilla 0. El lote es de 32 filas por actualización (8 por GPU) con longitud máxima de 4.096 tokens, y la pérdida se calcula sobre cada turno del asistente en las filas multiturno.

Los datos de entrenamiento combinan 2.992 pasos expertos publicados (374 trayectorias de AgentGym AgentTraj-L en el subconjunto textcraft) con 2.377 filas de reflexión escritas por el propio modelo base. Para generar estas reflexiones, el modelo base propuso acciones alternativas para cada estado experto, las ejecutó en el entorno y redactó cinco reflexiones con el prompt del artículo; se conservó una reflexión si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la acción experta. El conjunto de prueba son 170 objetivos TextCraft sin trayectoria de entrenamiento publicada, evaluados con un episodio por objetivo, máximo 20 rondas, temperatura 0,4 y top-p 1,0. No hay conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuación del mejor checkpoint es optimista.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Qwen2.5-7B-Instruct.
- Ejecución de tareas de agente en el entorno TextCraft: interpretación de observaciones, planificación de comandos de crafteo y manipulación de objetos.
- Razonamiento multi-paso dentro de un episodio de hasta 20 rondas.
- Aprendizaje por autorreflexión: el modelo ha sido entrenado con reflexiones generadas por sí mismo a partir de resultados reales de acciones alternativas.
- Soporte de conversación multiturno (la pérdida se aplica a cada turno del asistente).
- Capacidades de tool calling y function calling: no confirmadas explícitamente en la información disponible; presumiblemente heredadas del modelo base, pero no declaradas por el autor.
- Capacidades multilingües: no declaradas en la model card.
- Modo thinking, visión o audio: no disponibles en esta variante.

## Casos de uso

- Investigación en aprendizaje por experiencia temprana: el modelo sirve como punto de comparación para estudiar si las reflexiones generadas por el propio modelo base, validadas por ejecución real en el entorno, mejoran la política de un agente de 7B frente al ajuste solo con trayectorias expertas.
- Evaluación de agentes en entornos textuales: reproducción del protocolo de prueba del autor (170 objetivos retenidos, 20 rondas, temperatura 0,4) para medir la tasa de éxito en TextCraft y comparar checkpoints intermedios.
- Estudio de checkpoints intermedios: al liberarse la actualización 100 de 168, permite analizar la curva de aprendizaje y el efecto del número de actualizaciones sobre la tasa de éxito.
- Generación de datos sintéticos de reflexión: el modelo puede emplearse para proponer acciones alternativas y redactar reflexiones en dominios similares, replicando la metodología del artículo.
- Base para ajustes posteriores en tareas de planificación simbólica: al ser un full fine-tune con licencia Apache 2.0, puede reutilizarse como inicialización para otros entornos de agente con comandos estructurados.
- Docencia y experimentación con LlamaFactory y DeepSpeed ZeRO-3: la configuración documentada (bf16, gradient checkpointing, paged AdamW 8-bit, 4×A100 40GB) sirve como receta reproducible para ajustes completos de modelos de 7B.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos retenidos, 20 rondas, temp. 0,4, top-p 1,0) | Tasa de éxito | 35,9% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para este checkpoint. Tampoco se ofrecen comparaciones numéricas con el modelo base ni con otras variantes del mismo autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB solo para pesos, más memoria para el KV cache y activaciones; con contexto de 4.096 tokens y lote pequeño, un total práctico de 20-24 GB.
- GPU profesionales recomendadas: A100 40GB u 80GB, H100, L40S; el entrenamiento documentado usó 4×A100 40GB con ZeRO-3.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con lote 1 y contexto moderado; en RTX 3090 (24 GB) de forma ajustada; en GPUs de 16 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: al ser pesos safetensors de Qwen2, es compatible con vLLM, TGI y transformers; para llama.cpp u Ollama haría falta convertir los pesos a GGUF, paso no documentado en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.100.168 | 7,6B | 4.096 (entrenamiento) | Agente TextCraft | Apache 2.0 | Hugging Face, 34 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 (nativo Qwen2.5) | Propósito general | Apache 2.0 | Hugging Face, ampliamente disponible |
| Variantes TextCraft del mismo autor (otros checkpoints y brazos) | 7,6B | 4.096 | Agente TextCraft | Apache 2.0 | No confirmadas en la información disponible |

No se dispone de datos de rendimiento de las alternativas en el benchmark TextCraft dentro de la información proporcionada, por lo que no es posible una comparación numérica rigurosa.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 100 de 168 (0,60 épocas); no es el modelo final de la programación y su rendimiento puede no representar el del entrenamiento completo.
- Evaluación optimista: no hay conjunto de validación separado; los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la tasa de éxito del 35,9% está sesgada al alza.
- Protocolo de prueba no estándar: el artículo de referencia no incluye TextCraft, y el protocolo (170 objetivos, 20 rondas, temperatura 0,4) es una elección del autor, no un estándar de la literatura; la comparación con otros trabajos es difícil.
- Especialización estrecha: el ajuste está orientado a un único entorno de agente textual; su rendimiento en tareas generales de texto, código o matemáticas no se ha medido y podría haberse degradado respecto al modelo base.
- Riesgo de alucinación: inherente a los modelos de 7B; en entornos de agente, una acción inválida o un comando mal formado puede hacer fracasar el episodio completo.
- Idiomas no declarados: la model card no especifica qué idiomas soporta el ajuste; no se garantiza un comportamiento multilingüe tras el fine-tune.
- Sin cuantizaciones publicadas: solo hay safetensors en bf16; el despliegue en hardware limitado requiere convertir los pesos por cuenta propia.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen2.5-7B-Instruct, no evaluados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de osunlp/early-experience pueden tener condiciones adicionales que conviene revisar antes de un uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.100.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Artículo de referencia (Agent Learning via Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Framework LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- DeepSpeed ZeRO-3: https://www.deepspeed.ai/tutorials/zero/
