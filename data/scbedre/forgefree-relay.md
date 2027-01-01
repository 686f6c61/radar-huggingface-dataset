# scbedre/forgefree-relay

## Resumen

`scbedre/forgefree-relay` es un repositorio de Hugging Face que no contiene un modelo de inteligencia artificial en sentido estricto, sino el código de un servidor de retransmisión (relay) en la nube para la aplicación ForgeFree, un estudio de creación de recursos para Roblox que se ejecuta en iPhone. El relay expone un punto de conexión HTTPS público con el protocolo MCP (Model Context Protocol) que cualquier asistente de IA compatible (Claude, ChatGPT, Codex, Gemini, Rustudio, Hark, entre otros) puede consumir, mientras que el teléfono mantiene únicamente una conexión saliente por WebSocket.

El componente resuelve el problema de conectar una app móvil sin IP pública ni servidor propio con clientes de IA que necesitan un endpoint MCP accesible. Además, el relay incorpora una biblioteca comunitaria de recursos (publicación, listado, previsualización y descarga) con almacenamiento configurable en disco o en un dataset de Hugging Face.

Es relevante ahora por la popularización del protocolo MCP como estándar de facto para conectar asistentes de IA con herramientas externas, y porque muestra un patrón de despliegue ligero (contenedor `python:3.12-slim` sobre Render o Docker) que permite publicar herramientas de terceros a cualquier cliente compatible. No se trata de un modelo con pesos, arquitectura de red neuronal ni parámetros entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: servidor de retransmisión MCP (HTTP streamable, SSE y WebSocket) sobre Python 3.12 |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: código fuente (`boot.py`) y configuración de contenedor |

Otros datos tecnicos del repositorio:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | `scbedre/forgefree-relay` |
| Autor | scbedre |
| Versiones citadas | 1.0.0 y 1.2.0 |
| Descargas | 0 |
| Likes | 1 |
| Pipeline | No disponible |
| Fecha de creacion | 2026-12-29 |
| Fecha de actualizacion | 2027-01-01 |
| Etiquetas | mcp, roblox, forgefree, relay, region:us |
| Imagen base | `python:3.12-slim` |
| Puerto por defecto | 7860 |

## Arquitectura y entrenamiento

El repositorio contiene un servicio de red, no un modelo entrenado. El relay expone tres interfaces: `POST /mcp/{pairing}/{key}` para MCP sobre HTTP streamable, `GET /sse/{pairing}/{key}` para SSE heredado y `WS /device/{pairing}` para la conexión WebSocket saliente que mantiene la app de iPhone. Las herramientas con prefijo `classic_*` las responde el propio relay llamando al servidor Forge original de Rustudio (`CLASSIC_URL`, por defecto `https://rustudio-forge.onrender.com/mcp`), de modo que siguen operativas aunque el teléfono esté desconectado; en ese caso, `tools/list` devuelve las 31 herramientas clásicas.

La biblioteca comunitaria se sirve mediante `POST /community/publish`, `GET /community/list?q=&kind=`, `GET /community/get/{id}`, `GET /community/preview/{id}.png` y `GET /community`. Los datos se almacenan en el directorio indicado por `COMMUNITY_DIR` (por defecto `/tmp/forgefree-community`), con límites configurables (`COMMUNITY_MAX_ITEMS`, 3000 por defecto; `COMMUNITY_ITEM_MAX`, 10 MiB; `COMMUNITY_PER_HOUR`, 20 publicaciones por IP y hora). En la versión 1.2.0 se añade persistencia opcional en un dataset privado de Hugging Face (`HF_TOKEN` y `COMMUNITY_REPO`), con restauración al arranque y recuperación bajo demanda desde `index.json` y `items/<id>.json`; `GET /community/status` indica qué almacén está activo. No hay datos de entrenamiento ni proceso de alineación porque el componente no se entrena.

## Capacidades

- Retransmisión MCP entre clientes de IA remotos y una app móvil que solo abre conexiones salientes.
- Endpoint MCP sobre HTTP streamable y soporte heredado de SSE.
- Ejecución de las 31 herramientas `classic_*` desde el propio relay, incluso con el teléfono offline, delegando en `CLASSIC_URL`.
- Publicación y consulta de una biblioteca comunitaria con búsqueda por texto (`q`) y por tipo (`kind`), descarga individual y previsualizaciones PNG.
- Galería web de recursos en `GET /community`.
- Límites de uso configurables por IP y por tamaño de elemento.
- Persistencia opcional de la biblioteca en un dataset de Hugging Face para sobrevivir a reinicios en discos efímeros.
- Despliegue en contenedor `python:3.12-slim` con un único comando de arranque o mediante `docker build` y `docker run`.

## Casos de uso

- Conectar la app ForgeFree instalada en un iPhone con asistentes de IA que no pueden alcanzar directamente la red del teléfono: el relay expone una URL HTTPS pública y el dispositivo solo necesita una conexión saliente por WebSocket.
- Uso continuado de las herramientas `classic_*` cuando el teléfono está apagado o sin cobertura: el relay atiende las llamadas consultando el servidor Forge original.
- Distribución de recursos para Roblox creados en móvil: la app publica en `POST /community/publish` y otros usuarios los descubren en `GET /community/list` o en la galería HTML.
- Búsqueda curada de recursos en flujos de trabajo de desarrollo: filtros por `q` y `kind` permiten limitar el catálogo a recursos concretos antes de descargarlos con `GET /community/get/{id}`.
- Servidor de herramientas MCP personalizado para equipos pequeños: los límites por IP y por tamaño de elemento (`COMMUNITY_PER_HOUR`, `COMMUNITY_ITEM_MAX`) evitan abusos sin necesidad de infraestructura adicional.
- Despliegue en Render o en un contenedor Docker propio en una sola línea de comando, pensado para hosts con discos efímeros gracias a la copia de seguridad en un dataset de Hugging Face.
- Integración con clientes MCP que exigen transporte SSE heredado, además de los clientes modernos que usan HTTP streamable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un servicio Python sin inferencia de modelos.
- Memoria y CPU mínimas: el despliegue estándar usa `python:3.12-slim`; no se publican cifras concretas de consumo, pero el uso lo determinan el número de conexiones WebSocket y el tamaño de la biblioteca comunitaria.
- Almacenamiento: por defecto en `/tmp/forgefree-community`, con hasta 3000 elementos de 10 MiB cada uno en el peor caso; con `COMMUNITY_REPO` se delega en un dataset de Hugging Face.
- Opciones de despliegue: imagen oficial de Python, Render (campo Docker Command admitido sin comillas) o Docker (`docker build -t forgefree-relay . && docker run -p 7860:7860 forgefree-relay`).
- Variables de entorno relevantes: `PORT`, `CLASSIC_URL`, `CLASSIC_TIMEOUT` (120), `COMMUNITY_DIR`, `COMMUNITY_MAX_ITEMS`, `COMMUNITY_ITEM_MAX`, `COMMUNITY_PER_HOUR`, `RELAY_CALL_TIMEOUT` (150), `RELAY_SRC`, `HF_TOKEN`, `COMMUNITY_REPO`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA, por lo que no procede comparar parámetros, contexto ni rendimiento con modelos de la misma categoría. Las alternativas conceptuales serían otros relays MCP genéricos, pero no se dispone de datos comparativos en la información proporcionada.

| Criterio | `scbedre/forgefree-relay` | Alternativas MCP genericas |
|---|---|---|
| Tipo | Relay MCP específico para ForgeFree/Roblox | No disponible |
| Parametros | No aplica | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Repositorio público en Hugging Face | No disponible |

## Limitaciones y advertencias

- El contenido del repositorio es código de servidor; no hay pesos ni modelo multimodal, de texto o de cualquier otra índole.
- En hosts con discos efímeros, la biblioteca comunitaria se reinicia en cada redespliegue salvo que se configure `COMMUNITY_REPO` junto con un `HF_TOKEN` con permisos de escritura sobre un dataset privado.
- Las herramientas `classic_*` dependen de un servicio externo (`CLASSIC_URL`, por defecto `https://rustudio-forge.onrender.com/mcp`); si ese servidor no está disponible o supera `CLASSIC_TIMEOUT`, esas herramientas fallarán aunque el relay esté operativo.
- El comando de arranque documentado carga `boot.py` de forma remota desde Hugging Face en cada inicio, lo que introduce una dependencia de disponibilidad y de integridad del contenido servido; no se documenta verificación por hash.
- El comando de arranque está deliberadamente sin comillas porque el campo Docker Command de Render no respeta el entrecomillado de shell.
- Los límites por IP (`COMMUNITY_PER_HOUR`) pueden verse afectados en despliegues detrás de proxies o NAT.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el proyecto declara explícitamente que no está afiliado a ForgeGUI ni a Roblox, lo que conviene verificar antes de reutilizarlo en un producto relacionado con esas marcas.
- No se documentan medidas de seguridad adicionales sobre `HF_TOKEN` más allá de mantenerlo únicamente en el servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scbedre/forgefree-relay
- Servidor Forge original referenciado en la documentación: https://rustudio-forge.onrender.com/mcp
- Script de arranque citado: https://huggingface.co/scbedre/forgefree-relay/resolve/main/boot.py
