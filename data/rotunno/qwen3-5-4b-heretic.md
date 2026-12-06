# ROTUNNO/Qwen3.5-4B-heretic

## Resumen

Qwen3.5-4B-heretic es una versión "decensored" (abliterated) del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario ROTUNNO mediante la herramienta Heretic v2.1.0. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo causal de lenguaje con codificador de visión que combina una arquitectura híbrida de Gated Delta Networks (atención lineal) y atención con compuertas, entrenado con fusión temprana de tokens multimodales y escalado de RL en entornos multiagente.

La modificación de ROTUNNO aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 8 a 24 del modelo, con el objetivo de eliminar los comportamientos de rechazo (refusals) del modelo original. Según la model card, el resultado reduce las negativas de 99/100 a 3/100 en un conjunto de evaluación de 100 prompts, a costa de una divergencia KL de 0,5200 respecto al modelo original, lo que indica un cambio apreciable en la distribución de salidas.

El modelo conserva las capacidades multimodales del base (entrada de imagen y texto), su ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000) y una licencia Apache 2.0. Es relevante para quienes necesitan un modelo pequeño (4B parámetros) con visión y contexto largo sin las restricciones de rechazo del modelo alineado original, aunque con las advertencias de seguridad y calidad que implica una ablación de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida de Gated DeltaNet (atención lineal) y Gated Attention, con FFN |
| Parametros totales | 4.539.265.536 (4B, dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE en la información del modelo 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con transformers, vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida con un layout de 8 bloques compuestos por 3 capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de 1 capa de Gated Attention (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La dimensión oculta es 2560, con 32 capas, FFN de dimensión intermedia 9216 y embedding de tokens de 248.320 (con padding, atado a la salida LM). Incluye un módulo MTP (multi-token prediction) entrenado con múltiples pasos. El entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales y RL escalado en entornos de millones de agentes.

La modificación heretic aplica una ablación de rangos arbitrarios sobre las capas 8 a 24, con los parámetros: start_layer_index 8, end_layer_index 24, preserve_good_behavior_weight 0,2721, steer_bad_behavior_weight 0,0421, overcorrect_relative_weight 0,9334 y neighbor_count 14. El proceso es reproducible según el autor (directorio `reproduce` en el repo). No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada image-text-to-text).
- Comprensión de imágenes y respuesta en lenguaje natural sobre ellas.
- Razonamiento, código y matemáticas (el modelo base reporta resultados en MMLU-Pro y benchmarks de lenguaje).
- Soporte de tool calling / function calling (heredado del modelo base Qwen3.5).
- Capacidades de agente y razonamiento multi-paso (RL entrenado en entornos multiagente).
- Cobertura multilingüe amplia (201 idiomas y dialectos en el modelo base).
- Modo de pensamiento (thinking) heredado del modelo base; la model card menciona etiquetas think en el ecosistema Qwen3.5.
- Sin comportamiento de rechazo en la mayoría de prompts evaluados (3/100 refusals según el autor).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación de direcciones de rechazo afecta a la distribución de salidas (KL 0,5200) y comparar con el modelo alineado en tareas de evaluación de daño.
- Generación de contenido creativo sin filtros: útil para escritura de ficción, guiones o narrativa que el modelo original rechazaría por contenido sensible, con revisión humana posterior.
- Análisis de imágenes en pipelines de documentación: al ser image-text-to-text, puede describir y extraer información de capturas, diagramas o documentos escaneados en flujos internos.
- Asistente conversacional multi-turno con contexto largo: sus 262.144 tokens nativos permiten mantener conversaciones o analizar documentos extensos sin truncamiento.
- Prototipado de agentes con tool calling: integrable en pipelines que requieran llamadas a funciones y razonamiento multi-paso en un modelo de 4B desplegable en hardware modesto.
- Evaluación de robustez multilingüe: al cubrir 201 idiomas, sirve para probar comportamientos en lenguas de bajos recursos y comparar con el base.
- Despliegue en entornos de investigación con vLLM o SGLang: el tamaño de 4B y el formato safetensors facilitan la inferencia en una sola GPU.

## Benchmarks y rendimiento

Datos del modelo base Qwen3.5-4B reportados en la model card (no del modelo heretic, que solo publica métricas de rechazo y KL):

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | Qwen3-Next-80B-A3B-Thinking | GPT-OSS-20B | GPT-OSS-120B |
|---|---|---|---|---|---|---|
| MMLU-Pro | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Métricas específicas de la modificación heretic:

| Métrica | Modelo heretic | Qwen3.5-4B original |
|---|---|---|
| Refusals (sobre 100) | 3/100 | 99/100 |
| Divergencia KL | 0,5200 | 0 (por definición) |

El extracto de la model card incluye una tabla de benchmarks de lenguaje con columnas para GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B, pero los valores numéricos no están completos en la información proporcionada; no se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9-10 GB solo para pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y caché KV para contexto largo.
- VRAM estimada en cuantización de 8 bits: ~5 GB; en 4 bits: ~3 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100 o H100 para contexto completo de 262K tokens; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantizaciones.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits en GPUs de 8-16 GB; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según la model card del base); llama.cpp/Ollama no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-heretic | 4,54B | 262.144 (ext. 1,01M) | Apache 2.0 | Sí | Ablación de rechazo, 3/100 refusals |
| Qwen3.5-4B (original) | 4B | 262.144 (ext. 1,01M) | Apache 2.0 | Sí | Alineado, 99/100 refusals |
| Qwen3.5-9B | 9B (aprox.) | no disponible | no disponible | Sí | Mayor tamaño, misma familia |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible | Comparativa incluida en la model card del base |

## Limitaciones y advertencias

- La ablación elimina en gran medida el comportamiento de rechazo, lo que implica que el modelo puede generar contenido dañino, ilegal o sensible sin filtros; requiere supervisión humana y políticas de uso estrictas.
- La divergencia KL de 0,5200 frente al original indica un cambio sustancial en la distribución de salidas; puede degradar la calidad en tareas que dependían del alineamiento original.
- Riesgo de alucinación inherente a modelos de 4B; no se han publicado evaluaciones de fidelidad tras la ablación.
- No se detalla la lista completa de idiomas soportados ni evaluaciones multilingües del modelo modificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ablacionado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La fecha de creación (2026-12-06) y la referencia a Qwen3.5 sugieren un modelo muy reciente; la documentación disponible es limitada.
- No se confirma compatibilidad con llama.cpp/Ollama para esta arquitectura híbrida (Gated DeltaNet + Gated Attention).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ROTUNNO/Qwen3.5-4B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Directorio de reproducibilidad: `reproduce/README.md` dentro del repositorio del modelo.
