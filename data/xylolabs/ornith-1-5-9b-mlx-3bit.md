# Xylolabs/Ornith-1.5-9B-MLX-3bit

## Resumen

Ornith-1.5-9B-MLX-3bit es una versión cuantizada en formato MLX (3 bits) del modelo denso Ornith-1.5-9B, desarrollado por ornith-ai y convertido por Xylolabs mediante cuantización OBS/GPTQ. El modelo base es un transformer denso de 9.000 millones de parámetros, derivado de la familia Ornith-1.5, que a su vez se construye sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales. La versión cuantizada ocupa 4,126 GB, lo que permite ejecutarlo en equipos con Apple Silicon mediante la librería `mlx-lm`.

El modelo está diseñado para despliegue en un único GPU y, en su variante Mobile, en dispositivos móviles. Su relevancia radica en que combina un tamaño compacto (9B) con un proceso de auto-mejora end-to-end que optimiza conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo. La cuantización a 3 bits reduce el peso del repositorio a 4,1 GB, a costa de una degradación medible en la fidelidad de la distribución de salida (KL media de 0,17 frente a la referencia BF16).

La licencia es MIT, lo que permite uso comercial sin restricciones significativas. El modelo está orientado a generación de texto y conversación, con soporte para decodificación especulativa MTP (Multi-Token Prediction) en versiones recientes de oMLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/Gemma4) |
| Parámetros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 3-bit affine (grupo 64/128), 4-bit affine (lm_head), 8-bit affine (proyecciones de atención lineal), BF16/FP32 (normas y parámetros GatedDeltaNet) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con drafter MTP opcional en safetensors (290 MB) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de 9.000 millones de parámetros. Según la model card del autor original, Ornith-1.5 extiende Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training) ampliando el bucle de auto-mejora desde la optimización de scaffolds y rollouts hasta la optimización conjunta de generación de tareas, construcción de scaffolds y rollouts de soluciones. En lugar de depender de un conjunto fijo de tareas curadas manualmente y harnesses diseñados a mano, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora la política mediante aprendizaje por refuerzo.

La versión cuantizada emplea OBS/GPTQ con un mapa de precisión mixta: el `lm_head` (no atado) usa 4-bit affine con `group_size=128`; los `embed_tokens` usan 3-bit affine con `group_size=128`; las proyecciones `in_proj_a` e `in_proj_b` de atención lineal usan 8-bit affine con `group_size=64`; las proyecciones de self-attention y `linear_attn.{in_proj_qkv,in_proj_z,out_proj}` usan 3-bit affine con `group_size=64`; las proyecciones MLP (`gate`, `up`, `down`) usan 3-bit affine con `group_size=128`; y los pesos de normalización junto con los parámetros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet se mantienen en BF16/FP32. La presencia de GatedDeltaNet y `linear_attn` sugiere una arquitectura híbrida con atención lineal, aunque la model card no detalla la proporción de capas de cada tipo.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y resolución de tareas mediante el bucle de auto-mejora del modelo base (generación de tareas, scaffolds y rollouts).
- Decodificación especulativa MTP (Multi-Token Prediction) en oMLX >= 0.8.6rc1, con un drafter de 8 bits de 290 MB y 29 tensores `language_model.mtp.*`.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la información).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el diseño de auto-mejora con rollouts sugiere orientación a tareas multi-paso.
- Capacidades especiales: decodificación especulativa MTP; arquitectura con GatedDeltaNet y atención lineal.

## Casos de uso

- Despliegue local en Apple Silicon: el formato MLX y el tamaño de 4,126 GB permiten ejecutar el modelo en Macs con memoria unificada mediante `mlx_lm.generate`, ideal para prototipado y desarrollo sin GPU dedicada.
- Asistente conversacional en producción con presupuesto de memoria limitado: la cuantización a 3 bits reduce el peso a menos de 4,5 bits por peso, pensada explícitamente para entornos con memoria restringida, manteniendo un 81,87% de acuerdo top-1 en WikiText-2.
- Generación de código y tareas de razonamiento en pipelines de CI/CD: el modelo base está orientado a auto-mejora y resolución de tareas; puede integrarse como generador en flujos automatizados donde el coste de inferencia debe ser bajo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a la referencia BF16, lo que lo convierte en un caso de estudio para medir el impacto de la cuantización 3-bit en tareas de chat y prosa.
- Decodificación especulativa en oMLX: con `mtp_enabled = true` y el drafter MTP de 8 bits, se puede acelerar la generación en servidores oMLX para cargas interactivas.
- Prototipado de agentes con rollouts: el diseño del modelo base (generación de tareas, scaffolds y rollouts con RL) lo hace adecuado para experimentos de agentes que requieren exploración multi-paso, siempre que se validen las capacidades de tool calling no documentadas.
- Inferencia en dispositivos con memoria unificada de 8-16 GB: el tamaño de 4,1 GB deja margen para el contexto y el sistema operativo en equipos consumer.

## Benchmarks y rendimiento

La model card del repositorio cuantizado incluye métricas de fidelidad frente a la referencia PyTorch BF16 (evaluada en fp16 a 8 bits) en WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512). La comprobación de respuestas usa decodificación greedy en `mlx-lm` (BF16 = 6/7).

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,126 | 0,171576 | 81,87% | 0,137884 | 85,07% | 0,176864 | 82,12% | 6/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% | no disponible |
| Xylolabs MLX 6-bit | 7,566 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% | 6/7 |
| Xylolabs MLX 4-bit | 5,431 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% | 6/7 |

La model card del modelo base menciona una tabla de benchmarks comparativa con Ornith-1.0-9B y Qwen3.5-9B, pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,126 GB de pesos en 3 bits; con overhead de contexto y activaciones, se estima un uso de memoria unificada/VRAM de aproximadamente 5-6 GB para contextos moderados (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada, dado que el formato es MLX y requiere `mlx-lm` u oMLX. No está diseñado para CUDA.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada; no aplica a GPUs NVIDIA consumer porque el formato MLX es específico de Apple.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server`, oMLX (`omlx serve`) con soporte de MTP especulativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-3bit (este) | 9B (denso) | no disponible | KL 0,17 en WikiText-2; top-1 81,87% | MIT | Hugging Face (MLX) |
| Ornith-1.5-9B-MLX-4bit | 9B (denso) | no disponible | KL 0,046; top-1 90,18% | MIT | Hugging Face (MLX) |
| Ornith-1.5-9B-MLX-8bit | 9B (denso) | no disponible | KL 0,0027; top-1 97,41% | MIT | Hugging Face (MLX) |
| Ornith-1.0-9B | 9B (denso) | no disponible | no disponible (tabla truncada) | no disponible | no disponible |
| Qwen3.5-9B | 9B (denso) | no disponible | no disponible (tabla truncada) | no disponible | no disponible |

La comparativa con modelos de otras familias (Llama, Mistral, Gemma) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación notable: el acuerdo top-1 cae al 81,87% en WikiText-2 y al 85,07% en chat, frente al 97,41% y 98,42% de la versión 8-bit. La KL de 0,17 es dos órdenes de magnitud superior a la de 8-bit.
- La model card advierte explícitamente que la versión 3-bit está pensada para uso con memoria limitada ("below 4.5 bits per weight: for memory-limited use"), no como configuración por defecto de máxima calidad.
- El recuento de parámetros de 9B no está verificado por Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe sin validación.
- El soporte de tool calling y function calling no está documentado en la información disponible.
- La longitud de contexto no está especificada; no se puede planificar producción con ventanas largas sin confirmación.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a CUDA sin reconversión.
- La decodificación especulativa MTP requiere oMLX >= 0.8.6rc1 y el drafter `model-mtp.safetensors` (290 MB adicionales).
- Riesgo de alucinación: no cuantificado en la información disponible; la degradación por cuantización 3-bit puede aumentar errores en tareas de razonamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base deriva de Qwen3.5 y Gemma4; conviene revisar las licencias de los modelos originales si se redistribuye.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Versión 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Versión 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Versión 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
