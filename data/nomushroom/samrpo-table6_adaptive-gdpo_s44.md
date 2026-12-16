# noMushroom/samrpo-table6_adaptive-gdpo_s44

## Resumen

samrpo-table6_adaptive-gdpo_s44 es un checkpoint de investigación publicado por el usuario noMushroom, derivado del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de un ajuste fino mediante refuerzo (RL) con el método GDPO (multi-reward) dentro de los experimentos SA-MRPO, orientado a mejorar el razonamiento matemático con un control adaptativo de la longitud de la respuesta. Concretamente, se entrena con una recompensa de corrección combinada con una recompensa cuadrática de longitud acotada entre 1024 y 2048 tokens.

El modelo parte de la arquitectura Qwen2 de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y se distribuye en formato safetensors float32 con licencia MIT. Su relevancia es acotada: no es un modelo de producción, sino un artefacto reproducible de un estudio sobre optimización de políticas con múltiples recompensas, pensado para evaluar cómo el control de longitud afecta a la precisión en tareas matemáticas.

La información disponible es limitada (tarjeta de modelo breve, sin datos de idiomas ni de cuantizaciones publicadas), por lo que varias especificaciones se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (límite de respuesta usado en entrenamiento: 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de tipo Qwen2 del checkpoint base DeepSeek-R1-Distill-Qwen-7B, que a su vez es un destilado de DeepSeek-R1 sobre Qwen2-7B. Sobre esa base se aplica un ajuste fino por aprendizaje por refuerzo con el método GDPO y el marco experimental SA-MRPO, usando una recompensa múltiple: corrección de la respuesta más una recompensa cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens (configuración "adaptive reasoning").

El entrenamiento se realizó durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de 4.096 tokens por respuesta. La semilla de entrenamiento fue 44. El repositorio contiene la política final en float32. No se detallan en la información disponible datos sobre composición del dataset más allá del nombre del conjunto, ni sobre técnicas adicionales como decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento matemático, con énfasis en problemas de competición (AIME, AMC, MATH, Minerva).
- Razonamiento de tipo cadena de pensamiento, heredado del modelo base DeepSeek-R1-Distill-Qwen-7B (la model card no menciona explícitamente etiquetas think, pero el base las utiliza).
- Control adaptativo de la longitud de respuesta durante el entrenamiento (recompensa de longitud entre 1024 y 2048 tokens).
- Generación de código y capacidades generales de lenguaje: no documentadas específicamente en la model card, aunque el modelo base las soporta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Evaluación reproducible de métodos de RL: el checkpoint sirve para reproducir los resultados de la Tabla 6, Tabla 4 y Figuras 2-3 del estudio SA-MRPO mediante el script `eval_math.py`, permitiendo comparar configuraciones de recompensa de longitud.
- Investigación en control de longitud de razonamiento: útil para estudiar el compromiso entre precisión y número de tokens generados (media de 478 tokens en la evaluación externa), relevante para reducir coste de inferencia en modelos de razonamiento.
- Generación de soluciones matemáticas paso a paso: con una precisión del 69,40 % en MATH500 y 50,60 % en AMC23, puede emplearse como baseline en pipelines de resolución de problemas matemáticos de nivel escolar y de competición.
- Benchmarking de destilados de razonamiento: como punto de comparación frente a otros ajustes del mismo modelo base (DeepSeek-R1-Distill-Qwen-7B) para medir el efecto del RL con múltiples recompensas.
- Experimentos académicos de RLHF/RLVR: la configuración (DeepScaleR-Preview, 256 prompts por paso, 4 respuestas por prompt) es replicable y sirve de referencia para diseñar nuevos experimentos de optimización de políticas.
- Fine-tuning posterior: al estar en float32 y con licencia MIT, puede usarse como punto de partida para ajustes adicionales en tareas matemáticas o de razonamiento específicas.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4.096 tokens:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 581 |
| AMC23 | 83 | 50,60 | 526 |
| MATH500 | 500 | 69,40 | 407 |
| Minerva | 272 | 25,74 | 399 |
| Media | — | 42,27 | 478 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: al publicarse en float32, los pesos ocupan aproximadamente 30,5 GB (tamaño del repo), por lo que se requiere una GPU con al menos ~32 GB de VRAM para cargarlo en precisión completa. Con cuantización a 8 bits (no publicada, pero factible con herramientas estándar) bajaría a ~8 GB, y a 4 bits a ~4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de 32 GB o más para float32. El script de evaluación usa `--tp` con 4 GPUs por defecto.
- Cabe en GPU de consumo: sí, tras cuantización a 4 u 8 bits, en tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB); en float32 no cabe en GPUs de consumo típicas.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados en la información disponible, aunque el formato safetensors es compatible con vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gdpo_s44 | 7,6 B | no disponible | 42,27 % de media (AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | no disponible | no disponible en la información proporcionada | MIT | Hugging Face |
| Otros ajustes RL del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 36 descargas y 0 likes; no hay evidencia de validación en producción.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados; la precisión media del 42,27 % en benchmarks matemáticos indica que falla en más de la mitad de los problemas de competición.
- La model card no documenta idiomas soportados, sesgos conocidos ni comportamiento fuera del dominio matemático.
- La evaluación se realizó con decodificación greedy y límite de 4.096 tokens; el rendimiento con muestreo u otras configuraciones no está documentado.
- La recompensa de longitud acotada a (1024, 2048) tokens puede sesgar las respuestas hacia esa franja, con posible pérdida de precisión en problemas que requieran razonamientos más largos.
- Licencia MIT: permite uso comercial, pero el modelo base y este checkpoint no incluyen garantías ni soporte.
- Los pesos en float32 implican un coste de almacenamiento y VRAM elevado (30,5 GB de repo) para un modelo de 7,6 B.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gdpo_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración del experimento en el código: `samrpo/configs/table6_adaptive.yaml` (repositorio de código no enlazado en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
