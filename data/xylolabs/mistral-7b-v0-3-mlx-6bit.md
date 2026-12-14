# Xylolabs/Mistral-7B-v0.3-MLX-6bit

## Resumen

Mistral-7B-v0.3-MLX-6bit es una versión cuantizada a 6 bits del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs empleando la librería MLX de Apple para ejecución en silicio de la compañía (chips M-series). El modelo original es un transformer decoder-only de 7,3 mil millones de parámetros desarrollado por Mistral AI, sucesor de la v0.2 con un vocabulario ampliado a 32 768 tokens. Esta release no reentrena ni modifica la arquitectura: convierte los pesos BF16 originales a precisión de 6 bits y los empaqueta en safetensors para su uso con `mlx_lm`.

El interés de esta ficha radica en que permite ejecutar un modelo de 7B en hardware Apple con una huella de memoria reducida (6,07 GB de pesos) manteniendo una fidelidad alta respecto al BF16 de referencia: divergencia KL de 0,001082 en WikiText-2 y 98,26 % de acuerdo top-1, según las métricas publicadas por el autor. Es, por tanto, una opción práctica para inferencia local en Mac con GPU unificada, no para despliegues en servidores CUDA.

Conviene subrayar que se trata de un modelo base, no ajustado a instrucciones ni con alineamiento por RLHF, y que la model card hereda la sección de limitaciones del modelo original. No se declaran idiomas soportados de forma explícita ni se publican benchmarks de tareas (MMLU, HumanEval, etc.) en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (atención con ventana deslizante y atención completa alternadas, GQA), según el modelo base Mistral-7B-v0.3 |
| Parametros totales | 7,3 mil millones (modelo base; el recuento del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en esta ficha; el modelo base Mistral-7B-v0.3 declara 32 768 tokens |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica también variantes de 3, 4 y 8 bits |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only con atención de múltiples cabezas agrupadas (GQA), atención con ventana deslizante en algunas capas y atención completa en otras, y un vocabulario extendido a 32 768 tokens respecto a la v0.2. No se dispone de detalles adicionales sobre la composición del dataset de preentrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; la model card original no los detalla en la información proporcionada.

La contribución de Xylolabs es exclusivamente de cuantización: convierte los pesos BF16 del checkpoint `caa1feb0e54d` a 6 bits y los empaqueta para MLX. El autor reporta métricas de fidelidad frente a la referencia BF16 medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out, además de una prueba de verificación de respuestas (6/7 aciertos). No se documentan innovaciones de decodificación especulativa ni cambios arquitectónicos; el pipeline es text-generation estándar.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas, aunque sin lista oficial de idiomas declarada.
- Razonamiento y conocimiento general propios de un modelo base de 7B (sin alineamiento instruct).
- Generación de código y matemáticas a nivel de modelo base, sin garantías de formato.
- No soporta tool calling ni function calling de forma nativa: es un modelo base, no instruct.
- No está diseñado para agentes ni razonamiento multi-paso con formato estructurado.
- Capacidades multilingües no documentadas explícitamente.
- No incluye modo thinking, visión ni audio.
- Ejecución nativa en Apple Silicon mediante MLX, con soporte de cuantización 6-bit.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con `mlx_lm.generate` en un Mac con chip M-series aprovechando la memoria unificada y los 6,07 GB de pesos, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de texto en entornos de desarrollo Apple: iterar sobre prompts y pipelines con un modelo de 7B que cabe en un portátil de gama alta.
- Fine-tuning ligero sobre el modelo base: al ser un base model con licencia Apache 2.0, sirve como punto de partida para adaptaciones a dominio mediante LoRA o SFT.
- Generación de texto en lote offline: procesar corpus o datasets en local con un modelo cuantizado que reduce el coste de memoria frente al BF16.
- Evaluación comparativa de cuantizaciones: usar esta release junto a las variantes 3/4/8 bits del mismo autor para medir el impacto de la precisión en una tarea concreta.
- Educación y experimentación: estudiar el comportamiento de un transformer de 7B y el efecto de la cuantización 6-bit con métricas KL y top-1 publicadas.
- Sustitución de modelos mayores en entornos con restricciones de memoria: cuando no cabe un 13B o 70B, esta variante ofrece un compromiso entre tamaño y fidelidad.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | no disponible |
| MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | no disponible |
| MLX 3-bit | 3,528 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos en disco: 6,07 GB para la variante 6-bit (repo de 6,1 GB).
- VRAM/memoria unificada estimada para inferencia: en torno a 7-8 GB considerando pesos y overhead de contexto y KV cache; el dato exacto no está publicado.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para CUDA.
- ¿Cabe en GPU consumer? Sí en GPUs Apple con al menos 8 GB de memoria unificada; en GPUs NVIDIA no es el formato nativo y requeriría conversión.
- Opciones de despliegue: `mlx_lm` (CLI `mlx_lm.generate`), y ecosistema MLX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 7,3B | no disponible (base: 32 768) | 6-bit MLX | apache-2.0 | Apple Silicon |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7,3B | no disponible (base: 32 768) | 8-bit MLX | apache-2.0 | Apple Silicon |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7,3B | no disponible (base: 32 768) | 4-bit MLX | apache-2.0 | Apple Silicon |
| mistralai/Mistral-7B-v0.3 (BF16) | 7,3B | 32 768 | BF16 | apache-2.0 | GPU/CPU |

## Limitaciones y advertencias

- Es un modelo base sin alineamiento: no incorpora mecanismos de moderación ni rechazo de contenido dañino, tal como advierte la model card original.
- Riesgo de alucinación inherente a un modelo de 7B sin RLHF; no apto para producción sin evaluación y guardrails externos.
- La cuantización 6-bit introduce divergencia respecto al BF16 (KL ~0,001 en WikiText-2), aceptable pero no nula.
- No se declaran idiomas soportados; el rendimiento multilingüe no está garantizado.
- Dependencia exclusiva de MLX y Apple Silicon: no es portable directamente a CUDA sin conversión de formato.
- Al ser un base model, no soporta tool calling ni formatos de chat estructurados de forma nativa.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base y de los términos de Mistral AI.
- No hay benchmarks de tareas publicados que permitan estimar calidad en MMLU, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería de inferencia Mistral: https://github.com/mistralai/mistral-inference
- MLX (Apple): https://github.com/ml-explore/mlx
