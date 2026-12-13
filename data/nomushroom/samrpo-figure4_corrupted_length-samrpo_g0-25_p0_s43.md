# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43 es un checkpoint de investigación publicado por el usuario noMushroom en Hugging Face, resultado de un experimento de ajuste fino con aprendizaje por refuerzo sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Concretamente, se trata del resultado final de un entrenamiento con el método SA-MRPO (multi-reward reinforcement learning) con un factor de descuento γ = 0.25 y semilla 43, orientado a tareas de razonamiento matemático.

El checkpoint corresponde a la "ejecución de referencia no corrompida" del experimento Figure 4, en la que se combina una recompensa de corrección con una recompensa de longitud cuadrática con límites (L_min, L_max) = (1000, 4000) tokens. El entrenamiento se realizó durante una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta.

Se trata de un artefacto de investigación, no de un modelo pensado para producción: su relevancia es reproducir y auditar los resultados del artículo asociado al método SA-MRPO. Hereda la arquitectura y el tokenizador de Qwen2.5-3B-Instruct y se distribuye en float32, lo que explica el tamaño del repositorio (13,6 GB) frente a los aproximadamente 6,8 GB que ocuparían los pesos en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el limite de respuesta usado en entrenamiento fue de 4096 tokens) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en float32; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Qwen2, heredada directamente de Qwen2.5-3B-Instruct, con 3.397.103.616 parámetros totales. No se trata de un MoE ni de una arquitectura híbrida: es un transformer denso convencional con atención causal estándar y tokenizador de Qwen2.5. El checkpoint no introduce cambios arquitectónicos; la innovación está en el procedimiento de entrenamiento.

El ajuste fino se realizó con SA-MRPO (γ = 0.25), un método de aprendizaje por refuerzo con múltiples recompensas. La función de recompensa combina una señal de corrección (probablemente verificador de respuestas matemáticas) con una recompensa de longitud cuadrática definida sobre el intervalo (1000, 4000) tokens. El entrenamiento se ejecutó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y límite de 4096 tokens por respuesta, con semilla 43. Este checkpoint concreto corresponde a la ejecución de referencia no corrompida de la Figura 4 del estudio; no se documentan detalles adicionales sobre RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional y de razonamiento, heredadas del modelo base Qwen2.5-3B-Instruct.
- Razonamiento matemático: el entrenamiento con recompensa de corrección sobre DeepScaleR-Preview está específicamente orientado a problemas de matemáticas.
- Control de longitud de respuesta: la recompensa de longitud cuadrática con límites (1000, 4000) tokens modula la extensión de las respuestas generadas.
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card; se hereda potencialmente del modelo base, pero no está verificado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponible (los idiomas no se documentan).
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se declaran.

## Casos de uso

- Reproducción de experimentos de RL: el checkpoint sirve para reproducir la Figura 4 (ejecución de referencia no corrompida) del artículo SA-MRPO, ejecutando `python -m samrpo.evaluate` con la configuración `samrpo/configs/figure4_corrupted_length.yaml`.
- Investigación en recompensas de longitud: permite estudiar cómo una recompensa de longitud cuadrática con límites (1000, 4000) tokens afecta al comportamiento generativo de un modelo de 3B parámetros.
- Evaluación comparativa de métodos de RL multi-recompensa: sirve como línea base frente a otros checkpoints del mismo estudio con distintas semillas o valores de γ.
- Análisis de razonamiento matemático en modelos pequeños: útil para medir el efecto del ajuste por refuerzo sobre DeepScaleR-Preview en un modelo de 3B parámetros.
- Auditoría de metodología: al publicarse los pesos finales en float32, facilita la inspección de los pesos y la verificación de resultados de entrenamiento.
- Docencia y experimentación académica: adecuado para prácticas sobre RLHF y multi-reward optimization en entornos con recursos limitados, dado el tamaño de 3B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 13,6 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB de VRAM.
- VRAM estimada si se convierte a bf16: aproximadamente 6,8 GB para los pesos, más overhead; viable en GPUs de 12-16 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para evaluación en float32 sin conversión; RTX 4090 (24 GB) para float32 ajustado o bf16.
- GPU de consumo: cabe en RTX 4090 en float32 con margen limitado; en bf16 cabría en RTX 3090, RTX 4080 y posiblemente en GPUs de 12 GB con cuantización adicional no publicada.
- Opciones de despliegue: transformers (soporte nativo, tal como indica la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se publican variantes GGUF, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43 | 3,397 M | no disponible | qwen-research | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3.090 M (aprox.) | 32.768 tokens (según model card del base) | qwen-research | Hugging Face |
| Otros checkpoints del estudio SA-MRPO (mismo autor) | 3,397 M | no disponible | qwen-research | Hugging Face |
| Modelos de razonamiento matemático de ~3B (por ejemplo, variantes ajustadas sobre Qwen2.5) | ~3.000 M | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación: no se ha validado para uso en producción ni se han publicado evaluaciones de calidad.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros ajustados por RL sobre un dominio específico (matemáticas); puede degradar su comportamiento fuera de ese dominio.
- Sesgos conocidos: no documentados; se heredan potencialmente los del modelo base Qwen2.5-3B-Instruct.
- Limitaciones de contexto e idioma: no se documentan los idiomas soportados ni la longitud de contexto efectiva de este checkpoint.
- Restricciones de licencia: la Qwen Research License puede restringir el uso comercial; es necesario revisar los términos en el enlace de licencia del modelo base antes de cualquier despliegue.
- Pesos en float32: el repositorio ocupa 13,6 GB, lo que complica el despliegue en hardware modesto sin conversión previa.
- Sin variantes cuantizadas publicadas: no hay GGUF ni GPTQ/AWQ oficiales, lo que limita el uso en entornos de bajos recursos sin trabajo adicional.
- Reproducibilidad: el checkpoint está ligado a una semilla y configuración concretas (semilla 43, γ = 0,25); los resultados pueden no generalizarse a otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuración del experimento en el código: `samrpo/configs/figure4_corrupted_length.yaml` (repositorio de código no enlazado en la información disponible)
- Paper, blog o demo del método SA-MRPO: no disponible en la información proporcionada
