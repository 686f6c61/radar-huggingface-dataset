# oreriano/qwen3.5-9b-agent-rsi-round0

## Resumen

`oreriano/qwen3.5-9b-agent-rsi-round0` es un checkpoint experimental publicado por el usuario oreriano sobre el modelo base Qwen/Qwen3.5-9B, orientado a investigación en agentes de código dentro de un marco de mejora recursiva (recursive self-improvement). Forma parte de una serie por rondas (round0 a round3) en la que cada iteración empareja un checkpoint de modelo con un harness de agente distinto, evaluado sobre SWE-bench Verified. Este repositorio corresponde a la ronda 0, el punto de partida con el modelo original M0 emparejado con el harness H0.

El modelo conserva la arquitectura y los pesos del Qwen3.5-9B original: 9.653.104.368 parámetros, modalidad image-text-to-text (multimodal entrada de imagen y texto), ventana de contexto de 131.072 tokens y licencia Apache 2.0. Su interés radica en que documenta la línea base de un experimento de mejora iterativa de agentes, con trazas, hashes y emparejamientos verificables, lo que lo convierte en material de referencia para replicar experimentos de agentes de código.

No es un fine-tune nuevo en sentido estricto: la model card indica que es el checkpoint original de Qwen3.5-9B usado con Pi 1.4.0 (P0) y que el harness se distribuye por separado. Su relevancia práctica es, por tanto, metodológica y de reproducibilidad, no de mejora de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (tipo qwen3_5, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión completa o la del checkpoint original) |
| Idiomas soportados | No disponible en los metadatos del Hub; la model card no detalla la lista de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers, repo de 19,4 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva directamente de Qwen/Qwen3.5-9B, un modelo de la familia Qwen3.5 con pipeline image-text-to-text, es decir, capaz de procesar entradas de imagen y texto. La model card no aporta detalles adicionales sobre la arquitectura interna (número de capas, tipo de atención, mecanismos de visión), ni sobre el corpus de entrenamiento del modelo base. En el contexto de los experimentos de agentes, el modelo se sirvió con el alias `Qwen/Qwen3.5-9B`, longitud de contexto de 131.072 tokens, máximo de 32.768 tokens nuevos, modo de razonamiento "high", temperatura 1.0, top_p 0.95 y presence_penalty 1.5, usando SGLang con parsing de razonamiento qwen3, parsing de herramientas qwen3_coder y backend de atención Triton.

El componente diferencial de este repositorio no es el entrenamiento del modelo, sino el emparejamiento con el harness de agente Pi H0. La serie documenta rondas sucesivas (M0+H0, A+H1, B+H2, C+H3) y publica enlaces a la ronda 1, 2 y 3. Como evidencia, la model card menciona que en la comparación interna de 42 tareas con el mismo H1 entre la ronda 0 y la ronda 1, M0+H1 obtuvo 17/42 frente a 24/42 de A+H1; se aclara explícitamente que los resultados posteriores de evolution400 son comparaciones de adaptación o históricas y no resultados independientes en hold-out, y que no se reclama ninguna ganancia final en el test protegido de 100 tareas. De las 400 tareas completas, diez resultados siguen siendo desconocidos.

## Capacidades

- Generación de texto y razonamiento en modo "thinking high" (la model card menciona parsing de razonamiento qwen3).
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, con parsing de herramientas qwen3_coder en el perfil de servicio capturado.
- Uso como agente de código en tareas de resolución de incidencias tipo SWE-bench Verified, ejecutando múltiples pasos con un harness externo (Pi H0).
- Conversación multi-turno (etiqueta conversational) y endpoints compatibles (endpoints_compatible).
- Capacidades multilingües: la model card no las detalla; no disponible.
- Capacidades especiales: el checkpoint forma parte de un entorno experimental de mejora recursiva (recursive self-improvement) con emparejamiento verificable por checksums.

## Casos de uso

- Replicación de experimentos de agentes de código: descargar el checkpoint con la revisión `model-round0` y el harness H0 en un directorio limpio, verificar los pesos con `sha256sum -c files.sha256` y reproducir la línea base de la ronda 0 sobre SWE-bench Verified.
- Línea base en estudios de mejora recursiva: servir el modelo con nombre `Qwen/Qwen3.5-9B` y comparar su rendimiento con los checkpoints de rondas posteriores (A, B, C) bajo el mismo harness, usando la tabla de versiones de la model card como referencia.
- Agente de resolución de incidencias en repositorios de software: el modelo, con contexto de 131.072 tokens y tool calling, puede explorar código, editar ficheros y ejecutar pruebas dentro del harness de Pi, siempre que se instale el runtime por separado.
- Servicio de inferencia multimodal en producción experimental: el checkpoint es compatible con runtimes de la familia Qwen3.5 y con SGLang, por lo que puede desplegarse con parsing de razonamiento y herramientas para prototipos de asistentes que combinen imagen y texto.
- Evaluación de harnesses de agentes: al mantener los pesos sin cambios respecto al modelo base, permite aislar el efecto del harness (H0 frente a H1/H2/H3) en estudios controlados.
- Auditoría de reproducibilidad: los ficheros `agent.json`, `provenance.json` y los checksums permiten auditar qué pesos y qué runtime se usaron exactamente en cada ronda, útil en trabajos de investigación que requieran trazabilidad.
- Pruebas de integración con endpoints compatibles: la etiqueta `endpoints_compatible` facilita servir el modelo tras una API equivalente a la de OpenAI para prototipos de agentes con function calling.

## Benchmarks y rendimiento

La única evidencia numérica publicada en la model card es la comparación interna de 42 tareas con el mismo harness H1 entre las rondas 0 y 1. No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Evaluación | Modelo y harness | Resultado | Notas |
|---|---|---|---|
| SWE-bench Verified, comparación interna 42 tareas (H1) | M0 + H1 (ronda 0) | 17/42 | Comparación interna; no es hold-out independiente |
| SWE-bench Verified, comparación interna 42 tareas (H1) | A + H1 (ronda 1) | 24/42 | Comparación interna; no es hold-out independiente |
| SWE-bench Verified, full 400 tareas | Rondas 0-3 | Parcial | Diez resultados seguían siendo desconocidos según la model card |
| SWE-bench Verified, test protegido de 100 tareas | Rondas 0-3 | No se reclama ganancia final | Resultados posteriores tratados como históricos o de adaptación |

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.653.104.368 parámetros, en precisión de 16 bits se requieren aproximadamente 19,3 GB solo para pesos, más memoria para la caché KV sobre una ventana de hasta 131.072 tokens; en cuantizaciones de 8 bits rondaría los 10 GB y en 4 bits unos 5-6 GB, aunque el repositorio no distribuye versiones cuantizadas.
- GPU recomendadas: no se especifican en la información disponible; el perfil de servicio capturado usó SGLang con paralelismo tensorial según el hardware asignado, lo que sugiere GPUs de datacenter (A100, H100 u similares) para contexto completo. Para contexto reducido, una RTX 4090 de 24 GB puede albergar los pesos en 16 bits con poco margen, y con cuantización en 8 o 4 bits cabría en GPUs consumer de 16 a 24 GB.
- Cabe en GPU consumer: sí, con cuantización a 8 o 4 bits y contexto moderado; en 16 bits solo en GPUs de 24 GB o más con ventana de contexto reducida.
- Opciones de despliegue: el perfil capturado usa SGLang con parsing de razonamiento qwen3, parsing de herramientas qwen3_coder y backend de atención Triton; la model card indica que debe servirse con un runtime compatible con Qwen3.5, sin mencionar vLLM, llama.cpp, Ollama ni TGI de forma explícita. El repositorio es compatible con transformers y con endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-agent-rsi-round0 (este) | 9,65 B | 131.072 tokens | Sí (image-text-to-text) | Apache 2.0 | Checkpoint experimental de agente emparejado con harness H0; 59 descargas |
| Qwen/Qwen3.5-9B | No disponible en la información | 131.072 tokens (según perfil de servicio del checkpoint) | Sí | Apache 2.0 | Modelo base; los pesos de este repositorio proceden de él |
| oreriano/qwen3.5-9b-agent-rsi-round1 (A) | No disponible | No disponible | No disponible | Apache 2.0 (según la serie) | Ronda 1 de la serie; 24/42 en la comparación interna de 42 tareas con H1 |
| oreriano/qwen3.5-9b-agent-rsi-round2 (B) y round3 (C) | No disponible | No disponible | No disponible | No disponible | Rondas posteriores de la serie; resultados no detallados en la información |

No se dispone de datos para comparar este checkpoint con alternativas de otros autores de la misma categoría (agentes de código de ~9 B). La comparación más directa es con las otras rondas de la propia serie, cuyo rendimiento relativo solo se conoce parcialmente a través de la comparación interna de 42 tareas.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación, no un modelo afinado para producción; la model card lo describe como sistemas experimentales de investigación de agentes de código.
- Los resultados de las rondas posteriores (evolution400) son comparaciones de adaptación o históricas y no resultados independientes en hold-out; no se reclama ninguna ganancia en el test protegido de 100 tareas, y diez resultados de las 400 tareas completas siguen siendo desconocidos.
- Las trazas históricas registran Pi 1.4.0, pero los binarios y dependencias exactos de Node no se atestiguaron de forma independiente; solo el runtime separado del harness tiene hashes propios.
- La model card no informa de sesgos, riesgo de alucinación ni cobertura de idiomas; no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el runtime de Pi se distribuye por separado y conserva sus propios avisos de dependencias de terceros, que deben respetarse.
- El harness H0 es obligatorio para reproducir el comportamiento de agente descrito; el modelo por sí solo no incorpora ese comportamiento.
- Con 131.072 tokens de contexto, la memoria de la caché KV puede ser un cuello de botella importante en hardware consumer.
- No se distribuyen pesos cuantizados (GGUF o similares); quien necesite desplegarlo en GPUs pequeñas debe cuantizarlo por su cuenta, sin datos publicados de calidad tras la cuantización.

## Enlaces

- Repositorio del modelo: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0
- Revisión del checkpoint round0: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/tree/model-round0
- Release combinado original: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/tree/f8ee597c941c560a79f531fd838c7dc9fba25eb4
- Repositorio del harness Pi: https://huggingface.co/oreriano/agent-rsi-harnesses
- Guía del harness round 0: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-0/README.md
- Ficheros del harness round 0: https://huggingface.co/oreriano/agent-rsi-harnesses/tree/main/swe-bench-verified/round-0
- Checkpoint round 1 (A): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1/tree/model-round1
- Checkpoint round 2 (B): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2/tree/model-round2
- Checkpoint round 3 (C): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3/tree/model-round3
- Guía del harness round 1: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-1/README.md
- Guía del harness round 2: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-2/README.md
- Guía del harness round 3: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-3/README.md
- Extensión H1 del harness: https://huggingface.co/oreriano/agent-rsi-harnesses/resolve/main/swe-bench-verified/round-1/harness/H1.mjs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fichero agent.json (emparejamiento y checksums): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/blob/main/agent.json
- Fichero provenance.json: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/blob/main/provenance.json
- Model card upstream: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/blob/main/docs/UPSTREAM_MODEL_CARD.md
- Licencia Apache 2.0: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/blob/main/LICENSE
