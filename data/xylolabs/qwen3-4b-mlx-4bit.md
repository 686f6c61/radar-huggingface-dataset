# Xylolabs/Qwen3-4B-MLX-4bit

## Resumen

Qwen3-4B-MLX-4bit es una cuantización de 4 bits del modelo Qwen3-4B de Alibaba Qwen, empaquetada en formato MLX por Xylolabs para su ejecución eficiente en hardware Apple Silicon. El modelo base Qwen3-4B es un transformer denso de 4.022 millones de parámetros con modo de razonamiento (thinking mode) activado por defecto, disenado para tareas de generación de texto, razonamiento, código y conversación multilingüe con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN en el modelo original).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con calidad cercana a BF16 en un Mac con tan solo 2,32 GB de pesos, gracias a una estrategia de cuantización mixta (6-bit en proyecciones sensibles, 4-bit en el resto) optimizada con OBS de Hessiano completo en dos pasadas. Esto lo convierte en una opción práctica para desarrollo local, prototipado de agentes y despliegue en portátiles Apple sin GPU dedicada.

El autor (Xylolabs) mantiene una familia de cuantizaciones MLX para distintos tamanos de Qwen3, con métricas de divergencia KL y acuerdo top-1 publicadas frente a los pesos BF16 de referencia, lo que facilita evaluar la pérdida de calidad antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3) con modo de razonamiento |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta 32.768 tokens nativos, extensibles a 131.072 con YaRN) |
| Tipos de cuantizacion | 4-bit affine (group 64) mayoritario; 6-bit affine (group 64) en `v_proj` y `down_proj` del primer y ultimo octavo de capas; escalas y normas en bfloat16 |
| Idiomas soportados | no disponible (el modelo base Qwen3 es multilingüe, con especial cobertura de inglés y chino) |
| Licencia | Apache 2.0 (misma que Qwen/Qwen3-4B) |
| Formato de pesos | safetensors (MLX), libreria `mlx`; tamano del repo 2,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer decoder-only denso con atención de causal estándar, normalización RMSNorm y capas MLP con activación SwiGLU. El modelo original fue entrenado por Alibaba Qwen sobre un corpus multilingüe de gran escala y posteriormente alineado mediante RLHF y DPO; incorpora un modo de razonamiento (thinking) activado por defecto que genera una cadena de pensamiento antes de la respuesta final, y que puede desactivarse mediante la configuración de la plantilla de chat (`enable_thinking: false`).

La cuantización de Xylolabs aplica un esquema mixto: 6-bit affine con grupo de 64 en `v_proj` y `down_proj` de las capas del primer y ultimo octavo (las más sensibles a la cuantización), y 4-bit affine con grupo de 64 en el resto. Las escalas y normas se mantienen en bfloat16. El proceso de optimización emplea OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y refit de escalas y sesgos, lo que según el autor redujo la KL entre un 46,9 % y un 49,0 % respecto a la versión anterior de los pesos, manteniendo el mismo tamano de 2,32 GB.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat de Qwen3.
- Razonamiento explícito mediante etiquetas think, activado por defecto y desactivable por configuración.
- Generación de código y razonamiento matemático (heredados del modelo base Qwen3-4B).
- Soporte de tool calling / function calling, según las capacidades del modelo base (no verificado específicamente en esta cuantización).
- Capacidades multilingües heredadas del modelo base, con cobertura principal de inglés y chino.
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- No incluye visión ni audio (modelo puramente de texto).

## Casos de uso

- Desarrollo local en Mac: ejecutar un asistente de chat de 4B con razonamiento en un portátil Apple Silicon sin GPU dedicada, usando `mlx_lm.chat` y solo 2,32 GB de pesos en disco.
- Prototipado de agentes: el modo thinking y el soporte de tool calling permiten construir flujos multi-paso (planificación, llamada a herramientas, síntesis) en local antes de escalar a un modelo mayor en servidor.
- Generación de código asistida: integración en editores o scripts CLI para autocompletado y explicación de fragmentos, aprovechando el entrenamiento del modelo base en código.
- Razonamiento matemático y resolución de problemas: útil para tutoring o verificación de cálculos donde el modo thinking mejora la precisión a costa de latencia.
- Procesamiento de documentos con contexto medio: resumen y extracción de información de textos de hasta decenas de miles de tokens (limitado por la ventana efectiva del modelo base, no especificada en esta cuantización).
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten medir el impacto de la cuantización frente a BF16 antes de adoptar 4-bit en un pipeline.
- Fines educativos e investigación: experimentación con modelos Qwen3 en entornos sin acceso a GPU NVIDIA, usando MLX como backend.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a los pesos BF16 de referencia (`Qwen/Qwen3-4B@1cfa9a72`), no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproduce la tabla disponible:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,27 GB | 0,001937 | 97,88 % | 0,001214 | 98,56 % | 0,001736 | 97,89 % |
| MLX 4-bit | 2,32 GB | 0,060429 | 89,18 % | 0,047676 | 92,04 % | 0,067858 | 88,93 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantización concreta.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 2,32 GB; con overhead de MLX y KV cache para contexto largo, se recomienda al menos 6-8 GB de memoria unificada para uso cómodo.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con 8 GB de memoria unificada o superior; 16 GB recomendable para contextos largos y modo thinking.
- Despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No es compatible directamente con vLLM, TGI, llama.cpp ni Ollama, ya que el formato es MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-4bit | 4,02 B | no disponible (base: 32.768) | 4-bit mixto MLX | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,02 B | no disponible (base: 32.768) | 8-bit MLX | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3-4B (BF16) | 4,02 B | 32.768 (131.072 con YaRN) | BF16 | Apache 2.0 | GPU NVIDIA / CPU |
| Qwen3-4B en GGUF (llama.cpp/Ollama) | 4,02 B | 32.768 | Q4_K_M, Q5_K_M, etc. | Apache 2.0 | CPU, GPU, Apple Silicon |

La ventaja de esta versión frente a GGUF es la integración nativa con MLX y las métricas de fidelidad publicadas; frente a 8-bit ofrece la mitad de tamano con una pérdida de acuerdo top-1 de aproximadamente 8,7 puntos en WikiText-2.

## Limitaciones y advertencias

- La cuantización a 4-bit introduce una divergencia KL de 0,060 en WikiText-2 y un acuerdo top-1 del 89,18 %, lo que implica degradación medible frente a BF16 en tareas sensibles.
- El modo thinking está activado por defecto y aumenta la latencia y el consumo de tokens; debe desactivarse explícitamente para respuestas directas.
- Solo es ejecutable con MLX; no es portable a ecosistemas CUDA, ROCm ni a herramientas como vLLM, TGI o llama.cpp.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos heredados del corpus de entrenamiento de Qwen3, no evaluados específicamente en esta versión.
- La ventana de contexto efectiva tras la cuantización no está documentada; se asume la del modelo base, pero no verificada.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los cambios documentados en `NOTICE` y la licencia del modelo base.
- El repositorio tiene muy pocas descargas (56) y ningún like, lo que reduce la validación comunitaria de la calidad de los pesos.
- No se especifican idiomas soportados en la ficha; la cobertura multilingüe es la del modelo base, no verificada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-lm (libreria de ejecucion): no se proporciona enlace directo en la informacion disponible
