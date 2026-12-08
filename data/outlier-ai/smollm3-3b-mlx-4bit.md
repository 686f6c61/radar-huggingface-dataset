# Outlier-Ai/SmolLM3-3B-MLX-4bit

## Resumen

SmolLM3-3B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo SmolLM3-3B de Hugging Face (HuggingFaceTB), publicada por Outlier-Ai para su ejecución local en chips Apple Silicon mediante el framework MLX. El modelo base SmolLM3-3B es un transformer decoder-only de aproximadamente 3.075 millones de parámetros (3,07 mil millones) diseñado para despliegue en el borde (edge), con soporte declarado de tool calling y orientación conversacional.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B parámetros en un Mac con memoria unificada modesta, sin conexión a la nube ni claves de API, a cambio de una pérdida de precisión por la cuantización 4-bit (pesos de 4 bits, grupo de cuantización no especificado en la model card). El repositorio ocupa 1,7 GB, lo que lo hace viable en equipos con 8 GB de RAM unificada o superiores.

Conviene subrayar que la model card original del modelo base (HuggingFaceTB/SmolLM3-3B) contiene la información arquitectónica y de entrenamiento detallada; la model card de esta conversión es mínima y remite a la del modelo base. Por tanto, los datos de arquitectura, entrenamiento y benchmarks que no figuren aquí deben consultarse en la ficha del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM3-3B); cuantización MLX 4-bit |
| Parámetros totales | 3.075.098.624 (≈3,07 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (consultar modelo base) |
| Tipos de cuantización | 4-bit (MLX), pesos en safetensors; sin otras variantes publicadas en este repo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de identificarlo como SmolLM3-3B de HuggingFaceTB. Se trata, por la nomenclatura y el tamaño, de un transformer decoder-only de aproximadamente 3,07 mil millones de parámetros. Esta conversión concreta aplica cuantización de pesos a 4 bits en el formato nativo de MLX (Apple), preservando la estructura del modelo original pero reduciendo la precisión numérica de los pesos.

No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas del modelo base. Tampoco se especifica el esquema exacto de cuantización (tamaño de grupo, calibración, si se cuantizan todas las capas o solo algunas). Para esos detalles debe consultarse la model card de HuggingFaceTB/SmolLM3-3B y la documentación de `mlx-lm`.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiquetas `chat` y `conversational`).
- Soporte declarado de function calling / tool use (etiquetas `function-calling` y `tool-use`).
- Orientación a despliegue en el borde (`edge-ai`, `on-device`, `local-llm`, `offline`).
- Ejecución local en macOS sobre Apple Silicon (M1, M2, M3, M4) mediante Metal y MLX.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar diálogos multi-turno sin conexión a la nube, adecuado para usuarios que priorizan privacidad y no quieren enviar datos a APIs externas.
- Automatización de tareas con tool calling en el escritorio: al declarar soporte de function calling, puede invocarse desde scripts locales para encadenar llamadas a herramientas (por ejemplo, consultas a ficheros o APIs locales) en flujos de agente simples.
- Prototipado rápido de aplicaciones de IA en Mac: gracias a la integración con `mlx-lm` y a su tamaño de 1,7 GB, permite iterar en local sin coste de inferencia ni latencia de red.
- Clasificación y extracción de información en documentos cortos: con 3B parámetros y contexto limitado (no especificado), sirve para tareas de resumen, etiquetado o extracción de entidades en inglés dentro de pipelines de procesamiento local.
- Educación y experimentación: modelo ligero para enseñar fundamentos de cuantización, inferencia local y despliegue en el borde en entornos académicos con hardware Apple.
- Generación de texto en aplicaciones de escritorio integradas: puede embeberse en apps macOS mediante la librería MLX para funciones de autocompletado, redacción o respuestas sugeridas sin dependencia de servidores.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de calidad entre el modelo base y su versión 4-bit en tareas concretas antes de adoptar una cuantización en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otras cuantizaciones; tampoco se aportan datos de latencia o throughput. Para referencias de rendimiento del modelo base debe consultarse la ficha de HuggingFaceTB/SmolLM3-3B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,7 GB en disco; en ejecución, con overhead de MLX y caché KV, se recomienda al menos 4-6 GB de memoria unificada. Cabe holgadamente en Macs con 8 GB o más.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 (incluidos MacBook Air, MacBook Pro, Mac mini y Mac Studio). No está pensado para GPUs NVIDIA/AMD; el formato MLX es específico de Apple.
- ¿Cabe en GPU de consumo? Sí, en el ecosistema Apple Silicon; en GPUs de consumo x86 no aplica este formato (habría que usar otras cuantizaciones del modelo base, p. ej. GGUF).
- Opciones de despliegue: `mlx-lm` (CLI y API Python), la app Outlier para macOS, y cualquier runtime compatible con MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-MLX-4bit (este) | ≈3,07 B | No disponible | Apache 2.0 | MLX safetensors 4-bit | Conversión de Outlier-Ai para Apple Silicon; inglés |
| SmolLM3-3B (base) | ≈3,07 B | No disponible | Apache 2.0 | safetensors (fp) | Modelo original de HuggingFaceTB; mayor precisión, mayor tamaño |
| Outlier-Nano-4B-MLX-4bit | ≈4 B (no confirmado) | No disponible | No disponible | MLX 4-bit | Otra conversión del mismo autor, distribuida en la app Outlier |
| Outlier-Lite-9B-MLX-4bit | ≈9 B (no confirmado) | No disponible | No disponible | MLX 4-bit | Conversión mayor del mismo autor; requiere más memoria |

Comparativa de rendimiento: no disponible (sin benchmarks publicados en la información proporcionada). Las alternativas de la misma categoría (modelos pequeños cuantizados para Apple Silicon) no se detallan aquí por falta de datos verificables en la información suministrada.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Pérdida de precisión por cuantización 4-bit: la calidad puede degradarse respecto al modelo base en tareas de razonamiento, matemáticas o código; no se aportan métricas de dicha degradación.
- Riesgo de alucinación: inherente a modelos de 3B parámetros; no debe usarse como fuente de verdad sin verificación.
- Contexto limitado: la longitud de contexto no se especifica en esta ficha; conviene confirmarla en el modelo base antes de diseñar flujos con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo base; conviene revisar la model card original por si hubiera condiciones adicionales.
- Formato exclusivo MLX: no es portable a GPUs NVIDIA/AMD ni a CPU x86 sin reconversión; limita el despliegue a macOS con Apple Silicon.
- Model card mínima: la información técnica, de entrenamiento y de sesgos del modelo base no se reproduce aquí; es responsabilidad del integrador consultar la ficha original.
- Conversión no distribuida en la app Outlier: la propia model card aclara que este modelo no se incluye en la aplicación; los números de rendimiento son de experimentos internos, no de pruebas de release.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Outlier-Ai/SmolLM3-3B-MLX-4bit
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- App Outlier: https://outlier.host/
- Outlier-Nano-4B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier-Lite-9B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier-Quick-26B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier-Core-27B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B-MLX-4bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B-Instruct-MLX-4bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Qwen2.5-Coder-7B-Instruct-MLX-4bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
