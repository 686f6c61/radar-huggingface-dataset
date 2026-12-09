# noMushroom/samrpo-table6_adaptive-gd2po_hard_s43

## Resumen

samrpo-table6_adaptive-gd2po_hard_s43 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un método de aprendizaje por refuerzo con múltiples recompensas). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parámetros, y se ha afinado con GD²PO con máscara dura (hard mask) para tareas de razonamiento matemático.

El objetivo del entrenamiento es el control adaptativo de la longitud de razonamiento: la recompensa combina corrección de la respuesta con una penalización cuadrática de longitud dentro de una ventana objetivo de 1024 a 2048 tokens. El resultado es un modelo que produce cadenas de razonamiento relativamente cortas (una media de 499 tokens en la evaluación externa) manteniendo una precisión razonable en benchmarks matemáticos.

Es relevante como artefacto de reproducibilidad de un paper: corresponde a la configuración de la Tabla 6 (segunda ejecución, semilla 43), y el propio autor advierte que los pesos no son los de la primera ejecución cuyos números se reportan en el paper, ya que el muestreo de rollouts no es determinista. No es un modelo pensado para producción, sino para estudiar dinámicas de RL y longitud de razonamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el límite de respuesta usado en entrenamiento y evaluación es de 4096 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en float32; admite cuantización estándar vía transformers/GGUF, pero el autor no la documenta) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, heredado de DeepSeek-R1-Distill-Qwen-7B (destilación de DeepSeek-R1 sobre Qwen2.5-7B). Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo: GD²PO con máscara dura y múltiples recompensas (multi-reward), en la variante SA-MRPO. La recompensa combina la corrección de la respuesta con una recompensa cuadrática de longitud con L_min = 1024 y L_max = 2048 tokens, lo que incentiva cadenas de razonamiento dentro de esa ventana.

El entrenamiento se realizó durante una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un límite de respuesta de 4096 tokens. El checkpoint publicado corresponde a la semilla 43 y es la segunda ejecución de esa configuración; la primera, cuyos resultados aparecen en el paper, ya no está disponible. La diferencia entre ambas ejecuciones se atribuye a la no determinación del muestreo de rollouts.

## Capacidades

- Generación de texto y razonamiento paso a paso en el estilo de DeepSeek-R1, con etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento matemático: es la capacidad central entrenada, evaluada en AIME24, AMC23, MATH500 y Minerva.
- Generación de código y conocimiento general heredados del modelo base, aunque no se han evaluado en esta ficha.
- Conversación multi-turno (tag conversational), aunque el entrenamiento RL se centró en problemas matemáticos de un solo turno.
- Control de longitud de razonamiento: el modelo tiende a producir cadenas más cortas que el base gracias a la recompensa de longitud.
- Tool calling / function calling: no disponible (no documentado por el autor).
- Capacidades de agente multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Investigación en RL para LLM: reproducir o comparar la configuración de la Tabla 6 del paper SA-MRPO, ejecutando el código de evaluación (`python -m samrpo.evaluate`) sobre este checkpoint.
- Estudio del control de longitud de razonamiento: analizar cómo la recompensa cuadrática con ventana (1024, 2048) afecta a la distribución de tokens de respuesta frente al modelo base.
- Evaluación de robustez de métodos multi-recompensa: comparar esta ejecución (semilla 43, segunda corrida) con otras semillas o configuraciones para medir la varianza entre rollouts.
- Benchmarking de razonamiento matemático: usar el modelo como baseline en AIME24, AMC23, MATH500 y Minerva con decodificación greedy y límite de 4096 tokens.
- Destilación o generación de datos sintéticos de razonamiento matemático: producir cadenas de razonamiento cortas (media de ~500 tokens) para entrenar modelos más pequeños.
- Docencia y divulgación: ilustrar en un curso o blog cómo se comporta un modelo de 7B tras RL con penalización de longitud, comparando precisión y longitud media de respuesta.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 13,33 | 621 |
| AMC23 | 83 | 50,60 | 547 |
| MATH500 | 500 | 69,60 | 410 |
| Minerva | 272 | 24,26 | 419 |
| Media | — | 39,45 | 499 |

No se han publicado en la información disponible resultados comparativos con el modelo base ni con otras configuraciones del paper.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- En bf16/fp16: unos 15,2 GB de pesos; cabe en una RTX 4090 (24 GB) con margen para contexto moderado.
- En cuantización de 8 bits: ~7,6 GB; en 4 bits: ~3,8 GB, lo que permite ejecución en GPUs consumer de 8-12 GB (RTX 3060, 4060, 4070) mediante bitsandbytes o GGUF.
- Despliegue: compatible con transformers, text-generation-inference (tag endpoints_compatible) y, previsiblemente, vLLM y llama.cpp/Ollama tras conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gd2po_hard_s43 | 7,6 B | no disponible | RL (GD²PO, multi-reward) sobre DeepSeek-R1-Distill-Qwen-7B | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | 131.072 tokens (según model card del base) | Destilación de DeepSeek-R1 sobre Qwen2.5-7B | MIT | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 131.072 tokens | SFT + RLHF | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de Qwen2.5-7B-Instruct en la información proporcionada para establecer una comparación cuantitativa fiable; los valores de contexto del modelo base se citan de su model card pública y no han sido verificados en esta ficha.

## Limitaciones y advertencias

- No reproducibilidad exacta: es la segunda ejecución de la configuración; los números del paper corresponden a la primera, cuyos pesos ya no existen. Los resultados pueden diferir de los publicados.
- Precisión baja en benchmarks difíciles: 13,33 % en AIME24 y 24,26 % en Minerva, lejos de un modelo de razonamiento de producción.
- Entrenamiento muy corto (149 pasos, una época) y sobre un único dataset (DeepScaleR-Preview), lo que limita la generalización fuera del dominio matemático.
- Riesgo de alucinación heredado del modelo base y no mitigado específicamente en este ajuste.
- Idiomas soportados no documentados; el comportamiento multilingüe no está evaluado.
- Sin datos sobre sesgos, seguridad, tool calling ni capacidades de agente.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint de investigación no se recomienda su despliegue en producción sin evaluación adicional.
- El repositorio ocupa 30,5 GB por almacenar pesos en float32, lo que encarece el alojamiento y la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gd2po_hard_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Paper y código de SA-MRPO: no disponible en la información proporcionada (la model card referencia `samrpo/configs/table6_adaptive.yaml` en el código del proyecto, sin URL).
