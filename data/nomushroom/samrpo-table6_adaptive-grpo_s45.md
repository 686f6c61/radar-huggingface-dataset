# noMushroom/samrpo-table6_adaptive-grpo_s45

## Resumen

samrpo-table6_adaptive-grpo_s45 es un checkpoint experimental de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (probablemente "Scalarized/Adaptive Multi-Reward Policy Optimization"). Se trata de un ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parámetros derivado de la familia Qwen2 y destilado de DeepSeek-R1.

El modelo está orientado al razonamiento matemático y emplea una configuración de recompensa adaptativa que combina una señal de corrección con una recompensa cuadrática de longitud, acotada entre 1024 y 2048 tokens de respuesta. El objetivo del experimento es estudiar cómo el control explícito de la longitud de razonamiento afecta a la precisión en tareas matemáticas, reduciendo la verbosidad típica de los modelos de razonamiento extenso.

Es relevante como artefacto de investigación reproducible (semilla 45, configuración `table6_adaptive.yaml`), no como modelo de producción: sus resultados en benchmarks son modestos (33,68 % de media entre AIME24, AMC23, MATH500 y Minerva) y el propio autor advierte que su función objetivo no es idéntica a la de los métodos comparados. La licencia MIT facilita su reutilización y escrutinio académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el límite de respuesta en entrenamiento y evaluación es de 4096 tokens) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en float32 (compatibles con cuantización estándar vía transformers/GGUF, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer denso del DeepSeek-R1-Distill-Qwen-7B, que a su vez se basa en Qwen2 con aproximadamente 7,6 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino con GRPO (Group Relative Policy Optimization) durante una época, equivalente a 149 pasos de entrenamiento, usando el dataset DeepScaleR-Preview con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta.

La innovación del experimento reside en el diseño de la recompensa: una configuración "adaptativa" que combina una señal de corrección con una recompensa cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, penalizando respuestas demasiado cortas o largas. El entrenamiento se realizó con la recompensa escalarizada de verl, que incluye además una recompensa de formato y un término KL a nivel de recompensa con coeficiente 0,001. El autor señala explícitamente que este objetivo no es idéntico al de los demás métodos comparados, lo que limita la comparación directa.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con longitud de respuesta controlada por el entrenamiento (media observada de 705-982 tokens según benchmark).
- Resolución de problemas matemáticos de competición (AIME, AMC, MATH, Minerva).
- Razonamiento con cadenas de pensamiento (el modelo base es una destilación de DeepSeek-R1, que emplea etiquetas think).
- Generación conversacional (tag `conversational` en Hugging Face).
- Compatible con text-generation-inference y endpoints (tags de despliegue).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- Capacidades multilingües: no documentadas (idiomas no disponibles).

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir y analizar el efecto de recompensas de longitud adaptativas sobre la precisión matemática, usando la semilla 45 y la configuración `table6_adaptive.yaml` como referencia.
- Estudio de eficiencia de razonamiento: comparar la relación entre tokens generados (816 de media) y precisión frente a modelos de razonamiento verboso, midiendo el coste por respuesta correcta.
- Evaluación comparativa de métodos RL: servir como uno de los brazos de comparación en estudios sobre GRPO, DPO u otras variantes de optimización de política.
- Generación de soluciones matemáticas con presupuesto de tokens acotado: útil en pipelines donde el coste de inferencia está limitado a ~1000 tokens por problema.
- Docencia e investigación académica: modelo pequeño (7,6 B) y licencia MIT que permite experimentación sin restricciones comerciales ni de redistribución.
- Base para nuevos ajustes finos: punto de partida para experimentos de RL adicionales o destilación, dado su tamaño manejable y licencia permisiva.
- Validación de infraestructura de evaluación: probar el pipeline `python -m samrpo.evaluate` y flujos de TGI/endpoints con un modelo de referencia.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 6,67 | 982 |
| AMC23 | 83 | 50,60 | 850 |
| MATH500 | 500 | 59,80 | 729 |
| Minerva | 272 | 17,65 | 705 |
| Media | — | 33,68 | 816 |

No se proporcionan resultados de benchmarks para modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB (tamaño del repo), lo que exige GPU de 40 GB o más (A100 40/80 GB, H100).
- En bfloat16: ~15,2 GB, cabe en RTX 4090 (24 GB), L40S (48 GB) y A100 40 GB.
- En cuantización de 8 bits: ~7,6 GB; en 4 bits: ~3,8-4,5 GB, lo que permite ejecución en RTX 3090/4090, RTX 4080 y GPUs consumer de 8-12 GB con margen para el contexto.
- Despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados explícitamente, aunque la arquitectura Qwen2 es ampliamente soportada por estas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-grpo_s45 | 7,6 B | no disponible | 33,68 % (AIME24, AMC23, MATH500, Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Alternativas de 7 B para matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Precisión baja en benchmarks: 6,67 % en AIME24 y 17,65 % en Minerva, muy por debajo de lo esperable en modelos de razonamiento maduros; no apto para producción sin validación adicional.
- El autor advierte que la función objetivo (recompensa escalarizada de verl con recompensa de formato y término KL de 0,001) no es idéntica a la de los métodos comparados, lo que invalida comparaciones directas.
- Checkpoint experimental de una sola semilla (45) y una sola época (149 pasos); alta varianza esperable y sin garantías de robustez.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados, especialmente en problemas fuera de la distribución matemática.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada; el límite de 4096 tokens se refiere a la respuesta, no al contexto de entrada.
- La recompensa de longitud puede sesgar las respuestas hacia el rango 1024-2048 tokens, degradando tareas que requieran razonamientos más cortos o más largos.
- Licencia MIT permisiva, pero el uso comercial debe evaluarse con cautela dado el rendimiento limitado y la falta de documentación sobre sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-grpo_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de código del autor (referenciado como `samrpo` en la model card): no disponible como URL directa en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
