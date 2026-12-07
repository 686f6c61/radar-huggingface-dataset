# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada mediante técnicas de abliteration y publicada por Xylolabs (atribuida internamente a `hletrd`). El objetivo es ofrecer una variante sin rechazos (uncensored) del modelo base, ejecutable de forma nativa en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un transformer causal con encoder de visión, arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con 35B parámetros totales y 3B activos por token en un esquema MoE de 256 expertos.

La relevancia de esta ficha reside en dos factores: por un lado, la arquitectura Qwen4 introduce una ventana de contexto nativa de 1.000.000 de tokens y un diseño de caché reducido gracias a la atención lineal; por otro, la variante uncensored reduce drásticamente las tasas de rechazo (del 97,5% al 7,5% en HarmBench) manteniendo intactas las capas de embeddings, las primeras 13 capas y el encoder de visión. La cuantización 8-bit logra un KL medio de 0,023964 frente al BF16 de referencia, con un tamaño de repositorio de 59,4 GB.

El modelo suma 55.518.000.128 parámetros reales según safetensors, cifra que incluye los 35B del LM, los 20B de la tabla de embeddings n-gram y los 2B del módulo MTP (multi-token prediction). Está pensado para despliegue local en hardware Apple y para casos donde se requiera un asistente sin filtros de contenido, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y encoder de visión |
| Parámetros totales | 55.518.000.128 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantización | 8-bit MLX affine (esta build); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, layout affine estándar de `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas con layout `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention usa 16 cabezas de query y 2 de KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de query y 1 de key compartida con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es 248320 (padded) y se añade una tabla de embeddings n-gram de 10.000.000 de bigramas/trigramas en la capa 2, lo que mejora la calidad sin coste adicional de cómputo. El MoE tiene 256 expertos con 8 enrutados + 1 compartido activados por token.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento (RLHF/DPO no detallado en la información disponible). La innovación principal es la combinación de atención lineal y dispersa para reducir el footprint de caché y acelerar la inferencia en secuencias largas, junto con los embeddings n-gram y el módulo MTP de 2B para decodificación especulativa. La variante uncensored aplica ortogonalización direccional SVD de rango 3 sobre las capas 14-39, sin tocar embeddings, capas 0-13, la tabla n-gram de 20B ni el encoder de visión. La cuantización 8-bit se construyó con OBS Full-Hessian de dos pasadas en Triton y refit Gauss-Seidel de `(scale, bias)`, manteniendo router, norms y conv1d en BF16 exacto.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento de largo horizonte y tareas agénticas de múltiples pasos (multi-step reasoning).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de visión gracias al encoder de visión integrado (comprensión de imágenes).
- Soporte de tool calling / function calling (heredado del modelo base).
- Modo thinking con niveles de esfuerzo separados y thinking más conciso que en generaciones anteriores.
- Capacidades multilingües: no detalladas en la información disponible.
- Modo uncensored: la abliteration reduce los rechazos en HarmBench del 97,5% al 7,5% y en prompts seguros del 0,5% al 0,0%.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo puede integrarse en editores o pipelines de CI/CD mediante tool calling, aprovechando sus 3B parámetros activos para mantener latencia baja en Macs con memoria unificada amplia.
- Análisis de documentos largos: con 1.000.000 de tokens de contexto y caché reducida por atención lineal, es adecuado para resumir o consultar corpus extensos (informes, bases de código, expedientes) en una sola pasada.
- Agentes autónomos de larga duración: el soporte de razonamiento multi-paso y tool calling permite construir agentes que ejecutan tareas sostenidas con múltiples rondas de interacción y menor coste por tarea.
- Investigación sobre alineación y seguridad: la variante uncensored sirve para estudiar comportamientos sin rechazos, comparar tasas de refusal y analizar sesgos en entornos controlados.
- Desarrollo frontend y creativo: la capacidad de visión y generación de código facilita prototipado de interfaces, modelado 3D y scripting para herramientas de diseño.
- Procesamiento de imágenes con descripción textual: el encoder de visión permite tareas de image captioning, VQA o extracción de información de capturas y diagramas.
- Despliegue privado y self-hosted: al ser MLX y Apache 2.0, encaja en entornos donde no se quiere enviar datos a APIs externas y se dispone de hardware Apple.

## Benchmarks y rendimiento

| Benchmark | Modelo original | Variante uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts) | 97,5% | 7,5% |
| Safe prompt refusal (Alpaca, 200) | 0,5% | 0,0% |
| Thinking refusal | 96,7% | 8,3% |

| Métrica de cuantización | Valor |
|---|---:|
| Mean KL (8-bit vs BF16) | 0,023964 |
| WikiText-2 KL / Top-1 | 0,024084 / 93,62% |
| Held-out KL / Top-1 | 0,023845 / 94,35% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~59,4 GB para la build 8-bit MLX en safetensors; en la práctica se requiere un Mac con al menos 64 GB de memoria unificada (M2 Max/Ultra, M3 Max/Ultra, M4 Max/Ultra).
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64 GB o más). No es compatible de forma nativa con CUDA; para GPUs NVIDIA habría que usar otras builds del modelo base (vLLM, SGLang, TokenSpeed).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en esta cuantización; requeriría cuantizaciones más agresivas no publicadas en esta ficha.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y para el modelo base Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (original) | 35B + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina filtros de seguridad: el modelo puede generar contenido dañino, ilegal o sesgado sin rechazo; no es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad para esta variante.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al modelo base.
- La cuantización 8-bit introduce una pérdida de fidelidad medida (KL ~0,024), aceptable pero no nula; tareas sensibles a la precisión pueden requerir BF16.
- Restricción de hardware: el formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated.
- El modelo base referencia un servicio Qwen Cloud con nombre `qwen4-35b-a3b`; esta variante no está soportada oficialmente por Alibaba Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
