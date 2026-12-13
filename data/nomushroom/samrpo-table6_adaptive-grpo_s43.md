# noMushroom/samrpo-table6_adaptive-grpo_s43

## Resumen

samrpo-table6_adaptive-grpo_s43 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un estudio sobre métodos de recompensa múltiple para razonamiento matemático). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parámetros, y se ha afinado con GRPO (Group Relative Policy Optimization) durante una época sobre el dataset DeepScaleR-Preview. No es un modelo de propósito general nuevo, sino una política de razonamiento matemático optimizada con una recompensa compuesta de corrección más un término cuadrático de longitud.

La relevancia de este checkpoint es metodológica: documenta de forma explícita la configuración de entrenamiento (semilla 43, 149 pasos, 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6, límite de respuesta de 4.096 tokens) y forma parte de un conjunto de ablaciones que el autor referencia como tablas 4 y 6 y figuras 2 y 3 del código liberado. Su ventana de contexto heredada del modelo base es de 32.768 tokens, aunque el entrenamiento limita las respuestas a 4.096 tokens.

El interés práctico es acotado: se trata de un artefacto reproducible para estudiar el efecto de recompensas de longitud adaptativas en el razonamiento, no de un modelo listo para producción. La licencia MIT facilita su reutilización y análisis, pero sus resultados en benchmarks externos (32,65 % de precisión media) están por debajo de lo que sugiere el modelo base sin este ajuste específico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base); respuestas limitadas a 4.096 tokens en entrenamiento y evaluación |
| Tipos de cuantizacion | no disponible en la información proporcionada; pesos publicados en float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, destilado originalmente por DeepSeek a partir de DeepSeek-R1 hacia Qwen-7B. Sobre esa base, el autor aplicó GRPO con la implementación de verl, usando una recompensa escalarizada que combina una recompensa de formato, una recompensa de corrección y un término de KL a nivel de recompensa con coeficiente 0,001. La configuración concreta de este checkpoint ("adaptive reasoning") añade una recompensa cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, de modo que el modelo es incentivado a mantener sus cadenas de razonamiento dentro de esa franja.

El entrenamiento consistió en una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso y learning rate 1e-6. El autor advierte explícitamente que, al usar la recompensa escalarizada de verl con término KL, el objetivo de este checkpoint no es idéntico al de los demás métodos comparados en el estudio, lo que limita las comparaciones directas. El repositorio contiene la política final en float32 (30,5 GB), sin versiones cuantizadas publicadas.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con cadenas de razonamiento explícitas heredadas de la destilación de DeepSeek-R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) en formato de respuesta final.
- Control de longitud de razonamiento inducido por entrenamiento: el modelo tiende a producir respuestas en el rango de 700 a 1.100 tokens, coherente con la recompensa adaptativa aplicada.
- Generación de código y matemáticas básicas, como capacidad residual del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso orquestado: no disponible; el modelo no documenta integración con frameworks de agentes.
- Capacidades multilingües: no documentadas; el modelo base Qwen2 es multilingüe, pero este checkpoint no declara idiomas soportados.
- Modo thinking: el modelo base emplea etiquetas think para separar razonamiento y respuesta; este checkpoint no documenta un modo de activación o desactivación explícito.
- Visión y audio: no soportados.

## Casos de uso

- Investigación sobre recompensas de longitud en RL: el checkpoint sirve como referencia reproducible para estudiar cómo una recompensa cuadrática de longitud con cotas (1024, 2048) afecta la precisión y la verbosidad en tareas matemáticas, comparándolo con las demás semillas y configuraciones del estudio SA-MRPO.
- Reproducción de experimentos: con la configuración `samrpo/configs/table6_adaptive.yaml` y el comando `python -m samrpo.evaluate`, un investigador puede replicar la tabla de evaluación externa y verificar la estabilidad entre semillas.
- Evaluación de destilados de Razonamiento: útil para analizar hasta qué punto el ajuste fino con GRPO sobre DeepScaleR-Preview degrada o preserva las capacidades del DeepSeek-R1-Distill-Qwen-7B original en MATH500 y Minerva.
- Generación de soluciones matemáticas con presupuesto de tokens acotado: en pipelines donde el coste por respuesta importa, el modelo produce cadenas de razonamiento de ~850 tokens de media, lo que facilita la planificación de latencia y coste.
- Análisis de calibración y alucinación en matemáticas: sus resultados moderados (10 % en AIME24, 40,96 % en AMC23) lo convierten en un caso de estudio útil para medir cuándo un modelo de razonamiento falla de forma confiada.
- Baseline en ablaciones de RL: adecuado como punto de comparación frente a variantes con otras semillas o configuraciones de recompensa dentro del mismo estudio, dado que comparte base, dataset y presupuesto de entrenamiento.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4.096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 10,00 | 1057 |
| AMC23 | 83 | 40,96 | 893 |
| MATH500 | 500 | 59,40 | 744 |
| Minerva | 272 | 20,22 | 712 |
| Media | — | 32,65 | 852 |

No se han publicado en la información disponible resultados comparativos directos con el modelo base ni con las demás variantes del estudio.

## Requisitos de hardware

- VRAM estimada en float32: ~30,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 40 GB para inferencia cómoda.
- VRAM estimada en bf16/fp16 (conversión manual, no publicada): ~15,3 GB de pesos; ~20-24 GB con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 4 bits (no publicada, conversión propia): ~4-5 GB de pesos; viable en GPUs consumer de 8 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S para float32 o bf16; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización de 4-8 bits.
- Cabe en GPU consumer: sí, en cuantización de 4-8 bits; en bf16 solo en tarjetas de 24 GB o más.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MATH500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-grpo_s43 | 7,6 B | 32.768 | 59,40 % | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | 32.768 | no disponible en esta ficha | MIT | Hugging Face |
| Otras variantes SA-MRPO del mismo autor | 7,6 B | 32.768 | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de las otras variantes en la información proporcionada, por lo que la comparación cuantitativa queda limitada a la fila de este checkpoint.

## Limitaciones y advertencias

- Precisión modesta: 10 % en AIME24 y 20,22 % en Minerva indican que el ajuste con esta configuración de recompensa no mejora de forma clara al modelo base; no debe usarse como referencia de estado del arte.
- Objetivo de entrenamiento no equivalente: el autor advierte que el uso de la recompensa escalarizada de verl con término KL (0,001) hace que el objetivo difiera del de otros métodos del estudio, lo que invalida comparaciones directas.
- Sesgos conocidos: no documentados; al derivar de un destilado de Razonamiento entrenado mayoritariamente con datos en inglés, es esperable un rendimiento inferior en castellano, pero no hay datos que lo cuantifiquen.
- Riesgo de alucinación: alto en problemas matemáticos de competición, como sugieren los resultados en AIME24; el formato de razonamiento puede producir cadenas plausibles con resultados incorrectos.
- Limitación de contexto: aunque hereda 32.768 tokens, el entrenamiento y la evaluación usan un límite de 4.096 tokens de respuesta; respuestas más largas no están validadas.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; el modelo base también es MIT, por lo que no hay conflicto.
- Caveat para producción: es un checkpoint de investigación sin versiones cuantizadas, sin evaluación de seguridad y sin garantías de estabilidad; no se recomienda su despliegue directo en entornos de producción.
- Idiomas: no declarados; el soporte multilingüe no está verificado en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-grpo_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Dataset de entrenamiento (DeepScaleR-Preview): no disponible en la información proporcionada
- Paper del estudio SA-MRPO: no disponible en la información proporcionada
- Repositorio de código (paquete `samrpo`, configuración `samrpo/configs/table6_adaptive.yaml`): no disponible como URL en la información proporcionada
- Demo o espacio asociado: no disponible
