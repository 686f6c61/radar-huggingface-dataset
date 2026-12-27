# Xylolabs/Qwen3.5-27B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-3bit es una cuantización en 3 bits del modelo Qwen/Qwen3.5-27B, realizada por Xylolabs mediante cuantización OBS (Optimal Brain Surgeon) y empaquetada en el formato MLX para su uso con `mlx-lm` en hardware Apple Silicon. El modelo base, desarrollado por Alibaba Qwen, es un modelo causal de 27 000 millones de parámetros con arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención dispersa y capas de mezcla de expertos, junto con un codificador de visión que permite entrada multimodal.

La cuantización reduce el tamaño de los pesos a 11,99 GB (frente a 15,995 GB de la variante de 4 bits o 29,08 GB de la de 8 bits), lo que permite ejecutar un modelo de 27B en equipos Apple Silicon con memoria unificada limitada. La model card reporta métricas de fidelidad frente a BF16 sobre WikiText-2, chat y texto reservado, además de un "answer check" de 7/7.

Es relevante porque ofrece una alternativa de bajo consumo de memoria para equipos locales sin GPU dedicada, manteniendo una divergencia KL media de 0,0727 frente a la versión BF16 en WikiText-2, un compromiso razonable para uso con recursos restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con encoder de visión (tipo causal LM con visión) |
| Parametros totales | 27B (modelo base); no se especifican parámetros activos en la información disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit OBS/MLX (afín, group_size 64 y 128 según capa); pesos de norma y GatedDeltaNet en BF16/FP32 |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + drafter MTP en `model-mtp.safetensors` (8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura híbrida con 64 capas organizadas en 16 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. La Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK con dimensión 128; la Gated Attention usa 24 cabezas Q y 4 KV con dimensión 256. El modelo incorpora fusión temprana de tokens multimodales (texto y visión) y fue entrenado con preentrenamiento y post-entrenamiento, incluyendo RL a escala de entornos multiagente. No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición del dataset.

La cuantización de Xylolabs aplica una "precision map" heterogénea: `embed_tokens` y `lm_head` (untied) en 4 bits afín (group_size 128); proyecciones `in_proj_a/in_proj_b` de la atención lineal en 8 bits (group_size 64); el resto de proyecciones de atención y las MLP en 3 bits (group_size 64 y 128 respectivamente); y pesos de norma, `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet en BF16/FP32. Incluye un drafter MTP de 8 bits para decodificación especulativa en `oMLX >= 0.8.6rc1`.

## Capacidades

- Generación de texto conversacional y completado de texto.
- Razonamiento, código y matemáticas (heredados del Qwen3.5-27B base).
- Comprensión visual mediante el codificador de visión del modelo base (la cuantización MLX se orienta a text-generation; la disponibilidad de la ruta de visión en `mlx-lm` no se confirma en la información disponible).
- Capacidades multilingües: el base declara 201 idiomas y dialectos.
- Decodificación especulativa mediante MTP (drafter `model-mtp.safetensors` de 8 bits).
- Compatibilidad con `mlx-lm` y `oMLX`.
- Capacidad de agentes y tool calling: no confirmada explícitamente para esta cuantización en la información disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada (16-24 GB): el modelo ocupa 11,99 GB de pesos, por lo que cabe en Mac con 16 GB de RAM unificada con margen reducido, permitiendo ejecutar un 27B en portátil.
- Asistentes de código en editor: mediante `mlx-lm` o `oMLX` sirviendo el modelo en local, se puede integrar en flujos de autocompletado y revisión de código sin conexión a la nube, aprovechando las capacidades de razonamiento y código del base.
- Prototipado de agentes con decodificación especulativa: activando `mtp_enabled = true` en `oMLX >= 0.8.6rc1`, el drafter de 8 bits reduce la latencia por token en tareas de generación larga donde la memoria es la restricción principal.
- Generación de texto multilingüe: el modelo base cubre 201 idiomas, lo que permite atender consultas y generar documentación en castellano u otros idiomas en entornos desktop.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16 y frente a las variantes 4/6/8 bits, útil para equipos que comparan el coste de fidelidad de la cuantización en su propio corpus.
- Procesamiento de documentos y resúmenes en local: con un contexto que debe verificarse en el base (no disponible aquí), se puede usar para resumir y extraer información de documentos en máquinas sin GPU NVIDIA.

## Benchmarks y rendimiento

Mediciones proporcionadas por Xylolabs sobre NVIDIA H200 con `mlx-lm` frente a BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 11,990 | 0,072723 | 88,45% | 0,059633 | 90,39% | 0,089828 | 88,05% | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) al nivel de la cuantización en la información disponible; el autor enlaza a un archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,99 GB de pesos en 3 bits; con overhead de contexto y buffers se recomienda un mínimo de 14-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1 Pro/Max, M2/M3/M4 con ≥16 GB de memoria unificada) para ejecución nativa MLX. El autor midió precisión en NVIDIA H200 con `mlx-lm`, pero el formato no está orientado a CUDA.
- No cabe en GPUs de consumo con VRAM dedicada mediante `mlx-lm` (requiere backend MLX en macOS).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano repo | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B | 12,0 GB | no disponible | Apache 2.0 | MLX, safetensors |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B | 15,995 GB (pesos) | no disponible | Apache 2.0 | MLX, safetensors |
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B | 22,998 GB (pesos) | no disponible | Apache 2.0 | MLX, safetensors |
| Qwen/Qwen3.5-27B (base BF16) | 27B | no disponible | no disponible | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

## Limitaciones y advertencias

- La cuantización en 3 bits introduce degradación medible: KL en WikiText-2 de 0,0727 y concordancia top-1 del 88,45% frente a BF16, sustancialmente peor que la variante de 4 bits (0,0180 y 93,84%).
- El autor indica explícitamente que esta variante está pensada para uso con memoria limitada; para producción con máxima fidelidad recomienda las variantes de 4, 6 u 8 bits.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base hereda el riesgo típico de los LLM en tareas abiertas.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar los avisos del modelo base Qwen3.5-27B por si hay términos adicionales.
- Restricción de plataforma: el formato MLX está orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA/CUDA sin reconversión.
- Idiomas: la model card de la cuantización no especifica cobertura; las capacidades idiomáticas proceden del modelo base (201 idiomas declarados).
- Etiquetas think: la model card no menciona etiquetas think para esta cuantización; el comportamiento de modo pensamiento del base debe verificarse en la documentación oficial de Qwen3.5.
- Fecha de creación 2026-12-11 y actualización 2026-12-26; la cuantización es reciente y con pocas descargas (517), por lo que la validación comunitaria en distintos modelos de Mac es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variantes de Xylolabs: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit , https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit , https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit/blob/main/LICENSE
