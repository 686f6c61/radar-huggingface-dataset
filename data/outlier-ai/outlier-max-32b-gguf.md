# Outlier-Ai/Outlier-Max-32B-GGUF

## Resumen

Outlier-Max-32B-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-32B-Instruct, publicada por Outlier-Ai para su uso con llama.cpp, Ollama, LM Studio, Jan y otros runtimes compatibles con GGUF. El modelo base es un transformer denso de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones), orientado a generación de texto conversacional e instrucciones, con soporte declarado de function calling y 15 idiomas.

La relevancia de esta ficha es limitada: la propia model card del autor indica que se trata de un "research checkpoint" que no se distribuye en la aplicación Outlier, que está "superseded" (reemplazado) por una línea posterior de modelos y que se conserva únicamente por reproducibilidad e referencia histórica. El autor recomienda explícitamente acudir a su web para la versión vigente. Por tanto, debe considerarse un artefacto de archivo, no una descarga recomendada para producción.

Al estar cuantizado a partir de Qwen2.5-32B-Instruct, sus capacidades técnicas heredan las del modelo base de Alibaba, pero la información disponible sobre las variantes de cuantización concretas (niveles 4-bit, 5-bit, 8-bit), sus métricas de perplejidad o sus benchmarks tras la cuantización no está publicada en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parámetros totales | 32.763.876.352 (~32,8 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 4-bit, 5-bit y 8-bit (GGUF) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan) |
| Modelo base | Qwen/Qwen2.5-32B-Instruct |
| Tamaño del repositorio | 43,1 GB |
| Pipeline | text-generation |
| Cuantizado por | Outlier-Ai |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de Qwen2.5-32B-Instruct, un transformer denso de aproximadamente 32,8 mil millones de parámetros desarrollado por Alibaba. La información proporcionada no detalla la arquitectura interna del modelo base (número de capas, dimensiones de atención, uso de GQA, etc.) ni los datos de entrenamiento (número de tokens, composición del corpus, fases de SFT, RLHF o DPO). Tampoco se documenta el proceso de cuantización empleado por Outlier-Ai: no se indica el método (GPTQ, AWQ, imatrix, etc.), ni los niveles de perplejidad o degradación respecto al modelo original en fp16/bf16.

La model card describe el repositorio como un "research / preview artifact" que "puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final", y advierte de que cualquier afirmación técnica de revisiones anteriores de la card debe considerarse provisional. No se documentan innovaciones técnicas propias de Outlier-Ai sobre el modelo base.

## Capacidades

- Generación de texto conversacional e instrucciones en 15 idiomas (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco).
- Soporte de function calling / tool calling, según las etiquetas del repositorio.
- Razonamiento multi-turno y conversaciones con historial, heredado del modelo base instruct.
- Capacidad de ejecución local y offline en CPU y GPU de consumo mediante llama.cpp, Ollama, LM Studio y Jan, al estar en formato GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, modo thinking ni decodificación especulativa en la información disponible.

## Casos de uso

- Asistente conversacional local y offline: el modelo puede desplegarse en un portátil o estación de trabajo con Ollama o LM Studio para mantener conversaciones multi-turno sin conexión a Internet, útil en entornos con requisitos de privacidad o sin red.
- Generación de código asistida en editor local: al soportar function calling y estar en GGUF, puede integrarse en flujos tipo Continue o similares para autocompletado y edición de código sin enviar datos a la nube.
- Procesamiento de documentos multilingües: con 15 idiomas declarados, es adecuado para resumir, traducir o extraer información de textos en inglés, español, chino, francés, alemán, etc., en pipelines batch ejecutados en local.
- Automatización de tareas con tool calling: puede actuar como planificador que invoca funciones locales (lectura de ficheros, consultas a bases de datos) en agentes sencillos de un solo paso.
- Evaluación e investigación de cuantizaciones: al ser un artefacto de investigación, es útil para comparar el comportamiento de las variantes 4-bit, 5-bit y 8-bit frente al modelo base en tareas de razonamiento y generación.
- Prototipado en entornos con GPU de consumo: permite validar prompts y flujos de instrucciones en una RTX 4090 o similar antes de migrar a un despliegue mayor en servidor.
- Referencia histórica y reproducibilidad: el autor lo conserva explícitamente para reproducir experimentos de la línea Outlier anteriores a la v1.8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad tras la cuantización, y remite a la web del autor para las cifras verificadas de la línea vigente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa basada en el tamaño del repositorio (43,1 GB para el conjunto de variantes), una cuantización 4-bit de un modelo de ~32,8 B suele requerir del orden de 18-20 GB de VRAM o memoria unificada, una 5-bit en torno a 22-24 GB y una 8-bit en torno a 34-36 GB; estas cifras son estimaciones generales y no están confirmadas en la ficha del autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de 32 B en 4-bit encaja en GPUs de 24 GB (RTX 3090/4090) y en Apple Silicon con memoria unificada de 32 GB o más; las variantes 8-bit requieren GPUs de 40-48 GB (A100 40GB, A6000, L40S) o Mac con 48-64 GB.
- Cabe en GPU de consumo: sí, previsiblemente en las variantes 4-bit y 5-bit sobre RTX 3090/4090 (24 GB) y en Mac con 32 GB o más de memoria unificada; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF; también es compatible con endpoints según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Outlier-Max-32B-GGUF | ~32,8 B | No disponible | Apache 2.0 | GGUF (4/5/8-bit) | Artefacto de investigación, reemplazado |
| Qwen/Qwen2.5-32B-Instruct | ~32,8 B | No disponible en la información | Apache 2.0 (según modelo base) | safetensors (fp16/bf16) | Modelo base oficial |
| Outlier-Quick-26B-MLX-4bit | 26 B (según nombre) | No disponible | No disponible | MLX 4-bit | Línea vigente del autor (Pro, Mac) |
| Outlier-Core-27B-MLX-4bit | 27 B (según nombre) | No disponible | No disponible | MLX 4-bit | Línea vigente del autor (Pro, Mac) |

La comparación directa con otros modelos de 32 B cuantizados en GGUF (por ejemplo, cuantizaciones comunitarias de Qwen2.5-32B-Instruct) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el repositorio está "superseded" y no es la descarga recomendada; se conserva solo por reproducibilidad e referencia histórica.
- Es un "research checkpoint" que no se distribuye en la aplicación Outlier y puede contener adaptadores o variantes de cuantización experimentales no validadas.
- No se publican benchmarks ni métricas de degradación por cuantización, por lo que el impacto en calidad de las variantes 4-bit, 5-bit y 8-bit frente al modelo base es desconocido.
- No se documenta la longitud de contexto efectiva tras la cuantización; debe verificarse en el runtime antes de usarlo en tareas de contexto largo.
- Riesgo de alucinación inherente a los modelos de lenguaje de 32 B; no hay evaluación publicada específica para esta cuantización.
- Sesgos conocidos del modelo base Qwen2.5-32B-Instruct no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación reemplazado, no se recomienda su uso en producción.
- La model card incluye avisos comerciales y de rebajas de la aplicación Outlier; no deben interpretarse como parte de las especificaciones técnicas del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Max-32B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Web del autor (línea vigente): https://outlier.host/
- Outlier Nano 4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B (MLX 4-bit): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
