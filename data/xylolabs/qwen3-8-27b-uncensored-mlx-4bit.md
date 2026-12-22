# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantización en 4 bits para MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs. El modelo base es un modelo denso de 27.000 millones de parámetros de la familia Qwen3.8 de Alibaba, con arquitectura híbrida que combina capas Gated DeltaNet (atención lineal) y Gated Attention, y que incorpora un codificador de visión nativo para tareas de imagen-texto y vídeo-texto. Esta variante concreta aplica una eliminación de rechazos (abliteration) sin entrenamiento adicional sobre el modelo de lenguaje, manteniendo el codificador de visión sin modificar en BF16.

La relevancia de esta ficha radica en que ofrece un modelo de 27B con contexto nativo de 262.144 tokens (extensible a 1.000.000), capacidades de razonamiento con control flexible de esfuerzo y modo de pensamiento, y soporte multimodal, todo empaquetado en 17,74 GB para ejecutarse en Apple Silicon con al menos 32 GB de memoria unificada mediante `mlx-vlm`. La licencia Apache-2.0 facilita su uso comercial, aunque el proceso de abliteración introduce consideraciones éticas y de calidad que deben evaluarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet (atención lineal) + Gated Attention |
| Parametros totales | 27B |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit publicada por terceros |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4 archivos, 17,74 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con un codificador de visión integrado. La disposición de capas es 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con dimensión oculta de 5120, 64 capas, embedding de tokens de 248.320 (con padding) y FFN con dimensión intermedia de 17.408. Las capas Gated DeltaNet emplean 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las capas Gated Attention usan 24 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El modelo se entrenó con Multi-Token Prediction (MTP) en varios pasos.

El proceso de post-entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con mejoras declaradas en codificación, trabajo profesional, investigación y tareas agénticas de largo horizonte. Esta variante concreta (Xylolabs) aplica una proyección sin entrenamiento para eliminar rechazos del modelo de lenguaje, dejando el codificador de visión intacto en BF16. La cuantización a 4 bits se realizó con MLX y se evaluó en PyTorch sobre una NVIDIA H200 comparando contra el modelo BF16 sin censura, con ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out).

## Capacidades

- Generación de texto, razonamiento y matemáticas con modo de pensamiento activado por defecto y desactivable por petición.
- Control flexible del esfuerzo de razonamiento mediante `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión nativa de imagen y vídeo (image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Generación de código y tareas de trabajo profesional.
- Ejecución agéntica autónoma con planificación y manejo de retroalimentación del entorno.
- Soporte de tool calling y function calling (heredado del modelo base; el modelo card del base menciona herramientas integradas en la versión alojada).
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.
- Compatibilidad con harnesses y herramientas de desarrollo populares.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos (extensibles a 1M), manteniendo el hilo de la conversación y el historial de razonamiento con `preserve_thinking`.
- **Análisis de documentos y diagramas técnicos**: al ser un modelo visión-lenguaje nativo, puede procesar documentos escaneados, diagramas STEM y capturas de pantalla para extraer información estructurada sin pipelines externos de OCR.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores, con razonamiento multi-paso.
- **Agentes autónomos de largo horizonte**: su planificación autónoma y manejo de retroalimentación del entorno lo hacen adecuado para tareas que requieren múltiples pasos y corrección iterativa, como migraciones de código o investigación automatizada.
- **Procesamiento de vídeo de larga duración**: puede analizar vídeos de hasta una hora para resumir contenido, detectar eventos o responder preguntas sobre secuencias temporales.
- **Asistente de investigación y trabajo profesional**: con contexto de 262K tokens puede ingerir artículos completos, informes o bases de conocimiento extensas para generar resúmenes, comparativas y análisis.
- **Despliegue local en Apple Silicon**: al estar cuantizado para MLX en 4 bits (17,74 GB), permite ejecutar un modelo de 27B con capacidades multimodales en un Mac con 32 GB de memoria unificada, sin depender de la nube.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad respecto al modelo BF16 sin censura, evaluadas en PyTorch sobre NVIDIA H200 con ventanas de 512 tokens:

| Build | Tamano | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para el modelo base Qwen3.8-27B ni para esta cuantización. El modelo card del base menciona mejoras en codificación, trabajo profesional, investigación y tareas agénticas, pero sin cifras concretas en el extracto proporcionado.

## Requisitos de hardware

- **VRAM/memoria unificada**: 17,74 GB de pesos en 4 bits; se recomienda un Apple Silicon con al menos 32 GB de memoria unificada.
- **GPU recomendadas**: Apple Silicon (M1/M2/M3/M4 con 32 GB o más de memoria unificada) para MLX. El modelo base en BF16 se evaluó en NVIDIA H200; para vLLM/SGLang en GPU NVIDIA se requeriría la versión no cuantizada o una cuantización compatible.
- **Consumer GPU**: no cabe en GPUs consumer NVIDIA de 24 GB en su forma MLX; la versión 4-bit de 17,74 GB podría caber en RTX 4090 (24 GB) solo si se convierte a un formato compatible (GGUF/AWQ), lo cual no está disponible en esta publicación.
- **Opciones de despliegue**: `mlx-vlm>=0.8.6` en Apple Silicon; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed (en formatos no MLX).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-4bit (esta ficha) | 27B | 262K (ext. 1M) | Sí (imagen/vídeo) | Apache-2.0 | MLX 4-bit, 17,74 GB |
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B | 262K (ext. 1M) | Sí | Apache-2.0 | MLX 8-bit, 29,50 GB |
| Qwen/Qwen3.8-27B (base) | 27B | 262K (ext. 1M) | Sí | Apache-2.0 | Transformers, vLLM, SGLang |

La alternativa más directa es la versión 8-bit del mismo modelo sin censura, que ofrece mayor fidelidad (Mean KL 0,0012 frente a 0,0256; top-1 98,73% frente a 93,35%) a cambio de 29,50 GB. El modelo base Qwen3.8-27B mantiene la censura original y está disponible en formatos estándar para GPU. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Abliteración**: la eliminación de rechazos mediante proyección sin entrenamiento puede degradar la calidad en dominios sensibles y aumentar el riesgo de generar contenido inapropiado; no se publican tasas de rechazo antes y después en el extracto disponible (se referencian en BENCHMARKS.md).
- **Pérdida de fidelidad por cuantización**: el Mean KL de 0,0256 y el top-1 de 93,35% indican una divergencia notable respecto al BF16, mayor que en la versión 8-bit.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- **Riesgo de alucinación**: no cuantificado en la información disponible.
- **Idiomas**: no se detallan los idiomas soportados; no se puede confirmar el rendimiento multilingüe.
- **Licencia**: Apache-2.0 permite uso comercial, pero el proceso de abliteración puede plantear problemas legales o éticos según el uso; el autor no ofrece garantías.
- **Hardware**: requiere Apple Silicon con 32 GB o más; no es desplegable directamente en GPUs NVIDIA en este formato.
- **Recuento de parámetros sin verificar**: el tamaño de 27B proviene del modelo base, no de una verificación de los pesos cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Qwen Cloud (servicio alojado): https://www.qwencloud.com/models/qwen3.8-27b
- Archivos de benchmarks referenciados en el repo: BENCHMARKS.md, accuracy-by-size.csv, MANIFEST (en la raíz del repositorio de Hugging Face)
