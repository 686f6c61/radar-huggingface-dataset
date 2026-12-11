# XHToken/Spark-X2.6-4B

## Resumen

Spark-X2.6-4B es un modelo de lenguaje compacto de 4.112 millones de parametros (~4B), desarrollado por XHToken, disenado especificamente para despliegue en dispositivo (on-device) y flujos de trabajo agenticos. Se trata de la evolucion del Spark-X2.5-4B y conserva exactamente la misma arquitectura que su predecesor, logrando sus mejoras de capacidad exclusivamente mediante un post-entrenamiento mas refinado. Esta orientado a tareas del mundo real que requieren uso de herramientas, planificacion multi-paso e ingenieria de software.

El modelo destaca por incorporar un presupuesto de razonamiento controlable con tres niveles (none, low, high), lo que permite a las aplicaciones equilibrar dinamicamente calidad de razonamiento, latencia y coste de inferencia. Segun la model card, alcanza rendimiento state-of-the-art entre modelos open source de tamano similar, igualando o superando a modelos de aproximadamente 9B parametros en varios benchmarks.

Es relevante ahora porque la tendencia hacia agentes locales y privacidad en el borde hace que modelos de ~4B con capacidades agenticas solidas sean un objetivo prioritario para desarrolladores. Su licencia Apache 2.0 y su soporte para ingles y chino lo posicionan como una opcion practica para integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Spark-X2.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona mejoras en long-context pero no cifra la ventana) |
| Tipos de cuantizacion | no disponible en la model card principal; existe repositorio GGUF (XHToken/Spark-X2.6-4B-GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La model card indica que Spark-X2.6-4B conserva exactamente la misma arquitectura que Spark-X2.5-4B, por lo que las ganancias de capacidad provienen unicamente de un post-entrenamiento mejorado. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas como RLHF o DPO. El modelo base es XHToken/Spark-X2.6-4B-Base, sobre el que se aplico el post-entrenamiento que da lugar a esta version final.

La innovacion tecnica mas destacable es el presupuesto de razonamiento configurable en tres niveles (none, low, high). Segun los datos de la model card, al pasar de high a low en Spark-X2.6-4B la puntuacion media cae 1,7 puntos mientras que la longitud media de salida se reduce un 22,0%, lo que permite ajustar el coste de generacion. El modelo requiere `trust_remote_code` (tag custom_code) y su model card advierte sobre el uso de etiquetas think y sobre el riesgo de que el razonamiento consuma el presupuesto de salida en tareas de extraccion corta.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con presupuesto controlable (none, low, high).
- Codigo y tareas de ingenieria de software.
- Flujos agenticos con uso complejo de herramientas (tool calling) y planificacion multi-paso.
- Capacidades de contexto largo (mencionadas como mejora, sin cifra publica).
- Matematicas y conocimiento general.
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking: false`.
- Ajuste de esfuerzo de razonamiento mediante `reasoning_effort: low` o high.

## Casos de uso

- Agentes de codigo en IDE: integrable en clientes como Cline sobre un servidor local llama.cpp, usando `--jinja --reasoning-effort low` para acciones cortas como leer un fichero y high para cambios multi-paso, verificando siempre el nombre y argumentos de la herramienta devuelta.
- Extraccion estructurada de datos: para IDs, etiquetas y campos JSON cortos conviene desactivar el razonamiento (`enable_thinking: false`) y validar el valor extraido, ya que el razonamiento comparte el presupuesto de salida con la respuesta final.
- Automatizacion de atencion al cliente en el dispositivo: conversaciones multi-turno en ingles o chino sin enviar datos a la nube, aprovechando su tamano reducido para despliegue local.
- Asistentes personales on-device: al caber en hardware de consumo, permite privacidad y baja latencia en aplicaciones de escritorio o moviles con runtime GGUF.
- Pipelines de CI/CD para revision de codigo: su soporte de tool calling permite integrarlo en flujos que invocan herramientas de build o test y razonan sobre los resultados.
- Planificacion multi-paso en agentes autonomos: con el nivel high por defecto para tareas complejas y reintento en high cuando low devuelve resultados incompletos.
- Procesamiento de documentos largos en chino o ingles: aprovechando sus mejoras en contexto largo para resumen o Q&A sobre textos extensos.

## Benchmarks y rendimiento

La model card referencia graficos de benchmarks (agent, code, math, general y knowledge) comparando con modelos on-device de tamano similar y con modelos de ~9B, pero los valores numericos no estan incluidos en la informacion textual proporcionada. Los unicos datos cuantitativos disponibles son los del ajuste de esfuerzo de razonamiento:

| Metrica (high a low) | Spark-X2.6-4B | Spark-X2.6-1.7B |
|---|---|---|
| Caida de puntuacion media | 1,7 puntos | 4,0 puntos |
| Reduccion de longitud media de salida | 22,0% | 37,3% |

No se han publicado resultados numericos detallados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~4,1B parametros, en FP16 requeriria aproximadamente 8-9 GB y en cuantizacion de 4 bits alrededor de 3 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU de consumo: si, dado su tamano; existe repositorio GGUF orientado a ejecucion local (la model card menciona ajustes para LM Studio).
- Opciones de despliegue: transformers (formato nativo), llama.cpp (servidor `llama-server` con `--jinja`), LM Studio; otras opciones como vLLM, Ollama o TGI no se confirman en la informacion disponible.
- Latencia y throughput: la model card afirma eficiencia de inferencia a la par o mejor que modelos on-device comparables (Qwen3.5-4B y Gemma-E4B), pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-4B | ~4,1B | no disponible | Apache 2.0 | Presupuesto de razonamiento configurable; eficiencia on-device segun el autor |
| Qwen3.5-4B | ~4B | no disponible | no disponible | Citado por el autor como referencia de eficiencia de inferencia |
| Gemma-E4B | ~4B (E4B) | no disponible | no disponible | Citado por el autor como referencia de eficiencia de inferencia |

La model card afirma que Spark-X2.6-4B iguala o supera a modelos de ~9B en varios benchmarks, pero no se aportan cifras numericas en la informacion disponible para verificar la comparacion.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion no cuantificado; la model card recomienda validar los valores extraidos antes de usarlos.
- En tareas de extraccion corta, el razonamiento puede consumir el presupuesto de salida y dejar la respuesta final vacia; se recomienda desactivar el razonamiento o usar low y comprobar que la respuesta esta presente.
- La longitud de contexto no se especifica publicamente, lo que dificulta planificar aplicaciones de contexto largo.
- Requiere `trust_remote_code` (custom_code), lo que implica ejecutar codigo del autor.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio GGUF y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- FAQ GGUF y ajustes de LM Studio: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/FAQ.md
- Wiki FAQ: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- Runtimes locales: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#local-runtimes
- Extraccion estructurada: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#structured-extraction-with-spark-x26-4b
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
