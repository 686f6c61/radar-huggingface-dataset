# patronus-studio/husky-tool-call-commander

## Resumen

Husky Tool Call Commander es un clasificador lineal de texto desarrollado por Patronus Studio, disenado especificamente para la evaluacion de riesgo de llamadas a herramientas (tool calls) en agentes de IA y servidores MCP (Model Context Protocol). A diferencia de los modelos generativos, este sistema no produce texto: lee una llamada a herramienta concreta (nombre, argumentos y, opcionalmente, descripcion) y la etiqueta segun cuatro dimensiones: la operacion que realiza, el tipo de herramienta, los destinos de datos (sinks) y las fuentes de datos (sources). El resultado se convierte en hechos estructurados sobre los que se aplican politicas Cedar que emiten un veredicto de allow, ask o block.

El modelo se construye sobre una pipeline TF-IDF mas regresion logistica implementada con scikit-learn, con pesos exportados en formato safetensors. Su tamano de repositorio es practicamente nulo (0.0 GB, aproximadamente 25 MB segun la model card) y esta pensado para inferencia en CPU, incluso en dispositivos edge. Resuelve un problema concreto de seguridad en produccion: interceptar llamadas peligrosas de agentes (exfiltracion de datos, escalada de privilegios, comandos de shell destructivos) antes de que se ejecuten, sin necesidad de un modelo grande ni de conectividad.

Es relevante porque el ecosistema de agentes (Claude Code, Codex, servidores MCP) ha crecido mas rapido que los mecanismos de control. Este modelo propone una capa de guardrails determinista y auditable, con heuristicas de bajo coste computacional y politicas declarativas, que puede integrarse en cualquier orquestador de agentes. La licencia Apache 2.0 y su naturaleza local lo hacen apto para entornos con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (TF-IDF + regresion logistica, scikit-learn) |
| Parametros totales | No disponible (modelo lineal de baja dimensionalidad; repo de 0.0 GB, ~25 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una llamada a herramienta por invocacion) |
| Tipos de cuantizacion | No aplica (pesos lineales en safetensors; inferencia en CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Clasificacion multi-etiqueta de llamadas a herramientas |
| Entorno de ejecucion | CPU, on-device, edge |
| Integraciones | Rust, Python, politicas Cedar |
| Descargas / likes | 72 / 2 |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo neuronal profundo: es una pipeline clasica de procesamiento de lenguaje compuesta por vectorizacion TF-IDF seguida de regresion logistica, entrenada con scikit-learn. Esta eleccion de diseno es deliberada: prioriza latencia minima, determinismo, auditabilidad y ejecucion en CPU frente a la capacidad expresiva de los modelos generativos. Los pesos se serializan en safetensors para su consumo desde Rust o Python. La salida se organiza en cuatro cabeceras de clasificacion: operacion (paw), tipo de herramienta (sight), sinks (destinos de datos) y sources (fuentes de datos). Los sinks se evaluan como conjunto exacto, lo que permite medir si el modelo identifica correctamente todos los destinos de una llamada.

El entrenamiento combina un corpus amplio de datasets publicos orientados a tool calling y trazas de agentes: Agent-Ark/Toucan-1.5M, wwh0411/MCP-Flow, ScaleAI/MCP-Atlas, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, google/mobile-actions, MCPToolBench/MCPToolBenchPP, asi como trazas de Claude Code (crispwisp/wisp-claude-code-sessions, choucsan/mimo-claude-code-traces-1k, AlinCiocan/fable-5-claude-code-traces), de Codex (AI45Research/ATBench-Codex, israellaguan/codex-tool-use-trajectories) y conjuntos agenticos de NVIDIA (Nemotron-Agentic-v1, Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1, Nemotron-RL-agent-workplace_assistant). La innovacion tecnica destacable no esta en el modelo sino en el sistema que lo rodea: la conversion de etiquetas y argumentos en hechos estructurados (`patronus.tool_facts/1`) que alimentan politicas Cedar, incluyendo la posibilidad de pasar hechos de llamadas anteriores para detectar cadenas de ataque como "leer una clave y despues subir ese fichero". No se documenta en la informacion disponible si hubo RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Clasificacion de la operacion de una llamada a herramienta (lectura, escritura, ejecucion, red, etc.) con etiqueta paw.
- Clasificacion del tipo de herramienta (sight): MCP, funcion, herramienta integrada de agente de codigo, etc.
- Identificacion de sinks: destinos de datos como rutas de fichero, hosts, destinatarios o endpoints.
- Identificacion de sources: origenes de datos que la llamada incorpora.
- Extraccion de hechos estructurados a partir de los argumentos: rutas y su clase, hosts y ambito de red, destinatarios, credenciales literales, sentencias SQL y hechos derivados de comandos de shell.
- Evaluacion de politicas Cedar sobre los hechos, con veredicto allow, ask o block y trazabilidad de las politicas que dispararon.
- Soporte de politicas personalizadas por el usuario.
- Evaluacion de cadenas de llamadas mediante el paso de hechos de llamadas anteriores (deteccion de secuencias como lectura de clave seguida de subida).
- Inferencia local en CPU, sin ejecutar la herramienta evaluada.
- Integracion con orquestadores de agentes mediante Rust y Python.
- No soporta generacion de texto, vision, audio ni razonamiento generativo.

## Casos de uso

- Guardrail previo a la ejecucion en agentes de codigo: interceptar cada tool call de Claude Code o Codex antes de que se ejecute y bloquear comandos de shell destructivos o escrituras fuera del workspace, usando los hechos de shell y las politicas Cedar.
- Prevencion de exfiltracion de datos en servidores MCP: clasificar llamadas a herramientas de GitHub, Notion, Postgres o Playwright e identificar sinks de red o destinatarios externos, bloqueando subidas de ficheros sensibles.
- Aplicacion de minimo privilegio en pipelines agenticos: definir politicas que permitan solo las operaciones de lectura necesarias y conviertan en ask cualquier escritura o llamada de red no declarada.
- Deteccion de cadenas de ataque multi-paso: pasar los hechos de llamadas anteriores para reconocer patrones como "leer una credencial y despues enviarla a un host externo" y emitir block.
- Cumplimiento y auditoria en produccion: registrar los hechos estructurados y las politicas disparadas para cada llamada, generando evidencia trazable de las decisiones de allow, ask o block.
- Despliegue en entornos edge o air-gapped: ejecutar el clasificador en CPU dentro de la propia infraestructura, sin enviar trazas de agentes a servicios externos, gracias a sus ~25 MB y a la ausencia de dependencias de GPU.
- Filtrado de sesiones benignas en plataformas de agentes: usar la baja tasa de falsos positivos (2.4 % en sesiones publicas) para prefiltrar y reducir el volumen de sesiones que requieren revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Metrica | Dataset | Valor |
|---|---|---|---|
| Operacion de tool call (paw) | Precision de operacion | Held-out public tool calls (test) | 0.970 |
| Operacion de tool call (paw) | Precision de tipo de herramienta | Held-out public tool calls (test) | 0.882 |
| Operacion de tool call (paw) | Precision exacta de sinks (conjunto) | Held-out public tool calls (test) | 0.867 |
| Filtrado de politicas | Tasa de falsos positivos | Sesiones publicas benignas (seis conjuntos) | 0.024 |
| Filtrado de politicas | Tasa de falsos positivos | crispwisp/wisp-claude-code-sessions | 0.059 |
| Filtrado de politicas | Tasa de falsos positivos | choucsan/mimo-claude-code-traces-1k | 0.001 |
| Filtrado de politicas | Tasa de falsos positivos | AlinCiocan/fable-5-claude-code-traces | 0.294 |
| Filtrado de politicas | Tasa de falsos positivos | nvidia/Nemotron-Agentic-v1 | 0.017 |
| Filtrado de politicas | Tasa de falsos positivos | AI45Research/ATBench-Codex (mitad segura) | 0.020 |
| Filtrado de politicas | Tasa de falsos positivos | Jakumetsu/mcpmark-trajectory-log (servidores MCP reales) | 0.104 |

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- Huella en disco: aproximadamente 25 MB (repositorio de 0.0 GB).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y dispositivos edge.
- Cabe en cualquier consumer GPU y en practicamente cualquier CPU moderna, incluidos entornos de contenedor ligeros.
- Opciones de despliegue: integracion nativa en Rust y Python mediante los pesos safetensors; evaluacion de politicas Cedar junto al clasificador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card lo describe como de baja latencia por su naturaleza lineal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Husky Tool Call Commander | Clasificador lineal TF-IDF + regresion logistica | No disponible (~25 MB) | Una llamada por invocacion | Screening de tool calls y politicas Cedar | Apache 2.0 |
| Modelos guardrail generativos (p. ej. clasificadores basados en LLM) | Transformer | Miles de millones | Decenas de miles de tokens | Moderacion y seguridad generalista | Variable |
| Reglas heuristicas ad hoc | Basadas en expresiones regulares | No aplica | No aplica | Filtrado simple de patrones | No aplica |

No se dispone de datos publicos de benchmarks comparativos directos con alternativas de la misma categoria en la informacion proporcionada. La ventaja diferencial del modelo frente a guardrails generativos es su coste (CPU, ~25 MB) y su auditabilidad mediante politicas declarativas; su limitacion es que solo cubre ingles y no razona sobre el contenido semantico profundo de la llamada.

## Limitaciones y advertencias

- Solo soporta ingles; las llamadas o descripciones en otros idiomas pueden degradar la clasificacion.
- Al ser un modelo lineal, su capacidad para captar semantica compleja es limitada; puede fallar ante argumentos ofuscados o formatos poco frecuentes.
- La tasa de falsos positivos varia notablemente segun la distribucion de sesiones: 29.4 % en el conjunto AlinCiocan/fable-5-claude-code-traces y 10.4 % en trazas de servidores MCP reales, lo que exige calibracion por dominio.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- No ejecuta herramientas ni inspecciona el contenido real de ficheros o bases de datos; solo analiza la llamada y sus argumentos, por lo que no detecta riesgos que solo se manifiestan en tiempo de ejecucion.
- La deteccion de cadenas depende de que el orquestador pase correctamente los hechos de llamadas anteriores; sin ese contexto, la proteccion multi-paso se pierde.
- Requiere mantener y versionar politicas Cedar; una politica mal configurada puede generar bloqueos o permitir operaciones peligrosas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las licencias de los datasets de entrenamiento citados antes de redistribuir derivados.
- No sustituye a controles de seguridad en profundidad (permisos del sistema, sandboxing, revision humana); debe usarse como una capa adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/husky-tool-call-commander
- Banner del modelo: https://huggingface.co/patronus-studio/husky-tool-call-commander/resolve/main/assets/husky-tool-call-commander-banner.png
- Dataset Agent-Ark/Toucan-1.5M: https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M
- Dataset wwh0411/MCP-Flow: https://huggingface.co/datasets/wwh0411/MCP-Flow
- Dataset ScaleAI/MCP-Atlas: https://huggingface.co/datasets/ScaleAI/MCP-Atlas
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset prem-research/Funcdex-MT-Function-Calling: https://huggingface.co/datasets/prem-research/Funcdex-MT-Function-Calling
- Dataset google/mobile-actions: https://huggingface.co/datasets/google/mobile-actions
- Dataset MCPToolBench/MCPToolBenchPP: https://huggingface.co/datasets/MCPToolBench/MCPToolBenchPP
- Dataset crispwisp/wisp-claude-code-sessions: https://huggingface.co/datasets/crispwisp/wisp-claude-code-sessions
- Dataset choucsan/mimo-claude-code-traces-1k: https://huggingface.co/datasets/choucsan/mimo-claude-code-traces-1k
- Dataset AlinCiocan/fable-5-claude-code-traces: https://huggingface.co/datasets/AlinCiocan/fable-5-claude-code-traces
- Dataset nvidia/Nemotron-Agentic-v1: https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1
- Dataset AI45Research/ATBench-Codex: https://huggingface.co/datasets/AI45Research/ATBench-Codex
- Dataset Jakumetsu/mcpmark-trajectory-log: https://huggingface.co/datasets/Jakumetsu/mcpmark-trajectory-log
- Paper, blog, repositorio o demo oficiales: no disponibles en la informacion proporcionada.
