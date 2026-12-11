# XHToken/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B es un modelo de lenguaje compacto de 4.447 millones de parametros (aproximadamente 4,4B) desarrollado por XHToken, disenado especificamente para despliegue en dispositivo (on-device) y flujos de trabajo con agentes. Se trata de la evolucion del Spark-X2.5-4B, del que conserva exactamente la misma arquitectura, logrando sus mejoras mediante un post-entrenamiento refinado que incide en codificacion, capacidades agenticas, contexto largo, multilingue y razonamiento. El modelo se distribuye bajo licencia Apache 2.0 y soporta ingles y chino.

La relevancia actual del modelo radica en su orientacion a tareas reales de agentes: uso complejo de herramientas, planificacion multi-paso e ingenieria de software, con un rendimiento que el autor situa al nivel de modelos de aproximadamente 9B de parametros. Incorpora un mecanismo de presupuesto de razonamiento configurable en tres niveles (ninguno, bajo, alto), lo que permite ajustar la calidad del razonamiento, la latencia y el coste de inferencia segun la aplicacion.

Esta ficha cubre la variante cuantizada en formato GGUF publicada en el repositorio XHToken/Spark-X2.6-4B-GGUF, que acumula mas de un millon de descargas y 337 likes, lo que indica una adopcion notable en el ecosistema de inferencia local (llama.cpp, Ollama y runtimes compatibles con la API de OpenAI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (misma arquitectura que Spark-X2.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.447.623.680 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; se mencionan Q4_K_M y Q5_K_M en las discusiones) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo mantiene la misma arquitectura que su predecesor Spark-X2.5-4B, sin cambios estructurales; las ganancias de capacidad provienen exclusivamente de un post-entrenamiento mejorado. No se especifica en la informacion disponible el tipo exacto de transformer, el numero de capas, la dimension oculta ni los mecanismos de atencion empleados. Tampoco se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica destacable es el presupuesto de razonamiento configurable en tres niveles (none, low, high), que se controla mediante `chat_template_kwargs.enable_thinking` y, en runtimes que lo soportan, mediante `thinking_budget_tokens` (llama.cpp b12556). El modelo utiliza etiquetas think para el razonamiento interno, y el presupuesto de generacion (`max_tokens` o `options.num_predict` en Ollama) cubre tanto el razonamiento como la respuesta final. No se indica en la informacion disponible si se emplearon RLHF, DPO u otras tecnicas de alineacion concretas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo de pensamiento controlable (ninguno, bajo, alto) mediante etiquetas think.
- Codificacion y tareas de ingenieria de software.
- Flujos agenticos: uso complejo de herramientas, planificacion multi-paso y verificacion dirigida.
- Extraccion estructurada de campos en formato JSON, recomendada con el pensamiento desactivado.
- Soporte de subagentes y flujos de trabajo por fases (extraccion masiva, verificacion dirigida, puerta de finalizacion).
- Capacidades matematicas y de conocimiento general (evaluadas en los benchmarks del autor).
- Compatibilidad con endpoints de la API de OpenAI (tag `endpoints_compatible`).
- Capacidades de contexto largo (segun las notas tecnicas del autor).

## Casos de uso

- Extraccion masiva de campos estructurados: con el pensamiento desactivado (`enable_thinking: false`), el modelo devuelve JSON directamente en pocos tokens (23 tokens generados en una prueba local citada), lo que lo hace adecuado para pipelines de extraccion de datos a gran escala donde la latencia y el coste importan.
- Verificacion dirigida de campos: enviando solo los campos marcados y su evidencia de origen, con un presupuesto de razonamiento bajo (16-64 tokens), el modelo valida datos extraidos antes de pasarlos a la siguiente fase del pipeline.
- Agentes de codificacion en local: sus mejoras en codificacion y uso de herramientas permiten integrarlo en asistentes de desarrollo que operan sin conexion o en entornos con requisitos de privacidad.
- Automatizacion de flujos con subagentes: el modelo soporta puertas de finalizacion (comprobacion de codigo de salida y validacion de artefactos), util para orquestar tareas multi-paso donde cada paso debe verificarse.
- Clasificacion y copia de identificadores: tareas de baja complejidad que se benefician del modo sin razonamiento para minimizar latencia y evitar respuestas vacias por agotamiento del presupuesto.
- Despliegue en dispositivo y edge computing: al ser un modelo de 4,4B en GGUF, puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, habilitando asistentes locales con privacidad de datos.
- Atencion al cliente multilingue (ingles/chino): conversaciones multi-turno en los dos idiomas soportados, con la salvedad de que no cubre castellano.

## Benchmarks y rendimiento

El autor publica una comparativa grafica de benchmarks (imagen `benchmark.svg`) frente a modelos on-device de tamano similar, en las categorias de agente, codigo, matematicas, general y conocimiento. Sin embargo, los valores numericos concretos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 4,4B en Q4_K_M se situa tipicamente en el rango de 3-4 GB, y en Q5_K_M algo por encima, aunque estos valores son estimaciones generales y no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: si, por su tamano de 4,4B en cuantizaciones GGUF; se han reportado pruebas en Ollama 0.40.19 y llama.cpp con Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp (incluido llama-server con API compatible con OpenAI), Ollama, y runtimes compatibles con endpoints. El modelo base usa transformers.
- Latencia y throughput: no disponibles. Se documentan problemas de agotamiento del presupuesto de generacion en modo pensamiento alto (por ejemplo, 9 de 10 turnos con contenido final vacio en una replica independiente con Q5_K_M a 1.024-2.048 tokens por turno, y un turno que alcanzo 6.000 tokens sin respuesta final en Q4_K_M/Ollama).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-4B | 4,4B | no disponible | Apache 2.0 | Modelo de esta ficha; orientado a agentes on-device |
| Spark-X2.5-4B | 4B (aproximado) | no disponible | no disponible | Predecesor con la misma arquitectura; menor rendimiento en codigo, agente y contexto largo |
| Modelos de ~9B | ~9B | no disponible | no disponible | El autor afirma igualar o superar a modelos de este tamano, sin datos numericos disponibles |

No se dispone de datos numericos de benchmarks para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de respuestas vacias con el pensamiento activado: el razonamiento puede consumir todo el presupuesto de generacion y dejar el contenido final vacio. El autor recomienda desactivar el pensamiento para extraccion directa y validar siempre la salida visible.
- Presupuesto de generacion compartido: `max_tokens` (o `options.num_predict` en Ollama) cubre razonamiento y respuesta final, lo que exige dimensionar el limite con margen.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Longitud de contexto no documentada en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el autor insiste en verificar la evidencia citada contra su fuente antes de dar una tarea por completada.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos cuantizados.
- En produccion, tratar salidas truncadas o vacias como resultados incompletos y validar el JSON antes de usarlo en pasos posteriores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante DSpark GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Guia de presupuesto de pensamiento: ./THINKING-BUDGET.md
- Problemas conocidos de subagentes: ./SUBAGENT-KNOWN-ISSUES.md
- FAQ de despliegue y pensamiento: ./FAQ.md
- Informe de campo de subagentes: https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/29
- Discusion GGUF #12: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/discussions/12
- Discusion 4B #70: https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/70
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
