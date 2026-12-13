# noMushroom/samrpo-figure4_corrupted_length-saw_p0_s44

## Resumen

samrpo-figure4_corrupted_length-saw_p0_s44 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de un experimento de ajuste fino con aprendizaje por refuerzo sobre el modelo base Qwen/Qwen2.5-3B-Instruct. El modelo forma parte de la familia de experimentos SA-MRPO (probablemente "Self-Adaptive Multi-Reward Policy Optimization"), una línea de trabajo centrada en el entrenamiento de modelos con múltiples señales de recompensa, incluyendo corrección de respuestas y una recompensa cuadrática sobre la longitud de la respuesta.

El checkpoint corresponde a la configuración de referencia "uncorrupted" de la Figura 4 del paper asociado, con semilla de entrenamiento 44 y un rango objetivo de longitud de respuesta de entre 1000 y 4000 tokens. Se entrenó durante una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt y 256 prompts por paso, a una tasa de aprendizaje de 1e-6 y con un límite de 4096 tokens por respuesta.

Es relevante como artefacto de reproducibilidad para investigadores que trabajan en RLHF y optimización de políticas con múltiples recompensas, especialmente en el dominio de razonamiento matemático. No obstante, el propio autor advierte que estos pesos provienen de una segunda ejecución de la configuración, y que los números reportados en el paper corresponden a una primera ejecución cuyos pesos ya no están disponibles, debido a la no determinabilidad del muestreo de rollouts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 (aproximadamente 3,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del base Qwen2.5-3B-Instruct: un transformer decoder-only denso de aproximadamente 3,4 mil millones de parámetros, con atención causal estándar y sin componentes MoE ni híbridos SSM. El checkpoint se distribuye en float32, lo que explica el tamaño del repositorio de 13,6 GB.

El entrenamiento consistió en una época de ajuste fino con aprendizaje por refuerzo (149 pasos) sobre DeepScaleR-Preview, un dataset orientado a razonamiento matemático. La configuración SAW (una de las variantes del método SA-MRPO) combina una recompensa de corrección con una recompensa cuadrática de longitud, con cotas (L_min, L_max) = (1000, 4000) tokens. Se generaron 4 respuestas por prompt, 256 prompts por paso, con tasa de aprendizaje 1e-6 y un límite de 4096 tokens por respuesta. El método pertenece a la familia de optimización de políticas con múltiples recompensas (multi-reward RL), análoga en espíritu a enfoques como GRPO o PPO con funciones de recompensa compuestas.

Una advertencia importante de reproducibilidad: estos pesos son de una segunda ejecución de la configuración, y los resultados del paper provienen de una primera ejecución cuyos pesos ya no están disponibles. Las diferencias se deben a que el muestreo de rollouts no es determinista.

## Capacidades

- Generación de texto conversacional y de razonamiento, heredada del base Qwen2.5-3B-Instruct.
- Razonamiento matemático y resolución de problemas de varios pasos, reforzado mediante el entrenamiento con recompensa de corrección sobre DeepScaleR-Preview.
- Generación de cadenas de razonamiento largas (hasta 4096 tokens por respuesta durante el entrenamiento), con control implícito de longitud gracias a la recompensa cuadrática.
- Capacidad de conversación multi-turno (etiqueta "conversational" en el Hub).
- Compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- Soporte de tool calling y function calling: no confirmado de forma explícita en la información disponible, aunque el base Qwen2.5-3B-Instruct lo soporta.
- Capacidades multilingües: no confirmadas en la información proporcionada.
- Modo thinking explícito, visión o audio: no disponibles.

## Casos de uso

- Investigación en RLHF y optimización de políticas: el checkpoint sirve como referencia reproducible para comparar variantes del método SA-MRPO (SAW frente a otras) en experimentos de recompensa compuesta.
- Estudio del control de longitud en generación: permite analizar cómo una recompensa cuadrática sobre la longitud (1000-4000 tokens) modula el comportamiento del modelo en tareas de razonamiento.
- Evaluación de razonamiento matemático: adecuado para reproducir experimentos sobre DeepScaleR-Preview y medir la precisión en problemas de matemáticas de competición.
- Análisis de estabilidad del entrenamiento RL: al existir dos ejecuciones de la misma configuración con distinto resultado, es útil para estudiar la varianza debida al muestreo de rollouts.
- Generación de soluciones paso a paso en entornos educativos: el modelo produce razonamientos extendidos, útil para materiales didácticos de matemáticas (con revisión humana).
- Base para experimentos de destilación o comparación de métodos de RL: al ser un checkpoint de 3,4B en float32, se puede convertir a precisión reducida para servir como referencia en pipelines de evaluación.
- Prototipado de asistentes conversacionales con razonamiento: para pruebas internas de conversación multi-turno donde se requiera trazabilidad de la cadena de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que los números del paper corresponden a una primera ejecución cuyos pesos no se conservan, y que este repositorio contiene una segunda ejecución, por lo que no se ofrecen métricas asociadas a estos pesos concretos.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13,6 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, se recomienda al menos 24 GB para inferencia cómoda con contexto moderado.
- VRAM estimada en bfloat16 o float16 (tras conversión): aproximadamente 7 GB para pesos, más overhead; cabe en GPUs de 16 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB; en 4 bits, aproximadamente 2 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para float32 sin conversión; RTX 4090 (24 GB) o RTX 3090 (24 GB) para float32 ajustado o bfloat16 con holgura; RTX 4080/4070 Ti (16 GB) para bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y similares tras conversión a bfloat16 o cuantización; en float32 requiere al menos 16-24 GB.
- Opciones de despliegue: transformers (uso indicado por el autor), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras conversión a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-saw_p0_s44 | 3,4B | No disponible | RL multi-reward sobre Qwen2.5-3B-Instruct | qwen-research | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (según model card del base) | SFT + preferencias | qwen-research | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 4.096 tokens (según model card del base) | SFT + RL sobre datos matemáticos | qwen-research | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (según model card) | Destilación de razonamiento | MIT | Hugging Face |

La comparación con el base Qwen2.5-3B-Instruct es la más directa: comparten arquitectura y tamaño, pero este checkpoint ha pasado por un ajuste RL específico con recompensa de longitud y corrección, orientado a razonamiento matemático. Frente a modelos matemáticos dedicados como Qwen2.5-Math, el checkpoint aquí descrito es más pequeño y su propósito es la investigación metodológica más que el rendimiento bruto. No se dispone de métricas comparativas publicadas para estos pesos.

## Limitaciones y advertencias

- Reproducibilidad comprometida: los pesos corresponden a una segunda ejecución distinta de la reportada en el paper; los resultados numéricos del paper no son directamente atribuibles a este checkpoint.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen2.5, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: presente como en cualquier modelo generativo de 3,4B; el entrenamiento RL sobre matemáticas no elimina este riesgo en dominios abiertos.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se centró en un dataset matemático en inglés, lo que puede degradar el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: la Qwen Research License limita el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue productivo.
- Checkpoint de investigación: sin descargas ni validación comunitaria, sin benchmarks publicados y con un único propósito experimental; no recomendado para producción sin evaluación propia.
- Longitud de respuesta condicionada: la recompensa de longitud puede inducir respuestas más largas de lo necesario en tareas donde la brevedad es preferible.
- Contexto: no se confirma la ventana de contexto efectiva de este checkpoint; el límite de 4096 tokens durante el entrenamiento puede no coincidir con el contexto máximo del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-saw_p0_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base (Qwen Research License): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de código del método (referenciado en la model card como `samrpo`): no disponible como enlace directo en la información proporcionada
- Paper asociado: no disponible en la información proporcionada
