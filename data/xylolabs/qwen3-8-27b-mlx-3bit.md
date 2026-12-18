# Xylolabs/Qwen3.8-27B-MLX-3bit

## Resumen

Qwen3.8-27B-MLX-3bit es una cuantización de 3 bits del modelo Qwen3.8-27B de Alibaba Qwen, convertida al formato MLX por Xylolabs para su ejecución en Apple Silicon mediante `mlx-lm`. El modelo base es un transformer denso de 27.000 millones de parámetros con arquitectura híbrida que alterna capas de atención lineal (Gated DeltaNet) con capas de atención completa (Gated Attention), y que en su versión original es nativamente vision-language.

Esta build elimina la torre de visión y la capa MTP del modelo base, quedando como un modelo solo de texto. Con un tamaño de repositorio de 13,4 GB y una tasa de compresión de 3,99 bits por peso, está pensada para entornos con memoria limitada: según la model card, obtiene 6/7 en una prueba de respuestas de 7 ítems (85,7 % del rendimiento en BF16) y reduce a la mitad la divergencia KL en WikiText-2 frente a la cuantización estándar de `mlx-lm` a 3 bits.

Su relevancia radica en que permite ejecutar un modelo de 27B con capacidades de razonamiento, código y agentes en equipos Apple con memoria unificada moderada, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Gated Attention), 64 capas |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la versión hospedada en Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantizacion | 3 bits (3,99 bpw), con OBS y reconstrucción por bloques |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13,4 GB en repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso de 27B parámetros con dimensión oculta 5120, embedding de tokens de 248.320 (con padding), 64 capas y layout oculto de 16 bloques compuestos por 3 × (Gated DeltaNet → FFN) seguidos de 1 × (Gated Attention → FFN). Las capas de Gated DeltaNet usan 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las capas de Gated Attention usan 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de dimensión 64. El FFN tiene dimensión intermedia 17.408 y la salida LM es de 248.320. El modelo original incluye además una torre de visión y una capa MTP (Multi-Token Prediction), ambas omitidas en esta conversión MLX.

El entrenamiento del modelo base pasó por fases de pre-entrenamiento y post-entrenamiento, aunque el número de tokens y la composición del dataset no están disponibles en la información proporcionada. La cuantización a 3 bits se realizó con OBS (Optimal Brain Surrogate) y reconstrucción por bloques, según indica el NOTICE del repositorio. La model card reporta que esta build mantiene un 88,755 % de acuerdo top-1 con BF16 en WikiText-2 y un 88,147 % en texto held-out.

## Capacidades

- Generación de texto en modo conversacional, con plantilla de chat compatible con `mlx-lm`.
- Razonamiento con modo thinking activado por defecto; puede desactivarse por petición con `enable_thinking: false` en la configuración de plantilla de chat.
- Control flexible del razonamiento: `reasoning_effort` para ajustar la profundidad y `preserve_thinking` para retener el contexto de razonamiento de mensajes históricos (según la model card del modelo base).
- Capacidades de código, trabajo profesional, investigación y tareas agenticas de largo horizonte, según los highlights declarados por Qwen para la familia Qwen3.8.
- Ejecución agéntica autónoma con planificación y manejo de retroalimentación del entorno (declarado en la model card del base).
- Soporte multilingüe: no disponible en la información proporcionada.
- Vision-language: no disponible en esta build (la torre de visión se omite en la conversión MLX); el modelo base sí la incluye.
- Tool calling / function calling: no se detalla en la información proporcionada para esta build.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y revisar código en un flujo de chat con `mlx_lm.chat`, aprovechando la ventana de contexto del base y el modo thinking para tareas de depuración; es adecuado porque evita enviar código propietario a servicios externos.
- Razonamiento multi-paso en portátiles Apple con memoria unificada limitada: con 13,4 GB de pesos, cabe en equipos de 16-24 GB de memoria unificada, permitiendo ejecutar un modelo de 27B donde una cuantización de 4 bits (15,1 GB) o 8 bits (28,6 GB) no cabría.
- Automatización de tareas agenticas de largo horizonte: la model card del base destaca mejoras en planificación autónoma y manejo de retroalimentación del entorno, lo que lo hace apto para pipelines que encadenan múltiples pasos con herramientas.
- Generación de texto y resúmenes en local con privacidad: para procesar documentos internos sin salida a la nube, usando `mlx_lm.generate` con prompts directos o modo chat.
- Prototipado e investigación en MLX: útil para investigadores que quieran evaluar el comportamiento de Qwen3.8-27B en Apple Silicon antes de decidir una cuantización mayor (4, 6 u 8 bits) o el modelo en BF16.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, por lo que sirve como referencia para medir el compromiso entre tamaño y fidelidad en pipelines propios.
- Despliegue en entornos sin GPU NVIDIA: al estar en formato MLX, se ejecuta en Apple Silicon sin necesidad de CUDA, cubriendo casos de borde donde solo hay hardware Apple disponible.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm`:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,580 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % | 7/7 |
| Xylolabs MLX 6-bit | 21,856 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % | 7/7 |
| Xylolabs MLX 4-bit | 15,133 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % | 7/7 |
| Xylolabs MLX 3-bit | 13,401 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % | 6/7 |
| Xylolabs Q4_K_M (GGUF ref) | 16,564 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad de cuantización, no de capacidad de tarea.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 13,4 GB de pesos en disco; en memoria unificada de Apple Silicon se requiere al menos ese tamaño más el overhead de KV cache y activaciones, por lo que se recomienda un equipo con 16 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en sus variantes con memoria unificada suficiente). La model card indica que las mediciones de fidelidad se hicieron en NVIDIA H200 con `mlx-lm`, pero el formato MLX está orientado a Apple Silicon.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo con el runtime MLX; para CUDA habría que usar el modelo base o la build GGUF de Xylolabs (16,564 GB, Q4_K_M).
- Opciones de despliegue: `mlx-lm` versión 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). Para el modelo base en formato Transformers, la model card menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (fidelidad vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (esta build) | 27B (base) | No disponible | 88,755 % top-1 WikiText-2; 6/7 respuestas | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs MLX 4-bit | 27B (base) | No disponible | 92,245 % top-1 WikiText-2; 7/7 respuestas | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs Q4_K_M (GGUF ref) | 27B (base) | No disponible | 96,123 % top-1 WikiText-2; 7/7 respuestas | Apache 2.0 | Hugging Face, formato GGUF |
| Qwen3.8-27B (base BF16) | 27B | No disponible (1M en Qwen Cloud) | Referencia | Apache 2.0 | Hugging Face, formato Transformers |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Esta build omite la torre de visión y la capa MTP del modelo base: no puede procesar imágenes ni vídeo, a diferencia de Qwen3.8-27B original.
- La cuantización a 3 bits (3,99 bpw) reduce la fidelidad al 88,755 % top-1 en WikiText-2 y falla 1 de 7 ítems de la prueba de respuestas (el ítem de acertijo de hermanos), según la model card.
- La model card advierte explícitamente que esta build es "for memory-limited use"; para producción con requisitos de precisión se recomienda 4 bits o superior.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el modo thinking activado por defecto puede aumentar la latencia.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe de esta build.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el LICENSE y el NOTICE del repositorio.
- Requiere `mlx-lm==0.32.2`; versiones distintas pueden no cargar el modelo correctamente.
- El recuento de parámetros no está verificado según la información de Hugging Face; no se deben inferir tamaños de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Build GGUF Q4_K_M: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Qwen Cloud (servicio hospedado): https://www.qwencloud.com
- Overview de Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
