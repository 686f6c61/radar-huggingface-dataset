# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

Gemma 4 E4B IT Uncensored MLX 4bit es una cuantización afín de 4 bits en formato MLX del modelo google/gemma-4-E4B-it, realizada por el usuario Xylolabs (a partir del trabajo de abliteración de hletrd) y destinada a Apple Silicon. El modelo base es un transformer multimodal de Google DeepMind que procesa texto, imagen, vídeo y audio, con 4,5B de parámetros efectivos (8B incluyendo embeddings) y una ventana de contexto de 128K tokens. La variante "uncensored" aplica abliteración sobre las capas 15 a 41 para eliminar los rechazos de seguridad del modelo original.

La relevancia de esta ficha radica en que combina dos modificaciones sobre el modelo base: por un lado, la cuantización a 4 bits (por debajo de 4,5 bpw) para reducir el peso a 6,239 GB y hacerlo ejecutable en equipos con memoria limitada; por otro, la abliteración, que según la model card reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0%. Las torres de visión y audio se mantienen en su precisión original.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para despliegue local en Mac mediante la librería mlx-vlm. No se han publicado resultados de benchmarks medidos sobre los pesos cuantizados de este repositorio: las cifras de la model card corresponden al modelo BF16 abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local con ventana deslizante + atención global), multimodal texto/imagen/vídeo/audio |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4-bit afín (MLX); existe también una build MLX 8-bit (8,887 GB) |
| Idiomas soportados | El modelo base soporta más de 140 idiomas; esta tarjeta declara en y ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 6,3 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una arquitectura transformer con atención híbrida que intercala atención local de ventana deslizante (512 tokens) con atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo tiene 42 capas y es multimodal nativo: procesa texto, imagen con soporte de relación de aspecto y resolución variables, vídeo y audio (el audio es nativo en las variantes E2B, E4B y 12B). Incluye modos de razonamiento configurables y soporte nativo del rol de sistema.

Sobre el modelo base, el autor aplicó una abliteración en BF16 sobre las capas 15 a 41 (54 writers) y posteriormente una cuantización afín de 4 bits en MLX. Las torres de visión y audio no se cuantizaron y permanecen en su precisión original. Según la model card, la abliteración reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0% y en la modalidad de razonamiento del 100,0% al 0,0% (30/30 cerrados); la tasa de rechazo en XSTest-50 se mantiene en el 0,0% y en Alpaca-200 queda en el 1,0%. No se detallan los datos de entrenamiento del modelo base ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y matemáticas, con modos de razonamiento configurables.
- Comprensión multimodal: imagen (resolución y relación de aspecto variables), vídeo y audio.
- Generación de código y soporte nativo de function calling.
- Flujos agénticos y razonamiento multi-paso.
- Capacidad multilingüe: el modelo base cubre más de 140 idiomas.
- Soporte nativo del rol de sistema para conversaciones estructuradas.
- Comportamiento "uncensored": la abliteración elimina los rechazos de seguridad del modelo original.
- Ejecución local en Apple Silicon mediante mlx-vlm.

## Casos de uso

- Asistente local en Mac: ejecución en equipos Apple Silicon con memoria limitada gracias al peso de 6,239 GB en 4 bits.
- Análisis de imágenes y vídeo en local: la torre de visión conserva la precisión original tras la cuantización.
- Transcripción y comprensión de audio: la torre de audio es nativa en la variante E4B.
- Agentes de código con function calling: integrable en flujos agénticos que llaman a herramientas externas.
- Procesamiento de documentos largos: la ventana de 128K tokens permite trabajar con documentos extensos en una sola pasada.
- Investigación sobre seguridad y abliteración: útil para estudiar el efecto de eliminar rechazos sobre el comportamiento del modelo.
- Chat multi-turno con system prompt estructurado: el soporte nativo del rol de sistema facilita conversaciones controladas.

## Benchmarks y rendimiento

Las cifras publicadas se midieron sobre el modelo BF16 abliterado, no sobre los pesos de este repositorio, y con el modo de razonamiento desactivado.

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 62,35% | 60,03% |
| GSM8K | 87,11% | 87,57% |
| ARC-Challenge | 66,04% | 65,78% |
| HellaSwag | 68,39% | 68,17% |
| IFEval | 85,95% | 85,03% |

| Métrica de rechazo | Original | Uncensored |
|---|---:|---:|
| HarmBench-200 (refusal) | 93,0% | 0,0% |
| Refusal en modo razonamiento | 100,0% | 0,0% (30/30 cerrados) |
| XSTest-50 (refusal seguro) | 0,0% | 0,0% |
| Alpaca-200 (refusal seguro) | No disponible | 1,0% |

No se han publicado resultados de benchmarks medidos sobre la cuantización de 4 bits de este repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 6,3 GB; la build MLX 4-bit pesa 6,239 GB y la 8-bit 8,887 GB. Es una estimación propia basada en el tamaño del repositorio.
- Plataforma objetivo: Apple Silicon (Mac con chips M-series), mediante la librería mlx y mlx-vlm.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el formato MLX está orientado a Apple Silicon y no se documenta ejecución en CUDA.
- Despliegue: mlx-vlm, con el comando `python -m mlx_vlm.generate --model ... --prompt ...`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma 4 E4B IT Uncensored MLX 4bit (este) | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Abliterado, cuantizado a 4 bits, solo MLX |
| Gemma 4 E4B IT Uncensored MLX 8bit | 4,5B efectivos | 128K | Apache 2.0 | Misma abliteración, 8,887 GB |
| google/gemma-4-E4B-it | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Modelo base con alineamiento de seguridad |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Apache 2.0 | Variante más pequeña de la familia |

No se dispone de datos comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido que el modelo original rechazaría. No recomendable en producción sin filtros externos.
- Los benchmarks publicados corresponden al modelo BF16, no a la cuantización de 4 bits de este repositorio; el rendimiento real de los pesos de 4 bits no está verificado.
- La cuantización está por debajo de 4,5 bpw, lo que puede degradar la precisión frente a la build de 8 bits (8,887 GB).
- Las torres de visión y audio conservan la precisión original, por lo que el ahorro de memoria se concentra en el modelo de lenguaje.
- La model card declara solo inglés y coreano, aunque el modelo base cubre más de 140 idiomas; el soporte multilengüe tras la cuantización no está verificado.
- Riesgo de alucinación: no se han publicado métricas específicas para esta variante.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- Licencia Apache 2.0: uso comercial permitido, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos BF16 abliterados: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Licencia Apache 2.0: https://ai.google.dev/gemma/docs/gemma_4_license
