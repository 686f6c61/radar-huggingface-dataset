# RaulMermans/virtual-insanity

## Resumen

Virtual Insanity es un proyecto de motor de uso de computadora hibrido (Hybrid Computer Use Engine) de codigo abierto y orientado a ejecucion local, desarrollado por RaulMermans. Su objetivo es permitir que agentes de IA operen entornos digitales mediante tres modalidades complementarias: herramientas programaticas, control estructurado de navegador y interaccion visual de escritorio. El planteamiento separa el control deterministico (validacion, politica, presupuestos, terminacion) de las propuestas generadas por modelos, tratando la modalidad de ejecucion como una decision explicita y conmutable.

Es importante subrayar que el repositorio no contiene un agente de uso de computadora terminado ni pesos de un modelo de lenguaje. El estado actual corresponde a un Sprint 0 que establece el empaquetado, los contratos tipados, una ruta de humo compilada sobre LangGraph, trazas locales y estandares de ingenieria. No hay inferencia de modelo en vivo, ni control de navegador o escritorio, ni evaluacion GAIA/OSWorld, ni API FastAPI, ni MCP, ni checkpoints duraderos.

Por tanto, no se dispone de datos de arquitectura de red neuronal, numero de parametros, longitud de contexto, cuantizacion ni idiomas soportados. La ficha documenta lo que el proyecto declara en su model card y advierte explicitamente de los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio describe un motor de agente basado en LangGraph, no una red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 propuesta y pendiente de aprobacion del propietario; hasta su aprobacion el proyecto no se publica bajo esa licencia |
| Formato de pesos | No disponible (no se publican pesos) |

## Arquitectura y entrenamiento

El proyecto define una arquitectura objetivo basada en un grafo de agente con las siguientes etapas: peticion de mision, validacion de entrada, inicializacion del estado de ejecucion, planificacion del agente, enrutador de ejecucion (programatica, navegador o visual), observacion del resultado, verificacion y, segun el caso, continuacion, recuperacion, exito o terminacion controlada por agotamiento de presupuesto o bloqueo. La implementacion del Sprint 0 solo cubre la ruta CLI, validacion de mision, inicializacion de estado, nodo de humo LangGraph, validacion de resultado, resultado de mision y sumidero de trazas local.

No se documenta ningun proceso de entrenamiento, dataset, numero de tokens, RLHF, DPO ni innovacion de modelado. Las tres modalidades de ejecucion (programmatic, browser y visual) aparecen unicamente como identificadores; los adaptadores no estan implementados. La ejecucion en modo dry-run utiliza un grafo LangGraph real compilado y no produce efectos externos.

## Capacidades

- Contratos de mision tipados y politica de ejecucion fail-closed.
- Ruta de humo compilada sobre LangGraph con las etapas initialize, smoke y finalize.
- CLI `vi-agent` con subcomandos `doctor` y `run` en modo dry-run.
- Trazas locales en formato JSONL que omiten objetivos, prompts, argumentos de herramientas, credenciales y capturas de pantalla.
- Utilidades de desarrollo: tests, Ruff, Mypy, configuracion de pre-commit y flujo de GitHub Actions.
- No implementado: inferencia de modelo en vivo, control de navegador o escritorio, evaluacion GAIA/OSWorld, FastAPI, MCP, ingesta de Reeprov y checkpoints duraderos.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues, porque el proyecto no incluye un modelo con esas funciones.

## Casos de uso

- Evaluacion de infraestructura de agentes: el proyecto sirve como esqueleto para validar contratos de mision, politicas de ejecucion y terminacion controlada antes de conectar modelos reales.
- Desarrollo de enrutadores de modalidad: permite experimentar con la separacion entre ejecucion programatica, de navegador y visual como preocupacion conmutable.
- Auditoria y trazabilidad: el sumidero de trazas JSONL local facilita registrar ejecuciones sin objetivos ni secretos, util para entornos con requisitos de privacidad.
- Integracion en CI: los comandos `make lint`, `make typecheck`, `make test` y `make smoke` permiten validar cambios en el grafo de agente de forma automatizada.
- Formacion y prototipado: el quickstart con `uv run vi-agent run "Hello World" --dry-run` permite a un equipo familiarizarse con la estructura de un agente basado en LangGraph sin claves de API.
- Base para futuras evaluaciones GAIA/OSWorld: la hoja de ruta contempla la evaluacion en GAIA y la publicacion en Hugging Face como pasos posteriores, por lo que el repositorio puede usarse como punto de partida para construir dichos benchmarks.
- Control de privacidad en despliegues locales: la telemetria local y la desactivacion por defecto del trazado externo (incluido LangSmith) lo hacen adecuado para pilotos en maquinas aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se publican pesos ni modelo, por lo que no aplica una estimacion de VRAM para inferencia.
- El Sprint 0 requiere Python 3.12 y el gestor de paquetes `uv`.
- No se especifican GPU recomendadas ni latencia o throughput, ya que no hay inferencia en vivo.
- El modo dry-run se ejecuta en CPU y no necesita acelerador.
- Opciones de despliegue: ejecucion local mediante `uv run vi-agent`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo de lenguaje ni pesos comparables; es un esqueleto de motor de agente. No se dispone de datos de parametros, contexto, rendimiento ni licencia efectiva para establecer una comparacion con modelos de la misma categoria.

## Limitaciones y advertencias

- No es un agente de uso de computadora terminado: el propio autor indica que el repositorio no esta finalizado y que el Sprint 0 solo establece fundamentos.
- No hay inferencia de modelo en vivo; la ejecucion no dry-run se rechaza intencionadamente hasta que exista un adaptador.
- Las modalidades programmatic, browser y visual son solo identificadores sin adaptador implementado.
- La licencia Apache 2.0 esta propuesta y pendiente de aprobacion; hasta entonces el proyecto no se publica bajo esa licencia, lo que afecta a cualquier uso comercial.
- No se declaran sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque no hay modelo subyacente.
- Las trazas locales pueden ser leidas por cualquier proceso de la maquina; la retencion es manual y debe borrarse el directorio de datos al terminar.
- El trazado externo, incluido LangSmith, esta desactivado por defecto; no hay ruta de telemetria hacia el exterior en el runtime de humo.
- La publicacion de artefactos de evaluacion es una accion futura y explicita, no automatica.

## Enlaces

- Hugging Face: https://huggingface.co/RaulMermans/virtual-insanity
- GitHub: https://github.com/RaulMermans/virtual-insanity
- Documentacion de estado: docs/STATUS.md
- Hoja de ruta: docs/ROADMAP.md
- Vision: docs/VISION.md
- Arquitectura: docs/ARCHITECTURE.md
- Estrategia de evaluacion: docs/evals/evaluation-strategy.md
- Modelo de amenazas: docs/security/threat-model.md
- Privacidad: docs/security/privacy.md
- Contribucion: CONTRIBUTING.md
- Seguridad: SECURITY.md
