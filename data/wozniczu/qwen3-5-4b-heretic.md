# wozniczu/Qwen3.5-4B-heretic

## Resumen

Qwen3.5-4B-heretic es una variante "decensored" (abliterated) del modelo multimodal Qwen3.5-4B desarrollado por Alibaba Qwen, publicada por el usuario wozniczu. El modelo base Qwen3.5-4B es un modelo causal de lenguaje con codificador de visión que integra una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención completa (Gated Attention), con 4.539 millones de parámetros totales, 32 capas y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

La modificación heretic aplica una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 3 a 27 para reducir drásticamente la tasa de rechazos (refusals) del modelo original: pasa de 99/100 rechazos a 4/100, a costa de una divergencia KL de 1,0506 respecto al modelo base. El resultado es un modelo que responde a peticiones que el original rechazaría, manteniendo la mayor parte de sus capacidades.

Es relevante para investigadores que necesiten estudiar el comportamiento de modelos sin las capas de alineación de seguridad, para experimentos de red-teaming controlados, o para desarrolladores que requieran un modelo multimodal de 4B parámetros con contexto largo y sin restricciones de contenido. El proceso es reproducible, lo que facilita la auditoría del método.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE en la información del modelo de 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar vía transformers/vLLM) |
| Idiomas soportados | 201 idiomas y dialectos (según el modelo base Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida: 32 capas organizadas en 8 bloques de 4 capas cada uno, donde cada bloque contiene 3 capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de 1 capa de Gated Attention (16 cabezas para Q, 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La dimensión oculta es 2560, el FFN tiene dimensión intermedia 9216 y el embedding de tokens es de 248.320 (con padding), atado a la salida LM. Incluye entrenamiento con multi-token prediction (MTP). El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento con RL a escala de millones de entornos de agentes, con fusión temprana de tokens multimodales.

La modificación heretic (v2.1.0) aplica Arbitrary-Rank Ablation sobre las capas 3 a 27 con los siguientes parámetros: start_layer_index=3, end_layer_index=27, preserve_good_behavior_weight=0.4448, steer_bad_behavior_weight=0.1511, overcorrect_relative_weight=0.5506, neighbor_count=15. El proceso es reproducible y se documenta en el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-4B.
- Comprensión visual: el codificador de visión permite tareas de VQA, descripción de imágenes y razonamiento sobre documentos visuales.
- Soporte multilingüe amplio (201 idiomas y dialectos según el modelo base).
- Capacidad de respuesta sin rechazos (4/100 refusals) para contenido que el modelo original rechazaría.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base Qwen3.5 está orientado a agentes.
- Modo thinking: el modelo base Qwen3.5 incluye variantes thinking; no se confirma si esta variante conserva el modo explícito.
- Contexto largo: hasta 262.144 tokens nativos, útil para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Investigación de seguridad y red-teaming: el modelo permite estudiar respuestas sin filtros de alineación en entornos controlados, comparando su comportamiento con el modelo base para analizar qué información se suprime y cómo.
- Evaluación de técnicas de ablación: al ser reproducible, sirve para validar el método Heretic y medir el impacto de la ablación en distintas capas y pesos sobre las capacidades del modelo.
- Análisis de documentos largos con imágenes: gracias a su contexto de 262.144 tokens y codificador visual, puede procesar informes extensos con figuras y tablas en una sola pasada.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial que el modelo base rechazaría por sus filtros de seguridad.
- Atención al cliente sin filtros excesivos: conversaciones multi-turno donde el modelo original podría rechazar consultas legítimas por falsos positivos de seguridad.
- Experimentos académicos sobre alineación: comparación de distribuciones de salida (KL divergence 1,0506) para estudiar el coste de eliminar el comportamiento de rechazo.
- Prototipado multimodal en本地: al ser un modelo de 4B, puede desplegarse en hardware de consumo para pruebas de concepto con entrada de imagen y texto.

## Benchmarks y rendimiento

Los benchmarks del modelo base Qwen3.5-4B publicados en la model card incluyen comparaciones con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B. La información disponible solo muestra parcialmente la tabla (MMLU-Pro: GPT-OSS-120B 80,8; GPT-OSS-20B 74,8), sin los valores completos de Qwen3.5-4B. No se han publicado resultados de benchmarks completos para la variante heretic en la información disponible.

| Métrica | Este modelo (heretic) | Modelo original (Qwen3.5-4B) |
|---|---|---|
| Refusals | 4/100 | 99/100 |
| KL divergence | 1,0506 | 0 (por definición) |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,1 GB (tamaño del repo en safetensors), más overhead de activaciones y KV cache.
- En cuantización de 8 bits: ~4,5-5 GB de VRAM.
- En cuantización de 4 bits (GGUF/AWQ/GPTQ): ~2,5-3 GB de VRAM.
- GPU recomendadas: A100, H100 para producción con contexto largo; RTX 4090, RTX 3090 para desarrollo; RTX 4060 Ti (16 GB) o superior para FP16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en cuantización de 8/4 bits; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: transformers (librería indicada), vLLM, SGLang, KTransformers (según la model card del modelo base); llama.cpp/Ollama no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles. La arquitectura híbrida con Gated DeltaNet está diseñada para alto throughput y baja latencia según el modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-heretic | 4,54B | 262.144 (ext. 1.010.000) | Apache 2.0 | Multimodal, sin rechazos |
| Qwen3.5-4B (original) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Multimodal, alineado |
| Qwen3.5-9B | ~9B | no disponible en la información | Apache 2.0 | Multimodal, alineado |
| GPT-OSS-20B | 20B | no disponible | no disponible | Texto, alineado |

No se dispone de datos de benchmarks comparativos completos para la variante heretic frente a alternativas de la misma categoría (modelos decensored de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin alineación de seguridad: la ablación elimina los rechazos, por lo que puede generar contenido dañino, ilegal o éticamente problemático. No apto para despliegue público sin moderación externa.
- Divergencia KL de 1,0506 respecto al modelo base: indica un cambio sustancial en la distribución de salida que puede degradar capacidades en tareas sensibles a la alineación.
- Riesgo de alucinación: inherente a modelos de 4B; la ablación puede agravar la pérdida de calibración en dominios donde el rechazo actuaba como salvaguarda.
- Idiomas: aunque el modelo base soporta 201 idiomas, no se han validado las capacidades multilingües tras la ablación.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo sin filtros conlleva responsabilidad legal sobre el contenido generado.
- Contexto largo: aunque se declaran 262.144 tokens nativos, el rendimiento efectivo en ventanas extremas puede degradarse; no hay benchmarks de contexto largo para esta variante.
- Reproducibilidad: el proceso heretic es reproducible, pero requiere seguir la documentación del directorio `reproduce`.
- Sin datos de benchmarks propios: no se han publicado evaluaciones de MMLU, HumanEval o GSM8K para esta variante específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wozniczu/Qwen3.5-4B-heretic
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Proyecto Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
