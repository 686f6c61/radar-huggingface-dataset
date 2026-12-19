# therealwayan/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por el equipo Nanbeige, construido sobre Nanbeige4.2-3B y publicado en Hugging Face bajo el identificador `therealwayan/Nanbeige4.3-3B`. Emplea una arquitectura Looped Transformer con 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los metadatos del Hub) y está orientado a tareas de programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento.

Su relevancia radica en que, según la model card, supera a todas las líneas base de hasta 4B parámetros en 41 benchmarks y lidera el conjunto frente a modelos de 9B y 15B. El entrenamiento combina destilación on-policy (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL, junto con un modo non-thinking de baja latencia para flujos locales. Soporta inglés y chino, y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer |
| Parámetros totales | 4.169.800.704 (3B no de embedding) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Looped Transformer, una variante de transformer en la que ciertos bloques se aplican de forma iterativa, lo que permite aumentar la profundidad efectiva sin incrementar el número de parámetros. Cuenta con 3.000 millones de parámetros no de embedding y 4.169.800.704 parámetros totales según los metadatos del Hub. El repositorio ocupa 8,4 GB.

El entrenamiento parte de Nanbeige4.2-3B e incorpora una etapa de destilación on-policy (OPD) desde el modelo profesor Nanbeige4.3-33B, situada entre SFT y RL. La OPD combina dos componentes: una curación de datos consciente de capacidades, que fragmenta trayectorias multiturno en fronteras de turno del asistente, mezcla formatos de contexto con y sin razonamiento (Hybrid-Thinking Mixing) y sobremuestrea casos de recuperación de errores (fallos de herramientas y bucles de repetición) junto con turnos estructurales críticos como planificación, resumen y finalización; y un objetivo OPD ponderado por recompensa, que combina ventajas densas de reverse-KL a nivel de token procedentes del profesor congelado de 33B con pesos de respuesta normalizados por lote obtenidos de juicios por pares frente a la referencia cacheada del profesor. Esta etapa proporciona una inicialización sólida para el RL posterior.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y resolución de problemas de largo horizonte.
- Programación y tareas de ingeniería de software (benchmarks DeepSWE y Terminal-Bench 4.1).
- Uso de herramientas (tool calling) y comportamiento agéntico multiturno.
- Trabajo de oficina profesional (OfficeQA-Pro v2).
- Investigación profunda (deep research).
- Modo de razonamiento conmutable: thinking habilitado o deshabilitado mediante `enable_thinking=False`, con un modo non-thinking rápido y de baja latencia.
- Generalización entre distintos arneses de agentes (CodeBuddy Code, DeepSeek Harness y Claude Code).
- Recuperación de errores en trayectorias agénticas, con entrenamiento específico en fallos de herramientas y bucles de repetición.

## Casos de uso

- Agentes de programación locales: el modelo puede integrarse en entornos como Claude Code o CodeBuddy Code para resolver tareas de edición de código y terminal de extremo a extremo, gracias a su entrenamiento específico en DeepSWE y Terminal-Bench 4.1 y a su generalización entre arneses.
- Automatización de flujos con uso de herramientas: soporta tool calling y trayectorias multiturno, por lo que puede orquestar llamadas a APIs y recuperarse de errores de herramienta en pipelines de automatización.
- Atención al cliente y asistentes conversacionales en inglés o chino: el modo non-thinking permite respuestas de baja latencia en despliegues locales, adecuado para interacciones en tiempo real.
- Investigación y síntesis documental: sus capacidades de deep research y su rendimiento en benchmarks de investigación profunda lo hacen apto para resumir y razonar sobre documentación extensa.
- Tareas de oficina profesional: según la model card, mantiene buen rendimiento en 19 benchmarks de trabajo profesional e investigación profunda incluso con el razonamiento desactivado.
- Despliegue en entornos con recursos limitados: con 3B parámetros no de embedding, es viable en GPU de consumo para prototipado y ejecución local de agentes.
- Evaluación de pipelines agénticos: su comportamiento consistente entre arneses lo convierte en candidato para pruebas comparativas de harness de agentes.

## Benchmarks y rendimiento

La model card menciona resultados sobre 41 benchmarks que abarcan programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento, así como los benchmarks DeepSWE, Terminal-Bench 4.1 y OfficeQA-Pro v2. Sin embargo, las cifras concretas no están disponibles en la información proporcionada.

| Benchmark | Nanbeige4.3-3B | Líneas base ≤4B | Líneas base 9B–15B |
|---|---|---|---|
| Conjunto de 41 benchmarks | Mejor que todas las ≤4B y líder global frente a 9B–15B (cifras no disponibles) | no disponible | no disponible |
| DeepSWE | no disponible | no disponible | no disponible |
| Terminal-Bench 4.1 | no disponible | no disponible | no disponible |
| OfficeQA-Pro v2 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.169.800.704 parámetros totales, en FP16 se situaría en torno a 8,3 GB de pesos, y en cuantizaciones de 8 bits o 4 bits aproximadamente la mitad o un cuarto, aunque estos valores son estimaciones y no figuran en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; por tamaño de parámetros sería plausible en tarjetas con 8–16 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: el modelo usa la librería `transformers` con `custom_code` y pesos en `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card destaca un modo non-thinking rápido para flujos locales, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B | 4.169.800.704 totales (3B no embedding) | no disponible | Supera a ≤4B y lidera frente a 9B–15B según la model card | Apache 2.0 | Hugging Face |
| Nanbeige4.2-3B | no disponible | no disponible | Modelo base del que deriva | no disponible | Hugging Face |
| Nanbeige4.3-33B | 33B (según nombre) | no disponible | Modelo profesor en la destilación OPD | no disponible | Hugging Face |

No se dispone de datos detallados de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como modelo de lenguaje generativo, es un riesgo inherente, pero no se documenta en la información proporcionada.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; la longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; conviene revisar las obligaciones de la licencia en producción.
- Caveats para producción: el modelo requiere `custom_code` en `transformers`, lo que implica confiar en código personalizado del repositorio; el número de descargas y likes es 0 en el momento de la consulta, lo que sugiere una publicación reciente o poco validada por la comunidad; no hay datos de cuantización ni de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/therealwayan/Nanbeige4.3-3B
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Modelo base Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe técnico: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
