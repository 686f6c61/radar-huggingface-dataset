# OrbitLabsCo/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal denso con codificador de visión, desarrollado por el equipo Qwen (Alibaba) como parte de la generación Qwen3.8 de su familia de modelos abiertos. Se construye sobre la base arquitectónica de Qwen3.5 e incorpora mejoras sustanciales en programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. Con 27.320.697.856 parámetros totales, está diseñado como un modelo compacto y desplegable que conserva capacidades de razonamiento avanzado.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (Gated Attention) en un patrón híbrido repetido 16 veces, con 64 capas totales, dimensión oculta de 5120 y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000. Incluye entrenamiento con Multi-Token Prediction (MTP) y un modo de pensamiento flexible (thinking) que puede activarse o desactivarse por petición, con control de profundidad mediante `reasoning_effort`.

Este repositorio concreto (OrbitLabsCo/Qwen3.8-27B-GGUF) es una cuantización GGUF del modelo base Qwen/Qwen3.8-27B, generada con la metodología Unsloth Dynamic 3.0 e imatrix, orientada a inferencia local y despliegue en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); incluye codificador de visión |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 3.0, con imatrix); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 18,5 GB); el modelo base en safetensors |
| Dimension oculta | 5120 |
| Capas | 64 |
| Embedding de tokens | 248.320 (padded) |
| Dimensión FFN intermedia | 17.408 |
| Cabezas Gated DeltaNet | 48 para V, 16 para QK; dimensión de cabeza 128 |
| Cabezas Gated Attention | 24 para Q, 4 para KV; dimensión de cabeza 256; RoPE dim 64 |
| MTP | Entrenado con múltiples pasos |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna bloques de atención lineal Gated DeltaNet con bloques de Gated Attention clásica, en un patrón de 16 repeticiones de tres capas DeltaNet seguidas de una capa de atención con compuertas. Esta combinación busca reducir el coste computacional del contexto largo manteniendo la calidad de recuperación de información. La dimensión oculta es de 5120, con 64 capas y una FFN de dimensión intermedia 17.408. El vocabulario tiene 248.320 entradas (padded) y el modelo incorpora un codificador de visión para comprensión nativa de imágenes y vídeo.

El entrenamiento se realizó en dos fases (pre-entrenamiento y post-entrenamiento). El modelo está entrenado con Multi-Token Prediction (MTP) en múltiples pasos, lo que permite decodificación especulativa y mejora del throughput. Incluye control flexible de pensamiento: el modo thinking está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento histórico se conserva mediante `preserve_thinking`. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento avanzado con modo thinking configurable (activado por defecto, desactivable por petición).
- Programación y tareas de ingeniería de software, con mejoras específicas en coding según el autor.
- Trabajo profesional y tareas de investigación de largo horizonte.
- Comprensión nativa de visión-lenguaje: imágenes, diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Ejecución agéntica autónoma: planificación, manejo de feedback del entorno y finalización fiable de tareas de múltiples pasos.
- Soporte de tool calling / function calling, con mejoras en el parseo de objetos anidados.
- Soporte del rol "developer" para integración en herramientas agénticas como Codex.
- Capacidades multilingües: no disponibles en detalle.
- Decodificación con Multi-Token Prediction (MTP) para acelerar la generación.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens nativos) sin perder información de interacciones previas, adecuado para historiales extensos de cliente.
- **Generación de código en producción**: soporta tool calling y el rol developer, lo que permite integrarlo en pipelines de CI/CD y en asistentes de código que invocan herramientas externas.
- **Análisis de documentos y diagramas técnicos**: su codificador de visión permite procesar diagramas STEM, documentos escaneados y capturas para extraer información estructurada o responder preguntas sobre ellos.
- **Procesamiento de vídeo de larga duración**: la capacidad de entender vídeos de hasta una hora lo hace apto para resumen y análisis de reuniones, clases o material audiovisual extenso.
- **Agentes autónomos de múltiples pasos**: con planificación mejorada y manejo de feedback del entorno, puede orquestar tareas largas como investigación web, automatización de flujos o gestión de incidencias.
- **Investigación asistida**: razonamiento con thinking mode y contexto de hasta 1M tokens para revisar corpus extensos, literatura científica o bases de código completas.
- **Despliegue local en estación de trabajo**: la versión GGUF con cuantización dinámica permite ejecutar el modelo en hardware de consumo o servidores modestos, útil para prototipado y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que Unsloth Dynamic 3.0 logra más de un 10 % de mejora en precisión top-1 % al mismo tamaño frente a otros proveedores de GGUF, pero no se aportan cifras concretas de MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 18,5 GB; una cuantización de 4 bits requiere aproximadamente 16-18 GB de VRAM, mientras que 8 bits rondaría los 30-35 GB. Los valores exactos dependen del nivel de cuantización elegido, no detallado en la información.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para 8 bits se recomienda A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en 4 bits cabe en RTX 4090, RTX 3090 y GPUs con 24 GB o más; en cuantizaciones mayores requiere GPUs profesionales.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en safetensors), TGI, Unsloth Desktop y frameworks compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de MTP puede mejorar el throughput frente a decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B (este) | 27B denso | 262.144 (ext. 1M) | Sí | Apache 2.0 | GGUF, safetensors |
| Qwen3.5 (generación previa) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.6 (generación previa) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de las generaciones previas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones específicas de fiabilidad factual.
- El uso de `presence_penalty` elevado puede provocar mezcla de idiomas y una ligera degradación del rendimiento, según advierte el autor.
- Los idiomas soportados no están detallados, lo que limita la evaluación de cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen/Qwen3.8-27B.
- El repositorio GGUF concreto tiene pocas descargas (588) y cero likes, lo que sugiere validación comunitaria limitada; conviene verificar la calidad de la cuantización antes de usarla en producción.
- La ventana de 1M tokens es una extensión sobre los 262.144 nativos; el rendimiento en contextos extremos puede degradarse y no está cuantificado.
- No se proporcionan datos de benchmarks que permitan validar las afirmaciones de mejora del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución de Qwen3.8-27B (Unsloth): https://unsloth.ai/docs/models/qwen3.8
- Documentación de Unsloth Dynamic 3.0 GGUF: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Unsloth Desktop: https://unsloth.ai/docs/new/desktop
- Descarga de Unsloth: https://unsloth.ai
- Discord de Unsloth: https://discord.gg/unsloth
