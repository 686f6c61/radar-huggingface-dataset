# noMushroom/samrpo-table6_adaptive-focal_s45

## Resumen

samrpo-table6_adaptive-focal_s45 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de experimentos de ajuste fino con aprendizaje por refuerzo sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de una política entrenada con SA-MRPO (un esquema de optimización por refuerzo con múltiples recompensas) en el que se combina una recompensa de corrección con una recompensa cuadrática de longitud, en un ajuste adaptativo con ventana (L_min, L_max) = (1024, 2048) tokens. El checkpoint corresponde al método de "Focal Reward" con semilla 45 y se enmarca en los experimentos de las tablas 6 y 4 y las figuras 2-3 de un artículo todavía no identificado en la información disponible.

El modelo conserva la arquitectura Qwen2 del modelo base, con 7.615.616.512 parámetros y pesos en float32 (el repositorio ocupa 30,5 GB). Su propósito es el razonamiento matemático con control explícito de la longitud de la respuesta: el entrenamiento busca respuestas correctas pero acotadas en tokens, un compromiso relevante para despliegues donde el coste de inferencia por consulta importa tanto como la precisión.

Su interés práctico es doble. Por un lado, sirve como referencia reproducible de una técnica de RL multi-recompensa aplicada a un modelo de razonamiento destilado. Por otro, ofrece un punto de comparación cuantitativo con métricas publicadas en AIME24, AMC23, MATH500 y Minerva bajo decodificación greedy con un límite de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso un limite de respuesta de 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en float32; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un modelo de 7,6 mil millones de parámetros con arquitectura Qwen2, ajustado mediante destilación de trazas de razonamiento de DeepSeek-R1. Sobre esa base se aplica un entrenamiento de refuerzo con múltiples recompensas (SA-MRPO) durante una época, equivalente a 149 pasos, sobre el conjunto DeepScaleR-Preview. La configuración de entrenamiento usa 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4.096 tokens por respuesta.

La innovación principal es la función de recompensa: recompensa focal sobre la corrección combinada con una penalización cuadrática de longitud, con umbrales adaptativos (L_min, L_max) = (1024, 2048). El efecto perseguido es que el modelo aprenda a resolver problemas matemáticos sin generar cadenas de razonamiento innecesariamente largas. Los resultados publicados muestran respuestas medias de entre 433 y 722 tokens según el benchmark, muy por debajo del límite de 4.096 tokens, lo que confirma que el control de longitud está activo en la política final.

## Capacidades

- Generación de texto y razonamiento matemático en varios pasos, con trazas de razonamiento intermedias propias de un modelo destilado de R1.
- Resolución de problemas de competición matemática (AIME, AMC, MATH, Minerva) con respuestas acotadas en longitud.
- Control implícito de la verbosidad: el entrenamiento con recompensa de longitud favorece cadenas de razonamiento más cortas que el modelo base.
- Generación de código y texto general, heredada del modelo base Qwen2, aunque no evaluada en esta ficha.
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo de razonamiento extendido: el modelo base lo soporta; en este checkpoint el entrenamiento penaliza la longitud, por lo que el comportamiento esperable es de razonamiento más conciso.

## Casos de uso

- Evaluación de técnicas de RL multi-recompensa: el checkpoint permite reproducir los resultados de las tablas 6 y 4 del artículo asociado ejecutando `scripts/eval_math.py` con el repositorio de código, útil para investigadores que comparan funciones de recompensa.
- Tutoría matemática con coste controlado: el modelo resuelve problemas de nivel AMC/MATH con una media de 494-613 tokens por respuesta, lo que reduce el coste por consulta frente a modelos que generan trazas de miles de tokens.
- Generación de soluciones paso a paso en plataformas educativas: la ventana de longitud (1024, 2048) durante el entrenamiento produce explicaciones estructuradas y acotadas, adecuadas para interfaces con límite de longitud de respuesta.
- Línea base para ajuste fino posterior: al estar liberado en float32 y con licencia MIT, sirve como punto de partida para SFT o RL adicional sobre dominios matemáticos específicos.
- Investigación sobre alucinación en razonamiento: la precisión del 70,20% en MATH500 y del 20,00% en AIME24 permite estudiar la relación entre longitud de cadena y tasa de acierto.
- Despliegue en entornos con presupuesto de tokens: la penalización cuadrática de longitud hace que el modelo sea candidato para servicios donde el coste por token de salida es el cuello de botella, con un límite de 4.096 tokens por respuesta.
- Comparación de checkpoints: el mismo autor publica variantes (semilla 45, recompensa focal) que permiten aislar el efecto de la semilla y de la función de recompensa en el rendimiento final.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4.096 tokens, según la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 20,00 | 722 |
| AMC23 | 83 | 60,24 | 613 |
| MATH500 | 500 | 70,20 | 494 |
| Minerva | 272 | 26,84 | 433 |
| Media | - | 44,32 | 566 |

No se han publicado en la información disponible resultados comparativos frente al modelo base ni frente a otros checkpoints de la misma serie.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y caché KV; no cabe en GPU de consumo de 24 GB en esta precisión.
- En cuantización de 8 bits: unos 8 GB de pesos, más overhead; en 4 bits: unos 4-5 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas para float32: A100 40 GB, A100 80 GB, H100 80 GB o varias GPU con tensor parallelism (el script de evaluación usa `--tp` con 4 GPU por defecto).
- GPU de consumo: cabe en RTX 4090 (24 GB) solo tras cuantización a 8 o 4 bits; no cabe en float32.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference y endpoints compatibles según las etiquetas del repositorio. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-focal_s45 | 7,6 B | no disponible | Media 44,32% en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (28 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | no disponible | no disponible en esta ficha | MIT | Hugging Face (modelo base) |
| Otras variantes SA-MRPO del mismo autor | 7,6 B | no disponible | no disponible | MIT | Hugging Face |

La comparación directa con el modelo base no es posible con los datos disponibles: la model card no incluye las métricas del base en los mismos benchmarks, por lo que no se puede atribuir la ganancia o pérdida de precisión al entrenamiento RL.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 28 descargas y 0 likes; no hay evidencia de validación en producción ni de uso comunitario.
- La precisión en AIME24 (20,00%) y Minerva (26,84%) es baja en términos absolutos; no es adecuado para tareas matemáticas de alta exigencia sin verificación humana.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados: las trazas intermedias pueden contener pasos incorrectos que no se reflejan en la respuesta final.
- Idiomas soportados no declarados; el comportamiento multilingüe no está evaluado.
- La longitud de contexto no está documentada en la model card; solo se conoce el límite de 4.096 tokens usado en entrenamiento y evaluación.
- La licencia MIT del base se hereda, pero el autor no detalla restricciones adicionales; conviene revisar la licencia del modelo base antes de uso comercial.
- Los pesos están en float32 (30,5 GB), lo que obliga a cuantizar para despliegues en GPU de consumo; no se publican versiones cuantizadas oficiales.
- El entrenamiento se hizo con un único conjunto (DeepScaleR-Preview) y una sola época; el riesgo de sobreajuste a ese dominio no está analizado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-focal_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento citada en la model card: `samrpo/configs/table6_adaptive.yaml` (repositorio de código no enlazado en la información disponible)
- Scripts de evaluación citados: `scripts/prepare_matheval.py` y `scripts/eval_math.py` (repositorio de código no enlazado en la información disponible)
- Artículo, blog o demo: no disponible en la información proporcionada
