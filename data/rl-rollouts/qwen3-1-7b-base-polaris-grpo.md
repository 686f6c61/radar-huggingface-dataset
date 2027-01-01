# rl-rollouts/Qwen3-1.7B-Base-Polaris-GRPO

## Resumen

`rl-rollouts/Qwen3-1.7B-Base-Polaris-GRPO` es el checkpoint final (paso 1000) de un ajuste por refuerzo con GRPO online aplicado sobre el modelo base `Qwen/Qwen3-1.7B-Base` de Alibaba Qwen, dentro del conjunto de experimentos «Polaris-53K» descrito en el artículo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*. Lo publica el usuario `rl-rollouts`, que acompaña el modelo con el conjunto de datos de rollouts generados durante el propio entrenamiento.

Se trata de un modelo de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) en precisión bfloat16, con pesos completos en formato safetensors y un tamaño de repositorio de 3,5 GB. El objetivo declarado del experimento es estudiar si el aprendizaje por refuerzo puede recuperarse a partir de los propios rollouts de una ejecución de RL, de modo que el modelo sirve tanto como política final entrenada como referencia reproducible para investigaciones sobre RL y GRPO en modelos de lenguaje pequeños.

Su relevancia ahora radica en que demuestra una metodología de RL (GRPO online con registro completo de rollouts y fusión de pesos desde shards FSDP mediante `model_merger` de verl) aplicable a modelos de 1,7B de parámetros que pueden entrenarse y desplegarse en hardware de consumo. La licencia Apache 2.0, heredada del modelo base, facilita la reutilización tanto en investigación como en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen3-1.7B-Base; no se detalla en la model card) |
| Parametros totales | 1.720.574.976 (aprox. 1,7B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (a verificar en la ficha del modelo base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | No disponible en el repo; pesos publicados en bfloat16 safetensors |
| Idiomas soportados | No disponibles en la model card (el Hub no declara idiomas) |
| Licencia | Apache-2.0 (licencia del modelo base) |
| Formato de pesos | safetensors (bfloat16), 3,5 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un Transformer causal denso de Qwen3, y ha sido ajustado con GRPO (Group Relative Policy Optimization) en modo online durante 1000 pasos. La ejecución se corresponde con el ajuste «Qwen3-1.7B-Base / Polaris-53K» del artículo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027, autoría y arXiv ID pendientes de añadir en la model card). El nombre Polaris-53K sugiere un conjunto de prompts o datos de 53.000 elementos, aunque la model card no detalla el dataset ni la función de recompensa.

Los pesos finales se han obtenido fusionando los 16 shards FSDP de `global_step_1000/actor` con `model_merger` de verl y exportando en bf16 safetensors. No se incluye estado de optimizador. Como contribución destacable, el autor publica además los rollouts del entrenamiento en el dataset `rl-rollouts/Qwen3-1.7B-Base-Polaris-GRPO-rollouts`, lo que permite reproducir el entrenamiento offline a partir de las propias trayectorias generadas por el modelo (la tesis central del artículo). No se documenta en la información disponible el uso de RLHF, DPO ni SFT adicional.

## Capacidades

- Generación de texto en inglés y en otros idiomas heredados del modelo base, aunque la model card no confirma idiomas soportados oficialmente.
- Razonamiento y resolución de problemas como consecuencia del ajuste con GRPO en el conjunto de prompts Polaris-53K; el dominio concreto de las recompensas no está documentado.
- Ajuste de comportamiento al señal de recompensa del entrenamiento GRPO, con especial interés en tareas de razonamiento de formato verificable.
- Al ser la base `Qwen3-1.7B-Base` (sin ajuste de instrucciones), las capacidades de chat y de formato conversacional no están garantizadas: el uso recomendado en la model card es como modelo causal (`AutoModelForCausalLM`), sin chat template específico para instruct.
- Capacidad de servir como política de referencia reproducible para estudiar recuperación de RL a partir de rollouts propios.
- No se documentan soporte explícito de tool calling ni de function calling, ni modo de pensamiento dedicado, ni capacidades multimodales, en la información disponible.

## Casos de uso

- Investigación en RL sobre LLMs: reproducir el experimento Polaris-53K empleando el dataset de rollouts publicado junto al modelo para verificar si el ajuste puede recorrerse offline sin nuevas generaciones en línea.
- Servir como política de referencia (actor final) en comparaciones GRPO frente a PPO, DPO o SFT en modelos de 1,7B, ya que el checkpoint corresponde exactamente al paso 1000 reportado en el artículo.
- Generación de texto generalista en entornos con memoria limitada: al ser un modelo de 1,7B en bf16 (~3,4 GB de VRAM), es viable en GPUs de consumo para pruebas de inferencia y evaluación de razonamiento.
- Base para ajustes posteriores (SFT, DPO) en dominios específicos: al no ser un modelo instruct, es un punto de partida adecuado cuando se quiere construir un asistente desde cero con datos propios.
- Evaluación de técnicas de fusión de pesos FSDP (como `model_merger` de verl): el repo permite comprobar la corrección del pipeline de merging de 16 shards a un único safetensors.
- Benchmarking de modelos de razonamiento a escala 1,7B en laboratorio: utilizable como baseline de RL entrenado en tareas con recompensa automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, GSM8K, HumanEval ni de ningún otro bench, ni comparaciones numéricas con otros modelos tras el ajuste GRPO.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 3,5 GB para los pesos, más memoria de activaciones y KV cache; se recomiendan al menos 6-8 GB de VRAM para inferencia cómoda con contextos moderados.
- GPU recomendadas: RTX 4090, RTX 3090, A100 40/80 GB o H100 para entrenamiento y evaluación a mayor escala; una RTX 3060 de 12 GB o RTX 4070 bastan para inferencia en bf16.
- Cabe en GPU de consumo: sí, siempre que tenga 8 GB o más de VRAM en bf16; en cuantización 4-bit (si se generase) sería viable en 6 GB.
- Opciones de despliegue: el snippet oficial usa Hugging Face `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`); no se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI, pero al estar en safetensors bf16 son opciones habituales a probar.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-rollouts/Qwen3-1.7B-Base-Polaris-GRPO | 1,72B | No disponible en la model card | GRPO online, paso 1000 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | No disponible en la ficha proporcionada | Preentrenamiento | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | aprox. 1,7B | No disponible en la ficha proporcionada | SFT + RL de instrucciones | Apache-2.0 | Hugging Face |
| Otros modelos 1-2B de razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación principal es con el modelo base original (`Qwen3-1.7B-Base`), del que este checkpoint difiere solo en el ajuste GRPO; y con la variante instruct (`Qwen3-1.7B`), que incorpora chat template y alineación de instrucciones ausentes aquí. No hay benchmarks en la información disponible para cuantificar la mejora del ajuste GRPO.

## Limitaciones y advertencias

- No es un modelo instruct: al partir de la base Qwen3-1.7B-Base, no tiene chat template ni alineación conversacional; su uso como asistente requiere SFT o prompts cuidadosamente formateados.
- Riesgo de alucinación estándar de un modelo de 1,7B preentrenado; el ajuste GRPO sobre Polaris-53K no garantiza fidelidad factual fuera de los dominios entrenados.
- La model card no documenta el conjunto de datos, las recompensas ni la composición de Polaris-53K, lo que limita la evaluación de sesgos y de generalización.
- Sin métricas de benchmarks publicadas no es posible validar empíricamente el efecto del RL con GRPO frente al modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del base; el autor no ofrece garantías.
- Repositorio creado y actualizado en 2027-01-01, con 0 descargas y 0 likes: no existe todavía validación comunitaria ni documentación adicional más allá de la model card mínima.
- No se incluye estado de optimizador ni código de entrenamiento en este repo; la reproducibilidad depende del dataset de rollouts y del código de verl.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-Polaris-GRPO
- Dataset de rollouts del entrenamiento: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-Polaris-GRPO-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
