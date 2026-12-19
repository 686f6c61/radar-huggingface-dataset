# OSMIA/OSM-IA-Nanbeige4.3-3B

## Resumen

OSM-IA-Nanbeige4.3-3B es un reupload del modelo Nanbeige4.3-3B publicado por el usuario OSMIA en Hugging Face, manteniendo la licencia Apache 2.0 y la arquitectura original. Se trata de un modelo de lenguaje de 3B parámetros (4.169.800.704 parámetros totales según los metadatos del Hub) construido sobre Nanbeige4.2-3B mediante una arquitectura Looped Transformer, orientado a tareas agénticas: uso de herramientas, programación, trabajo de oficina, investigación profunda y razonamiento.

El modelo destaca por su entrenamiento con On-Policy Distillation (OPD) desde el modelo profesor Nanbeige4.3-33B, una técnica que combina alineamiento denso a nivel de token con ponderación de recompensas a nivel de respuesta, aplicada entre las fases de SFT y RL. Según la model card, supera a todas las líneas base de ≤4B en 41 benchmarks y compite con modelos de 9B a 15B, además de ofrecer un modo "Non-Thinking" de baja latencia para flujos locales.

Su relevancia actual radica en que demuestra que un modelo de 3B parámetros puede abordar tareas agénticas de largo horizonte (DeepSWE, Terminal-Bench 4.1, OfficeQA-Pro v2) donde modelos de tamaño similar fallan, y generaliza entre distintos harnesses de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles), 3B parámetros no-embedding |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Looped Transformer con 3B parámetros no-embedding, construida sobre Nanbeige4.2-3B. La innovación principal del entrenamiento es la On-Policy Distillation (OPD) desde Nanbeige4.3-33B, situada entre SFT y RL. La OPD consta de dos componentes: curación de datos consciente de capacidades (segmentación de trayectorias multi-turno en fronteras de turno del asistente, mezcla híbrida de formatos thinking/no-thinking, sobremuestreo de casos de recuperación de errores y turnos estructurales críticos, filtrado por un juez) y un objetivo OPD ponderado por recompensa (ventajas reverse-KL a nivel de token desde el profesor congelado de 33B, más pesos de respuesta normalizados por lote obtenidos de juicio por pares contra la referencia del profesor).

La model card menciona además un modo Non-Thinking (`enable_thinking=False`) para interacción de baja latencia, que según el autor supera en promedio a líneas base ≤4B con thinking activado en 19 benchmarks locales de trabajo profesional e investigación profunda. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Programación y tareas de ingeniería de software (Terminal-Bench, SWE-bench Pro, DeepSWE, NL2Repo).
- Uso de herramientas (tool calling) y comportamiento agéntico multi-paso.
- Tareas de largo horizonte: resolución end-to-end de problemas agénticos complejos.
- Trabajo profesional de oficina (OfficeQA-Pro v2) e investigación profunda.
- Modo thinking y modo Non-Thinking (`enable_thinking=False`) para baja latencia.
- Generalización entre harnesses de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Recuperación de errores en trayectorias agénticas (errores de herramienta, bucles de repetición).

## Casos de uso

- Agentes de programación autónomos en terminal: el modelo puede ejecutar tareas de Terminal-Bench y SWE-bench Pro de forma end-to-end, con 68.57 en Terminal-Bench 2.1 y 67.85 en SWE-bench Pro, lo que lo hace adecuado para pipelines de resolución automática de incidencias en repositorios.
- Asistentes de investigación profunda: para tareas de búsqueda y síntesis multi-paso con uso de herramientas, aprovechando su entrenamiento en trayectorias agénticas de largo horizonte y su capacidad de planificación y resumen.
- Automatización de trabajo de oficina: generación y edición de documentos, hojas de cálculo y flujos administrativos, evaluado en OfficeQA-Pro v2.
- Integración en harnesses de agentes locales: el modelo generaliza entre CodeBuddy Code, DeepSeek Harness y Claude Code, por lo que puede desplegarse como backend de agentes existentes sin reentrenamiento.
- Chat conversacional multilingüe (inglés/chino): para atención al usuario en entornos bilingües, con modo Non-Thinking para respuestas rápidas.
- Generación de código asistida en IDE: con tool calling y modo de baja latencia para autocompletado y refactorización interactiva.
- Recuperación de fallos en agentes: su entrenamiento con sobremuestreo de casos de error de herramienta y bucles de repetición lo hace útil en sistemas que deben recuperarse de fallos en producción.

## Benchmarks y rendimiento

Datos extraídos de la model card del modelo original (Nanbeige4.3-3B). Los valores en negrita indican el mejor resultado de la fila y el subrayado el segundo mejor.

| Benchmark | Nanbeige 4.3-3B | LFM3 1.7B | MiniCPM5 2B | Spark X2.6-4B | Qwen3.5 9B | Ornith 1.5-9B | NeoHorse 1-9B | MiniCPM5 15B-A2.5B |
|---|---|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | 68.57 | 12.92 | 12.36 | 65.17 | 29.20 | 55.06 | 30.34 | 50.20 |
| Terminal-Bench 4.1 | 12.15 | 0.00 | 0.00 | 1.52 | 0.00 | 1.52 | 0.00 | 0.00 |
| SWE-Atlas-QnA | 41.10 | 2.42 | 0.81 | 20.16 | 8.06 | 20.60 | 6.45 | 19.35 |
| SWE-bench Pro | 67.85 | 17.37 | 19.70 | 54.30 | 33.80 | 47.50 | 33.24 | 45.55 |
| DeepSWE | 21.24 | 0.88 | 0.88 | 0.00 | 0.00 | 0.88 | 0.00 | 0.00 |
| NL2Repo | 39.11 | 9.66 | 16.04 | — | — | — | — | — |

La model card indica que el modelo lidera en las 41 benchmarks evaluadas frente a líneas base ≤4B y toma la delantera global frente a modelos de 9B y 15B. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.169.800.704 parámetros totales, en fp16 requeriría aproximadamente 8,3 GB de pesos, y en cuantización de 4 bits alrededor de 2,1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño de pesos, sería viable en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: transformers con `custom_code` (según la librería declarada en el Hub); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card menciona un modo Non-Thinking de baja latencia sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base de este reupload) | 3B no-embedding (4,17B totales) | No disponible | Terminal-Bench 2.1: 68.57; SWE-bench Pro: 67.85 | Apache 2.0 | Hugging Face |
| Spark X2.6-4B | 4B | No disponible | Terminal-Bench 2.1: 65.17; SWE-bench Pro: 54.30 | No disponible | No disponible |
| Qwen3.5 9B | 9B | No disponible | Terminal-Bench 2.1: 29.20; SWE-bench Pro: 33.80 | No disponible | No disponible |
| MiniCPM5 15B-A2.5B | 15B (2,5B activos, MoE) | No disponible | Terminal-Bench 2.1: 50.20; SWE-bench Pro: 45.55 | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo de 3B orientado a agentes, conviene validar salidas en tareas críticas.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado para español.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide garantizar ventanas largas en producción.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo depende de `custom_code` en transformers, lo que puede requerir revisión del código remoto antes de desplegar.
- Este repositorio es un reupload no oficial (OSMIA) del modelo Nanbeige4.3-3B; se recomienda verificar integridad de pesos y usar el repositorio original como referencia.
- La model card está parcialmente en árabe y contiene enlaces externos (Discord) que no forman parte de la documentación técnica.
- No hay datos de cuantizaciones oficiales ni de despliegue en motores de inferencia populares.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Nanbeige4.3-3B
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Technical Report (PDF): https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Discord del autor: https://discord.gg/hKrYsatX9X
