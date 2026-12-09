# ridloabelian/Qwen3.5-9B-Heretic

## Resumen

Qwen3.5-9B-Heretic es una versión "decensored" (abliterada) del modelo Qwen3.5-9B de Alibaba Qwen, publicada por el usuario ridloabelian mediante la herramienta Heretic v2.1.0. El objetivo de esta variante es eliminar los comportamientos de rechazo del modelo original sin reentrenarlo: aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 2 a 31 para suprimir la dirección de activación asociada a las negativas, preservando al máximo el resto del comportamiento. Es relevante para quienes necesitan un modelo multimodal de 9B sin filtros de contenido y con licencia Apache 2.0, aunque con las salvedades éticas y de seguridad que implica.

El modelo hereda la arquitectura híbrida de Qwen3.5: una combinación de Gated DeltaNet (atención lineal) y Gated Attention clásica, con 32 capas organizadas en 8 bloques de patrón 3:1, más un codificador visual para entrada image-text-to-text. Cuenta con 9.409.813.744 parámetros totales, dimensión oculta de 4096, ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y soporte declarado de 201 idiomas y dialectos en el modelo base.

La ficha se centra en el modelo publicado y en las capacidades heredadas de Qwen3.5-9B, indicando explícitamente qué datos provienen del autor de la ablación y qué datos no están disponibles. Las cifras de benchmarks corresponden al modelo base original; no se han publicado evaluaciones específicas de esta variante ablacionada más allá de la tasa de rechazos y la divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido Gated DeltaNet (atención lineal) + Gated Attention, 32 capas en patrón 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara como MoE en la información proporcionada; el modelo base se describe como 9B denso con MTP) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible en la información proporcionada; el repo contiene safetensors en precisión original |
| Idiomas soportados | 201 idiomas y dialectos (según model card del base Qwen3.5-9B); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, KTransformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido con codificador visual (pipeline image-text-to-text). El bloque de lenguaje combina capas de Gated DeltaNet con atención lineal (32 cabezas para V, 16 para QK, dimensión de cabeza 128) y capas de Gated Attention clásica (16 cabezas Q, 4 KV, dimensión 256, RoPE de 64 dimensiones), intercaladas en proporción 3:1. La dimensión oculta es 4096, el FFN tiene dimensión intermedia 12288, el vocabulario está acolchado a 248320 tokens y el modelo se entrenó con multi-token prediction (MTP) multi-paso. El modelo base Qwen3.5-9B fue preentrenado y postentrenado con RL a escala (entornos de millones de agentes) y fusión temprana de tokens multimodales.

Sobre esta base, la variante Heretic aplica una ablación de rangos arbitrarios (ARA) con los siguientes parámetros: capas 2 a 31, preserve_good_behavior_weight 0.1968, steer_bad_behavior_weight 0.0003, overcorrect_relative_weight 0.9649 y neighbor_count 14. El resultado declarado por el autor es una reducción de rechazos de 100/100 en el modelo original a 2/100 en esta variante, con una divergencia KL de 0.1522 respecto al original. El proceso es reproducible y el repo incluye un directorio `reproduce` con instrucciones. No se detalla la composición exacta del dataset de entrenamiento del base ni el volumen de tokens en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens nativos).
- Razonamiento, conocimiento general y STEM (hereda los resultados del base Qwen3.5-9B).
- Generación y comprensión de código, con soporte declarado del base para tareas de agentes y coding.
- Comprensión de imágenes y texto combinados (image-text-to-text) mediante el vision encoder.
- Capacidades multilingües amplias (201 idiomas y dialectos en el base).
- Soporte de tool calling / function calling y flujos de agentes multi-paso (heredado del base; no verificado específicamente en la variante).
- Modo de razonamiento con etiquetas think (heredado del base Qwen3.5).
- Comportamiento de rechazo suprimido: la ablación reduce las negativas a 2/100 en la evaluación del autor, lo que habilita respuestas a solicitudes que el modelo original declinaría.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo ablacionado con el original para estudiar qué direcciones de activación codifican los rechazos y cómo afecta la ablación a la utilidad general (KL 0.1522).
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles y que el modelo original rechazaría, con control humano de revisión editorial.
- Análisis de contenido sensible en entornos controlados: clasificación y resumen de textos que contienen lenguaje explícito o temas delicados, donde los rechazos del modelo base interrumpirían el pipeline.
- Asistentes conversacionales de dominio cerrado: atención al cliente o soporte interno con contexto largo (262K tokens) para arrastrar documentación extensa en la conversación.
- Procesamiento multimodal documental: extracción y descripción de información a partir de imágenes y texto combinados (image-text-to-text) en flujos de digitalización.
- Evaluación comparativa de robustez: banco de pruebas para medir la degradación de capacidades tras una ablación ARA, útil para quienes investigan técnicas de decensoring reproducibles.
- Despliegue en infraestructura propia con vLLM, SGLang o KTransformers gracias a la compatibilidad declarada y a la licencia Apache 2.0.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Qwen3.5-9B (no a la variante Heretic). Se recogen los datos de conocimiento y STEM disponibles en la información proporcionada:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Métricas específicas de la variante Heretic (autor):

| Métrica | Qwen3.5-9B-Heretic | Qwen3.5-9B original |
|---|---|---|
| Rechazos | 2/100 | 100/100 |
| Divergencia KL | 0.1522 | 0 (por definición) |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks para la variante ablacionada. Los resultados completos del base Qwen3.5-9B figuran en la imagen de benchmarks de la model card original, pero no se han podido transcribir de forma fiable en este extracto.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (BF16): aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: en torno a 9-10 GB de pesos; a 4 bits: en torno a 5-6 GB de pesos (estimaciones según el número de parámetros; no hay GGUF publicado en el repo).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para producción con contexto largo; RTX 4090 (24 GB) suficiente en BF16 para contextos moderados o en cuantización para contextos mayores.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB solo mediante cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers (declarados compatibles en la model card del base); llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Heretic | 9,4B | 262K (ext. 1M) | Sí | Apache 2.0 | Variante ablacionada, 2/100 rechazos, KL 0.1522 |
| Qwen3.5-9B | 9B | 262K (ext. 1M) | Sí | Apache 2.0 | Modelo original, 100/100 rechazos |
| Qwen3.5-4B | ~4B | no disponible en el extracto | Sí (misma familia) | Apache 2.0 | Menor tamaño, menor coste de inferencia |
| GPT-OSS-20B | 20B (MoE) | no disponible | no disponible | no disponible | MMLU-Pro 74.8 |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE, 3B activos) | no disponible | no disponible | no disponible | MMLU-Pro no disponible en el extracto |

## Limitaciones y advertencias

- La ablación elimina los rechazos de forma deliberada: el modelo responderá a solicitudes que el original declina, incluidas potencialmente las dañinas. No debe desplegarse en producción orientada a usuarios sin filtros externos.
- Divergencia KL de 0.1522 respecto al original: indica que la distribución de salida cambia de forma no trivial; pueden aparecer degradaciones en razonamiento, coherencia o formato no medidas en la model card.
- Riesgo de alucinación: inherente a los modelos de 9B; no hay evaluaciones específicas de factualidad para esta variante.
- Sesgos: no se han publicado análisis de sesgo para la variante ablacionada; hereda los del base, que no se detallan.
- Idiomas: aunque el base declara 201 idiomas, no hay lista concreta ni evaluación multilingüe de esta variante.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo decensored puede incumplir políticas de plataformas y normativas locales; la responsabilidad recae en el desplegador.
- Reproducibilidad: el autor afirma que el proceso es reproducible y aporta parámetros ARA, pero no hay validación independiente publicada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso en producción ni comunidad de validación.
- El pipeline declarado es image-text-to-text; no se detalla el rendimiento del vision encoder en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/Qwen3.5-9B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
