# noMushroom/samrpo-table6_adaptive-focal_s45

## Resumen

samrpo-table6_adaptive-focal_s45 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un método de aprendizaje por refuerzo con múltiples recompensas). Se construye sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un modelo de 7.615.616.512 parámetros (7,6 mil millones) con arquitectura transformer tipo Qwen2 y licencia MIT. El modelo está afinado específicamente para razonamiento matemático mediante una recompensa focal que combina corrección de la respuesta con una penalización cuadrática de longitud, con un objetivo de entre 1024 y 2048 tokens por respuesta.

El interés de este checkpoint es principalmente metodológico: documenta una ablación concreta (semilla 45, configuración `table6_adaptive.yaml`) dentro de un conjunto de experimentos de RL. El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un límite de respuesta de 4096 tokens. Los pesos se distribuyen en float32, lo que explica un repositorio de 30,5 GB.

No es un modelo pensado para producción ni para uso general, sino una pieza reproducible de un estudio sobre control de longitud en razonamiento. Su relevancia actual radica en que permite a investigadores replicar y comparar variantes de SA-MRPO sin reentrenar, y en que ofrece métricas externas publicadas (AIME24, AMC23, MATH500, Minerva) que sirven de referencia para evaluar el efecto de la recompensa focal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa respuestas de hasta 4096 tokens; la ventana de contexto del modelo base no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible en el repo (pesos en float32); al derivar de Qwen2-7B es compatible con cuantizaciones habituales (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-R1-Distill-Qwen-7B, es decir, un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con aprendizaje por refuerzo (SA-MRPO) usando múltiples recompensas: una recompensa de corrección (exactitud de la respuesta) y una recompensa focal de longitud cuadrática con cotas (L_min, L_max) = (1024, 2048) tokens. El objetivo es incentivar respuestas correctas pero más compactas, penalizando desviaciones respecto a ese rango.

El entrenamiento se ejecutó durante una época (149 pasos) sobre el dataset DeepScaleR-Preview, generando 4 respuestas por prompt y procesando 256 prompts por paso, con learning rate de 1e-6 y un límite de respuesta de 4096 tokens. La semilla empleada fue 45. No se especifican en la información disponible detalles sobre composición del dataset, uso de DPO/RLHF adicional ni innovaciones de decodificación (como decodificación especulativa o atención lineal). El checkpoint corresponde a la configuración `samrpo/configs/table6_adaptive.yaml` del código liberado.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con modo de razonamiento largo característico de los modelos destilados de R1 (etiquetas think).
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva), con respuestas de longitud controlada por el entrenamiento.
- Generación de código y matemáticas básicas heredadas del modelo base, aunque no evaluadas específicamente en la información disponible.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el formato de razonamiento largo es compatible con pipelines de cadena de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: control de longitud de respuesta mediante la recompensa focal; sin visión ni audio.

## Casos de uso

- Investigación en RL para LLM: reproducir el experimento SA-MRPO con la semilla 45 y la configuración `table6_adaptive.yaml`, comparando el efecto de la recompensa focal frente a otras variantes del estudio.
- Evaluación de control de longitud: medir cómo la penalización cuadrática entre 1024 y 2048 tokens afecta a la precisión en MATH500 y AIME24, usando el script `samrpo.evaluate`.
- Benchmarking de razonamiento matemático: emplear el checkpoint como referencia en tablas comparativas de modelos destilados de 7B con decodificación greedy y límite de 4096 tokens.
- Docencia y divulgación: ilustrar cómo se comporta un modelo de razonamiento cuando se le induce a ser más conciso, con métricas públicas de tokens medios por respuesta.
- Generación de soluciones matemáticas paso a paso en entornos controlados: útil para prototipos de asistentes educativos donde la brevedad importa, aunque requiere validación humana.
- Análisis de ablaciones: comparar esta semilla con otras del mismo estudio para estudiar varianza entre ejecuciones de RL.
- Base para ajuste adicional: al estar bajo licencia MIT y en safetensors float32, puede servir como punto de partida para fine-tuning supervisado en dominios matemáticos específicos.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 20,00 | 722 |
| AMC23 | 83 | 60,24 | 613 |
| MATH500 | 500 | 70,20 | 494 |
| Minerva | 272 | 26,84 | 433 |
| Media | — | 44,32 | 566 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks bajo idénticas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- En float16/bfloat16: unos 15,2 GB de pesos, viable en A100 40 GB, L40S, RTX 6000 Ada o dos RTX 4090.
- En cuantización de 8 bits: alrededor de 8 GB; en 4 bits, unos 4-5 GB, lo que permite ejecución en una RTX 4090, RTX 3090 o RTX 4080.
- GPU consumer: sí, cabe en RTX 4090/3090 con cuantización 8 o 4 bits; en float32 no cabe en GPUs consumer.
- Opciones de despliegue: transformers (soporte nativo del repo), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles en la información proporcionada; a modo de referencia, el modelo genera respuestas medias de 433-722 tokens en los benchmarks publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-focal_s45 | 7,6 B | no disponible | 44,32 % (media AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | no disponible en la información | no disponible en la información | MIT | Hugging Face |
| Qwen2.5-Math-7B | 7,6 B | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |

No se dispone de datos comparativos directos bajo las mismas condiciones de evaluación para el modelo base ni para alternativas, por lo que la comparación cuantitativa queda limitada a la fila de este checkpoint.

## Limitaciones y advertencias

- Checkpoint de investigación: no está pensado para producción ni para uso general; su propósito es reproducir un experimento concreto de RL.
- Riesgo de alucinación: como todo modelo de razonamiento destilado, puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente fuera de dominios matemáticos.
- Sesgos: no se documentan sesgos específicos; al heredar del modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Idiomas: no se especifican idiomas soportados; el rendimiento fuera del inglés no está garantizado.
- Contexto: la ventana de contexto no se documenta; el entrenamiento limita las respuestas a 4096 tokens, lo que puede truncar razonamientos largos.
- Licencia: MIT, permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base.
- Formato: los pesos en float32 ocupan 30,5 GB, lo que complica su despliegue sin cuantización previa.
- Reproducibilidad: depende de la configuración `table6_adaptive.yaml` y del código `samrpo`; sin ellos, la replicación exacta no es posible.
- Métricas limitadas: solo se publican cuatro benchmarks matemáticos con decodificación greedy; no hay datos de tool calling, agentes ni evaluación multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-focal_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
