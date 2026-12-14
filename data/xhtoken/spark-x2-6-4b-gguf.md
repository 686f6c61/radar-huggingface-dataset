# XHToken/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B es un modelo de lenguaje de 4.447 millones de parametros (4,4B) desarrollado por XHToken, orientado a tareas de agente y subagente en dispositivos locales ("on-device agents"). Esta ficha corresponde a la version cuantizada en GGUF del checkpoint base XHToken/Spark-X2.6-4B, publicada bajo licencia Apache 2.0 y con soporte para ingles y chino. El modelo emplea un transformer denso con modo de razonamiento configurable (thinking on/off/low) y esta disenado explicitamente para flujos de extraccion estructurada, verificacion de campos y orquestacion de subagentes.

La relevancia actual del modelo radica en su enfoque en la gestion del presupuesto de generacion: la model card dedica una parte sustancial a explicar como el razonamiento y la respuesta visible comparten el limite de tokens, y como un uso incorrecto del modo thinking puede producir respuestas finales vacias. Esto lo convierte en un caso de estudio practico para despliegues de agentes en produccion donde la fiabilidad del output estructurado es critica.

El repositorio GGUF acumula mas de un millon de descargas y 341 likes, lo que indica una adopcion considerable en la comunidad de inferencia local. El modelo base tiene 4.447.623.680 parametros segun los metadatos del Hub, y el repositorio GGUF ocupa 19,3 GB, lo que sugiere la presencia de multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica variante en la informacion disponible) |
| Parametros totales | 4.447.623.680 (4,4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no listados; el repo incluye Q4_K_M y Q5_K_M segun las discusiones citadas) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de identificarlo como un LLM transformer denso de 4,4B parametros. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable que si documenta la model card es el sistema de presupuesto de razonamiento ("thinking budget"): el modelo soporta modos thinking Off, Low y High, controlables mediante `chat_template_kwargs.enable_thinking` en llama.cpp y mediante `thinking_budget_tokens` en versiones recientes del runtime (llama.cpp b12556). El modelo esta disenado para que el razonamiento y la respuesta final compartan el limite de `max_tokens`, lo que exige dimensionar cuidadosamente el presupuesto de generacion. La model card incluye guias especificas (THINKING-BUDGET.md, SUBAGENT-KNOWN-ISSUES.md) con recomendaciones operativas derivadas de pruebas reales.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking configurable (Off, Low, High) y presupuesto de tokens de razonamiento independiente en runtimes compatibles.
- Extraccion estructurada de campos en formato JSON, con validacion de campos requeridos.
- Flujos de agente y subagente: extraccion masiva en primera ronda, verificacion dirigida en fases posteriores y puertas de completitud basadas en codigo de salida del validador.
- Verificacion de evidencia: el modelo puede citar registros fuente y comprobar artefactos guardados frente a su origen.
- Soporte de plantillas de chat y compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling nativo en la informacion disponible.

## Casos de uso

- Extraccion estructurada de datos: usar el modo thinking Off para convertir documentos o registros en JSON con campos definidos, dimensionando `max_tokens` al tamano esperado del output y validando el resultado con un parser. El modelo esta explicitamente disenado para esta tarea.
- Verificacion de campos flagged: enviar solo los campos dudosos junto con su evidencia fuente, con thinking Low y un presupuesto de razonamiento de 16 a 64 tokens, para confirmar o corregir valores extraidos.
- Orquestacion de subagentes: emplear el modelo como subagente dentro de un pipeline mayor, con una puerta de completitud que exija codigo de salida 0 del validador y comprobacion del artefacto guardado.
- Clasificacion y copia de identificadores: tareas de baja complejidad donde el modo thinking Off evita el consumo de presupuesto en razonamiento y devuelve resultados directos.
- Procesamiento local en dispositivos: al ser un modelo de 4,4B en GGUF, puede ejecutarse en hardware de consumo para tareas de agente offline o con requisitos de privacidad.
- Atencion al cliente y conversacion multi-turno en ingles o chino: el modelo soporta plantillas conversacionales, aunque la longitud de contexto no esta documentada, por lo que la gestion de historiales largos requiere verificacion previa.
- Automatizacion de pipelines de validacion: integrar el modelo como componente de extraccion y verificacion con validadores externos que comprueben la salida antes de aceptar el resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas. Los unicos datos de rendimiento observados son operativos: en la discusion GGUF #12, una replicacion independiente en llama.cpp sobre AtomicChat Q5_K_M devolvio contenido final vacio en 9 de 10 turnos con configuraciones de 1.024 o 2.048 tokens generados por turno; en la discusion 4B #70, una prueba con Q4_K_M y Ollama 0.40.19 alcanzo 6.000 tokens en un turno con thinking activado sin respuesta final; y en una prueba local con Q4_K_M y llama.cpp con limite de 64 tokens, el modo High agoto el presupuesto con razonamiento y salida vacia, mientras que el modo Off devolvio el JSON esperado en 23 tokens generados.

## Requisitos de hardware

- VRAM estimada: para un modelo de 4,4B parametros, las cuantizaciones GGUF de 4 bits requieren aproximadamente 2,5-3 GB de VRAM; las de 5 bits, alrededor de 3-3,5 GB; las de 8 bits, en torno a 4,5-5 GB. Estas cifras son estimaciones por tamano de parametros, no datos publicados en la informacion disponible.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090. Para despliegues en servidor, A100 o H100 son sobredimensionadas para este tamano, aunque permiten mayor paralelismo y throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6 GB o mas de VRAM usando cuantizaciones de 4 o 5 bits.
- Opciones de despliegue: llama.cpp (soporte documentado para `chat_template_kwargs` y `thinking_budget_tokens` en b12556), Ollama (limite de output via `options.num_predict`), y runtimes compatibles con endpoints OpenAI. El modelo base en safetensors es compatible con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los datos operativos de las discusiones indican que el modo thinking puede consumir miles de tokens antes de producir respuesta final, lo que afecta directamente a la latencia percibida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparacion cuantitativa fiable con alternativas. La siguiente tabla compara caracteristicas estructurales con modelos de tamano similar de la categoria de agentes en dispositivo, marcando los campos sin datos verificados.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B | 4,4B | No disponible | Apache 2.0 | GGUF, safetensors | Thinking budget configurable, enfoque en subagentes |
| Alternativas de 4B (generico) | ~4B | No disponible | Variable | GGUF, safetensors | No se dispone de comparacion de rendimiento verificada |

No se conocen modelos comparables con datos de rendimiento publicados en la informacion disponible para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Riesgo de respuesta final vacia: el razonamiento y la respuesta visible comparten el limite de generacion; con thinking activado y presupuestos ajustados, el modelo puede agotar `max_tokens` en razonamiento y devolver contenido vacio o truncado. La model card documenta este fallo en multiples configuraciones (9 de 10 turnos vacios en una replicacion con Q5_K_M).
- Repeticion de decisiones: en flujos de subagente, el razonamiento puede revisitar la misma decision de forma repetida; la guia recomienda detener el paso repetido y reintentar contra la evidencia concreta.
- Alucinacion de citas: la model card menciona que una replicacion detecto una cita no soportada y un valor extraido incorrecto, por lo que toda salida debe validarse contra la fuente.
- Idiomas limitados: solo ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para conversaciones multi-turno o documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones deben verificarse contra los terminos del autor; no se documentan restricciones adicionales.
- Caveat de produccion: la model card insiste en tratar cualquier parada por `length` o contenido vacio como resultado incompleto y en exigir validacion externa con codigo de salida 0 antes de aceptar el output.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante DSpark GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Guia de presupuesto de razonamiento: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md
- Problemas conocidos de subagentes: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/SUBAGENT-KNOWN-ISSUES.md
- FAQ: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/FAQ.md
- Discusion GGUF #12 (replicacion llama.cpp): https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/discussions/12
- Discusion 4B #70 (prueba Ollama): https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/70
- Informe de campo de subagentes: https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/29
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
