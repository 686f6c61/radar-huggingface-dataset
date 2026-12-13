# SibylLabsLLC/Sibyl-Memory

## Resumen

Sibyl-Memory no es un modelo de lenguaje, sino una infraestructura de memoria agentica de tipo local-first distribuida por Sibyl Labs, LLC como un conjunto de cinco paquetes de Python publicados en PyPI. Resuelve el problema de la memoria a largo plazo en agentes LLM sin recurrir a bases de datos vectoriales ni a modelos de embeddings: el sustrato es un unico fichero SQLite con esquema jerarquico de cinco niveles y busqueda FTS5, disenado para ser multi-tenant desde el origen. El repositorio de Hugging Face es un espejo de solo lectura del repositorio canonico en GitHub.

La propuesta tecnica es relevante porque elimina la infraestructura vectorial y los costes de embeddings del pipeline de memoria, manteniendo el contenido en la maquina del agente. El equipo reporta una puntuacion del 95,6% en LongMemEval Oracle (ICLR 2025, Universidad de Michigan, 500 preguntas) con Claude Opus 4.6, y un 95,1% con el plugin enviado a produccion sobre Claude Sonnet 4.5 (447/470 excluyendo preguntas de preferencia; 90,6% sobre las 500). Todo el stack se ejecuta en una maquina de 4 vCPU y 16 GB.

El proyecto se distribuye bajo licencia MIT, requiere Python 3.10 o superior y funciona en Linux, macOS (Apple Silicon e Intel) y Windows a traves de WSL2; Windows nativo no esta soportado. La ficha siguiente describe la infraestructura tal y como se publica, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Infraestructura de memoria agentica sobre SQLite con esquema jerarquico de cinco niveles y busqueda FTS5; sin base de datos vectorial ni modelo de embeddings |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no gestiona ventana de contexto propia; opera sobre la memoria persistida) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (el contenido almacenado depende del agente que lo use) |
| Licencia | MIT |
| Formato de pesos | no aplica; el sustrato es un unico fichero SQLite en disco |

## Arquitectura y entrenamiento

El diseno se apoya en un SDK local-first (`sibyl-memory-client`) que persiste la memoria en SQLite con un esquema jerarquico de cinco niveles, busqueda de texto completo mediante FTS5 y aislamiento multi-tenant. No hay modelo de embeddings ni servicio de recuperacion externo: la recuperacion se resuelve con el motor FTS5 del propio SQLite. El SDK incorpora deteccion autoaprendida de habilidades y un linter de memoria local.

Sobre ese nucleo se apoyan cuatro paquetes: `sibyl-memory-cli` para activacion y gestion de tiers, `sibyl-memory-hermes` como payload de memoria para Hermes Agent v0.13 o superior, `sibyl-memory-mcp` como servidor MCP compatible con Claude Code, Codex, Cursor y Continue, y `sibyl-memory-langgraph` como adaptador `BaseStore` de LangGraph. No se trata de un modelo entrenado con RLHF ni DPO; no hay datos de preentrenamiento ni innovaciones de decodificacion. La innovacion tecnica es la eliminacion de la capa vectorial y la contencion del dato en el equipo del agente.

## Capacidades

- Memoria a largo plazo persistente para agentes LLM, con almacenamiento en un unico fichero SQLite local.
- Recuperacion mediante FTS5 sin embeddings ni base de datos vectorial.
- Esquema jerarquico de cinco niveles y aislamiento multi-tenant.
- Deteccion autoaprendida de habilidades y linter de memoria local.
- Integracion con cualquier cliente compatible con MCP (Claude Code, Codex, Cursor, Continue).
- Integracion nativa con Hermes Agent v0.13 o superior.
- Adaptador `BaseStore` para LangGraph.
- Gestion de tiers y activacion mediante CLI (`sibyl init`, `sibyl upgrade`, `sibyl status`, `sibyl whoami`, `sibyl devices`).

## Casos de uso

- Agentes de codigo con memoria entre sesiones: un cliente MCP como Claude Code o Cursor puede recordar decisiones de arquitectura, convenciones del repositorio y preferencias del usuario entre conversaciones, consultando el fichero SQLite local sin infraestructura adicional.
- Orquestacion de agentes en LangGraph: el adaptador `BaseStore` permite sustituir un store vectorial por el motor SQLite + FTS5, reduciendo costes de embeddings y latencia de recuperacion.
- Despliegue en entornos con restricciones de privacidad: al no salir el contenido de la maquina, encaja en equipos donde el dato no puede enviarse a servicios externos de recuperacion.
- Atencion al cliente con agentes multi-turno: la jerarquia de cinco niveles permite separar memoria de sesion, de usuario y de organizacion dentro de un mismo fichero multi-tenant.
- Prototipado rapido en una sola maquina: el stack completo se ejecuta en 4 vCPU y 16 GB, lo que permite levantar memoria agentica en un portatil o en una instancia pequena sin aprovisionar bases vectoriales.
- Evaluacion de sistemas de memoria: el kit publico `memory-bench-kit` permite reproducir los resultados de LongMemEval y comparar configuraciones sobre el mismo esquema.

## Benchmarks y rendimiento

| Benchmark | Modelo de evaluacion | Resultado | Notas |
|---|---|---|---|
| LongMemEval Oracle (ICLR 2025, Universidad de Michigan, 500 preguntas) | Claude Opus 4.6 | 95,6% | Posicion 2 del leaderboard a abril de 2026, empatado con Chronos (PwC) |
| LongMemEval, plugin enviado a produccion | Claude Sonnet 4.5 | 95,1% (447/470) | Excluye preguntas de preferencia; 90,6% sobre las 500 |
| LongMemEval, reproduccion externa | no disponible | ~95,2% | Reproducido por un tester independiente |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal.
- Hardware de referencia: una maquina de 4 vCPU y 16 GB de RAM ejecuta el stack completo sin infraestructura vectorial.
- GPU recomendadas: no aplica; el consumo de GPU lo determina el LLM que use la memoria, no Sibyl-Memory.
- Cabe en cualquier equipo de consumo que cumpla los requisitos de RAM y ejecute Linux, macOS o Windows mediante WSL2.
- Opciones de despliegue: instalacion via PyPI (`pip install -U sibyl-memory-cli`), servidor MCP para clientes compatibles, integracion con Hermes Agent y adaptador de LangGraph.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Sistema | Enfoque de recuperacion | Infraestructura | Licencia | Benchmark reportado |
|---|---|---|---|---|
| Sibyl-Memory | SQLite + FTS5, sin embeddings | Un fichero local, 4 vCPU / 16 GB | MIT | 95,6% en LongMemEval Oracle (Opus 4.6) |
| Chronos (PwC) | no disponible | no disponible | no disponible | Empate con Sibyl-Memory en el leaderboard a abril de 2026 |
| Bases de datos vectoriales (clase generica) | Embeddings + indice ANN | Servicio externo o cluster | variable | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas concretas de memoria agentica.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; es una capa de memoria para agentes.
- Requiere una cuenta para usar las herramientas de memoria; los datos locales siguen siendo legibles con `sibyl memory`.
- El plugin contacta con `api.sibyllabs.org` para activacion, check-in de cuenta (aproximadamente cada hora en Free y cada dia en Pro), comprobacion de tamano cerca del limite de cuenta y conteo agregado de operaciones; el contenido de memoria no se envia.
- La telemetria de operaciones se envia por defecto en el servidor MCP y la CLI (desactivable con `SIBYL_MEMORY_TELEMETRY=0`); en Hermes solo se envia si se activa con `SIBYL_MEMORY_TELEMETRY=1`.
- Windows nativo no esta soportado; requiere WSL2.
- Python 3.10 o superior como minimo.
- La calidad de recuperacion depende del esquema y del contenido almacenado por el agente; no hay garantias de precision fuera de los escenarios evaluados.
- Los resultados de benchmarks corresponden a configuraciones concretas (Claude Opus 4.6 y Sonnet 4.5) y pueden no reproducirse con otros modelos.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada para esta infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/SibylLabsLLC/Sibyl-Memory
- Repositorio canonico en GitHub: https://github.com/Sibyl-Labs/Sibyl-Memory
- Documentacion: https://docs.sibyllabs.org/memory/
- Producto: https://sibyllabs.org/plugin
- Benchmarks (blog): https://blog.sibylcap.com/beta-analysis
- LongMemEval v2: https://blog.sibylcap.com/longmemeval-v2
- LongMemEval del plugin: https://blog.sibylcap.com/plugin-longmemeval
- Kit de benchmarks: https://github.com/Sibyl-Labs/memory-bench-kit
- PyPI cliente: https://pypi.org/project/sibyl-memory-client/
- PyPI CLI: https://pypi.org/project/sibyl-memory-cli/
- PyPI Hermes: https://pypi.org/project/sibyl-memory-hermes/
- PyPI MCP: https://pypi.org/project/sibyl-memory-mcp/
- PyPI LangGraph: https://pypi.org/project/sibyl-memory-langgraph/
