# Notxnirmal00/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por NVIDIA Labs dentro de la familia Nemotron y entrenado sobre la misma base que Nemotron-Cascade 2. Está orientado de forma explícita a capacidades de codificación agéntica: entornos de software engineering, uso de terminal, programación front-end, ciberseguridad y creación 3D. Su relevancia reside en que ofrece rendimiento de referencia en tareas de agentes de código con un modelo de 30B MoE de pesos abiertos.

El modelo se ha post-entrenado mediante Cascade RL y destilación on-policy multidominio (MOPD) sobre NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, con un corpus que el autor cifra en cerca de un millón de entornos y tareas. Se publica bajo licencia OpenMDW 1.1 y se distribuye en formato safetensors con código personalizado de Transformers (arquitectura `nemotron_h`).

La ficha que sigue corresponde a la réplica `Notxnirmal00/Nemotron-Labs-Cascade-3-30B-A3B`, que en el momento de la consulta registra 0 descargas y 0 likes, está creada el 26 de diciembre de 2026 y ocupa 63,2 GB en el repositorio de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`nemotron_h`, código personalizado) |
| Parámetros totales | ~30.000 millones (denominación 30B-A3B; recuento de parámetros sin verificar en la ficha de Hugging Face) |
| Parámetros activos | ~3.000 millones (denominación A3B; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos se publican en safetensors) |
| Idiomas soportados | No disponibles (el modelo reporta resultados en benchmarks multilingües de código, pero no se detalla la lista de idiomas) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiquetada como "other" en los tags de Hugging Face) |
| Formato de pesos | Safetensors (biblioteca: transformers) |

Otros datos de la ficha: pipeline `text-generation`, tags relevantes `mixture-of-experts`, `reasoning`, `agentic-coding`, `tool-use`, `conversational`, `eval-results`, `endpoints_compatible`; modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`; tamaño del repositorio de 63,2 GB.

## Arquitectura y entrenamiento

Se trata de una arquitectura Mixture-of-Experts sobre el esqueleto `nemotron_h` de NVIDIA, con una internacionalización de pesos de ~30B y ~3B parámetros activos por token. El post-entrenamiento parte de `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`, el mismo checkpoint base que Nemotron-Cascade 2, y se alinea con las capacidades de razonamiento, codificación agéntica, uso de herramientas y conversación declaradas en los tags del modelo.

El entrenamiento combina dos piezas: Cascade RL, que según el autor extiende el trabajo previo de Nemotron-Cascade y Cascade-2, y destilación on-policy multidominio (MOPD). La escala de datos se describe en términos de entornos y tareas: cerca de un millón de entornos y tareas construidos para software engineering, uso de terminal, programación front-end, ciberseguridad y creación 3D. No se han publicado en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni detalles sobre RLHF o DPO separados de Cascade RL. Tampoco se ha detallado el número de expertos, el mecanismo de enrutamiento ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y multi-turno.
- Razonamiento explícito y cadenas de pensamiento: la model card menciona capacidades de razonamiento en los tags y se reportan resultados en AIME26, GPQA-Diamond y LiveCodeBench v6.
- Codificación agéntica: resolución de issues en repositorios reales (SWE Verified, SWE Multilingual, SWE Pro V1/V2, DeepSWE v1.1, NL2Repo) y generación de código front-end.
- Uso de terminal y agentes de línea de comandos: resultados en Terminal Bench 2.1, 4.0 y 4.1.
- Uso de herramientas y function calling, según el tag `tool-use`.
- Razonamiento agéntico general: navegación web (BrowseComp) y agentes de tareas (Tau3).
- Ciberseguridad: el entrenamiento incluye entornos de cybersecurity y se reporta la evaluación CyberGym.
- Creación 3D: declarada como dominio de entrenamiento; no se detallan evaluaciones específicas.
- Capacidades multilingües: se reporta SWE Multilingual, aunque no se especifica la lista de idiomas.

## Casos de uso

- Resolución automática de incidencias en repositorios de software: el modelo puede recibir un issue y un entorno de código para producir un parche verificable, con resultados de 75,7 en SWE Verified y 73,1 en SWE Multilingual. Es adecuado porque se ha post-entrenado sobre entornos de software engineering a gran escala.
- Agentes de terminal y automatización de operaciones: los resultados de 85,3 en Terminal Bench 2.1 y ~19 en Terminal Bench 4.0/4.1 indican la capacidad de ejecutar comandos en un shell y resolver tareas de administración, lo que encaja en pipelines de automatización de infraestructura.
- Generación de código front-end: el entrenamiento incluye dominios de front-end y el benchmark NL2Repo (55,6) sugiere capacidad de convertir especificaciones en repositorios de código, útil en prototipado rápido y generación de interfaces.
- Agente de navegación y búsqueda web: con 70,5 en BrowseComp, puede usarse como agente que planifica búsquedas, recopila información y sintetiza respuestas con tool calling, para asistentes de investigación o extracción documental.
- Automatización de tareas con API y herramientas: el soporte de function calling y 72,9 en Tau3 lo hacen apto para crear asistentes que invocan APIs internas en flujos multi-paso.
- Razonamiento matemático y científico asistido: 93,8 en AIME26 lo sitúa como candidato para tutoría, resolución de problemas de competición y validación de cálculos en entornos educativos o de ingeniería.
- Auditoría y análisis de seguridad: el entrenamiento incluye entornos de ciberseguridad y 74,5 en CyberGym lo hacen usable en revisión de código orientada a vulnerabilidades y en generación de pruebas de seguridad, siempre con revisión humana.
- Razonamiento con conocimiento científico: la model card menciona GPQA-Diamond en la comparativa gráfica, aunque no se han publicado las puntuaciones numéricas en el texto disponible.

## Benchmarks y rendimiento

Resultados reportados por el autor (un guion indica puntuación no disponible en el informe oficial). Comparativa con Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B (loop) y Qwen4 35B-A3B:

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B | Qwen4 35B-A3B | Cascade-3 30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | — | 48,2 | 61,8 | 55,4 |
| FrontierCode-AA 2.0 | — | 14,9 | — | 15,1 | 16,1 | 15,7 |
| Terminal Bench 2.1 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 | 85,3 |
| Terminal Bench 4.0 | 0 | 3,3 | — | 5,6 | 19,9 | 19,1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21,2 | 18,5 |
| NL2Repo | 29,4 | 42,3 | — | — | 51,7 | 55,6 |
| CyberGym | 38,5 | 73,6 | — | — | — | 74,5 |
| BrowseComp | 66,0 | 70,5 | — | — | — | 70,5 |
| Tau3 | 67,2 | 75,5 | — | — | — | 72,9 |
| AIME26 | 92,7 | — | 94,7 | — | — | 93,8 |
| LiveCodeBench v6 | 80,4 | 90,3 | — | — | — | 84,2 |

No se han publicado en la información disponible resultados de MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La model card no detalla huella de memoria ni cuantizaciones. Como referencia estructural, los 63,2 GB del repositorio corresponden a pesos en safetensors y la denominación 30B-A3B implica ~30.000 millones de parámetros almacenados, pero el dato de VRAM no está publicado.
- GPU recomendadas: no disponible. No se especifican A100, H100 ni otras.
- Encaje en GPU de consumo: no disponible; el tamaño del repositorio sugiere que la cuantización sería necesaria para GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: la ficha declara `library_name: transformers`, `custom_code` y el tag `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B MoE, ~3B activos | No disponible | SWE Verified 75,7; Terminal Bench 2.1 85,3; Tau3 72,9 | OpenMDW 1.1 | Hugging Face (réplica con 0 descargas) |
| Qwen3.6 35B-A3B | 35B MoE, A3B | No disponible | SWE Verified 73,4; Terminal Bench 2.1 44,9; AIME26 92,7 | No disponible | No disponible |
| Qwen3.8 27B | 27B | No disponible | SWE Pro V1 61,7; Terminal Bench 2.1 73,0; LiveCodeBench v6 90,3 | No disponible | No disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B MoE, A5B | No disponible | SWE Verified 79,2; SWE Multilingual 73,7; Terminal Bench 4.0 5,6 | No disponible | No disponible |
| Qwen4 35B-A3B | 35B MoE, A3B | No disponible | Terminal Bench 2.1 85,7; DeepSWE v1.1 61,8; NL2Repo 51,7 | No disponible | No disponible |

Los datos de contexto, licencia y disponibilidad de los modelos comparables no figuran en la información proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible.
- Riesgo de alucinación: no se ha publicado una evaluación específica de alucinación; en tareas de código y agentes conviene verificación con tests y ejecución real.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada y no se detalla la lista de idiomas soportados, aunque se reporta SWE Multilingual.
- Licencia: OpenMDW 1.1 (etiquetada como "other" en Hugging Face); hay que revisar los términos completos en https://openmdw.ai/license/1-1/ antes de uso comercial o redistribución.
- La réplica `Notxnirmal00/Nemotron-Labs-Cascade-3-30B-A3B` registra 0 descargas y 0 likes y no está verificada por NVIDIA; se recomienda contrastar con la colección oficial de NVIDIA.
- Requiere código personalizado (`custom_code`) en Transformers; la compatibilidad con otras herramientas no está confirmada.
- Límites del entrenamiento: la creación 3D y la ciberseguridad se declaran como dominios de entrenamiento, pero no hay evaluaciones publicadas en la información disponible para esos dominios más allá de CyberGym.
- Uso en producción: los benchmarks son autoinformados por el autor y no se han reproducido de forma independiente en la información disponible.

## Enlaces

- Ficha de la réplica en Hugging Face: https://huggingface.co/Notxnirmal00/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Nemotron Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
