# parkjo/Qwen2.5-Coder-1.5B-Instruct_grpo_ppl_adv_rollout_8_ent_0.0_kl_True_0.001_20260619_094333

## Resumen

Este repositorio contiene checkpoints intermedios de un ajuste fino mediante aprendizaje por refuerzo (RL) sobre el modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario parkjo. No se trata de un modelo nuevo entrenado desde cero, sino del resultado de un experimento de RL con el algoritmo GRPO (Group Relative Policy Optimization) aplicado al dominio de código, usando el framework verl de Volcengine y datos del conjunto prime_code. El nombre del repositorio codifica los hiperparámetros del experimento: 8 rollouts por prompt, entropía 0.0, coeficiente KL de 0.001 y una variante de ventaja basada en perplejidad (ppl_adv).

La relevancia es fundamentalmente experimental: se publican los checkpoints en bruto del entrenador (formato FSDP de verl), no un modelo listo para usar con pesos en safetensors. Para obtener un modelo utilizable hay que fusionar manualmente los fragmentos con la herramienta model_merger de verl. El modelo base, Qwen2.5-Coder-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parámetros especializado en código, con una ventana de contexto de 32.768 tokens.

Dado que el repositorio no incluye model card descriptiva, resultados de evaluación ni datos de rendimiento, esta ficha se apoya en las características conocidas del modelo base y en la información estructural que sí proporciona el autor sobre el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | no disponible en este repositorio (el modelo base admite GPTQ, AWQ, GGUF en sus repos derivados) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-Coder soporta principalmente ingles y chino, con cobertura limitada de otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | checkpoints FSDP de verl en fp32 (`.pt`), no safetensors ni GGUF |
| Framework de entrenamiento | verl (FSDP, world size 1) |
| Algoritmo | GRPO con ventaja basada en perplejidad, 8 rollouts, entropía 0.0, KL 0.001 |
| Pasos guardados | 50, 100, 150, 200 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención de tipo causal, normalización RMSNorm y activación SwiGLU, entrenado por Alibaba Qwen sobre un corpus extenso de código y texto. Sobre esta base, el autor aplica un ciclo de RL con GRPO usando verl: se generan 8 rollouts por prompt (rollout_8), se calcula la ventaja relativa dentro del grupo y se actualiza la política con un coeficiente KL de 0.001 frente a la política de referencia. La variante "ppl_adv" sugiere que la ventaja se deriva de una señal de perplejidad, y "ent_0.0" indica que no se añade término de entropía al objetivo.

El entrenamiento se realizó en el dominio de código con datos prime_code. Los checkpoints se guardan cada 50 pasos hasta el paso 200, en formato FSDP con un único rank (world size 1). No se conserva el estado del optimizador, solo el state dict del actor en fp32, el estado del scheduler de LR y RNG, la configuración y el tokenizador, además del estado del dataloader. No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de alineación.

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre código: explicación, depuración y refactorización.
- Relleno de código (fill-in-the-middle) en el modelo base, aunque no se confirma que se preserve tras el RL.
- Generación de texto general y respuesta a instrucciones (el modelo base es Instruct).
- Soporte de tool calling y function calling según las capacidades del modelo base Qwen2.5.
- Capacidades multilingües limitadas: el modelo base está orientado a inglés y chino.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en este repositorio.

## Casos de uso

- Investigación en RL para código: el repositorio sirve para reproducir o analizar la evolución de la política a lo largo de los pasos 50, 100, 150 y 200, comparando checkpoints intermedios.
- Estudio de variantes de ventaja: la señal ppl_adv y la ausencia de término de entropía permiten estudiar su efecto sobre la diversidad y la calidad de las soluciones generadas.
- Evaluación de la estabilidad del entrenamiento: al guardar checkpoints cada 50 pasos se puede medir la degradación o mejora de la política y el efecto del coeficiente KL.
- Generación de código asistida una vez fusionado el checkpoint: el modelo resultante puede emplearse para autocompletar y sugerir código en editores, gracias a los 32.768 tokens de contexto del modelo base.
- Fine-tuning posterior: los checkpoints fusionados pueden servir como punto de partida para ajustes adicionales con SFT o DPO en dominios específicos.
- Docencia y experimentación con verl: el repositorio ejemplifica la estructura de salida de verl con FSDP y sirve como plantilla para configurar experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3 GB para los pesos de 1.500 millones de parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 1,6 GB; en 4 bits, alrededor de 0,9 GB (estimaciones sobre el modelo base, no verificadas en este repositorio).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo base cuantizado; para fp16 se recomienda 8-12 GB.
- Cabe en GPU consumer: sí, el modelo base de 1.5B es apto para GPUs de gama media.
- Despliegue: los checkpoints deben fusionarse primero con `verl.model_merger`; después el modelo resultante puede servirse con vLLM, TGI, llama.cpp u Ollama tras la conversión a los formatos correspondientes.
- Latencia y throughput: no disponibles para este repositorio; en el modelo base se esperan decenas de tokens por segundo en GPUs consumer, pero no hay mediciones publicadas aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| parkjo/Qwen2.5-Coder-1.5B-Instruct_grpo... | 1.5B | 32.768 | no disponible | checkpoints FSDP, requiere fusión |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 (modelo base) | pesos safetensors listos para usar |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Apache 2.0 | pesos safetensors listos para usar |
| deepseek-ai/DeepSeek-Coder-1.3B-Instruct | 1.3B | 16.384 | DeepSeek License | pesos safetensors listos para usar |

La comparación con el modelo base es la más directa: este repositorio añade un ciclo de RL sobre el mismo, pero en un formato que exige un paso de conversión. Frente a alternativas de mayor tamaño como Qwen2.5-Coder-7B, el modelo de 1.5B sacrifica capacidad por ligereza y facilidad de despliegue en hardware modesto.

## Limitaciones y advertencias

- El repositorio contiene checkpoints en bruto de verl en fp32, no un modelo listo para inferencia; es imprescindible fusionarlos con `verl.model_merger`.
- No se guardó el estado del optimizador, lo que impide reanudar el entrenamiento desde estos checkpoints.
- No hay licencia declarada en el repositorio, lo que genera incertidumbre sobre el uso comercial; conviene remitirse a la licencia Apache 2.0 del modelo base.
- No se publican métricas de evaluación, por lo que se desconoce si el RL mejora o degrada el rendimiento respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en explicaciones de código y APIs.
- El modelo base está orientado a inglés y chino; el soporte de castellano es limitado.
- La entropía 0.0 y el coeficiente KL bajo pueden favorecer el colapso de la diversidad en las respuestas; no hay datos que lo confirmen.
- El nombre del repositorio incluye una fecha (20260619) posterior a la fecha de creación publicada, lo que sugiere posibles inconsistencias en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/parkjo/Qwen2.5-Coder-1.5B-Instruct_grpo_ppl_adv_rollout_8_ent_0.0_kl_True_0.001_20260619_094333
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Framework verl: https://github.com/volcengine/verl
