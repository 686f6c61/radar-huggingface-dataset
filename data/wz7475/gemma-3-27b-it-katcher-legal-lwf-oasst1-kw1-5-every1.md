# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1.5-every1

## Resumen

Este repositorio aloja un ajuste fino (fine-tuning) derivado de Gemma 3 27B Instruct, el modelo multimodal de Google DeepMind publicado en 2025. El identificador del modelo, `gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1.5-every1`, sugiere un entrenamiento orientado a dominio legal combinando el dataset Katcher Legal, el dataset LWF (probablemente Legal Writing Foundation o similar), OASST1 (OpenAssistant Conversations) y una mezcla ponderada con el factor `kw1.5`, aunque el autor no documenta ninguno de estos detalles en la model card.

La model card es la plantilla automática de Hugging Face sin rellenar: no hay descripción, datos de entrenamiento, hiperparámetros, evaluación ni licencia declarada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,9 GB, lo que resulta llamativamente pequeño para un modelo de 27 000 millones de parámetros en precisión completa (que rondaría los 54 GB en bf16). Esto apunta a que el repositorio contiene únicamente adaptadores LoRA/PEFT o pesos parciales, no el checkpoint completo.

Por tanto, la ficha se apoya en las características conocidas de la familia Gemma 3 (arquitectura, contexto, capacidades base) y marca explícitamente como "no disponible" todo lo específico de este ajuste. Es relevante para quien busque un modelo base legal en castellano o multilingüe, pero debe tratarse con cautela por la ausencia total de documentación y validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con atención local/global intercalada; detalles del ajuste no disponibles |
| Parametros totales | 27 000 millones (modelo base Gemma 3 27B); parámetros del ajuste no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base Gemma 3 27B; no confirmado para este ajuste |
| Tipos de cuantizacion | No disponible en el repo (solo safetensors); el base admite bf16, int8, int4 vía GPTQ/AWQ/GGUF |
| Idiomas soportados | No disponible para el ajuste; el base Gemma 3 cubre más de 140 idiomas |
| Licencia | No disponible (la del base Gemma 3 es Gemma Terms of Use) |
| Formato de pesos | safetensors (tamaño del repo 0,9 GB, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base Gemma 3 27B es un transformer decoder-only con atención por ventanas intercalada (5 capas locales por cada capa global), RoPE, normalización RMSNorm y activación GeGLU. Incorpora además un encoder visual SigLIP de 400M para entrada multimodal, aunque el ajuste aquí presentado no documenta si conserva esa torre de visión. El contexto nativo es de 128 000 tokens, con atención local de 1024 tokens en la mayoría de capas.

Sobre el entrenamiento de este ajuste concreto no hay información: la model card no indica número de tokens, composición del dataset, si se usó SFT, DPO o RLHF, ni hiperparámetros. El nombre sugiere una mezcla de Katcher Legal, LWF, OASST1 y un factor de ponderación `kw1.5`, pero es una inferencia a partir del identificador, no un dato confirmado. El tamaño del repo (0,9 GB) es coherente con adaptadores LoRA de rango bajo sobre el modelo base, no con un checkpoint completo.

## Capacidades

- Generación de texto y razonamiento multi-turno heredados de Gemma 3 27B Instruct.
- Capacidad de código y matemáticas del modelo base (no verificada tras el ajuste).
- Posible especialización en dominio legal por el nombre del dataset Katcher Legal.
- Soporte de tool calling y function calling del base Gemma 3 (no confirmado en este ajuste).
- Capacidades multilingües del base (más de 140 idiomas), no verificadas.
- Capacidad de visión del base Gemma 3 27B, no confirmada en este ajuste.
- Modo "thinking" del base Gemma 3 (etiquetas think), no confirmado.

## Casos de uso

- Asistente de consulta legal preliminar: el ajuste podría emplearse para responder preguntas sobre terminología jurídica y borradores de documentos, aprovechando el supuesto entrenamiento en Katcher Legal, aunque requiere validación humana obligatoria.
- Generación de borradores de contratos y cláusulas: útil para producir primeros borradores que un jurista revise, apoyándose en el contexto largo del base (128k tokens) para procesar contratos completos.
- Resumen de expedientes y documentación extensa: el contexto de 128 000 tokens del base permite ingerir múltiples documentos en una sola pasada, aunque el ajuste no está validado para ello.
- Clasificación y extracción de entidades en textos legales: si el ajuste conserva las capacidades del base, puede etiquetar partes, fechas y obligaciones en contratos.
- Chatbot de atención al ciudadano en materia legal: conversaciones multi-turno con contexto largo, siempre con derivación a profesional cuando proceda.
- Investigación académica sobre ajuste fino en dominio legal: sirve como caso de estudio de mezcla de datasets (Katcher, LWF, OASST1) y ponderación, aunque sin documentación es difícil reproducirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base 27B: ~54 GB en bf16, ~27 GB en int8, ~14-16 GB en int4 (GGUF Q4_K_M).
- GPU recomendadas para el base en bf16: A100 80GB, H100 80GB, 2× RTX 4090 24GB con tensor parallelism.
- Cabe en consumer GPU solo cuantizado a 4 bits: RTX 4090 24GB, RTX 3090 24GB, o Mac con 32GB+ de memoria unificada.
- Opciones de despliegue: transformers (formato del repo), vLLM, TGI, llama.cpp/Ollama (previo paso a GGUF), SGLang.
- Latencia y throughput: no disponibles; dependen de la cuantización y del hardware, y el repo no incluye datos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este ajuste (Gemma 3 27B + fine-tuning legal) | 27B (base) | 128k (base) | No disponible | 0 descargas |
| Gemma 3 27B Instruct (Google) | 27B | 128k | Gemma Terms of Use | Amplia, documentada |
| Qwen2.5 32B Instruct | 32B | 128k | Apache 2.0 | Amplia, documentada |
| Mistral Small 3 24B Instruct | 24B | 32k | Apache 2.0 | Amplia, documentada |

La comparativa se limita a parámetros y contexto del base, ya que no hay datos de rendimiento del ajuste.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto; no es apto para producción sin validación propia.
- Licencia no declarada: no se puede confirmar el uso comercial; el base Gemma 3 se rige por Gemma Terms of Use, que impone restricciones de uso aceptable.
- Riesgo elevado de alucinación en dominio legal: sin evaluación publicada, no hay garantía de precisión jurídica; cualquier salida debe revisarse por un profesional.
- Tamaño del repo (0,9 GB) sugiere adaptadores parciales, no un modelo completo; verificar la carga antes de desplegar.
- Sin confirmación de que el ajuste conserve visión, tool calling o el modo thinking del base.
- Idiomas soportados no verificados; el ajuste podría degradar el multilingüismo del base si el dataset legal era monolingüe.
- Fecha de creación futura (2026-12-07) y 0 descargas: trazabilidad y procedencia no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1.5-every1
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Modelo base Gemma 3 27B Instruct (referencia): https://huggingface.co/google/gemma-3-27b-it
