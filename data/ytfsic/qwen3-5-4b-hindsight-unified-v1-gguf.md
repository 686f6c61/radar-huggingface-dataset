# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-GGUF es la versión cuantizada en formato GGUF del modelo Qwen3.5-4B-Hindsight-Unified-v1, un ajuste fino de 4.205.751.296 parámetros desarrollado por el usuario ytfsic sobre la base Qwen3.5-4B. El modelo está específicamente diseñado para cubrir todas las llamadas generativas de un pipeline de memoria de agentes denominado Hindsight: extracción de hechos y entidades, consolidación, deduplicación, actualización y retracción de modelos mentales, y enrutamiento de reflexión con llamadas a herramientas, todo ello con salida JSON estricta.

La relevancia del modelo radica en su enfoque de eficiencia: sustituye múltiples LLM de gran tamaño por un único modelo de 4B parámetros que cabe en GPUs de consumo (desde 6 GB de VRAM) manteniendo la calidad semántica gracias a una calibración cuidadosa con imatrix y verificaciones de siete puertas. El repositorio ofrece cuatro cuantizaciones verificadas con SHA-256, todas con licencia Apache-2.0, lo que facilita su uso comercial y su despliegue en llama.cpp, Ollama y LM Studio.

La arquitectura subyacente combina atención transformer con capas DeltaNet híbridas (hybrid-deltanet), e incluye 24 puertas ssm_beta_alpha preservadas en F16 durante la cuantización para mantener la fidelidad numérica. El modelo es bilingüe inglés-portugués y está optimizado para decodificación determinista (temperatura 0.0) en tareas de extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet (hybrid-deltanet) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64K (recomendado 48K en 8 GB GPU; 32K para menor VRAM) |
| Tipos de cuantizacion | UD-Q5_K_XL, UD-Q4_K_XL, Q8_0-H, Q5_K_M (GGUF); también MLX 8-bit y 6-bit mixed en repos hermanos |
| Idiomas soportados | Inglés (en), portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b12774, con -DLLAMA_LLGUIDANCE=ON); safetensors en el modelo base BF16 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B y emplea una arquitectura híbrida que combina capas de atención transformer con capas DeltaNet, un mecanismo de atención lineal con estado recurrente. La model card destaca que las 24 puertas ssm_beta_alpha de DeltaNet se preservan en F16 durante la cuantización GGUF, lo que garantiza soporte nativo en Tensor Cores desde Turing SM75+ hasta Blackwell, así como en Vulkan y Apple Metal. Esta decisión de diseño evita la degradación numérica que sufrirían estas puertas con cuantizaciones más agresivas.

El ajuste fino está orientado a tareas de memoria de agentes y salida estructurada JSON, con un enfoque en extracción de hechos y entidades, consolidación y deduplicación. La cuantización se realizó con una importance matrix (imatrix) de 80 chunks con ventana de 8192 y proporción 75/25, calibrada específicamente para las tareas del pipeline Hindsight. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona verificaciones de siete puertas y comparaciones de divergencia KL (KLD) frente a BF16 para validar cada cuantización.

## Capacidades

- Extracción de hechos y entidades con etiquetas ENTITY LABELS en formato JSON estricto.
- Consolidación y deduplicación de memoria de agentes.
- Actualización y retracción de modelos mentales (mental model updates/retractions).
- Enrutamiento de reflexión (Reflect routing) con llamadas a herramientas.
- Salida estructurada JSON con enmascaramiento de esquema (~50 µs de overhead con LLAMA_LLGUIDANCE).
- Soporte bilingüe inglés-portugués.
- Modo thinking desactivable mediante parámetros de plantilla de chat (enable_thinking: false).
- Compatible con tool calling y function calling a través de plantilla Jinja.
- Inferencia determinista con temperatura 0.0 y penalizaciones neutras.

## Casos de uso

- Pipeline de memoria de agentes Hindsight: el modelo sustituye todas las llamadas generativas (HINDSIGHT_API_LLM_*) por un único modelo de 4B, gestionando Retain, Consolidation, Mental Models y Reflect con salida JSON estricta.
- Extracción de entidades y hechos en producción: con enmascaramiento de esquema JSON y temperatura 0.0, genera salidas deterministas y parseables para ingestión automática en bases de datos de conocimiento.
- Deduplicación de memoria a largo plazo: procesa registros consolidados y detecta duplicados semánticos gracias a su ajuste específico en tareas de consolidación.
- Enrutamiento de herramientas en agentes multi-paso: el modelo decide qué herramienta invocar y con qué parámetros, integrándose en flujos de reflexión con llamadas a funciones.
- Despliegue en GPUs de consumo: con la cuantización UD-Q4_K_XL (2.71 GiB) cabe en GPUs de 6 GB y permite contexto completo de 64K en 8 GB, ideal para estaciones de trabajo locales.
- Asistencia bilingüe inglés-portugués: atención al cliente o procesamiento documental en ambos idiomas con un solo modelo compacto.
- Servicio local con llama-server, Ollama o LM Studio: integración vía API compatible con OpenAI para prototipado rápido y despliegue en edge.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL (KLD) frente a BF16 y comparaciones de calidad entre cuantizaciones, pero no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | KLD media vs BF16 | Notas de calidad |
|---|---|---|---|
| UD-Q5_K_XL | 3.03 GiB | 0.01205 | Pérdida semántica nula vs Q8_0-H (0.0000 diff en Retain, +1.32% en Synthesis) |
| UD-Q4_K_XL | 2.71 GiB | 0.03345 | Prácticamente sin pérdida en Retain (-0.27 pp vs Q8_0-H) |
| Q8_0-H | 4.18 GiB | 0.00803 | Calidad de referencia |
| Q5_K_M | 2.88 GiB | 0.01484 | Baseline calibrado estándar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: UD-Q5_K_XL ~4.11 GiB a 32K y ~4.46 GiB a 48K; UD-Q4_K_XL ~3.3–3.45 GiB a 16K y ~4.35–4.48 GiB a 64K; Q8_0-H ~5.29 GiB a 32K y ~5.98 GiB a 64K en Metal.
- GPU recomendadas: 8 GB+ (RTX 3060/4060, RTX 3070/4070) para UD-Q5_K_XL; 6 GB (RTX 2060, GTX 1660) para UD-Q4_K_XL; 12 GB+ (RTX 4070 Ti, A100, H100) para Q8_0-H.
- Cabe en GPU de consumo: sí, desde 6 GB con UD-Q4_K_XL; 8 GB es el punto óptimo con UD-Q5_K_XL.
- Apple Silicon: MLX 8-bit (4.17 GiB) para 16–24+ GB; MLX 6-bit mixed (3.60 GiB) para 16 GB.
- Opciones de despliegue: llama.cpp (b12723+ con -DLLAMA_LLGUIDANCE=ON), llama-server, Ollama, LM Studio, vllm-mlx, mlx-lm >= 0.32.2, vLLM, SGLang y Transformers para BF16.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona ~50 µs de overhead por enmascaramiento de esquema JSON.
- Configuración recomendada: KV cache en q8_0 (-ctk q8_0 -ctv q8_0), --fit off, -fa on, --jinja, thinking desactivado, temperatura 0.0 y penalizaciones neutras (repeat 1.0, presence 0.0, frequency 0.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4.2B | 64K | Apache-2.0 | GGUF, MLX, BF16 | Memoria de agentes, JSON estricto |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | safetensors | Propósito general |
| Modelos de extracción JSON de 3–7B (genéricos) | 3–7B | 8K–32K | variable | variable | Extracción estructurada |

La comparativa con alternativas específicas de memoria de agentes no está disponible en la información proporcionada. El modelo se posiciona frente a LLM de mayor tamaño que normalmente se usan en pipelines de memoria, ofreciendo un footprint de 2.71–4.18 GiB con calidad calibrada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre Qwen3.5, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM; mitigado parcialmente por temperatura 0.0 y salida JSON con esquema forzado.
- Limitaciones de idioma: solo inglés y portugués; no soporta castellano de forma nativa.
- Contexto: aunque soporta hasta 64K, en GPUs de 8 GB se recomienda 32K–48K para evitar desbordamiento de VRAM.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-4B.
- Caveats de producción: requiere llama.cpp >= b12723 con LLAMA_LLGUIDANCE=ON para el enmascaramiento JSON; thinking debe desactivarse; las penalizaciones de sampling deben ser neutras para evitar degradar la salida estructurada.
- Las cuantizaciones UD-Q4_K_XL y UD-Q5_K_XL introducen cierta divergencia KL (0.03345 y 0.01205 respectivamente) que puede afectar tareas distintas a las calibradas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Modelo base BF16: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- MLX 6-bit mixed: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Colección Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Modelo de embeddings: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking: https://huggingface.co/hindsight-ai/hs-rerank-1
