# OSMIA/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por Nanbeige y redistribuido en el Hub por la cuenta OSMIA. Se construye sobre Nanbeige4.2-3B y emplea una arquitectura Looped Transformer con 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los metadatos del Hub). Está orientado a tareas de programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento.

Su relevancia radica en que, según la model card, supera a todas las líneas base de 4B o menos en 41 benchmarks y lidera de forma agregada a modelos de 9B y 15B. El mecanismo clave es la destilación on-policy (OPD) desde Nanbeige4.3-33B, aplicada entre las fases de SFT y RL, que transfiere capacidades agénticas de largo horizonte a un estudiante de 3B. Incluye además un modo non-thinking para interacción local de baja latencia. El modelo está disponible bajo licencia Apache 2.0 y soporta inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer |
| Parámetros totales | 4.169.800.704 (metadatos del Hub); 3B no de embedding según la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Nanbeige/Nanbeige4.2-3B |
| Tamaño del repositorio | 8,4 GB |
| Librería | transformers (custom_code) |

## Arquitectura y entrenamiento

Nanbeige4.3-3B es un Looped Transformer, una variante de transformer en la que los bloques se reutilizan en varios ciclos de cómputo, lo que permite aumentar la profundidad efectiva sin incrementar el número de parámetros. El modelo cuenta con 3B parámetros no de embedding y 4.169.800.704 parámetros totales según los metadatos del Hub. Se parte de Nanbeige4.2-3B como modelo base y se entrena mediante un pipeline de tres fases: SFT, destilación on-policy (OPD) y RL.

La innovación central es la OPD desde el profesor Nanbeige4.3-33B, situada entre SFT y RL. Consta de dos componentes. Primero, una curación de datos consciente de la capacidad: se trocean trayectorias multiturno en los límites de turno del asistente, se mezclan formatos de contexto thinking y non-thinking (Hybrid-Thinking Mixing) y se sobremuestrean casos de recuperación de errores (fallos de herramientas y bucles de repetición) junto con turnos estructurales críticos (planificación, resumen y finalización); un juez filtra el conjunto para retener historias donde el profesor destaca y el estudiante falla, cacheando las respuestas de referencia del profesor. Segundo, un objetivo OPD ponderado por recompensa: el estudiante genera una respuesta nueva por turno y aprende de dos señales acopladas, ventajas densas token a token de divergencia KL inversa respecto al profesor congelado de 33B, y pesos de respuesta normalizados por lote provenientes de un juicio por pares contra la referencia cacheada del profesor. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Programación y ingeniería de software: resolución de tareas de terminal, parcheo de repositorios y generación de código a nivel de proyecto.
- Uso de herramientas y function calling, con recuperación de errores de herramientas y de bucles de repetición.
- Comportamiento agéntico de largo horizonte: planificación, resumen, finalización y razonamiento multi-paso.
- Generalización entre distintos arneses de agente (CodeBuddy Code, DeepSeek Harness y Claude Code según la model card).
- Modo thinking y modo non-thinking conmutables mediante `enable_thinking`; el modo non-thinking prioriza baja latencia.
- Investigación profunda y tareas de oficina profesional.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Automatización de tareas de terminal y DevOps: el modelo resuelve tareas de Terminal-Bench 2.1 con 68,57 puntos, por lo que puede integrarse en flujos que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Agentes de parcheo de código en CI/CD: con 67,85 en SWE-bench Pro y 39,11 en NL2Repo, es adecuado para pipelines que reciben un issue, localizan el fallo en el repositorio y generan un parche verificable.
- Asistentes de programación locales: al caber en GPU de consumo en cuantizaciones de 4 bits y ofrecer modo non-thinking, sirve para autocompletado y refactorización en el puesto de trabajo sin depender de la nube.
- Agentes de investigación profunda: su rendimiento en tareas de investigación y su soporte de tool calling permiten encadenar búsquedas, lectura de documentos y síntesis de resultados en flujos multi-paso.
- Automatización de oficina profesional: la model card reporta ventajas en 19 benchmarks de trabajo profesional e investigación profunda en modo non-thinking, lo que lo hace apto para generación de informes, extracción estructurada y resúmenes de documentos.
- Orquestación de agentes con múltiples arneses: su generalización entre CodeBuddy Code, DeepSeek Harness y Claude Code permite desplegarlo como componente plug-and-play en distintos entornos de agente sin reentrenamiento.
- Atención conversacional multilingüe inglés-chino: útil para soporte y asistentes en entornos bilingües, aunque la longitud de contexto no está publicada y debe validarse antes de producción.

## Benchmarks y rendimiento

Resultados publicados en la model card (los valores en negrita son los mejores de cada fila; el subrayado, los segundos mejores):

| Benchmark | Nanbeige4.3-3B | LFM3 1.7B | MiniCPM5 2B | Spark X2.6-4B | Qwen3.5 9B | Ornith 1.5-9B | NeoHorse 1-9B | MiniCPM5 15B-A2.5B |
|---|---|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | 68,57 | 12,92 | 12,36 | 65,17 | 29,20 | 55,06 | 30,34 | 50,20 |
| Terminal-Bench 4.1 | 12,15 | 0,00 | 0,00 | 1,52 | 0,00 | 1,52 | 0,00 | 0,00 |
| SWE-Atlas-QnA | 41,10 | 2,42 | 0,81 | 20,16 | 8,06 | 20,60 | 6,45 | 19,35 |
| SWE-bench Pro | 67,85 | 17,37 | 19,70 | 54,30 | 33,80 | 47,50 | 33,24 | 45,55 |
| DeepSWE | 21,24 | 0,88 | 0,88 | 0,00 | 0,00 | 0,88 | 0,00 | 0,00 |
| NL2Repo | 39,11 | 9,66 | 16,04 | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card afirma que el modelo supera a todas las líneas base de 4B o menos en 41 benchmarks y que lidera de forma agregada a modelos de 9B y 15B. Los resultados completos de los 41 benchmarks, así como los de MMLU, HumanEval o GSM8K, no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 4.169.800.704 parámetros en FP16 requiere aproximadamente 8,4 GB de pesos, en 8 bits unos 4,2 GB y en 4 bits unos 2,1 GB, más el overhead de la caché KV y del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 4090 (24 GB) en FP16 y en GPUs de consumo de 8-12 GB en cuantización de 4 bits; para despliegue en servidor, A100 o H100 son opciones razonables, aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cuantizaciones de 4 y 8 bits; no confirmado por el autor.
- Opciones de despliegue: transformers con `custom_code` (requiere `trust_remote_code=True`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona un modo non-thinking para baja latencia, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (referencia) | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B | 4,17B totales (3B no embedding) | No disponible | Apache 2.0 | Terminal-Bench 2.1: 68,57; SWE-bench Pro: 67,85 | Hugging Face (OSMIA y Nanbeige) |
| Spark X2.6-4B | 4B | No disponible | No disponible | Terminal-Bench 2.1: 65,17; SWE-bench Pro: 54,30 | No disponible |
| Qwen3.5 9B | 9B | No disponible | No disponible | Terminal-Bench 2.1: 29,20; SWE-bench Pro: 33,80 | No disponible |
| MiniCPM5 15B-A2.5B | 15B (2,5B activos) | No disponible | No disponible | Terminal-Bench 2.1: 50,20; SWE-bench Pro: 45,55 | No disponible |

Las cifras de los modelos comparados proceden de la tabla de la model card de Nanbeige4.3-3B; no se han verificado de forma independiente y sus especificaciones de contexto y licencia no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con datos en inglés y chino, es previsible un sesgo hacia esos dominios culturales y lingüísticos.
- Riesgo de alucinación: no cuantificado por el autor; como todo LLM de 3B, puede generar contenido plausible pero incorrecto, especialmente en tareas de largo horizonte.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada, lo que impide planificar cargas de trabajo que dependan de ventanas largas. El soporte multilingüe se limita a inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo requiere `trust_remote_code` por su código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- Caveats para producción: el repositorio OSMIA/Nanbeige4.3-3B es una re-subida del original Nanbeige/Nanbeige4.3-3B y no está verificado por el autor original; para producción se recomienda usar el repositorio oficial. La model card está incompleta en la información disponible (corta en la tabla de benchmarks) y no documenta cuantizaciones ni requisitos de hardware. El modelo base es Nanbeige4.2-3B, por lo que hereda sus limitaciones.

## Enlaces

- Hugging Face (re-subida OSMIA): https://huggingface.co/OSMIA/Nanbeige4.3-3B
- Hugging Face (original Nanbeige): https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe técnico: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Discord: https://discord.gg/hKrYsatX9X
- Resultados de búsqueda web: no relevantes (corresponden a entidades homónimas sin relación con el modelo: osmia.fr, byosmia.com, osmia-journal-hymenoptera.com, Wikipedia sobre el género de abejas Osmia).
