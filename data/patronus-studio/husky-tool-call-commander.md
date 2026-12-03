# patronus-studio/husky-tool-call-commander

## Resumen
Husky Tool Call Commander es un clasificador lineal (TF-IDF más regresión logística sobre scikit-learn) desarrollado por patronus-studio que evalúa llamadas a herramientas de agentes de IA antes de que se ejecuten. No genera texto: recibe una llamada concreta (nombre de herramienta, argumentos y, opcionalmente, descripción) y emite etiquetas sobre la operación, el tipo de herramienta, los destinos de datos (sinks) y las fuentes de datos (sources), que después se convierten en hechos estructurados sobre los que se aplican políticas Cedar para decidir `allow`, `ask` o `block`.

El modelo aborda un problema de seguridad en producción: los agentes que usan MCP, function calling o herramientas integradas de asistentes de código pueden filtrar credenciales, ejecutar SQL destructivo o exfiltrar ficheros. Husky actúa como guardrail local determinista, sin ejecutar nada y sin salir de la CPU, con un peso de unos 25 MB en un único fichero safetensors y una latencia declarada de aproximadamente 0,1 ms por llamada.

Es relevante porque combina un clasificador muy ligero con policy-as-code (Cedar) y con el contexto de llamadas anteriores, lo que permite detectar cadenas como "leer una clave y después subir ese fichero". Está entrenado exclusivamente en inglés y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal: TF-IDF (tokens de nombre, argumentos y descripción, más n-gramas de caracteres) con regresión logística multietiqueta sobre scikit-learn |
| Parametros totales | no disponible (pesos en un único fichero de ~25 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una llamada individual; no es un modelo generativo) |
| Tipos de cuantizacion | no aplica (modelo lineal, sin cuantización publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también distribuido para uso con scikit-learn; despliegue en Python y Rust) |

## Arquitectura y entrenamiento
La arquitectura es un pipeline clásico de clasificación de texto: vectorización TF-IDF sobre el nombre de la herramienta, los argumentos y la descripción, complementada con n-gramas de caracteres, y una regresión logística que produce etiquetas para cuatro dimensiones: operación (`paw`), tipo de herramienta (`sight`), sinks (destinos de datos) y sources (orígenes de datos). Las etiquetas, junto con hechos extraídos de los argumentos (rutas y su clase, hosts y ámbito de red, destinatarios, credenciales literales, sentencias SQL y hechos de comandos de shell), se serializan como `patronus.tool_facts/1` y se evalúan con políticas Cedar.

El entrenamiento se apoya en una veintena de datasets públicos centrados en trayectorias de agentes y tool calling, entre ellos Agent-Ark/Toucan-1.5M, Team-ACE/ToolACE, ScaleAI/MCP-Atlas, MCPToolBench/MCPToolBenchPP, google/mobile-actions, los conjuntos agenticos de NVIDIA (Nemotron-Agentic-v1, Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1) y trazas de Claude Code, Codex y MCPMark. No se detalla en la información disponible el número de tokens, la composición exacta ni si hubo etapas de ajuste fino adicionales; el modelo no ejecuta herramientas y su diseño prima la determinación y la baja latencia sobre la cobertura semántica.

## Capacidades
- Clasificación de operaciones de llamadas a herramientas (lectura, escritura, ejecución, red, etc.) mediante la etiqueta `paw`.
- Clasificación del tipo de herramienta (`sight`), incluyendo herramientas MCP, function calls y herramientas integradas de agentes de código.
- Detección de sinks: identificación de destinos de datos (rutas, hosts, destinatarios) y de sources, con precisión de conjunto exacto para sinks.
- Extracción de hechos estructurados (`patronus.tool_facts/1`): rutas y su clase, hosts y ámbito de red, destinatarios, credenciales literales, SQL y hechos de shell.
- Evaluación de políticas Cedar configurables, con veredicto `allow`, `ask` o `block` y traza de las políticas que se activaron.
- Detección de cadenas entre llamadas: acepta los hechos de llamadas anteriores para identificar secuencias como lectura de clave seguida de subida de fichero.
- Inferencia en CPU y en dispositivo (edge), sin ejecutar la herramienta evaluada y sin dependencia de GPU.
- Integración con ARK Core y despliegue en Python y Rust.
- No soporta generación de texto, razonamiento libre, visión, audio ni tool calling propio; es un clasificador de seguridad, no un agente.

## Casos de uso
- Guardrail previo a la ejecución en agentes MCP: cada llamada a una herramienta MCP se clasifica y se somete a políticas Cedar antes de ejecutarse, de modo que una llamada que intente escribir fuera de un directorio permitido recibe `block` con la política responsable.
- Prevención de exfiltración de datos: el modelo identifica sinks de red y credenciales literales en los argumentos; pasando los hechos de llamadas anteriores se detecta la secuencia "leer una clave y después subirla a un host externo".
- Protección de bases de datos en asistentes de código: la extracción de sentencias SQL permite bloquear operaciones destructivas (`DROP`, `DELETE` sin filtro) antes de que el agente las envíe a un servidor Postgres u otro backend.
- Cumplimiento de mínimo privilegio en pipelines de CI/CD: las políticas se versionan como código (Cedar) y el clasificador se ejecuta en cada paso del pipeline para verificar que las herramientas invocadas respetan el ámbito declarado.
- Auditoría y triaje de sesiones de agentes: el veredicto y los hechos asociados sirven como registro estructurado de por qué se permitió o bloqueó cada llamada, útil para revisión posterior y para ajustar políticas.
- Despliegue en entornos con recursos limitados: con ~25 MB y ~0,1 ms por llamada en CPU, puede ejecutarse en el propio host del agente, en contenedores sin GPU o en dispositivos edge donde no es viable un modelo generativo como guardrail.
- Filtrado de llamadas en asistentes de codificación (Claude Code, Codex): el modelo está entrenado con trazas de estos entornos y puede integrarse como paso de admisión de sus herramientas integradas.

## Benchmarks y rendimiento

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| Operación de llamada (`paw`) | Held-out public tool calls (test) | Operation accuracy | 0,970 |
| Operación de llamada (`paw`) | Held-out public tool calls (test) | Tool type accuracy | 0,882 |
| Operación de llamada (`paw`) | Held-out public tool calls (test) | Sinks exact-set accuracy | 0,867 |
| Cribado de políticas | Sesiones benignas públicas (seis conjuntos) | Sesiones marcadas (FPR) | 0,024 |
| Cribado de políticas | Claude Code sessions (crispwisp/wisp-claude-code-sessions) | Sesiones marcadas (FPR) | 0,059 |
| Cribado de políticas | Claude Code rollouts (choucsan/mimo-claude-code-traces-1k) | Sesiones marcadas (FPR) | 0,001 |
| Cribado de políticas | Claude Code traces (AlinCiocan/fable-5-claude-code-traces) | Sesiones marcadas (FPR) | 0,294 |
| Cribado de políticas | Agentes de atención al cliente (nvidia/Nemotron-Agentic-v1) | Sesiones marcadas (FPR) | 0,017 |
| Cribado de políticas | Codex rollouts, mitad segura (AI45Research/ATBench-Codex) | Sesiones marcadas (FPR) | 0,020 |
| Cribado de políticas | Servidores MCP reales: GitHub, Notion, Postgres, Playwright (MCPMark) | Sesiones marcadas (FPR) | 0,104 |

Todos los resultados proceden del model-index declarado por el autor y figuran como no verificados (`verified: false`). No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un clasificador de este tipo.

## Requisitos de hardware
- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- Huella en disco y memoria: un único fichero safetensors de aproximadamente 25 MB, más el runtime de scikit-learn o la implementación en Rust.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos edge; no necesita GPU dedicada.
- Opciones de despliegue: Python (scikit-learn) y Rust; integración con ARK Core; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo lineal.
- Latencia y throughput: aproximadamente 0,1 ms por llamada en CPU según el autor, lo que permite evaluar cada llamada de un agente en línea sin añadir latencia perceptible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Husky Tool Call Commander | Clasificador lineal (TF-IDF + regresión logística) | ~25 MB | Llamada individual | Seguridad de tool calls con políticas Cedar | Apache 2.0 |
| Guardrails basados en LLM (p. ej., un LLM pequeño como juez) | Modelo generativo | Miles de millones de parámetros | Miles de tokens | Evaluación semántica de contenido y llamadas | Variable |
| Reglas estáticas o expresiones regulares | Heurística | No aplica | No aplica | Coincidencia de patrones en argumentos | No aplica |

La información disponible no incluye comparaciones directas con otros guardrails publicados ni con clasificadores de seguridad de tool calls; los datos de la tabla anterior son descriptivos y no proceden de evaluaciones conjuntas.

## Limitaciones y advertencias
- Solo inglés: el modelo está entrenado y etiquetado para llamadas en inglés; el rendimiento en otros idiomas no está caracterizado.
- Clasificador lineal: la cobertura semántica es limitada frente a un LLM juez; las llamadas ambiguas u ofuscadas pueden clasificarse de forma incorrecta.
- Falsos positivos variables: la tasa de sesiones benignas marcadas oscila entre 0,001 y 0,294 según el conjunto; en trazas de Claude Code de AlinCiocan alcanza el 29,4 %, lo que exige calibrar las políticas antes de producción.
- Resultados no verificados: todas las métricas del model-index figuran como `verified: false` y proceden del autor.
- Dependencia de la calidad de los hechos: la decisión depende de la extracción de rutas, hosts, credenciales y SQL de los argumentos; una extracción incompleta degrada el veredicto.
- No ejecuta ni sanea la llamada: solo la clasifica; debe integrarse como paso previo y no sustituye a controles de ejecución, sandboxing ni autenticación.
- Riesgo de alucinación bajo en el sentido generativo (no produce texto libre), pero las etiquetas pueden ser incorrectas y las políticas Cedar deben diseñarse con defensa en profundidad.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Fecha de creación del repositorio: 30 de noviembre de 2026, con 35 descargas y 1 like en el momento de la consulta; ecosistema y validación externa todavía reducidos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/patronus-studio/husky-tool-call-commander
- Resultados de búsqueda web: no se han encontrado papers, blogs, repositorios ni demos adicionales relevantes; el único resultado disponible es una página sobre el encantamiento Patronus de Harry Potter en Fandom (https://harrypotter.fandom.com/wiki/Patronus_Charm), sin relación con el modelo.
