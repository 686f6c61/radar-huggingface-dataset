# suryatmodulus/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por Nanbeige, construido sobre Nanbeige4.2-3B mediante un proceso de destilación on-policy (OPD) a partir del modelo mayor Nanbeige4.3-33B. Emplea una arquitectura de transformer con bucles (Looped Transformer) y cuenta con aproximadamente 3.000 millones de parámetros no de embedding, aunque el repositorio de safetensors declara 4.169.800.704 parámetros totales incluyendo embeddings. Está diseñado para cubrir programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento dentro de un tamaño muy reducido.

Su relevancia actual radica en que, según la model card, supera a todas las líneas base de hasta 4.000 millones de parámetros en 41 benchmarks y lidera el conjunto frente a modelos de 9B y 15B. Además, generaliza entre distintos arneses de agentes (CodeBuddy Code, DeepSeek Harness y Claude Code) y ofrece un modo sin razonamiento (non-thinking) de baja latencia que sigue superando a las líneas base de hasta 4B con razonamiento activado en 19 benchmarks de trabajo profesional e investigación profunda.

La licencia es Apache 2.0 y los idiomas declarados son inglés y chino. El modelo se distribuye en formato transformers con pesos safetensors y requiere código personalizado (custom_code) para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles), basada en Nanbeige4.2-3B |
| Parametros totales | 4.169.800.704 (safetensors); ~3B no de embedding segun la model card |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.2-3B y emplea una arquitectura Looped Transformer, en la que el bloque transformer se reutiliza en varios ciclos para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El entrenamiento incluye una etapa de destilación on-policy (OPD) situada entre el SFT y el RL, en la que el modelo de 33B actúa como profesor congelado. La OPD combina dos señales: ventajas densas a nivel de token mediante KL inversa respecto al profesor, y pesos de respuesta normalizados por lote obtenidos de una evaluación por pares contra las respuestas de referencia del profesor.

La curación de datos de la OPD segmenta trayectorias multiturno en los límites de turno del asistente, mezcla formatos de contexto con y sin razonamiento (Hybrid-Thinking Mixing) y sobremuestrea casos de recuperación de fallos (errores de herramienta y bucles de repetición) junto con turnos estructurales críticos como planificación, resumen y finalización. Un juez filtra el conjunto para conservar historiales donde el profesor rinde bien y el alumno aún falla. Tras la OPD se aplica un refinamiento por RL. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento activable y desactivable mediante el parámetro enable_thinking.
- Programación y resolución de tareas de código de largo horizonte (evaluado en DeepSWE y Terminal-Bench 4.1).
- Uso de herramientas (tool use) y ejecución en entornos de agentes.
- Razonamiento multi-paso y planificación de tareas agénticas prolongadas.
- Trabajo de oficina profesional e investigación profunda (evaluado en OfficeQA-Pro v2 y 19 benchmarks de trabajo profesional).
- Generalización entre distintos arneses de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Modo non-thinking de baja latencia para flujos locales responsivos.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en un IDE o CLI de agentes para tareas de edición y resolución de bugs en varios pasos, gracias a su entrenamiento en trayectorias de largo horizonte y su generalización entre arneses como Claude Code o CodeBuddy Code.
- Automatización de terminal y operaciones: con Terminal-Bench 4.1 como referencia, puede ejecutar secuencias de comandos encadenadas y recuperarse de errores de herramienta, lo que lo hace adecuado para agentes de administración de sistemas en entornos controlados.
- Agente de atención al cliente multi-turno: su modo non-thinking permite respuestas de baja latencia en conversaciones encadenadas, y su soporte de inglés y chino cubre mercados bilingües.
- Investigación profunda asistida: puede descomponer preguntas complejas y sintetizar información en flujos de varios pasos, adecuado para herramientas de research interno con presupuesto de cómputo reducido.
- Generación de código en pipelines de CI/CD: su tamaño de ~3B permite desplegarlo en infraestructura modesta para revisiones automáticas, generación de tests o parches sugeridos dentro de un pipeline.
- Trabajo de oficina profesional: redacción de documentos, resúmenes y tareas estructuradas de oficina, evaluadas en los benchmarks de trabajo profesional de la model card.
- Despliegue en hardware de consumo: al ser un modelo de ~3B, puede ejecutarse en GPU de gama alta para consumidores, lo que facilita prototipos locales de agentes sin depender de la nube.

## Benchmarks y rendimiento

La model card menciona resultados en 41 benchmarks (programación, uso de herramientas, trabajo de oficina, investigación profunda y razonamiento) y afirma que supera a todas las líneas base de hasta 4B y lidera frente a modelos de 9B y 15B. Sin embargo, la tabla de resultados está truncada en la información proporcionada y no incluye cifras numéricas concretas por benchmark.

No se han publicado resultados numéricos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~4.170 millones de parámetros, en fp16 se requieren aproximadamente 8,3 GB solo para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o A100/H100 son opciones holgadas en fp16; una RTX 3090 o 4080 también sería viable.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 12-24 GB según cuantización, aunque no hay cifras oficiales.
- Opciones de despliegue: transformers con custom_code (requisito declarado); no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card destaca un modo non-thinking de baja latencia, pero sin cifras.

## Comparativa con modelos similares

La model card compara el modelo con líneas base de hasta 4B y de 9B-15B, pero los nombres y cifras concretos no están disponibles en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B | ~4,17B totales (~3B no embedding) | no disponible | Apache 2.0 | Destilado de Nanbeige4.3-33B, modo thinking y non-thinking |
| Nanbeige4.2-3B | no disponible | no disponible | no disponible | Modelo base del que parte |
| Nanbeige4.3-33B | 33B (segun nombre) | no disponible | no disponible | Profesor usado en la OPD |

Comparativa detallada con alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos propios de esos corpus.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; la model card no reporta tasas de alucinación.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está validado. La longitud de contexto no se especifica.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Nanbeige4.2-3B y del profesor Nanbeige4.3-33B si se redistribuyen derivados.
- Requiere custom_code en transformers, lo que puede complicar el despliegue en frameworks de inferencia que no soporten código personalizado.
- El repositorio pertenece a un autor distinto (suryatmodulus) del desarrollador original (Nanbeige); es una publicación derivada con 0 descargas y 0 likes, por lo que su validación independiente es limitada.
- Los resultados de benchmarks están respaldados únicamente por la model card del autor; no hay verificación externa disponible.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/suryatmodulus/Nanbeige4.3-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
