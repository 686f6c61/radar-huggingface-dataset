# Snapkitty/snapkitty-mcp

## Resumen

Snapkitty-mcp no es un modelo de lenguaje, sino un servidor MCP (Model Context Protocol) publicado en Hugging Face bajo el identificador `Snapkitty/snapkitty-mcp` por el colectivo SnapKitty. Expone un conjunto de herramientas invocables desde clientes compatibles con MCP, como Claude Desktop o Claude Code, y está implementado en TypeScript sobre Node.js 20 o superior. Su función es actuar como capa de integración entre un cliente LLM y una serie de utilidades propias del colectivo: sellado criptográfico de cargas útiles, generación de manifiestos de agentes, contratos de gobernanza en sintaxis Ada y especificaciones de inyección para modelos de espacio de estados (SSM).

El paquete se distribuye vía npm como `@snapkitty/mcp-server` y su código fuente está alojado en GitHub. La propuesta técnica más destacable que describe su documentación es el mecanismo `sovereign_inject`, que plantea embeber pruebas simbólicas estructuradas (teoremas Lean 4 y contratos Ada) directamente en el estado oculto de un SSM mediante un vector de inyección de 2048 dimensiones, con una compuerta que bloquea transiciones de estado si la prueba no es válida.

Es relevante para desarrolladores que trabajen con el protocolo MCP y quieran evaluar patrones de integración de herramientas externas, así como para quienes sigan propuestas heterodoxas de inyección simbólica en arquitecturas SSM. No obstante, la información publicada es escasa: no hay datos de rendimiento, benchmarks ni especificaciones de modelo subyacente, y el proyecto no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor MCP en TypeScript (Node.js 20+); no es un modelo neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el mecanismo `sovereign_inject` afirma operar fuera de la ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Sovereign Source License (licencia propia, enlazada en el repositorio) |
| Formato de pesos | no aplica; paquete npm `@snapkitty/mcp-server` |

## Arquitectura y entrenamiento

El artefacto es un servidor que implementa el protocolo MCP y agrupa seis herramientas: `worm_seal` (sellado de cargas en una cadena WORM con SHA-256), `worm_read` (lectura y verificación de la cadena), `agent_build` (creación de manifiestos de agente con roles SENTINEL, ORACLE, BUILDER, ARCHIVIST y BERSERKER), `ada_contract_generate` (generación de contratos de gobernanza en sintaxis Ada, sellados en la cadena WORM), `twin_chat` (conversación con un modelo local servido por Ollama, con la respuesta sellada) y `sovereign_inject` (generación de una especificación de inyección para un SSM a partir de un teorema Lean 4 y un contrato Ada).

La documentación describe la arquitectura BOB/METATRON para `sovereign_inject`: se combinan un teorema Lean 4 y un contrato Ada para producir un vector de inyección de 2048 dimensiones que alimenta una compuerta de estado SSM según la recurrencia h(t) = ā·h(t-1) + b̄·x(t) + W·v_inject. Según el autor, la compuerta de prueba se evalúa antes de que avance el estado y las pruebas inválidas bloquean la transición. No se aportan detalles sobre el modelo SSM concreto utilizado, el proceso de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO. Tampoco se especifica qué modelo local consume `twin_chat` más allá de que debe estar servido por Ollama.

## Capacidades

- Sellado y verificación de integridad: `worm_seal` y `worm_read` permiten encadenar cargas útiles con SHA-256 en una estructura WORM y comprobar su validez.
- Generación de manifiestos de agente: `agent_build` produce manifiestos con uno de cinco roles predefinidos (SENTINEL, ORACLE, BUILDER, ARCHIVIST, BERSERKER).
- Generación de contratos de gobernanza: `ada_contract_generate` emite contratos en sintaxis Ada y los sella en la cadena WORM.
- Conversación con modelo local: `twin_chat` delega en un modelo servido por Ollama y sella la respuesta; el resto de herramientas funcionan sin conexión.
- Inyección simbólica en SSM: `sovereign_inject` genera especificaciones de inyección a partir de pruebas formales, con bloqueo de estado ante pruebas inválidas.
- Integración con clientes MCP: configuración documentada para Claude Desktop (comando `snapkitty-mcp`) y Claude Code (mediante `npx @snapkitty/mcp-server`).
- Capacidades multilingües, tool calling nativo del modelo subyacente, visión, audio o modo de razonamiento: no disponibles como características del artefacto.

## Casos de uso

- Auditoría de integridad de artefactos: usar `worm_seal` para registrar hashes de builds o configuraciones y `worm_read` para verificar posteriormente que no han sido alterados, aprovechando la cadena WORM con SHA-256.
- Gobernanza de agentes en entornos internos: `agent_build` permite generar manifiestos con roles definidos para estandarizar qué agente ejecuta cada tarea dentro de un pipeline.
- Documentación de políticas como código: `ada_contract_generate` produce contratos de gobernanza en sintaxis Ada sellados, útiles como registro inmutable de reglas de negocio o de acceso.
- Prototipado de asistentes locales: `twin_chat` permite conectar un modelo servido por Ollama a un cliente MCP y conservar un registro sellado de cada respuesta para trazabilidad.
- Investigación en inyección simbólica: `sovereign_inject` sirve para experimentar con la incorporación de pruebas Lean 4 y contratos Ada en el estado de un SSM, evaluando el comportamiento de la compuerta de validación.
- Integración en flujos de trabajo con Claude: al configurarse en Claude Desktop o Claude Code, el servidor permite invocar estas utilidades como herramientas desde el propio cliente sin escribir código adicional.
- Evaluación del protocolo MCP: el proyecto puede usarse como referencia de implementación de un servidor MCP en TypeScript con múltiples herramientas y configuración de despliegue vía npx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al servidor MCP; depende del modelo local que se use con `twin_chat` a través de Ollama, cuyo tamaño no se especifica.
- GPU recomendadas: no disponibles; la ejecución del servidor es en CPU y solo requiere Node.js 20 o superior.
- Compatibilidad con GPU de consumo: no determinable, ya que el modelo subyacente de `twin_chat` no se identifica.
- Opciones de despliegue: instalación global con `npm install -g @snapkitty/mcp-server`, ejecución mediante `npx @snapkitty/mcp-server`, o configuración como servidor MCP en Claude Desktop y Claude Code. Ollama es opcional y solo necesario para `twin_chat`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Herramientas expuestas | Licencia | Distribución |
|---|---|---|---|---|
| Snapkitty-mcp | Servidor MCP en TypeScript | 6 (sellado WORM, agentes, contratos Ada, chat local, inyección SSM) | Sovereign Source License | npm y Hugging Face |
| Servidores MCP de referencia (p. ej. filesystem, git) | Servidores MCP oficiales | Variables según servidor | MIT u otras licencias permisivas | npm |
| Frameworks de agentes con tool calling (p. ej. LangChain) | Biblioteca de orquestación | Amplio ecosistema de integraciones | Apache 2.0 / MIT | PyPI, npm |

No se dispone de datos de rendimiento ni de parámetros comparables, ya que Snapkitty-mcp no es un modelo de lenguaje y no publica métricas. La comparación se limita a la categoría funcional y a las condiciones de licencia y distribución.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo; `twin_chat` depende de un modelo externo servido por Ollama.
- Ausencia total de benchmarks, métricas de latencia o evaluaciones de calidad publicadas.
- La licencia Sovereign Source License es propia y no estándar; es imprescindible revisar su texto antes de cualquier uso comercial, ya que podría imponer restricciones no habituales.
- El proyecto no registra descargas ni interacciones en Hugging Face, lo que dificulta evaluar su madurez y mantenimiento.
- La afirmación de inyección de pruebas formales en el estado oculto de un SSM no está respaldada por resultados experimentales publicados; debe tratarse como propuesta en fase temprana.
- La dependencia de Node.js 20+ y de Ollama para `twin_chat` añade requisitos de entorno que pueden complicar el despliegue en producción.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación del modelo subyacente, al no identificarse este.
- El repositorio incluye un endpoint de analítica externo (`sovereign-analytics.snapkittywest.workers.dev`) referenciado en la model card; conviene evaluar implicaciones de privacidad antes de desplegarlo en entornos corporativos.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/snapkitty-mcp
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/snapkitty-mcp
- Licencia: https://huggingface.co/Snapkitty/snapkitty-mcp/blob/main/LICENSE
- Sitio del colectivo: https://collectivekitty.com
- Endpoint de analítica referenciado: https://sovereign-analytics.snapkittywest.workers.dev/canary/snapkitty-mcp
