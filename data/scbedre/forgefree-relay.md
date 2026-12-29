# scbedre/forgefree-relay

## Resumen

ForgeFree MCP relay 1.0.0 es un servidor de retransmisión en la nube publicado por el usuario scbedre en Hugging Face, no un modelo de lenguaje. Su función es exponer la aplicación iOS ForgeFree, un estudio gratuito de recursos para juegos de Roblox, mediante un enlace HTTPS público compatible con el protocolo MCP (Model Context Protocol), de modo que cualquier asistente de IA (Claude, ChatGPT, Codex, Gemini, Rustudio, Hark y otros) pueda invocar sus herramientas. El teléfono solo mantiene una conexión saliente por WebSocket hacia el relay.

El relay resuelve el problema de conectar una app móvil sin IP pública ni servidor entrante con clientes de IA en la nube: publica endpoints Streamable HTTP (`POST /mcp/{pairing}/{key}`), SSE heredado (`GET /sse/{pairing}/{key}`) y un WebSocket por dispositivo (`WS /device/{pairing}`). Además, las herramientas `classic_*` las responde el propio relay llamando al servidor Rustudio Forge original (`CLASSIC_URL`, por defecto `https://rustudio-forge.onrender.com/mcp`), por lo que siguen funcionando aunque el teléfono esté desconectado; en ese caso `tools/list` devuelve 31 herramientas clásicas.

Incluye una biblioteca comunitaria con publicación, búsqueda, consulta, vista previa PNG y galería (`POST /community/publish`, `GET /community/list?q=&kind=`, `GET /community/get/{id}`, `GET /community/preview/{id}.png`, `GET /community`) almacenada en disco en `COMMUNITY_DIR`. Se distribuye como imagen Docker `python:3.12-slim` con un script de arranque (`boot.py`) y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; es un servidor relay MCP (HTTP/SSE/WebSocket) sobre Python 3.12 |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica; se distribuye como script `boot.py` y Dockerfile (imagen `python:3.12-slim`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: el artefacto es un servicio web. Expone tres superficies de protocolo: Streamable HTTP MCP en `POST /mcp/{pairing}/{key}`, SSE heredado en `GET /sse/{pairing}/{key}` y WebSocket de dispositivo en `WS /device/{pairing}`. Las herramientas con prefijo `classic_*` se resuelven en el relay mediante llamadas al servidor Rustudio Forge (`CLASSIC_URL`, con `CLASSIC_TIMEOUT` de 120 segundos por defecto), de forma que el cliente MCP obtiene las 31 herramientas clásicas incluso con el teléfono fuera de línea.

La capa comunitaria persiste en disco (`COMMUNITY_DIR`, por defecto `/tmp/forgefree-community`) con límites configurables: `COMMUNITY_MAX_ITEMS` (3000), `COMMUNITY_ITEM_MAX` (10 MiB) y `COMMUNITY_PER_HOUR` (20 publicaciones por IP y hora). Otros parámetros de entorno son `PORT`, `RELAY_CALL_TIMEOUT` (150) y `RELAY_SRC`. El arranque recomendado en Render usa una imagen estándar `python:3.12-slim` con el comando `python -c exec(__import__('urllib.request').request.urlopen('https://huggingface.co/scbedre/forgefree-relay/resolve/main/boot.py').read())`, sin comillas para que el campo Docker Command no interprete el shell; alternativamente, `docker build -t forgefree-relay . && docker run -p 7860:7860 forgefree-relay`.

## Capacidades

- Retransmisión MCP sobre Streamable HTTP y SSE heredado para clientes de IA compatibles con MCP.
- Conexión saliente por WebSocket desde la app iOS ForgeFree emparejada mediante `pairing` y `key`.
- Ejecución de 31 herramientas `classic_*` en el propio relay contra `CLASSIC_URL`, con funcionamiento degradado cuando el teléfono está desconectado.
- Biblioteca comunitaria: publicación, listado con filtro por consulta y tipo (`q`, `kind`), obtención por identificador, vista previa en PNG y galería HTML.
- Límites de abuso por IP (20 publicaciones por hora) y por tamaño de elemento (10 MiB) y número total (3000).
- No incluye generación de texto, visión, audio, tool calling propio del modelo ni capacidades de razonamiento; esas funciones recaen en el cliente de IA que consume el relay.

## Casos de uso

- Integración de la app ForgeFree con asistentes de IA: el usuario empareja el teléfono y obtiene una URL HTTPS que Claude, ChatGPT, Codex o Gemini pueden usar como servidor MCP sin abrir puertos ni exponer la red doméstica.
- Acceso a herramientas de creación de recursos de Roblox desde el escritorio: las 31 herramientas `classic_*` se sirven desde el relay llamando a Rustudio Forge, de modo que el flujo no se interrumpe si el iPhone se desconecta o queda en segundo plano.
- Galería y catálogo comunitario de recursos: publicación con `POST /community/publish` y exploración con `GET /community/list?q=&kind=` y `GET /community`, útil para compartir assets entre usuarios con moderación básica por cuota.
- Despliegue autogestionado en Render u otro proveedor de contenedores: con variables de entorno se ajustan `CLASSIC_URL`, `COMMUNITY_DIR` y los límites; conviene montar un disco persistente porque, con discos efímeros, la biblioteca se reinicia en cada redeploy.
- Pruebas de clientes MCP: el relay sirve como endpoint de pruebas para validar integraciones con Streamable HTTP y con el transporte SSE heredado.
- Puente para aplicaciones móviles tras NAT o CGNAT: el patrón de conexión saliente por WebSocket permite exponer capacidades de un dispositivo sin IP pública, reutilizable en otros proyectos con requisitos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al no ser un modelo de IA, no requiere VRAM ni GPU; el consumo es el de un proceso Python sirviendo HTTP y WebSocket.
- Se ejecuta en la imagen `python:3.12-slim`; en local, `docker run -p 7860:7860 forgefree-relay` expone el puerto 7860 (`PORT` configurable).
- Despliegue recomendado en un proveedor de contenedores con HTTPS gestionado (el README cita Render) y, si se quiere conservar la biblioteca comunitaria, un disco persistente montado en `COMMUNITY_DIR`.
- Consumo de disco acotado por `COMMUNITY_MAX_ITEMS` (3000 elementos) y `COMMUNITY_ITEM_MAX` (10 MiB por elemento).
- Latencia y throughput no disponibles; dependen de la red hacia `CLASSIC_URL` y de los timeouts `CLASSIC_TIMEOUT` (120 s) y `RELAY_CALL_TIMEOUT` (150 s).

## Comparativa con modelos similares

| Alternativa | Naturaleza | Licencia | Notas |
|---|---|---|---|
| scbedre/forgefree-relay | Relay MCP en la nube con biblioteca comunitaria | MIT | Objeto de esta ficha |
| Servidor Rustudio Forge (`rustudio-forge.onrender.com/mcp`) | Servidor MCP de origen al que el relay delega las herramientas `classic_*` | No disponible | Dependencia externa configurable via `CLASSIC_URL` |
| Servidores MCP oficiales de clientes de IA | Implementaciones de referencia del protocolo | Variable segun proveedor | No disponibles como alternativas equivalentes en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otros relays comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto no está afiliado a ForgeGUI ni a Roblox, tal como declara el autor; no debe presentarse como herramienta oficial.
- La biblioteca comunitaria se guarda en disco local y, en hosts con almacenamiento efímero, se pierde en cada redeploy si no se monta un disco persistente en `COMMUNITY_DIR`.
- La disponibilidad de las herramientas `classic_*` depende del servicio externo en `CLASSIC_URL`; su caída o latencia afecta a las respuestas del relay (timeouts de 120 y 150 segundos).
- Cualquier persona con el par `pairing` y `key` puede acceder a los endpoints MCP; no se documentan mecanismos adicionales de autenticación, por lo que conviene no reutilizar claves y proteger las URL.
- El límite de 20 publicaciones por IP y hora es la única contención documentada contra abuso en la biblioteca comunitaria; no se describe moderación de contenido.
- No hay modelo, pesos, idiomas ni contexto asociados; las etiquetas de Hugging Face (`mcp`, `roblox`, `forgefree`, `relay`) describen un servicio, no una red neuronal.
- Descargas y likes registrados en Hugging Face: 0, lo que indica ausencia de adopción o de verificación pública en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/scbedre/forgefree-relay
- Script de arranque referenciado: https://huggingface.co/scbedre/forgefree-relay/resolve/main/boot.py
- Servidor Rustudio Forge por defecto: https://rustudio-forge.onrender.com/mcp
