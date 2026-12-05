# Xylolabs/Qwen3.6-35B-A3B-MLX-3bit

## Resumen

Qwen3.6-35B-A3B-MLX-3bit es una cuantización de 3 bits del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicada por Xylolabs y optimizada para la librería MLX de Apple (Apple Silicon). El modelo base es un transformer causal con arquitectura MoE (Mixture of Experts) de 35B parámetros totales y 3B activos por token, diseñado para generación de texto, razonamiento y coding agéntico. Esta versión cuantizada reduce el peso a 16,5 GB, lo que permite ejecutarlo en equipos con memoria unificada limitada.

La cuantización emplea una calibración Full-Hessian Block-OBS con GPTQ intra-bloque y reconstrucción por bloques, con un tamaño de grupo de 64 y 3,82 bits efectivos por peso. El encoder de visión y la cabeza MTP del modelo original se han omitido, por lo que esta variante es exclusivamente de texto. La licencia es Apache 2.0, heredada del modelo base.

Es relevante para desarrolladores que trabajan en Mac con memoria unificada de 16-24 GB y necesitan un modelo MoE de gran tamaño con contexto nativo de 262.144 tokens. Xylolabs ofrece también una variante de 4 bits (20,7 GB) para equipos con más memoria, y recomienda esta de 3 bits solo cuando la memoria es el factor limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con Gated DeltaNet y Gated Attention (híbrida) |
| Parametros totales | 34.660.608.768 (35B) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX 3-bit (3,82 bits efectivos/peso, group_size=64) con mapa de precisión mixto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer causal con un layout híbrido: 10 bloques de la forma 3 × (Gated DeltaNet → MoE) + 1 × (Gated Attention → MoE), con 40 capas totales, dimensión oculta de 2048 y embedding de 248.320 tokens. La parte de atención combina Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y Gated Attention clásica (16 cabezas Q, 2 KV, dimensión 256, RoPE de 64). El componente MoE tiene 256 expertos con 8 enrutados + 1 compartido activos por token, con dimensión intermedia de experto de 512. Incluye una cabeza MTP entrenada con múltiples pasos para decodificación especulativa.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con énfasis declarado en coding agéntico y preservación del contexto de razonamiento entre mensajes históricos (thinking preservation). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. La cuantización de Xylolabs aplica un mapa de precisión mixto: embeddings y lm_head en 8 bits afín, atención/GDN/experto compartido/proyecciones sensibles en 6 bits afín, expertos enrutados del switch_mlp en 3 bits afín (con OBS MoE de 2 pasadas) y normas y gates del router en bfloat16. Se midió contra la referencia BF16 con step=1024.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto nativo de 262.144 tokens.
- Coding agéntico: flujos de frontend y razonamiento a nivel de repositorio según el modelo base.
- Preservación de contexto de razonamiento entre mensajes históricos (thinking preservation).
- Soporte de tool calling / function calling heredado del modelo base (compatible con Transformers, vLLM, SGLang, KTransformers en su forma original).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Esta variante cuantizada es solo texto: el encoder de visión y la cabeza MTP se han omitido.

## Casos de uso

- Asistencia de coding en local sobre Mac: el modelo puede gestionar tareas de razonamiento a nivel de repositorio y flujos de frontend, aprovechando el contexto largo y el modo de preservación de razonamiento para iteraciones de desarrollo.
- Análisis de documentos extensos: con 262.144 tokens de contexto nativo, se puede procesar un repositorio completo o un corpus documental largo en una sola pasada.
- Agentes multi-paso en local: el soporte de tool calling y el razonamiento multi-paso permiten construir pipelines agénticos sin depender de la nube, útil para entornos con requisitos de privacidad.
- Prototipado en Apple Silicon: con 16,5 GB de pesos, es viable en Mac con memoria unificada de 16-24 GB para experimentación y demos.
- Generación de código en pipelines de CI/CD: integrable como paso de revisión o generación en flujos automatizados, siempre que el hardware sea Apple Silicon.
- Chat de atención al cliente con contexto largo: conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens, en despliegues locales sobre Mac.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de 3 bits frente a 4/6/8 bits en tareas reales antes de decidir el despliegue.

## Benchmarks y rendimiento

Resultados de la cuantización frente a la referencia BF16 (step=1024), según la model card:

| Cuantización | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 36,828 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| MLX 6-bit | 28,795 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| MLX 4-bit | 20,722 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| MLX 3-bit | 16,530 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización concreta; la model card solo incluye métricas de fidelidad frente a BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB de pesos; en la práctica se necesita algo más para el estado de inferencia, por lo que se recomienda memoria unificada de 24 GB o superior en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no está pensado para CUDA.
- Cabe en consumer GPU: no aplica (formato MLX, no CUDA); en Mac consumer es viable en configuraciones de 24 GB o más.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor); no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B MLX 3-bit | 35B totales / 3B activos | 262.144 | Apache 2.0 | MLX, safetensors |
| Xylolabs Qwen3.6-35B-A3B MLX 4-bit | 35B totales / 3B activos | 262.144 | Apache 2.0 | MLX, safetensors |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

No se dispone de datos de benchmarks estándar comparativos con otras familias en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible frente a BF16: WikiText-2 top-1 baja al 90,91 % y held-out top-1 al 90,19 %, con KL de 0,049861 y 0,094646 respectivamente; el autor la recomienda solo para uso con memoria limitada.
- Solo texto: el encoder de visión y la cabeza MTP se han omitido, por lo que no hay capacidades multimodales ni decodificación especulativa MTP.
- Formato MLX exclusivo: no ejecutable en CUDA ni en GPUs NVIDIA; requiere Apple Silicon.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria aún.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no disponible como enlace directo en la información proporcionada
