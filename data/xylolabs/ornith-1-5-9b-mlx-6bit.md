# Xylolabs/Ornith-1.5-9B-MLX-6bit

## Resumen

Ornith-1.5-9B-MLX-6bit es una cuantización en 6 bits para MLX (el framework de Apple Silicon) del modelo denso ornith-ai/Ornith-1.5-9B, publicada por Xylolabs el 11 de diciembre de 2026. El modelo base pertenece a la familia Ornith-1.5, desarrollada por Ornith AI y construida a partir de Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-training, con un bucle de auto-mejora que genera tareas, construye el andamiaje (scaffold) y optimiza los rollouts mediante aprendizaje por refuerzo.

La cuantización emplea un esquema OBS/GPTQ en 6 bits con group_size=64 sobre los pesos lineales (embeddings, lm_head, atención y MLP), manteniendo en BF16/FP32 las normas y los parámetros específicos de GatedDeltaNet. El repositorio ocupa 7,6 GB e incluye además un drafter MTP de 8 bits (model-mtp.safetensors, 290 MB) para decodificación especulativa en oMLX.

Es relevante ahora porque permite ejecutar un modelo de 9B en Mac con Apple Silicon con una fidelidad muy alta respecto al BF16 de referencia (96,83% de top-1 en WikiText-2) y con decodificación especulativa integrada, lo que reduce la latencia en entornos de desarrollo local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de atención lineal GatedDeltaNet y cabezal MTP (multi-token prediction); familia qwen3_5 |
| Parametros totales | 9B (según el modelo base; el modelo base no verifica el recuento) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX, affine, group_size=64); el repo incluye un drafter MTP en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), más model-mtp.safetensors para el drafter |

Pesos en BF16/FP32 para normas y para los parámetros A_log, dt_bias y conv1d de GatedDeltaNet. Tamaño del repo: 7,6 GB; el archivo de cuantización de 6 bits pesa 7,566 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9B con capas de atención lineal GatedDeltaNet, coherente con la rama qwen3_5. El mapa de precisión de la cuantización confirma la presencia de `layers.*.self_attn.{q,k,v,o}_proj` junto con `linear_attn.*`, MLP con puertas (`gate`, `up`, `down`) y Embedding y LM head sin atado (untied). Xylolabs aplica OBS/GPTQ para seleccionar y cuantizar en 6 bits agrupados de 64, dejando en semiprecisión las partes sensibles (normas, parámetros dinámicos de la atención lineal).

Ornith-1.5 extiende Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training) ampliando el bucle de auto-mejora para optimizar conjuntamente generación de tareas, construcción del scaffold y rollouts, mediante aprendizaje por refuerzo. No se dispone de número de tokens, composición del dataset ni detalles de RLHF/DPO en la información proporcionada. El repositorio añade un drafter MTP de 8 bits (29 tensores `language_model.mtp.*` extraídos del checkpoint `489cb97981`) para decodificación especulativa.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y resolución de problemas mediante RL y auto-mejora de rollouts (según la descripción del modelo base).
- Generación de código y construcción de scaffolds (el modelo base menciona optimización de scaffold y harness).
- Decodificación especulativa mediante el drafter MTP incluido (requiere oMLX >= 0.8.6rc1 con `mtp_enabled = true`).
- Cuantización agresiva orientada a Mac con Apple Silicon (MLX).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de código locales en Mac: integrar el modelo con mlx-lm u oMLX para autocompletado y generación de fragmentos de código en el portátil, aprovechando la baja huella de la cuantización de 6 bits y la decodificación especulativa MTP para reducir latencia.
- Agentes de programación en local: el modelo base está entrenado con un bucle de optimización de scaffolds, lo que lo hace adecuado para tareas multi-paso controladas por herramientas en entornos de desarrollo sin GPU dedicada.
- Chats conversacionales de larga duración: aunque no se especifica la ventana de contexto, el pipeline conversacional y las capas de atención lineal permiten gestionar diálogos interactivos en local con coste marginal bajo.
- Prototipado de investigación en IA: como checkpoint de 9B cuantizado para comparar metodologías de auto-mejora (task generation, harness, rollouts) sin necesidad de infraestructura de GPU petaescalar.
- Evaluación de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16, útil para decisionar entre 6 bits (7,566 GB) y 8 bits (9,805 GB) según memoria disponible y fidelidad requerida.
- Despliegue en Mac Mini o MacBook Pro para equipos de desarrollo interno: `mlx_lm.generate` u `omlx serve` proporcionan un servidor local con API sin dependencias de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización; el model card del base incluye una imagen de benchmarks sin valores numéricos extraíbles.

Métricas de fidelidad de cuantización (medidas frente a BF16 de referencia en PyTorch, evaluando 8 bits en fp16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6 bits (esta) | 7,566 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% |
| MLX 8 bits | 9,805 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% |
| MLX 4 bits | 5,431 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% |
| MLX 3 bits | 4,126 | 0,171576 | 81,87% | 0,137884 | 85,07% | 0,176864 | 82,12% |

Evaluaciones sobre WikiText-2 (80x512), chat en texto plano (37x512) y prosa de retención (40x512).

## Requisitos de hardware

- Inferencia solo en Apple Silicon con MLX (mlx-lm); no se suministran pesos GGUF ni safetensors estándar de PyTorch.
- Memoria unificada estimada: carga del archivo de 7,566 GB más margen para KV cache y overhead (según contexto elegido). Un Mac con 16 GB de memoria unificada debería ser suficiente en la práctica; 32 GB o más ofrece margen para contextos largos.
- No se especifican GPU CUDA recomendadas; el repositorio es específico de MLX.
- Opciones de despliegue: `mlx_lm.generate`, `mlx-lm` como librería, o `omlx serve --model-dir ./models` para servidor local con soporte MTP.
- Latencia y throughput: no disponibles en la información proporcionada (la decodificación especulativa MTP está disponible para oMLX >= 0.8.6rc1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-6bit (este) | 9B | No disponible | MIT | HF, MLX | Cuantización 6 bits con drafter MTP |
| Ornith-1.5-9B-MLX-8bit | 9B | No disponible | MIT | HF, MLX | Cuantización 8 bits, 9,805 GB, mayor fidelidad (97,41% top-1 WikiText-2) |
| Ornith-1.5-9B-MLX-4bit | 9B | No disponible | MIT | HF, MLX | Cuantización 4 bits, 5,431 GB, top-1 90,18% |
| Ornith-1.5-9B (base) | 9B | No disponible | MIT (según base) | HF | Pesos originales en PyTorch, referencia BF16 |

No se dispone de comparación con modelos de terceros más allá de las referencias al base (Qwen3.5, Gemma4) mencionadas en el entrenamiento.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; heredados del modelo base Ornith-1.5-9B y de los corpus de entrenamiento no detallados.
- Riesgo de alucinación inherente a modelos generativos de 9B; no se aportan tasas de evaluación.
- Longitud de contexto no documentada: no se puede asumir un valor concreto para despliegues en producción.
- Idiomas soportados no documentados: no se garantiza rendimiento en castellano u otros idiomas distintos de los presumiblemente cubiertos por el base.
- Restricción de plataforma: los pesos son exclusivamente MLX; no funcionan en CUDA, ROCm ni CPU sin conversión.
- La cuantización de 6 bits introducirá degradaciones mensurables frente al BF16 (KL en WikiText-2 de 0,0055, top-1 de 96,83%); para tareas sensibles a fidelidad puede convenir la variante de 8 bits.
- La decodificación especulativa MTP requiere oMLX >= 0.8.6rc1; no está disponible en versiones anteriores ni en mlx-lm genérico.
- El recuento de parámetros no ha sido verificado (aviso explícito en la información de HF).
- Licencia MIT: permite uso comercial y redistribución, pero se recomienda revisar las condiciones del modelo base ornith-ai/Ornith-1.5-9B, ya que los pesos se derivan de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Lakebase commit del modelo base: `489cb97981b8654bcfcf30ce1f94ed1b62e07b53`
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Variante 8 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit/blob/main/BENCHMARKS.md
