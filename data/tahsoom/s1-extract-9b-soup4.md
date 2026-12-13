# Tahsoom/s1-extract-9b-soup4

## Resumen

Tahsoom/s1-extract-9b-soup4 es un ajuste fino (fine-tune) publicado en Hugging Face por el usuario Tahsoom, derivado del modelo base Qwen/Qwen3.5-9B-Base. Se distribuye bajo licencia Apache 2.0 y está etiquetado para la tarea image-text-to-text, lo que indica que conserva la capacidad multimodal del modelo original. El nombre "soup4" sugiere una técnica de model souping (promediado de pesos de varios fine-tunes), aunque el autor no lo documenta en la model card. El repositorio tiene 0 descargas y 0 likes, y no incluye model card propia: el README es una copia de la model card del modelo Qwen3.5-9B original.

El modelo hereda la arquitectura híbrida de Qwen3.5, que combina capas de Gated DeltaNet (atención lineal) con capas de Gated Attention clásica, y un encoder de visión para entrada de imágenes. Con 8.955.201.152 parámetros totales (aproximadamente 9B) y un contexto nativo de 262.144 tokens extensible hasta 1.010.000, está pensado para tareas de razonamiento, código, agentes y comprensión visual con un coste de inferencia contenido.

Es relevante para desarrolladores que buscan un modelo multimodal de ~9B con licencia permisiva y contexto muy largo, pero conviene señalar que este fine-tune concreto no documenta su proceso de entrenamiento ni sus datos, y su rendimiento real puede diferir del Qwen3.5-9B oficial que se usa como referencia en los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Gated Attention) con encoder de visión |
| Parametros totales | 8.955.201.152 (~9B) |
| Parametros activos | no disponible (la model card no confirma configuración MoE para esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (no documentado por el autor del fine-tune) |
| Idiomas soportados | no disponible para este fine-tune; el modelo base Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-9B: un modelo de lenguaje causal con encoder de visión, 32 capas, dimensión oculta de 4096 y embedding de 248.320 tokens (con padding). El layout oculto es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, una proporción de tres capas de atención lineal Gated DeltaNet por cada capa de atención con compuerta. Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de 64 dimensiones. La FFN tiene dimensión intermedia de 12288. El modelo incorpora además entrenamiento con multi-token prediction (MTP) en varios pasos, lo que habilita decodificación especulativa.

Según la model card heredada, Qwen3.5 se entrenó con fusión temprana de tokens multimodales (paridad con Qwen3 en texto y superior a Qwen3-VL en visión), RL a escala de millones de entornos de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo texto. Sin embargo, el autor del fine-tune s1-extract-9b-soup4 no documenta qué datos, método (SFT, DPO, RLHF) ni hiperparámetros se usaron para producir estos pesos, por lo que el proceso de ajuste concreto es no disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con contexto nativo de 262.144 tokens.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), heredada del encoder de visión del modelo base.
- Generación de código y matemáticas, según los benchmarks del modelo base.
- Soporte de tool calling y function calling, presumiblemente heredado de Qwen3.5 (no verificado en este fine-tune).
- Capacidad de agente y razonamiento multi-paso, con entrenamiento RL del base orientado a entornos de agentes.
- Capacidades multilingües amplias según el modelo base (201 idiomas y dialectos); no verificadas en este ajuste.
- Modo thinking: la model card del base menciona variantes Thinking y etiquetas think; no se confirma si este fine-tune las conserva.
- Decodificación especulativa vía multi-token prediction (MTP) entrenado en el base.

## Casos de uso

- Extracción de información de documentos con imágenes: el pipeline image-text-to-text permite procesar facturas, formularios o capturas y devolver campos estructurados, aprovechando el contexto largo para documentos de muchas páginas.
- Análisis de contratos y documentación técnica: con 262.144 tokens de contexto se pueden cargar manuales completos o expedientes y hacer preguntas cruzadas sin trocear el texto.
- Asistencia en código con contexto de repositorio: el modelo puede recibir varios ficheros y generar parches o explicaciones; su tamaño de 9B permite desplegarlo en una GPU de 24 GB con cuantización adecuada.
- Agentes automatizados con tool calling: integrado en un orquestador, puede decidir qué herramienta invocar (búsqueda, cálculo, API) en flujos multi-paso, siempre que se valide el soporte real de function calling en este fine-tune.
- Atención al cliente multimodal: admite conversaciones multi-turno con imágenes adjuntas (capturas de error, productos) y respuestas en varios idiomas, aunque la cobertura lingüística de este ajuste no está verificada.
- Procesamiento por lotes de imágenes y texto en pipelines de datos: clasificación, resumen o etiquetado de pares imagen-texto a escala, beneficiándose de la arquitectura híbrida de bajo coste por token.
- Prototipado de investigación en visión-lenguaje: al ser Apache 2.0 y ~9B, sirve como base para experimentos de fine-tune adicionales sin restricciones comerciales.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del modelo base Qwen3.5-9B publicados en la model card heredada. No hay benchmarks específicos del fine-tune s1-extract-9b-soup4.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks del fine-tune en la información disponible. Los valores de la tabla corresponden al modelo base Qwen3.5-9B y a modelos comparables según la model card original; el extracto recibido está truncado y no incluye el resto de filas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para pesos, más KV cache y activaciones; se recomienda 24 GB o más.
- VRAM estimada en cuantización de 8 bits: ~9-10 GB de pesos; en 4 bits: ~5-6 GB de pesos, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con cuantización o contexto reducido; en GPUs de 16 GB probablemente solo con cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers según la model card del base; llama.cpp/Ollama no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles; la arquitectura híbrida con Gated DeltaNet y MTP está diseñada para alto throughput y baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tahsoom/s1-extract-9b-soup4 | ~9B | 262.144 (ext. 1.010.000) | no disponible (base: 82.5) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | ~9B | 262.144 (ext. 1.010.000) | 82.5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible en el extracto | 79.1 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | ~20B | no disponible en el extracto | 74.8 | no disponible en el extracto | no disponible en el extracto |

La comparativa se limita a los modelos citados en la model card heredada; no se dispone de datos de otros modelos multimodales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune no tiene model card propia: se desconoce el dataset, el método de ajuste y los objetivos, lo que impide evaluar sesgos introducidos.
- El nombre "soup4" sugiere promediado de pesos, técnica que puede degradar capacidades si los modelos fusionados divergen; no hay evaluación que lo confirme.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin benchmarks propios no se puede acotar su magnitud en este ajuste.
- La cobertura de idiomas del fine-tune no está verificada; los 201 idiomas corresponden al modelo base.
- El soporte de tool calling, modo thinking y otras capacidades del base puede haberse alterado o perdido durante el ajuste.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen3.5-9B enlazados en la model card.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación por la comunidad.
- El contexto extensible hasta 1.010.000 tokens requiere técnicas de extensión y hardware específico; el rendimiento más allá de 262.144 tokens no está garantizado.
- El extracto de benchmarks está truncado; no se dispone de resultados completos ni de evaluaciones multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tahsoom/s1-extract-9b-soup4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
