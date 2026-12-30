# Xylolabs/Qwen3-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-MLX-6bit es una cuantización en formato MLX affine de 6 bits del modelo Qwen3-4B de Alibaba Qwen, preparada por Xylolabs para su ejecución en Apple Silicon (macOS). El modelo base es un transformer causal denso de 4.000 millones de parámetros (3.600 millones sin embeddings), 36 capas y atención con GQA (32 cabezas de consulta y 8 de clave/valor), con una longitud de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La relevancia de esta versión reside en su compromiso entre tamaño y fidelidad: el checkpoint ocupa 3,366 GB (6,69 bits por peso) frente a los 4,274 GB de la variante de 8 bits, manteniendo una divergencia KL de 0,004043 y un 97,16 % de acuerdo top-1 con el modelo BF16 en WikiText-2. Para desarrolladores en equipos Mac, esto permite ejecutar un modelo de 4B con capacidades de razonamiento, generación de código y soporte multilingüe en memoria unificada, sin depender de GPUs CUDA.

La cuantización se ha realizado con OBS/GPTQ sobre el commit fijado `1cfa9a720891` de Qwen/Qwen3-4B, con un mapa de precisión mixto que preserva embeddings y cabeza LM en 8 bits y mantiene las normalizaciones RMSNorm en BF16. El repo se publica bajo licencia Apache 2.0 y se distribuye en safetensors compatible con `mlx-lm`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parámetros totales | 4.000 millones (modelo base); 3.600 millones sin embeddings |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantización | MLX affine de 6 bits (grupo 64) con OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorm en BF16. Existen variantes de 8, 6, 4 y 3 bits del mismo modelo |
| Idiomas soportados | No disponible en la model card de esta cuantización; el modelo base Qwen3 declara soporte de más de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, embeddings de 4.000 millones de parámetros totales y atención con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor). Emplea RMSNorm y proyecciones MLP gate/up/down. El entrenamiento del modelo base comprende dos fases, preentrenamiento y postentrenamiento, e incluye el soporte de conmutación entre modo de razonamiento (etiquetas think) y modo directo dentro de un mismo modelo, así como alineación de preferencias humanas. Los detalles concretos de volumen de tokens, composición del dataset y métodos de RLHF/DPO no se proporcionan en la información disponible.

La innovación de esta versión específica es la cuantización: Xylolabs aplicó OBS/GPTQ para generar pesos MLX affine de 6 bits con tamaño de grupo 64. Las proyecciones de atención y MLP se cuantizan a 6 bits, mientras que los embeddings y la cabeza LM se mantienen a 8 bits y las RMSNorm en BF16, una asignación de precisión que reduce el error en las capas más sensibles. El modelo es de solo texto; no incluye visión ni audio.

## Capacidades

- Generación de texto en modo conversacional y de instrucciones.
- Razonamiento lógico y matemático en modo de pensamiento activado mediante etiquetas think, con conmutación a modo directo para diálogo general.
- Generación y comprensión de código, con mejoras declaradas frente a Qwen2.5 instruct en matemáticas, código y razonamiento de sentido común.
- Soporte de tool calling y function calling, integrable con herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso para tareas complejas.
- Multilingüe en el modelo base (más de 100 idiomas y dialectos según Qwen), aunque esta cuantización no publica métricas específicas por idioma.
- Alineación de preferencias orientada a escritura creativa, role-playing y diálogos multiturno.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `mlx-lm` en un Mac con memoria unificada para conversaciones privadas sin enviar datos a la nube, aprovechando la ventana de 32.768 tokens.
- Generación de código en el portátil de desarrollo: completar y explicar fragmentos de código con el modo de razonamiento activado para problemas algorítmicos.
- Agente con tool calling en flujos locales: orquestar APIs y scripts desde un entorno Apple Silicon con integración de llamadas a funciones.
- Análisis de documentos largos: procesar informes o artículos de hasta 32K tokens (o 131K con YaRN) para resumen y extracción de datos.
- Prototipado de asistentes conversacionales multilingües: validar diálogos multi-turno en distintos idiomas antes de desplegar en producción.
- Evaluación académica y benchmarking: comparar el comportamiento de una cuantización de 6 bits frente al BF16 en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de fidelidad de la cuantización frente al modelo BF16 (`step=1024`):

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,366 GB de pesos; con overhead de contexto y caché KV, se recomienda al menos 5-6 GB de memoria unificada para ventanas de 32K.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 o superiores) mediante MLX; no se ejecuta en GPUs CUDA sin conversión previa a otro formato.
- Cabe en Mac consumer: cualquier Mac con 8 GB de memoria unificada o más puede ejecutar el modelo; 16 GB o más es recomendable para contextos largos.
- Opciones de despliegue: `mlx-lm` (indicado por el autor); no se mencionan soportes oficiales para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-6bit | 4.000 M (base) | 32.768 nativos / 131.072 YaRN | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-4B (BF16) | 4.000 M | 32.768 nativos / 131.072 YaRN | Apache 2.0 | Hugging Face, safetensors |
| Xylolabs/Qwen3-4B-MLX-8bit | 4.000 M (base) | 32.768 nativos | Apache 2.0 | Hugging Face, formato MLX (4,274 GB) |
| Xylolabs/Qwen3-4B-MLX-4bit | 4.000 M (base) | 32.768 nativos | Apache 2.0 | Hugging Face, formato MLX (2,318 GB) |

La variante de 6 bits ofrece cerca del 97 % de acuerdo con BF16 a 3,366 GB, mientras la de 4 bits baja al 89 % de acuerdo top-1 y la de 8 bits ocupa 0,9 GB más con fidelidad casi perfecta.

## Limitaciones y advertencias

- El modelo es solo texto; no dispone de visión, audio ni otras modalidades.
- Solo ejecutable vía MLX en Apple Silicon; no es directamente compatible con pipelines CUDA, vLLM ni llama.cpp.
- La cuantización introduce una divergencia KL de 0,004043 frente al BF16, lo que puede afectar a tareas sensibles a la precisión.
- El modelo base Qwen3 puede producir repeticiones sin fin con parámetros de muestreo inadecuados; se recomienda `presence_penalty=1.5` según la model card upstream.
- Riesgo de alucinación presente, como en cualquier modelo de 4B; no se han publicado tasas específicas.
- La model card de esta cuantización no detalla sesgos conocidos ni métricas por idioma; deben asumirse los del modelo base.
- Licencia Apache 2.0 permite uso comercial con atribución; no se advierten restricciones adicionales.
- El contexto de 131.072 tokens requiere activar YaRN y no funciona por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers citados: arxiv 2309.00071, arxiv 2505.09388
