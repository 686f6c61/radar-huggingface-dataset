# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Qwen3.5-9B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3.5-9B, publicada por Xylolabs y pensada para ejecución en Apple Silicon mediante la librería `mlx` / `mlx-lm`. El modelo base, desarrollado por el equipo Qwen (Alibaba), es un modelo de lenguaje causal de 9 000 millones de parámetros con arquitectura híbrida que combina Gated DeltaNet (atención lineal recurrente) y atención con compuertas, además de un codificador de visión para entrada multimodal.

La relevancia de esta variante radica en el compromiso entre tamaño y fidelidad: ocupa 7,566 GB en el repositorio frente a los 9,805 GB de la versión de 8 bits, manteniendo un 97,27 % de coincidencia top-1 con el modelo BF16 en WikiText-2 y un 97,57 % en el conjunto held-out. El modelo base declara 262 144 tokens de contexto nativo, extensible hasta 1 010 000, y 201 idiomas y dialectos.

Xylolabs documenta el pipeline de cuantización (afín de 6 bits con group size 64 aplicando OBS/GPTQ), la precisión por capas y una tabla comparativa de cuantizaciones de 3, 4, 6 y 8 bits, lo que permite elegir el punto de operación según la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention (8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Parametros totales | 9B (modelo base Qwen3.5-9B); 7,566 GB de pesos en esta cuantización de 6 bits |
| Parametros activos | No consta que el modelo base sea MoE; no disponible |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 010 000 |
| Tipos de cuantizacion | MLX 6-bit afín, group size 64 (OBS/GPTQ) en proyecciones de atención, recurrencia y MLP; embeddings y LM head en 8-bit afín group size 64; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 32 capas con dimensión oculta 4096, vocabulario y salida de 248 320 tokens (con padding) y FFN de dimensión intermedia 12288. El bloque Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; el bloque Gated Attention usa 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y RoPE de dimensión 64. Adicionalmente, el modelo se entrenó con múltiples pasos de MTP (multi-token prediction), lo que habilita decodificación especulativa en `oMLX >= 0.8.6rc1` mediante `mtp_enabled = true`.

Según la model card del modelo base, Qwen3.5 se entrenó con fusión temprana sobre tokens multimodales (visión y lenguaje), aprendizaje por refuerzo escalado a entornos de millones de agentes y una infraestructura de entrenamiento asíncrono. La cuantización de Xylolabs aplica 6 bits afín con group size 64 mediante OBS/GPTQ a las proyecciones de atención, recurrencia y MLP, deja embeddings y LM head en 8 bits y mantiene las RMSNorms en BF16. El modelo base referenciado es la revisión `c20223623576`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión visual (modelo base con codificador de visión y fusión temprana multimodal).
- Razonamiento, código y agentes: la model card del modelo base reporta comparativa con Qwen3 y Qwen3-VL en benchmarks de razonamiento, coding, agentes y comprensión visual.
- Capacidad multilingüe amplia: 201 idiomas y dialectos.
- Decodificación especulativa mediante MTP (multi-token prediction) en `oMLX >= 0.8.6rc1`.
- Compatibilidad con `mlx-lm` para generación local y con `oMLX` como servidor.
- No se han documentado explícitamente en la información disponible capacidades de tool calling, function calling ni modos de audio.

## Casos de uso

- Asistente local en Mac con Apple Silicon: usar `mlx_lm.generate` o `omlx serve` para servir el modelo con 7,57 GB de pesos, adecuado para equipos con memoria unificada de 16 GB o más.
- Procesamiento de documentos largos: con 262 144 tokens de contexto nativo, cabe el análisis íntegro de contratos, informes o bases de código extensas en una sola pasada.
- Agentes de código en local: la decodificación especulativa MTP reduce la latencia de generación en `oMLX >= 0.8.6rc1`, lo que hace viable iterar sobre código en un flujo de edición asistida sin salida a red.
- Atención al cliente multilingüe: los 201 idiomas y dialectos del modelo base permiten atender consultas en idiomas minoritarios sin modelos adicionales.
- Transcripción y razonamiento sobre imágenes técnicas: la fusión temprana multimodada del modelo base permite describir diagramas y documentación visual, siempre que la ejecución soporte la entrada de imagen en MLX.
- Resumen y extracción de información en pipelines por lotes: la variante de 6 bits con 97,27 % de coincidencia top-1 respecto a BF16 es un punto de equilibrio razonable cuando la memoria disponible no permite la versión de 8 bits.
- Despliegue aislado sin GPU dedicada: al ser un formato MLX, los equipos Apple Silicon actúan como plataforma de inferencia completa sin depender de CUDA.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente al modelo base en BF16 (`step=1024`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible sobre esta cuantización; la model card del modelo base remite a una figura de resultados (`qwen3.5_small_size_score.png`) cuyo contenido numérico no aparece en el texto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,566 GB solo de pesos en 6 bits; hay que añadir KV cache y overhead del runtime, por lo que se recomienda un mínimo de 12-16 GB de memoria unificada.
- Plataforma: Apple Silicon obligatoriamente; el formato MLX no se ejecuta en GPU NVIDIA de forma directa.
- GPU recomendadas: chips Apple Silicon (series M de Apple). No aplica A100, H100 ni RTX 4090 para este formato concreto.
- Cabe en equipos de consumo Apple: Mac con 16 GB o 24 GB de memoria unificada; con 16 GB el margen para KV cache y contexto largo será reducido.
- Opciones de despliegue: `mlx-lm` (generación desde línea de comandos) y `oMLX >= 0.8.6rc1` (servidor local con soporte de decodificación especulativa MTP).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | 262 144 nativos (extensible a 1 010 000) | apache-2.0 | MLX safetensors, 7,566 GB | 97,27 % top-1 en WikiText-2 frente a BF16 |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | 262 144 nativos | apache-2.0 | MLX safetensors, 9,805 GB | 99,05 % top-1 en WikiText-2 |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | 262 144 nativos | apache-2.0 | MLX safetensors, 5,990 GB | 92,22 % top-1 en WikiText-2 |
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | 262 144 nativos | apache-2.0 | MLX safetensors, 4,98 GB | 88,667 % top-1; orientada a uso con memoria limitada |
| Qwen/Qwen3.5-9B (BF16) | 9B | 262 144 nativos | apache-2.0 | HF Transformers, vLLM, SGLang, KTransformers | Referencia de fidelidad; no apta para MLX sin conversión |

No se dispone de datos comparativos frente a modelos de otros fabricantes para esta entrada.

## Limitaciones y advertencias

- Plataforma exclusiva: los pesos MLX solo se ejecutan en Apple Silicon, lo que excluye despliegues en GPUs NVIDIA o servidores x86 con aceleradores dedicados.
- La cuantización de 6 bits introduce una pérdida medible de fidelidad: KL de 0,003068 en WikiText-2 y 97,57 % de coincidencia top-1 en held-out frente a BF16, con posible degradación acumulada en contextos muy largos.
- El modelo base no garantiza ausencia de sesgos; la model card del modelo base no documenta evaluación de sesgos.
- Riesgo de alucinación estándar en modelos generativos; no hay datos publicados específicos para esta cuantización.
- No se documenta si las capacidades multimodales del modelo base (codificador de visión) funcionan íntegramente tras la cuantización MLX ni si `mlx-lm` acepta entrada de imagen en este repositorio.
- Licencia Apache 2.0: no impone restricciones de uso comercial, pero se recomienda revisar los términos del modelo base y de cualquier componente adicional del repositorio.
- No hay resultados publicados de benchmarks de tarea para esta cuantización, por lo que la evaluación en producción debe realizarse con un conjunto propio.
- El repositorio no tiene likes y lleva pocos días publicado (creado el 2026-12-05), lo que implica un historial de validación comunitaria limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-6bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Cuantización de 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Cuantización de 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Cuantización de 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit/blob/main/BENCHMARKS.md
