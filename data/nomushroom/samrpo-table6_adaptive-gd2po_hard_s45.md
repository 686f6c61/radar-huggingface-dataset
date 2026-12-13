# noMushroom/samrpo-table6_adaptive-gd2po_hard_s45

## Resumen

samrpo-table6_adaptive-gd2po_hard_s45 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un marco de aprendizaje por refuerzo con multiples recompensas). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615 millones de parametros derivado de la familia Qwen2, y se ha afinado con el metodo GD²PO (hard mask) para tareas de razonamiento matematico.

El objetivo del entrenamiento es adaptar la longitud del razonamiento: se aplica una recompensa de correctitud combinada con una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, de modo que el modelo aprenda a producir cadenas de razonamiento dentro de esa franja. El entrenamiento consistio en una sola epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de 4096 tokens por respuesta.

Es relevante como artefacto reproducible de investigacion: el autor publica tanto los pesos en float32 como la configuracion (`samrpo/configs/table6_adaptive.yaml`) y un modulo de evaluacion, lo que permite replicar los resultados de las tablas 4 y 6 y las figuras 2-3 del trabajo. No es un modelo orientado a produccion generalista, sino un punto de control experimental dentro de un estudio sobre control de longitud del razonamiento mediante RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), base DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (limite de respuesta en entrenamiento y evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer decoder-only denso de la familia Qwen2 con 7.615 millones de parametros, heredado de DeepSeek-R1-Distill-Qwen-7B. Sobre esa base no se modifica la topologia; el trabajo se concentra en el post-entrenamiento por refuerzo. El metodo GD²PO con hard mask aplica un enmascaramiento duro sobre las recompensas, y la variante "adaptive" combina la recompensa de correctitud con una recompensa cuadratica de longitud acotada entre 1024 y 2048 tokens.

Los datos de entrenamiento provienen de DeepScaleR-Preview. La configuracion concreta: una epoca, 149 pasos, 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y limite de 4096 tokens por respuesta. La semilla es 45. El checkpoint final se distribuye en float32, sin cuantizaciones oficiales ni variantes GGUF. No se documentan en la informacion disponible detalles sobre composicion del dataset, tecnicas de RLHF/DPO adicionales ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio matematico, con cadenas de razonamiento moduladas por la recompensa de longitud del entrenamiento.
- Resolucion de problemas de competicion matematica (AIME, AMC, MATH, Minerva), segun la evaluacion externa del autor.
- Generacion de codigo y matematicas basicas heredadas del modelo base, aunque no evaluadas de forma especifica en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del propio chain-of-thought matematico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking explicito ni capacidades de vision o audio.

## Casos de uso

- Investigacion en RL para LLM: reproducir los experimentos SA-MRPO con la configuracion publicada y comparar el efecto de la recompensa de longitud sobre la precision en matematicas.
- Evaluacion de control de longitud del razonamiento: medir como varia la precision en MATH500 o AIME24 al modificar las cotas (L_min, L_max) en el entrenamiento.
- Generacion de soluciones matematicas con presupuesto de tokens controlado: util para estudiar el compromiso entre tokens generados y exactitud en entornos con latencia limitada.
- Baseline academico para ablaciones: punto de comparacion frente a otros checkpoints de la misma familia (distintas semillas o metodos de enmascaramiento).
- Analisis de trazas de razonamiento: inspeccionar cadenas de pensamiento de longitud acotada para estudiar sesgos o errores sistematicos en problemas de competicion.
- Docencia e investigacion en post-entrenamiento: ejemplo reproducible de un pipeline de RL con multiples recompensas sobre un modelo de 7B.

## Benchmarks y rendimiento

Evaluacion externa del autor con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 20,00 | 559 |
| AMC23 | 83 | 46,99 | 534 |
| MATH500 | 500 | 68,40 | 418 |
| Minerva | 272 | 25,00 | 375 |
| Media | — | 40,10 | 471 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 40 GB para comodidad.
- En bfloat16 (conversion manual): unos 15,2 GB de pesos; cabe en una RTX 4090 de 24 GB con margen limitado para contexto largo.
- En cuantizacion de 8 bits: aproximadamente 7,6 GB; en 4 bits: aproximadamente 3,8 GB, aunque el autor no publica variantes cuantizadas y habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S para float32; RTX 4090 o RTX 3090 para bfloat16 o cuantizacion.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) tras conversion a bfloat16 o cuantizacion.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| samrpo-table6_adaptive-gd2po_hard_s45 | 7,6B | no disponible | RL con recompensa de longitud (GD²PO) | MIT |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible | Destilacion de R1 sobre Qwen2 | MIT |
| Qwen2.5-Math-7B | 7,6B | no disponible | Pre-entrenamiento y SFT en matematicas | Apache 2.0 (segun version) |

La comparacion cuantitativa de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada; el autor solo reporta los resultados del checkpoint en cuatro benchmarks matematicos.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados.
- Entrenado solo para matematicas y con una unica epoca (149 pasos); el riesgo de sobreajuste al dominio y de degradacion en tareas generales es alto.
- La recompensa de longitud puede inducir respuestas truncadas o artificialmente cortas en problemas que requieren razonamientos mas largos que L_max.
- Riesgo de alucinacion en problemas fuera de distribucion y en tareas no matematicas.
- Idiomas soportados no documentados; se desconoce el comportamiento en castellano.
- No se documentan sesgos especificos, pero hereda los del modelo base y del dataset DeepScaleR-Preview.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint experimental no hay garantias de calidad ni soporte.
- Pesos en float32 (30,5 GB de repo): requiere conversion o cuantizacion para despliegue eficiente.
- No se publican resultados de seguridad, alineacion ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gd2po_hard_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
