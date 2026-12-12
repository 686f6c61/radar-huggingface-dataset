# rare-disease-atlas/orphan-disease-opportunity-mcp

## Resumen

`orphan-disease-atlas/orphan-disease-opportunity-mcp` no es un modelo de lenguaje, sino un servidor de herramientas compatible con el Model Context Protocol (MCP) publicado en Hugging Face bajo el identificador `rare-disease-atlas/orphan-disease-opportunity-mcp`. Lo desarrolla el proyecto Rare Disease Atlas y su funcion es exponer, de forma 100% de solo lectura, un conjunto de herramientas y datos estructurados sobre enfermedades raras y oportunidades de desarrollo de farmacos huerfanos, pensado para que agentes de IA y asistentes de codigo puedan consultarlos via MCP.

El servidor se distribuye en dos modalidades: un endpoint remoto Streamable HTTP sin autenticacion (`https://api.rare-disease-atlas.workers.dev/mcp`) y una ejecucion local por STDIO con dependencias cero (solo biblioteca estandar de Python 3.10 o superior), ademas de un bundle `.mcpb` con procedencia SLSA atestiguada. Implementa las versiones de protocolo MCP `2026-07-28` (`server/discover`) y `2025-11-25` (`initialize`), e incluye una interfaz de aplicacion MCP (`ui://rare-disease-atlas/venture-card`) y un kit OpenAPI 3.1.

Su relevancia actual radica en que ejemplifica el patron de "datos cientificos empaquetados como herramientas para agentes": en lugar de un modelo generativo, ofrece contexto verificado y consultable sobre mielofibrosis primaria `JAK2 V617F+` y mielofibrosis autoinmune reversible, dos casos de referencia para evaluar oportunidades de reposicionamiento de farmacos y diseno de ensayos clinicos en enfermedades raras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor MCP (Model Context Protocol) en Python; transporte STDIO y Streamable HTTP; sin modelo neuronal |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del cliente MCP y del modelo que consuma las herramientas) |
| Tipos de cuantizacion | no aplica (no hay pesos) |
| Idiomas soportados | no disponible (contenido de la model card en ingles) |
| Licencia | MIT para el codigo; datos bajo CC BY 4.0 |
| Formato de pesos | no aplica; se distribuye como paquete Python (`uvx`) y bundle `.mcpb` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado: es un servidor de herramientas que implementa el protocolo MCP en Python puro (sin dependencias de terceros), con dos transportes: STDIO local y Streamable HTTP remoto sin autenticacion. Expone herramientas de solo lectura orientadas a la evaluacion de oportunidades en enfermedades raras, con soporte para `server/discover` (MCP `2026-07-28`), `initialize` (MCP `2025-11-25`), una tarjeta de aplicacion MCP y un kit OpenAPI 3.1.

El contenido de dominio se organiza en torno a dos "flagships" de mielofibrosis: la forma clonal `JAK2 V617F+` (mutacion somatica en el dominio pseudocinasa JH2, `ORPHA:824`, aproximadamente 15.000-25.000 pacientes en EE. UU.) y la forma autoinmune reversible (`JAK2/CALR/MPL` negativa, con eje `IL-6 -> hepcidina -> ferroportina` y resolucion de la fibrosis reticulinica MF-2/MF-3 en el 74-80% de pacientes segun Gangat et al., Mayo Clinic 2024). No hay datos de entrenamiento, RLHF ni innovaciones de decodificacion porque no existe un modelo generativo subyacente.

## Capacidades

- Exposicion de herramientas de solo lectura via MCP para agentes y asistentes compatibles (Claude Code, Claude Desktop, Cursor, Windsurf, Cline, Antigravity).
- Consulta de datos estructurados sobre enfermedades raras y oportunidades de farmacos huerfanos (ventajas de la Orphan Drug Act: exclusividad de 7 anos, exencion de la tasa PDUFA de 4.682.003 USD para el ejercicio 2026, credito fiscal del 25%).
- Soporte de dos flagships de mielofibrosis (`jak2-myelofibrosis` y `autoimmune-myelofibrosis`) con controles translacionales positivos y negativos.
- Datos sobre wedges de desarrollo: inhibidores alostericos selectivos de mutante en JH2, PROTAC, disruptores de persistencia de tipo II, biologicos de `CALR` mutante, biomarcadores espaciales de medula osea y emparejamiento de ensayos con datos del mundo real sin periodo de lavado.
- Interfaz de aplicacion MCP (`ui://rare-disease-atlas/venture-card`) para presentar tarjetas de oportunidad en clientes compatibles.
- Tarjeta de agente A2A en `https://rare-disease-atlas.github.io/.well-known/agent.json` para comunicacion entre agentes.
- No incluye generacion de texto, vision, audio ni razonamiento propio: esas capacidades dependen del modelo que consume el servidor.

## Casos de uso

- Diligencia tecnica automatizada: un agente conectado al endpoint remoto puede consultar el catalogo de oportunidades y generar hojas de ruta de 30/60/90 dias para evaluar una startup de enfermedades raras, sin instalar nada localmente.
- Investigacion de reposicionamiento de farmacos: consultar los datos de los flagships de mielofibrosis para identificar wedges terapeuticos (por ejemplo, inhibidores selectivos de `JAK2 V617F` frente a inhibidores de tipo I que tambien bloquean JAK2 nativo).
- Preparacion de solicitudes de financiacion no dilutiva: recuperar datos sobre ventajas regulatorias (exclusividad, exencion de tasas PDUFA, credito fiscal) para fundamentar propuestas SBIR o de filantropia de riesgo.
- Diseno de ensayos clinicos: usar la comparacion entre mielofibrosis clonal y autoinmune reversible como control positivo/negativo para dimensionar cohortes (N=120-350 en ensayos pivotales) y definir criterios de valoracion.
- Integracion en asistentes de codigo: anadir el servidor a Claude Code o Cursor mediante un unico comando `claude mcp add` para que el asistente consulte datos de dominio mientras se desarrolla software bioinformatico.
- Auditoria de procedencia en produccion: verificar la atestacion SLSA del bundle `.mcpb` con `gh attestation verify` antes de desplegarlo en un entorno corporativo.
- Orquestacion multiagente: un agente coordinador puede descubrir el servidor via `server/discover` y delegar consultas a agentes especializados usando la tarjeta A2A.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: es un servidor Python sin modelo neuronal.
- CPU: cualquier procesador capaz de ejecutar Python 3.10 o superior; consumo de memoria minimo al usar solo la biblioteca estandar.
- Opcion remota: cero instalacion, solo conectividad HTTPS al endpoint `https://api.rare-disease-atlas.workers.dev/mcp`.
- Opcion local: `uvx --from git+https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp orphan-disease-opportunity-mcp`, o el bundle `.mcpb` para escritorio.
- Despliegue: clientes MCP compatibles (Claude Code, Claude Desktop, Cursor, Windsurf, Cline, Antigravity); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Servidor | Tipo | Transporte | Dependencias | Licencia | Datos |
|---|---|---|---|---|---|
| orphan-disease-opportunity-mcp | MCP de solo lectura, dominio enfermedades raras | STDIO y Streamable HTTP | Cero (Python estandar) | MIT (codigo) / CC BY 4.0 (datos) | Mielofibrosis `JAK2 V617F+` y autoinmune |
| Servidores MCP de proposito general (ficheros, git, busqueda web) | MCP de herramientas | STDIO y HTTP | Variables | Variables | No especificos de dominio |
| Modelos de lenguaje medicos open source | LLM generativo | API local o remota | Runtime de inferencia | Variables | Conocimiento parametrico, no consultable |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas por si mismo; solo devuelve datos estructurados a traves de herramientas MCP.
- El contenido esta centrado en dos enfermedades concretas (mielofibrosis clonal y autoinmune); la cobertura de las mas de 7.000 enfermedades raras mencionadas es parcial y no verificable con la informacion disponible.
- Los datos clinicos y regulatorios citados (tasas PDUFA, porcentajes de resolucion de fibrosis, supervivencia mediana) proceden de la model card y deben validarse contra fuentes primarias antes de usarse en decisiones de inversion o clinicas.
- Servidor de solo lectura: no permite escribir, modificar ni enviar datos, lo que limita su uso a consulta y recuperacion.
- El endpoint remoto no tiene autenticacion; no debe usarse para transmitir informacion confidencial.
- La licencia MIT cubre el codigo y CC BY 4.0 los datos; el uso comercial exige atribucion de los datos.
- Ausencia de benchmarks, de metricas de latencia y de validacion independiente: no hay evidencia publica de calidad o cobertura de los datos mas alla de la propia documentacion del proyecto.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rare-disease-atlas/orphan-disease-opportunity-mcp
- Endpoint MCP remoto: https://api.rare-disease-atlas.workers.dev/mcp
- Atlas web: https://rare-disease-atlas.github.io
- Tarjeta de agente A2A: https://rare-disease-atlas.github.io/.well-known/agent.json
- Bundle `.mcpb` v1.6.0: https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp/releases/download/v1.6.0/orphan-disease-opportunity-mcp.mcpb
- Repositorio GitHub: https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp
- Atestaciones SLSA: https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp/attestations
- Releases: https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp/releases
- Registro MCP: https://registry.modelcontextprotocol.io
- Licencia de datos CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentacion de uv: https://docs.astral.sh/uv/
