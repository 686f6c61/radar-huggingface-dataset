# noMushroom/samrpo-table6_adaptive-dvao_s45

## Resumen

samrpo-table6_adaptive-dvao_s45 es un checkpoint experimental de ajuste fino mediante aprendizaje por refuerzo sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom como parte de los experimentos SA-MRPO. El modelo hereda la arquitectura Qwen2 del modelo base (un transformer denso de 7.615.616.512 parámetros) y se ha entrenado con el método DVAO (seed 45) bajo un esquema de razonamiento adaptativo con recompensa de corrección y una penalización cuadrática de longitud con (L_min, L_max) = (1024, 2048) tokens.

El objetivo del entrenamiento es reducir la verbosidad de las respuestas de razonamiento sin degradar la precisión en tareas matemáticas, un problema relevante en modelos de razonamiento que generan cadenas de pensamiento muy largas y encarecen la inferencia. El checkpoint se entrenó durante una época (149 pasos) sobre DeepScaleR-Preview con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y un límite de respuesta de 4.096 tokens, y se distribuye en float32 con licencia MIT.

Es relevante ahora porque documenta de forma reproducible (configuración en `samrpo/configs/table6_adaptive.yaml`) el compromiso entre precisión y longitud de respuesta en modelos de 7B orientados a matemáticas, con evaluación externa publicada en AIME24, AMC23, MATH500 y Minerva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2 con 7.615.616.512 parámetros, obtenido por ajuste fino del modelo destilado DeepSeek-R1-Distill-Qwen-7B. El entrenamiento se realizó con aprendizaje por refuerzo multi-recompensa (SA-MRPO) usando el método DVAO, con semilla 45, durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview. En cada paso se muestrearon 256 prompts con 4 respuestas por prompt, learning rate de 1e-6 y un límite de 4.096 tokens por respuesta.

La innovación técnica principal es el esquema de razonamiento adaptativo: la función de recompensa combina corrección de la respuesta con una penalización cuadrática de longitud acotada entre L_min = 1024 y L_max = 2048 tokens. Esto empuja al modelo a producir cadenas de razonamiento más cortas cuando la tarea lo permite, manteniendo la precisión. El checkpoint final se publica en float32 y corresponde a la configuración `table6_adaptive.yaml` del repositorio de código de SA-MRPO, empleada en las Tablas 4 y 6 y en las Figuras 2-3 del trabajo.

## Capacidades

- Generación de texto y razonamiento matemático con cadenas de pensamiento (hereda el modo de razonamiento del modelo base destilado de DeepSeek-R1).
- Resolución de problemas de competición matemática (AIME, AMC, MATH, Minerva) con respuestas acotadas en longitud.
- Razonamiento adaptativo: el entrenamiento con recompensa de longitud produce respuestas más concisas (media de 516 tokens en la evaluación externa) frente a cadenas de pensamiento extensas.
- Generación de código y matemáticas básicas, como capacidad heredada del modelo base; no se documenta evaluación específica.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Evaluación de investigación en RL para razonamiento: el checkpoint sirve como referencia reproducible para comparar métodos de recompensa de longitud (DVAO frente a otras variantes SA-MRPO) sobre el mismo modelo base y dataset, usando el script `scripts/eval_math.py` del repositorio.
- Sistemas de tutoría matemática con coste controlado: al limitar las cadenas de pensamiento a rangos de 1024-2048 tokens, el modelo reduce el coste por consulta en despliegues educativos donde la latencia y el gasto en tokens importan.
- Generación de soluciones paso a paso para problemas de competición: adecuado para prototipos que resuelven problemas de tipo AIME/AMC/MATH con precisión moderada (42,20 % de media) y respuestas cortas.
- Benchmarking interno de modelos de razonamiento: útil como línea base de un modelo de 7B ajustado con RL para medir el efecto de penalizaciones de longitud en precisión y verbosidad.
- Filtrado y destilación de datos matemáticos: el modelo puede generar soluciones concisas que sirvan como datos de entrenamiento para modelos menores, aprovechando su tendencia a respuestas breves.
- Investigación sobre alineación y recompensas: el checkpoint permite estudiar cómo una recompensa cuadrática de longitud afecta al comportamiento de razonamiento sin necesidad de reentrenar desde cero.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4.096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 640 |
| AMC23 | 83 | 53,01 | 594 |
| MATH500 | 500 | 70,80 | 426 |
| Minerva | 272 | 28,31 | 403 |
| Media | | 42,20 | 516 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32 (formato publicado) los 7.615.616.512 parámetros ocupan aproximadamente 30,5 GB de pesos, por lo que se requiere una GPU con al menos 32 GB (A100 40GB, H100, o varias GPUs). El repositorio ocupa 30,5 GB.
- En cuantización de 16 bits (bf16/fp16) los pesos ocuparían aproximadamente 15,2 GB; en 8 bits unos 7,6 GB; en 4 bits unos 3,8 GB, aunque no se publican checkpoints cuantizados.
- GPU recomendadas: A100 40GB/80GB, H100 80GB para el checkpoint en float32; para cuantizaciones de 16 bits o menores, RTX 4090 (24 GB) o RTX A6000 (48 GB) serían suficientes.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo si se cuantiza a 16 bits o inferior; en float32 no cabe.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatible; vLLM, llama.cpp y Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles. La evaluación del autor usa `--tp` con 4 GPUs por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media matemática | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-dvao_s45 | 7,62B | no disponible | 42,20 % (AIME24, AMC23, MATH500, Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,62B | no disponible | no disponible en la información | MIT | Hugging Face |
| Otros modelos de 7B ajustados con RL para matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks de alternativas en la información disponible.

## Limitaciones y advertencias

- Precisión moderada: 16,67 % en AIME24 y 28,31 % en Minerva, insuficiente para uso en producción sin verificación humana en tareas de competición.
- Riesgo de alucinación: como todo modelo de razonamiento destilado, puede generar cadenas de pensamiento plausibles pero incorrectas; la evaluación con decodificación greedy no garantiza robustez.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se realizó sobre DeepScaleR-Preview, un dataset matemático en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base también es MIT.
- Caveat de producción: es un checkpoint experimental de investigación (seed 45, una época, 149 pasos) con solo 53 descargas y 0 likes; no hay garantías de estabilidad ni de soporte.
- El formato publicado en float32 duplica el requisito de memoria frente a bf16 y no se ofrecen versiones cuantizadas.
- El límite de respuesta de 4.096 tokens y la penalización de longitud pueden truncar razonamientos largos necesarios en problemas muy difíciles.
- No se documenta soporte de tool calling, agentes ni contexto largo; la longitud de contexto no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-dvao_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (repositorio de código SA-MRPO, sin URL proporcionada)
- Paper, blog o demo: no disponibles en la información proporcionada
