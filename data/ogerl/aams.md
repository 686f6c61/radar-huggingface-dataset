# ogerl/AAMS

## Resumen

AAMS (Autonomous Agent Manifest Specification) no es un modelo de lenguaje, sino una especificación de manifiesto legible por máquina orientada a la gestión de contexto persistente entre sesiones y herramientas de IA. El artefacto publicado en Hugging Face bajo el identificador `ogerl/AAMS` consiste en un único fichero `.agent.json` que define un contrato compartido entre el usuario y cualquier agente que opere sobre un proyecto, de modo que herramientas como Copilot, Cursor, Claude Code, Codex, Windsurf o Aider recuperen el estado de decisiones previas al reincorporarse al trabajo.

El problema que aborda es la pérdida de contexto entre sesiones de asistencia con IA: cada nueva conversación obliga a reexplicar decisiones, descartes y estado del proyecto. AAMS propone una estructura de carpetas (`WORKING/` con subdirectorios `WORKPAPER`, `WHITEPAPER`, `DIARY`, `MEMORY`, `TOOLS`, `LOGS`, `GUIDELINES` y `TEAM.md`) que actúa como memoria persistente y trazable, sin dependencia de la nube y con funcionamiento local.

Es relevante en el ecosistema actual de agentes de código porque estandariza un formato de contexto compartido entre herramientas heterogéneas mediante el fichero `AGENTS.md` como punto de entrada. No incluye pesos, arquitectura neuronal ni parámetros: es una convención de documentación, no un artefacto inferible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una especificacion de manifiesto `.agent.json`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun el repositorio GitHub enlazado en la model card; el campo de licencia en Hugging Face figura como no disponible) |
| Formato de pesos | no disponible (el artefacto es un fichero JSON de especificacion, no pesos) |

## Arquitectura y entrenamiento

No aplica. AAMS no es un transformer, ni un MoE, ni un modelo SSM: es una especificación documental. Su "arquitectura" es una jerarquía de carpetas y ficheros Markdown/JSON que codifica el estado de un proyecto en capas diferenciadas: sesiones activas (`WORKPAPER`), decisiones estables de sistema (`WHITEPAPER`), diario cronológico (`DIARY`), memoria de largo plazo (`MEMORY`), utilidades (`TOOLS`), trazas de auditoría (`LOGS`), convenciones de código (`GUIDELINES`) y composición del equipo (`TEAM.md`).

No existe entrenamiento, dataset, RLHF ni DPO asociado. La innovación técnica declarada es la detección pasiva de metadatos de autoría y herramienta (modelo, local o nube) a partir del entorno, sin registro ni entrada manual, desde la versión 2.6.0 de la especificación. El flujo de incorporación se activa mediante la instrucción al agente de leer `.agent.json` y ejecutar `agent_conventions.on_first_entry`, que crea la estructura `WORKING/`, escanea el repositorio y genera el primer workpaper.

## Capacidades

- Definición de un contrato compartido entre múltiples agentes de código (Copilot, Cursor, Claude Code, Codex, Windsurf, Aider y otros) mediante un único fichero `.agent.json`.
- Persistencia de contexto entre sesiones: recuperación del estado de decisiones, descartes y trabajo en curso tras semanas o meses de inactividad.
- Trazabilidad de decisiones: registro de quién decidió qué, cuándo, con qué herramienta y modelo, y por qué.
- Estructuración de sesiones de trabajo en activas, pausadas (`observe/`) y cerradas (`closed/`), con archivo permanente sin borrado.
- Funcionamiento 100 % local, sin dependencia de nube ni bloqueo de proveedor.
- Detección pasiva de metadatos de autoría y herramienta desde el entorno (desde AAMS/2.6.0).
- Aplicable a cualquier tipo de proyecto, no solo proyectos de IA (trabajo, clientes, ámbito familiar, según la model card).
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües propias: esas funciones las aportan los agentes que consumen la especificación.

## Casos de uso

- Gestión de contexto en proyectos de larga duración: un equipo retoma un repositorio tras meses y el agente lee `.agent.json` para reconstruir el estado de decisiones y descartes sin reexplicaciones, gracias a la capa `MEMORY/` y al `DIARY/`.
- Estandarización de contexto entre herramientas heterogéneas: un mismo proyecto se trabaja alternando Cursor y Claude Code, y ambos agentes leen el mismo contrato vía `AGENTS.md`, evitando divergencias de contexto.
- Auditoría de decisiones en trabajo con clientes: cada decisión y rechazo queda registrado en `LOGS/` y `DIARY/` con autoría, herramienta y modelo, lo que permite justificar cambios ante el cliente.
- Incorporación de nuevos miembros a un equipo: `TEAM.md` y `WHITEPAPER/` documentan quién trabaja en el proyecto y las decisiones arquitectónicas estables, reduciendo la curva de entrada.
- Archivado de sesiones cerradas: las sesiones finalizadas se mueven a `WORKPAPER/closed/` sin borrarse, preservando el histórico completo del proyecto de forma consultable.
- Estandarización de convenciones de código: `GUIDELINES/` centraliza los estándares que cualquier agente debe respetar al generar o modificar código en el repositorio.
- Repositorios de investigación reproducibles: la estructura de capas permite documentar experimentos, hipótesis descartadas y resultados en `WHITEPAPER/` y `WORKPAPER/`, facilitando la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No requiere GPU ni VRAM: el artefacto es un fichero de especificación y una estructura de carpetas.
- No requiere hardware especializado; funciona en cualquier máquina con sistema de ficheros local.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos que servir.
- No aplica latencia ni throughput de inferencia.
- El consumo de recursos es el del agente de IA que consuma la especificación, no el de AAMS.

## Comparativa con modelos similares

No disponible. AAMS no es un modelo de lenguaje y no existen alternativas directamente comparables en términos de parámetros, contexto o rendimiento. Como referencia cualitativa, se sitúa en la categoría de convenciones de contexto para agentes (junto a enfoques como el fichero `AGENTS.md` o los manifiestos de proyecto), pero no se dispone de datos comparativos publicados.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no ejecuta código ni realiza inferencia. Cualquier expectativa de uso como modelo de lenguaje es incorrecta.
- La licencia figura como MIT en el repositorio GitHub enlazado, pero el campo de licencia en Hugging Face está vacío; conviene verificar el fichero `LICENSE` del repositorio antes de uso comercial.
- No se declaran idiomas soportados; la especificación está redactada en inglés en la model card.
- Depende de que cada agente de IA respete e interprete el contrato `.agent.json`; el comportamiento no está garantizado de forma uniforme entre herramientas.
- La trazabilidad de autoría y herramienta se basa en detección pasiva del entorno, lo que puede producir metadatos incompletos o incorrectos según la configuración del cliente.
- No se han publicado métricas, validaciones independientes ni auditorías de terceros sobre la eficacia de la especificación.
- El repositorio en Hugging Face es un espejo; la fuente de verdad y el historial completo residen en GitHub.
- Riesgo de obsolescencia si los agentes cambian sus mecanismos de lectura de convenciones (por ejemplo, variaciones en `AGENTS.md`).

## Enlaces

- Hugging Face: https://huggingface.co/ogerl/AAMS
- Repositorio GitHub (fuente de verdad): https://github.com/ogerly/AAMS
- Fichero de especificación: https://raw.githubusercontent.com/ogerly/AAMS/main/.agent.json
- Licencia: https://github.com/ogerly/AAMS/blob/main/LICENSE
- Animación de estructura y flujo de conocimiento: https://raw.githubusercontent.com/ogerly/AAMS/main/docs/aams-flow.gif
