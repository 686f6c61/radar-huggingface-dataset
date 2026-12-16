# noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s43

## Resumen

samrpo-table6_adaptive-samrpo_g0.75_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de un modelo de generacion de texto de 7.615.616.512 parametros (~7,6 mil millones) entrenado con SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas) para mejorar el razonamiento matematico y controlar la longitud de las respuestas.

El checkpoint corresponde a la configuracion "adaptive reasoning" con gamma = 0,75 y semilla 43, utilizando una recompensa de correccion combinada con una recompensa cuadratica de longitud entre 1024 y 2048 tokens. Forma parte de los experimentos de la Tabla 6, Tabla 4 y Figuras 2, 3 y 5 de un trabajo de investigacion sobre SA-MRPO.

Su relevancia es fundamentalmente academica: sirve como artefacto reproducible para evaluar metodos de RL multi-recompensa sobre modelos de razonamiento destilados, con resultados publicados en cuatro benchmarks matematicos (AIME24, AMC23, MATH500 y Minerva). No es un modelo orientado a produccion general, sino a investigacion en entrenamiento por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso un limite de respuesta de 4096 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del base DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only denso de ~7,6B parametros. Sobre esa base se aplico un ajuste con SA-MRPO (gamma = 0,75), un metodo de aprendizaje por refuerzo con multiples recompensas que combina una recompensa de correccion con una recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens, en un esquema de "adaptive reasoning".

El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de respuesta de 4096 tokens. El repositorio contiene la politica final en float32. El checkpoint esta asociado a la configuracion `samrpo/configs/table6_adaptive.yaml` del codigo de liberacion.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, con respuestas de cadena de pensamiento (hereda el comportamiento de razonamiento del base DeepSeek-R1-Distill-Qwen-7B).
- Control adaptativo de la longitud de la respuesta: la recompensa de longitud empuja las respuestas hacia el rango de 1024-2048 tokens, reduciendo la verbosidad tipica de los modelos de razonamiento.
- Resolucion de problemas de competicion matematica (AIME, AMC, MATH, Minerva).
- Generacion de codigo y matematicas basicas, como capacidad heredada del base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo "thinking": heredado del base (etiquetas think de DeepSeek-R1), aunque no se documenta explicitamente en la model card.

## Casos de uso

- Evaluacion de metodos de RL multi-recompensa: el checkpoint permite reproducir los resultados de la Tabla 6 y comparar SA-MRPO frente a otras variantes de recompensa y longitudes objetivo, usando el script `scripts/eval_math.py` del codigo de liberacion.
- Investigacion sobre control de longitud en modelos de razonamiento: sirve para estudiar el compromiso entre precision y numero de tokens generados, dado que la recompensa cuadratica fuerza respuestas en el rango 1024-2048 tokens.
- Benchmarking de razonamiento matematico: util como linea base en AIME24, AMC23, MATH500 y Minerva para comparar checkpoints intermedios o finales de un mismo pipeline de entrenamiento.
- Generacion de soluciones matematicas paso a paso en entornos academicos: el modelo produce cadenas de razonamiento con un presupuesto de tokens acotado, adecuado para experimentos de destilacion o evaluacion automatica.
- Estudio de sensibilidad a la semilla y a gamma: al estar etiquetado con semilla 43 y gamma 0,75, permite analizar la varianza del entrenamiento RL frente a otros checkpoints del mismo autor.
- Fine-tuning posterior como base para tareas de matematicas: al estar bajo licencia MIT y en safetensors float32, puede cargarse con `transformers` y ajustarse en dominios especificos de razonamiento.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 33,33 | 1586 |
| AMC23 | 83 | 67,47 | 827 |
| MATH500 | 500 | 76,20 | 559 |
| Minerva | 272 | 28,68 | 501 |
| Media | - | 51,42 | 868 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,2 GB en float32 (pesos completos), ~7,6 GB en bf16/fp16 y ~4-5 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs de 8-12 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090/3090 sin cuantizar en bf16, y en GPUs de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte nativo, segun la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles. El script de evaluacion usa por defecto 4 GPUs (`--tp`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.75_s43 | ~7,6B | No disponible | Media 51,42% en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (43 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | ~7,6B | No disponible | No disponible en la informacion proporcionada | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | ~7,6B | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 43 descargas y 0 likes; no ha pasado por un proceso de validacion orientado a produccion.
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente fuera de dominios matematicos.
- El entrenamiento se limito a una epoca (149 pasos) sobre DeepScaleR-Preview, por lo que el ajuste puede estar sesgado hacia la distribucion de ese dataset.
- La recompensa de longitud fuerza respuestas en 1024-2048 tokens, lo que puede penalizar tareas que requieren respuestas muy cortas o muy largas.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Licencia MIT: permite uso comercial, pero no hay garantias ni soporte del autor.
- Los pesos se publican en float32 (30,5 GB de repo), lo que incrementa los requisitos de almacenamiento y descarga.
- No se documenta soporte de tool calling, agentes ni vision.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demos) en la informacion proporcionada.
