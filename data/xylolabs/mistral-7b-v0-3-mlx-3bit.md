# Xylolabs/Mistral-7B-v0.3-MLX-3bit

## Resumen

Mistral-7B-v0.3-MLX-3bit es una versión cuantizada a 3 bits del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en hardware Apple Silicon. No se trata de un modelo nuevo, sino de una conversión de pesos orientada a reducir el consumo de memoria al mínimo, manteniendo la arquitectura y el vocabulario del original. El repositorio ocupa 3,5 GB y está pensado para escenarios con restricciones severas de memoria unificada.

El modelo hereda la arquitectura transformer decoder-only de Mistral 7B v0.3, con 7.000 millones de parámetros y un vocabulario ampliado a 32.768 tokens respecto a v0.2. La cuantización a 3 bits (por debajo de 4,5 bits por peso) busca que el modelo quepa en equipos con 8-16 GB de memoria unificada, a costa de una degradación medible en la fidelidad de salida frente a la referencia BF16.

La relevancia de esta ficha es doble: por un lado, documenta el rendimiento real de una cuantización agresiva (KL de 0,0576 en WikiText-2 y 89,64% de acuerdo top-1), y por otro, advierte de que el modelo base es un modelo de lenguaje sin alineación ni moderación, por lo que su uso en producción requiere capas adicionales de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3) |
| Parametros totales | 7.000 millones (según modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Mistral 7B v0.3 soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | 3 bits (MLX); existen variantes del mismo autor en 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B v0.3: un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm y activación SwiGLU. El cambio principal de v0.3 respecto a v0.2 es la ampliación del vocabulario a 32.768 tokens. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento ni de la composición del dataset original; la model card citada solo reproduce la documentación de Mistral AI.

La innovación de esta publicación concreta es la cuantización a 3 bits mediante la librería MLX, con métricas de fidelidad medidas contra la referencia BF16: divergencia KL en WikiText-2 de 0,057627, acuerdo top-1 del 89,64%, KL en chat de 0,044853 y KL en held-out de 0,040110. El autor indica explícitamente que esta variante está pensada para uso con memoria limitada, por debajo de 4,5 bits por peso. No se documenta en la información disponible si hubo RLHF, DPO ni ningún proceso de alineación posterior; el modelo base es un modelo preentrenado sin instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas presentes en el corpus de Mistral 7B v0.3 (no se detalla la lista).
- Razonamiento general y respuesta a preguntas, heredado del modelo base.
- Generación de código y matemáticas a nivel del modelo base, sin garantías específicas por la cuantización.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta capacidad de visión ni audio.
- Capacidades multilingües no especificadas; el vocabulario ampliado a 32.768 tokens del modelo base sugiere mejor cobertura que v0.2, pero no hay datos concretos.

## Casos de uso

- Prototipado en Mac con memoria unificada limitada: el modelo cabe en 3,5 GB, por lo que puede ejecutarse en equipos Apple Silicon de 8 GB o 16 GB mediante `mlx_lm.generate`, permitiendo experimentar con un LLM de 7B sin GPU dedicada.
- Generación de texto offline en portátiles: al no requerir conexión ni servidores, es adecuado para tareas de redacción, resumen o extracción de información en local, aceptando la pérdida de fidelidad del 3 bits.
- Evaluación de cuantizaciones: sirve como punto de comparación frente a las variantes 4, 6 y 8 bits del mismo autor para medir el impacto de la compresión en tareas concretas antes de elegir una.
- Docencia y experimentación con MLX: útil para demostrar el flujo de conversión y ejecución de modelos cuantizados en el ecosistema MLX de Apple.
- Generación de borradores y texto creativo no crítico: tareas donde la variabilidad de salida es aceptable y no se requiere exactitud factual estricta.
- Base para fine-tuning ligero en local: al ser un modelo pequeño y con licencia Apache 2.0, puede servir de punto de partida para ajustes con LoRA en entornos con recursos limitados, aunque la cuantización a 3 bits complica el entrenamiento directo.
- No se recomienda para atención al cliente automatizada, agentes en producción ni pipelines de código crítico, dado que no hay alineación ni moderación documentadas y la fidelidad es inferior a la referencia.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor frente a la referencia BF16:

| Variante | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 3,53 GB | 0,057627 | 89,64% | 0,044853 | 90,94% | 0,040110 | 90,55% | 7/7 |
| MLX 4-bit | 4,20 GB | 0,017594 | 93,20% | 0,012895 | 94,82% | 0,016213 | 93,12% | no disponible |
| MLX 6-bit | 6,07 GB | 0,001082 | 98,26% | 0,000843 | 98,76% | 0,000899 | 98,35% | 6/7 |
| MLX 8-bit | 7,70 GB | 0,000534 | 98,74% | 0,000475 | 99,06% | 0,000659 | 98,86% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3,5 GB para los pesos en 3 bits, más overhead de activaciones y contexto; en la práctica se recomienda al menos 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con MLX; no está pensado para GPU NVIDIA.
- Cabe en GPU de consumidor Apple con 8 GB o más de memoria unificada; en GPUs NVIDIA no es la ruta recomendada al estar empaquetado para MLX.
- Opciones de despliegue: `mlx_lm.generate` de la librería MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-3bit | 7B | no disponible | 3 bits MLX | apache-2.0 | Hugging Face |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7B | no disponible | 4 bits MLX | apache-2.0 | Hugging Face |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7B | no disponible | 8 bits MLX | apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (base) | 7B | 32.768 (según modelo base) | BF16 | apache-2.0 | Hugging Face |

La comparación relevante es interna a la familia de cuantizaciones de Xylolabs: el 3 bits ofrece el menor tamaño (3,53 GB) a cambio de un KL de 0,0576 y un top-1 de 89,64%, frente al 4 bits (4,20 GB, KL 0,0176, top-1 93,20%) y el 8 bits (7,70 GB, KL 0,0005, top-1 98,74%). Para la mayoría de usos, el 4 bits representa un mejor equilibrio; el 3 bits solo se justifica cuando la memoria es el factor limitante.

## Limitaciones y advertencias

- El modelo base Mistral 7B v0.3 no tiene mecanismos de moderación ni alineación; la model card original lo advierte explícitamente.
- Riesgo de alucinación inherente a un modelo preentrenado de 7B, agravado por la cuantización a 3 bits (top-1 del 89,64% frente a BF16).
- Degradación medible en fidelidad: KL de 0,0576 en WikiText-2 es aproximadamente 100 veces mayor que la variante de 8 bits.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- Longitud de contexto no confirmada en esta ficha; no asumir 32.768 tokens sin verificar el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de moderación traslada al desplegador la responsabilidad sobre el contenido generado.
- Formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversión.
- Sin soporte documentado de tool calling, agentes ni modo thinking; no apto para pipelines que dependan de estas capacidades.
- El recuento de descargas (129) y likes (0) indica baja adopción, con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX: https://github.com/ml-explore/mlx
- Mistral inference: https://github.com/mistralai/mistral-inference
