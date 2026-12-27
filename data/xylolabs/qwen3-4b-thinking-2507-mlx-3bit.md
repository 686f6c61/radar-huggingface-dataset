# Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-3bit es una versión cuantizada a 3 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Qwen (Alibaba), publicada por Xylolabs. Está pensada para ejecutarse en Apple Silicon mediante la librería `mlx` y `mlx-lm`, reduciendo el peso del modelo a aproximadamente 2,06 GB para escenarios con memoria limitada.

El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin contar embeddings) con 36 capas, atención GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. Su particularidad es que opera únicamente en modo de razonamiento: la plantilla de chat incluye por defecto la etiqueta de apertura think y la salida suele contener solo la etiqueta de cierre.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 4B con contexto largo en equipos con Apple Silicon y memoria unificada reducida, a costa de una pérdida medible de fidelidad frente a la referencia BF16 (KL de 0,101756 en WikiText-2 y 87,28 % de coincidencia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits MLX (esta variante); el autor publica también 4 bits y 8 bits |
| Idiomas soportados | No disponible (la model card del modelo base menciona evaluación multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 36 capas con atención de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave-valor. Qwen indica que Qwen3-4B-Thinking-2507 se obtuvo mediante preentrenamiento y postentrenamiento con foco en escalar la capacidad de razonamiento de Qwen3-4B, mejorando la profundidad y calidad del razonamiento, las capacidades generales (seguimiento de instrucciones, uso de herramientas, generación de texto) y la comprensión de contexto largo de 256K. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación de esta variante concreta es la cuantización a 3 bits en formato MLX realizada por Xylolabs, medida frente a la referencia BF16 con métricas de divergencia KL y coincidencia top-1 en WikiText-2, un conjunto de chat y un conjunto held-out. El autor advierte que esta cuantización está por debajo de 4,5 bits por peso y está destinada a uso con memoria limitada.

## Capacidades

- Generación de texto y razonamiento en modo thinking obligatorio (no admite modo sin razonamiento).
- Razonamiento lógico, matemáticas, ciencia y código, con mejoras reportadas por Qwen en AIME25, HMMT25, GPQA y LiveCodeBench v6.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Uso de herramientas y function calling (evaluado con BFCL-v3 y TAU).
- Comportamiento agéntico y razonamiento multi-paso.
- Capacidades multilingües (evaluadas con MultiIF, MMLU-ProX, INCLUDE y PolyMATH).
- Seguimiento de instrucciones y alineación con preferencias humanas (IFEval, Arena-Hard v2, WritingBench).
- Capacidad especial: plantilla de chat que fuerza el modo de razonamiento con etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un modelo de razonamiento de 4B con ~2,06 GB de pesos en Mac con memoria unificada limitada, usando `mlx_lm.generate` o `mlx-lm`.
- Razonamiento matemático y científico offline: resolver problemas de competición (AIME, HMMT) o cuestiones de nivel avanzado sin conexión, aprovechando el modo thinking.
- Asistente de programación local: generar y revisar código con razonamiento paso a paso en entornos de desarrollo sin GPU dedicada.
- Procesamiento de documentos largos: análisis y resumen de contratos, informes o bases de código extensas gracias a la ventana de 262K tokens.
- Agentes con herramientas: integración en flujos agénticos que requieren function calling y razonamiento multi-paso (TAU, BFCL) en dispositivos locales.
- Prototipado y evaluación de cuantizaciones: comparar fidelidad 3/4/8 bits frente a BF16 usando las métricas KL y top-1 publicadas por el autor.
- Generación de texto asistida con instrucciones complejas: redacción técnica o creativa con seguimiento de instrucciones (IFEval, WritingBench).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) específicos de esta variante cuantizada. La model card proporciona métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,06 GB | 0.101756 | 87,28 % | 0.104437 | 87,78 % | 0.087469 | 86,24 % | 7/7 |
| Xylolabs MLX 4-bit | 2,32 GB | 0.055407 | 88,86 % | 0.061059 | 89,20 % | 0.067007 | 87,63 % | No disponible |
| Xylolabs MLX 8-bit | 4,27 GB | 0.001442 | 98,27 % | 0.002618 | 98,65 % | 0.001809 | 97,86 % | No disponible |

El modelo base Qwen3-4B-Thinking-2507 reporta los siguientes resultados frente a Qwen3-30B-A3B Thinking y Qwen3-4B Thinking:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |
| AIME25 | 70.9 | 65.6 | 81.3 |
| HMMT25 | 49.8 | 42.1 | 55.5 |
| LiveBench 20241125 | 74.3 | 63.6 | 71.8 |
| LiveCodeBench v6 | 57.4 | 48.4 | 55.2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20.7 | 16.1 | 17.9 |
| IFEval | 86.5 | 81.9 | 87.4 |
| Arena-Hard v2 | 36.3 | 13.7 | 34.9 |
| Creative Writing v3 | 79.1 | 61.1 | 75.6 |
| WritingBench | 77.0 | 73.5 | 83.3 |
| BFCL-v3 | 69.1 | 65.9 | 71.2 |
| TAU1-Retail | 61.7 | 33.9 | 66.1 |
| TAU1-Airline | 32.0 | 32.0 | 48.0 |
| TAU2-Retail | 34.2 | 38.6 | 53.5 |
| TAU2-Airline | 36.0 | 28.0 | 58.0 |
| TAU2-Telecom | 22.8 | 17.5 | 27.2 |
| MultiIF | 72.2 | 66.3 | 77.3 |
| MMLU-ProX | 73.1 | 61.0 | 64.2 |
| INCLUDE | 71.9 | 61.8 | 64.4 |
| PolyMATH | 46.1 | 40.0 | 46.2 |

Nota: los resultados del modelo base corresponden a Qwen3-4B-Thinking-2507 sin cuantizar y no equivalen al rendimiento de esta variante a 3 bits.

## Requisitos de hardware

- VRAM y memoria: la variante 3 bits ocupa ~2,06 GB de pesos; el repositorio completo mide 2,1 GB. Con caché KV y sobrecarga de ejecución, el modelo encaja en equipos con Apple Silicon y memoria unificada modesta.
- GPU recomendadas: orientado a Apple Silicon con soporte MLX (chips M-series); no está diseñado para CUDA.
- Consumo en GPU de consumo: cabe en cualquier Mac con Apple Silicon, incluidos modelos base de M1/M2/M3/M4 con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), la guía de Model Zoo de Xylolabs y `ml-explore/mlx-lm`. No está pensado para vLLM, llama.cpp, Ollama ni TGI (requieren formatos CUDA/GGUF, no MLX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso (cuantizacion) | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-MLX-3bit | 4,0B | 262.144 | 2,06 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | 2,32 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | 4,27 GB | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | No disponible | Apache 2.0 | Múltiple |

Frente a las otras cuantizaciones del mismo autor, la 3 bits sacrifica fidelidad (top-1 de 87,28 % frente a 88,86 % en 4 bits y 98,27 % en 8 bits) a cambio del menor tamaño. La referencia BF16 tiene la máxima fidelidad pero mayor huella de memoria.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una pérdida de fidelidad considerable: KL de 0,101756 en WikiText-2 y top-1 de 87,28 %. El propio autor la marca para uso con memoria limitada.
- El modelo solo funciona en modo de razonamiento; no existe modo no-thinking. La plantilla de chat añade la etiqueta de apertura think automáticamente.
- El aumento de longitud de razonamiento puede incrementar la latencia y el consumo de tokens frente a versiones anteriores.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.
- Idiomas soportados no disponibles en la ficha; la evaluación multilingüe del modelo base sugiere cobertura amplia pero no inequívoca.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y la atribución al modelo base.
- Dependencia del ecosistema MLX: no es ejecutable fuera de Apple Silicon sin reconvertir los pesos.
- Repositorio con 0 likes y 493 descargas; comunidad limitada y menor validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-3bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Paper (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
