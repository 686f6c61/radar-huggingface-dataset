# OSMIA/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por OSMIA (organización ligada al ecosistema Nanbeige), construido sobre Nanbeige4.2-3B mediante ajuste fino y destilación. Emplea una arquitectura Looped Transformer con aproximadamente 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los metadatos del Hub) y está orientado a tareas de agente: uso de herramientas, programación, trabajo de oficina profesional, investigación profunda y razonamiento.

Su relevancia radica en que, según la model card, supera a todas las líneas base de 4B o menos en 41 benchmarks y toma la delantera global frente a modelos de 9B y 15B, gracias a una etapa de destilación on-policy (OPD) desde el modelo profesor Nanbeige4.3-33B. Además, incorpora un modo "non-thinking" de baja latencia para flujos de trabajo locales, y generaliza entre distintos arneses de agente (CodeBuddy Code, DeepSeek Harness y Claude Code). La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer |
| Parametros totales | 4.169.800.704 (metadatos del Hub); ~3B no de embedding según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Looped Transformer, una variante de transformer en la que ciertos bloques se reutilizan iterativamente, lo que permite aumentar la profundidad efectiva sin incrementar el número de parámetros. El modelo parte de Nanbeige4.2-3B y se entrena en varias etapas: SFT, seguida de una etapa de destilación on-policy (OPD) desde Nanbeige4.3-33B y, posteriormente, refinamiento mediante RL.

La OPD introduce dos componentes: una curación de datos consciente de capacidades, que segmenta trayectorias multiturno en los límites de turno del asistente, mezcla formatos de contexto con y sin razonamiento (*Hybrid-Thinking Mixing*) y sobremuestrea casos de recuperación de errores (fallos de herramientas y bucles de repetición) junto con turnos estructurales críticos (planificación, resumen y finalización), filtrando después con un juez para conservar historias donde el profesor destaca y el estudiante falla; y un objetivo OPD ponderado por recompensa, que combina ventajas densas de reverse-KL a nivel de token respecto al profesor congelado de 33B con pesos de respuesta normalizados por lote obtenidos de una evaluación por pares contra la referencia del profesor. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Programación y resolución de tareas de código, incluyendo tareas de largo horizonte (el modelo cita DeepSWE y Terminal-Bench 4.1).
- Uso de herramientas (*tool use*) y comportamiento agéntico multiturno.
- Trabajo de oficina profesional e investigación profunda (cita OfficeQA-Pro v2).
- Modo de razonamiento activable o desactivable: con `enable_thinking=False` funciona en modo "non-thinking" de baja latencia, y aun así supera en media a líneas base de 4B o menos con razonamiento activado en 19 benchmarks locales de trabajo profesional e investigación profunda.
- Generalización entre arneses de agente: CodeBuddy Code, DeepSeek Harness y Claude Code.
- Recuperación de errores de herramientas y bucles de repetición, reforzada explícitamente durante el entrenamiento.
- Capacidades de visión y audio: no disponibles.

## Casos de uso

- Agente local de programación: el modelo puede integrarse en arneses como Claude Code o CodeBuddy Code para resolver tareas de edición de código y terminal de varios pasos, gracias a su entrenamiento en trayectorias multiturno y a su recuperación de errores de herramientas.
- Automatización de tareas de oficina: generación y revisión de documentos, hojas de cálculo y flujos administrativos en inglés y chino, aprovechando el modo non-thinking para respuestas rápidas en entornos de escritorio.
- Investigación profunda asistida: resúmenes y síntesis de fuentes con planificación y finalización estructuradas, capacidades reforzadas durante la curación de datos de la OPD.
- Ejecución de pipelines de CI/CD con uso de herramientas: el soporte de tool calling permite invocar comandos y APIs desde un agente que corrige sus propios fallos ante errores de herramienta.
- Despliegue en portátiles o estaciones de trabajo sin GPU de datacenter: al tener ~3B parámetros no de embedding y un modo de baja latencia, es adecuado para asistentes locales con requisitos de privacidad.
- Chat multi-turno bilingüe (inglés/chino) para atención al cliente o soporte técnico, con contexto gestionado por el arnés de agente.
- Evaluación de agentes en entornos simulados: por su generalización entre arneses, sirve como modelo de referencia pequeño para comparar configuraciones de agente.

## Benchmarks y rendimiento

La model card afirma que el modelo supera a todas las líneas base de 4B o menos en 41 benchmarks y que toma la delantera global frente a modelos de 9B y 15B, con resultados destacados en DeepSWE, Terminal-Bench 4.1 y OfficeQA-Pro v2, y primer puesto en todas las combinaciones benchmark–arnés evaluadas (CodeBuddy Code, DeepSeek Harness, Claude Code). Sin embargo, en la información proporcionada no se incluyen las tablas numéricas de resultados.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.169.800.704 parámetros totales, en FP16 se requieren aproximadamente 8,3 GB solo para pesos, y en cuantización de 8 bits unos 4,2 GB, más memoria para el contexto y el estado de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño (~3B no de embedding), es previsible que quepa en GPU de consumo de 8–16 GB en cuantizaciones reducidas, aunque la model card no lo confirma.
- Opciones de despliegue: la librería declarada es transformers con `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card solo indica que el modo non-thinking ofrece baja latencia para flujos locales.

## Comparativa con modelos similares

La model card compara el modelo con líneas base de 4B o menos y con modelos de 9B y 15B, pero no se proporcionan los nombres ni las cifras concretas de esos modelos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B | 4,17B totales (~3B no de embedding) | no disponible | Supera a ≤4B en 41 benchmarks y lidera frente a 9B–15B según la model card | Apache 2.0 | Hugging Face (OSMIA/Nanbeige4.3-3B) |
| Nanbeige4.2-3B | no disponible | no disponible | Modelo base del que parte | no disponible | Hugging Face (Nanbeige/Nanbeige4.2-3B) |
| Nanbeige4.3-33B | no disponible | no disponible | Modelo profesor en la OPD | no disponible | Hugging Face (Nanbeige/Nanbeige4.3-33B) |

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no se especifica, lo que impide planificar despliegues con ventanas largas sin verificar la configuración del modelo.
- Riesgo de alucinación: no se documentan tasas ni mitigaciones específicas en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del código personalizado (`custom_code`) incluido en el repositorio.
- Dependencia de `custom_code`: requiere `trust_remote_code` en transformers, lo que implica ejecutar código del autor y revisarlo antes de usarlo en producción.
- Arneses de agente: el rendimiento puede variar según el arnés; la model card reporta generalización entre tres arneses concretos, pero no se han probado otros.
- Datos de benchmarks sin cifras públicas en la información disponible: las afirmaciones de superioridad no pueden verificarse numéricamente con los datos proporcionados.
- Fecha de creación del repositorio (2026-12-18) y 0 descargas/0 likes en el momento de la consulta: el modelo es muy reciente y carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/Nanbeige4.3-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe técnico: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
