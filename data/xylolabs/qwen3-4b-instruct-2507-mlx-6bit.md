# Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit

## Resumen
Esta ficha describe el paquete cuantizado Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit, una compilación de pesos MLX de 6 bits (formato afín, 3,366 GB, 6,69 bpw) del modelo original Qwen/Qwen3-4B-Instruct-2507, realizada por Xylolabs con métodos de cuantización OBS/GPTQ. Está diseñado específicamente para ejecutarse en Apple Silicon mediante la librería ml-explore/mlx-lm, y es el punto intermedio de una colección que también ofrece variantes de 8, 4 y 3 bits.

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal de 4,0B parámetros (3,6B sin embeddings) desarrollado por el equipo Qwen de Alibaba, con 36 capas, atención GQA (32 cabezas Q, 8 KV) y una longitud de contexto nativa de 262.144 tokens. Es la versión actualizada en modo no pensante ("non-thinking") de Qwen3-4B, con mejoras notables en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas.

La relevancia de este paquete radica en que permite ejecutar un modelo de 4B con contexto extremadamente largo (256K) en equipos Apple Silicon con memoria unificada moderada, manteniendo una calidad muy alta frente al modelo BF16 original: el 97,09% de coincidencia top-1 en WikiText-2 y 97,41% en el conjunto held-out, con 7/7 aciertos en el test de respuesta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA: 32 cabezas Q, 8 cabezas KV, 36 capas |
| Parámetros totales | 4,0B (3,6B sin embeddings) según la model card del modelo base |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | MLX afín de 6 bits (grupo 64) en proyecciones de atención y MLP; embeddings/LM head (tied) en 8 bits (grupo 64); RMSNorms en BF16 |
| Idiomas soportados | No disponible (la información de tags no detalla idiomas; el modelo base declara cobertura multilingüe de cola larga sin listado cerrado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), archivo model.safetensors, 3,366 GB en disco |

## Arquitectura y entrenamiento
El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso de 4,0B parámetros con 36 capas y atención de consultas agrupadas (GQA) con 32 cabezas Q y 8 cabezas KV, lo que reduce la memoria del KV cache durante la inferencia con contextos largos. La model card del modelo original indica que fue entrenado en dos fases (pretraining y post-training), pero no detalla el número exacto de tokens ni la composición del dataset ni si se usaron técnicas concretas de RLHF o DPO.

Esta ficha corresponde al paquete cuantizado de Xylolabs, que aplica cuantización MLX afín de 6 bits con algoritmo OBS/GPTQ a las proyecciones de atención (q/k/v/o_proj) y del MLP (gate/up/down_proj) con tamaño de grupo 64; los token embeddings y el LM head (compartidos, tied) se mantienen en 8 bits y los RMSNorms en BF16. El paquete fija el commit cdbee75f17c0 del modelo base y se publica con objetos safetensors de 3,366 GB (6,69 bpw).

## Capacidades
- Generación de texto conversacional en modo no pensante (no genera bloques de razonamiento ni etiquetas think).
- Razonamiento lógico y matemático: el modelo base obtiene 47,4 en AIME25, 31,0 en HMMT25 y 80,2 en ZebraLogic.
- Comprensión de conocimiento general y científico: 69,6 en MMLU-Pro, 84,2 en MMLU-Redux y 62,0 en GPQA en el modelo base.
- Generación de código: 35,1 en LiveCodeBench v6, 76,8 en MultiPL-E y 24,4 en Aider-Polyglot para el modelo base.
- Uso de herramientas y function calling: la model card del modelo base cita mejoras en tool usage.
- Comprensión de contexto largo: 262.144 tokens nativos (256K), con mejoras declaradas en el modelo base.
- Multilingüismo: la model card del modelo base declara ganancias en conocimiento de cola larga en múltiples idiomas, pero no proporciona lista ni métricas por idioma.
- Ejecución en Apple Silicon mediante mlx-lm, con API de generación (mlx_lm.generate).

## Casos de uso
- Asistentes conversacionales locales en Mac: el paquete MLX de 3,366 GB cabe en equipos Apple Silicon con 8 GB de memoria unificada o superior, permitiendo conversaciones privadas sin salida a red y con respuestas rápidas en modo no pensante.
- Análisis de documentos largos en local: el contexto nativo de 262.144 tokens permite resumir, extraer información o responder preguntas sobre libros, contratos o bases de código completas sin trocear el texto.
- Generación y revisión de código en flujos de desarrollo: el modelo base obtiene 76,8 en MultiPL-E y 35,1 en LiveCodeBench v6; integrado con mlx-lm puede usarse desde scripts o agentes en macOS para completar funciones, explicar errores y sugerir parches.
- Automatización de razonamiento matemático y científico: los resultados de AIME25 (47,4), HMMT25 (31,0) y ZebraLogic (80,2) del modelo base lo hacen adecuado para problemas de competición, resolución de acertijos lógicos y asistencia en tareas STEM dentro de notebooks locales.
- Uso de herramientas en agentes: la mejora en tool usage declarada por el modelo base permite construir agentes que invocan APIs o funciones estructuradas en entornos locales sin depender de la nube.
- Evaluación y experimentación académica: investigadores en Apple Silicon pueden reproducir experimentos de cuantización comparando las variantes de 8, 6, 4 y 3 bits de Xylolabs, con las métricas de KL y top-1 publicadas como referencia.
- Despliegue embebido en aplicaciones de escritorio: la librería mlx-lm permite integrar este modelo en apps macOS (por ejemplo, editores o clientes de correo) para tareas de reescritura, resumen y clasificación con latencias bajas y sin GPU dedicada.

## Benchmarks y rendimiento
La model card de este paquete publica métricas de fidelidad respecto al modelo base BF16 (step=1024), medidas como divergencia KL (menor es mejor) y acuerdo top-1 (mayor es mejor):

| Variante Xylolabs | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| **MLX 6-bit (esta)** | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

Benchmarks del modelo base Qwen3-4B-Instruct-2507 frente a alternativas (según la model card del modelo base):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | No disponible | No disponible |

## Requisitos de hardware
- Memoria: el archivo de pesos ocupa 3,366 GB; con contexto corto, el paquete entra en equipos Apple Silicon con 8 GB de memoria unificada. Con contexto largo (hasta 262.144 tokens), el KV cache crece proporcionalmente y se recomienda al menos 16-32 GB de memoria unificada, aunque no se publican cifras exactas de consumo.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en sus variantes base, Pro, Max y Ultra) mediante mlx-lm. No está pensado para GPU NVIDIA; para estas existe la versión original BF16 o cuantizaciones GGUF/AWQ no incluidas en esta ficha.
- Compatibilidad con GPU de consumo: no aplica a GPUs dedicadas (RTX 4090, etc.); el destino es memoria unificada de los chips de Apple.
- Opciones de despliegue: mlx-lm (pip install -U mlx-lm) con mlx_lm.generate; también disponible la guía de Model Zoo de Xylolabs. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el rendimiento depende del chip Apple Silicon, la longitud de contexto y el tamaño del KV cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4,0B (3,6B sin embeddings) | 262.144 tokens | Apache 2.0 | Hugging Face, formato MLX | Cuantización 6 bits; 3,366 GB; 97,09% top-1 en WikiText-2 |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 tokens | Apache 2.0 | Hugging Face, safetensors BF16 | Referencia sin cuantizar; requiere más memoria |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 tokens | Apache 2.0 | Hugging Face, formato MLX | 4,274 GB; 98,63% top-1 en WikiText-2; mayor fidelidad |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 tokens | Apache 2.0 | Hugging Face, formato MLX | 2,318 GB; 87,95% top-1; menor consumo, más pérdida |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit | 4,0B | 262.144 tokens | Apache 2.0 | Hugging Face, formato MLX | 2,039 GB; 85,83% top-1; 6/7 en answer check |

## Limitaciones y advertencias
- Modo no pensante: el modelo base no genera bloques de razonamiento (etiquetas think); no se debe usar para tareas que requieran traza de pensamiento explícita y el parámetro enable_thinking=False ya no es necesario.
- Riesgo de alucinación y errores: como cualquier modelo de 4B, puede producir afirmaciones incorrectas o inventar hechos; el uso en producción debería combinarse con verificación externa y filtros.
- Degradación por cuantización: aunque esta variante de 6 bits mantiene el 97,09% de acuerdo top-1, no es idéntica al modelo BF16; para tareas sensibles conviene la variante de 8 bits o el modelo original.
- Limitaciones de idioma: la model card del modelo base declara cobertura multilingüe, pero la información disponible no especifica qué idiomas ni métricas por idioma; el castellano está soportado como idioma de conversación general, sin garantías más allá de las declaraciones del autor original.
- Limitaciones de contexto: aunque el modelo soporta 262.144 tokens, la calidad efectiva puede degradarse en los extremos del contexto y el tamaño del KV cache puede ser prohibitivo en equipos con poca memoria unificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; deben respetarse las obligaciones de atribución (archivo NOTICE) y los términos del modelo base.
- Dependencia de la librería mlx-lm: los pesos en formato MLX no son directamente compatibles con vLLM, llama.cpp u Ollama; requieren macOS con Apple Silicon o el ecosistema MLX.
- Idiomas de los tags: los tags no enumeran idiomas y la model card del paquete no detalla el reparto de datos; no hay garantía específica para tareas multilingües críticas.

## Enlaces
- Hugging Face (este paquete): https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Guía de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-6bit/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3 en GitHub: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Papel de Qwen3 (referencia arXiv): https://arxiv.org/abs/2505.09388
