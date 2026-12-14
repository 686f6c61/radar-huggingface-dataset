# Snapkitty/ortho32-mcp

## Resumen

ortho32-mcp es un servidor MCP (Model Context Protocol) sobre stdio implementado en AWK, publicado por el usuario Snapkitty. No es un modelo de lenguaje: es una herramienta de infraestructura que permite a un cliente MCP (por ejemplo, un agente basado en un LLM) invocar utilidades deterministas de procesamiento de texto a través de JSON-RPC 2.0, una peticion por linea en `stdin` y una respuesta por linea en `stdout`. El repositorio se declara intencionadamente pequeno y su proposito es demostrar que el modelo de flujo orientado a registros de AWK es estructuralmente compatible con el procesamiento de mensajes MCP sobre stdio.

El servidor implementa los metodos `initialize`, `notifications/initialized`, `tools/list` y `tools/call`, y expone cinco herramientas: `awk_count`, `awk_fields`, `awk_filter`, `awk_regex` y `awk_transform`. La implementacion es AWK-only, con un parser de frontera JSON propio y determinista adaptado a las formas de peticion MCP soportadas; `jq` no es necesario, aunque se contempla como utilidad de frontera futura. No realiza inferencia de ningun tipo, no ejecuta AWK arbitrario proporcionado por el cliente y no interpola cadenas del cliente en comandos de shell.

Su relevancia actual es acotada pero concreta: sirve como referencia minimalista y auditable de como construir un servidor MCP sin dependencias de runtime pesadas, util para entornos donde se quiere evitar Node.js o Python en la ruta de ejecucion de herramientas. La ficha se redacta a partir de la model card publica; no hay informacion sobre parametros, contexto ni benchmarks porque no es un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor MCP sobre stdio; despacho explicito de metodos en AWK (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (AGPL-3.0 para uso open source; licencia comercial propietaria disponible) |
| Formato de pesos | no disponible (no hay pesos; codigo AWK en `bin/ortho32-mcp.awk`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La arquitectura es un pipeline de linea de comandos: el cliente MCP envia JSON-RPC sobre stdio, el mensaje entra en `bin/ortho32-mcp.awk`, se resuelve el metodo mediante despacho explicito, se ejecutan herramientas AWK deterministas y se emite la respuesta JSON-RPC por `stdout`. Los diagnosticos van a `stderr`; `stdout` es exclusivamente protocolo. El modelo de ejecucion AWK se describe como `record -> pattern/action -> deterministic transformation -> JSON result`.

La implementacion incluye un parser de frontera JSON pequeno y determinista, adaptado a las formas de peticion MCP soportadas. El servidor distingue peticiones, notificaciones, respuestas y errores de protocolo, e ignora las respuestas JSON-RPC que le llegan, como corresponde a un runtime de servidor sobre stdio. El nucleo evita numeros aleatorios, marcas de tiempo en la salida de protocolo, ejecucion de shell a partir de entrada controlada por el cliente, inferencia de LLM y llamadas ocultas a servicios externos, lo que garantiza que, para el mismo estado del servidor y la misma entrada, la salida de las herramientas sea identica. No se documentan datos de entrenamiento, RLHF ni DPO porque no aplican.

## Capacidades

- Servidor MCP sobre stdio con JSON-RPC 2.0, una peticion por linea y una respuesta por linea.
- Metodos soportados: `initialize`, `notifications/initialized`, `tools/list` y `tools/call`.
- Herramienta `awk_count`: cuenta lineas, lineas no vacias y caracteres.
- Herramienta `awk_fields`: divide registros en campos usando un separador explicito.
- Herramienta `awk_filter`: devuelve las lineas que casan con una expresion regular AWK.
- Herramienta `awk_regex`: cuenta las lineas que casan con una expresion regular AWK.
- Herramienta `awk_transform`: aplica `upper`, `lower` o `trim`.
- Esquema JSON explicito por herramienta en la respuesta de `tools/list`.
- Determinismo estricto y replay reproducible de peticiones.
- Separacion de canales: `stdout` solo protocolo, `stderr` para diagnostico.
- No soporta tool calling de LLM, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo.

## Casos de uso

- Integracion MCP en entornos sin Node.js ni Python: un agente puede invocar `awk_count` o `awk_filter` en un host minimo donde solo hay un binario AWK disponible (por ejemplo, Git for Windows incluye `awk.exe`), reduciendo la superficie de dependencias.
- Preprocesado determinista de logs antes de enviarlos a un LLM: `awk_filter` y `awk_regex` permiten recortar lineas relevantes de un fichero de log y pasar solo ese subconjunto al modelo, ahorrando tokens y manteniendo el filtrado auditable.
- Validacion reproducible en pipelines de CI: el harness `npm test` conduce el servidor por stdin/stdout y cubre `initialize`, `tools/list`, `tools/call`, metodo desconocido, herramienta desconocida, argumentos invalidos, peticiones secuenciales, JSON malformado, replay determinista y stdout solo-protocolo; util como prueba de conformidad MCP en integracion continua.
- Extraccion de campos de ficheros delimitados: `awk_fields` con separador explicito sirve para trocear CSV/TSV o salidas de comandos en campos antes de un procesamiento posterior, sin introducir un parser completo.
- Normalizacion de texto en tuberias: `awk_transform` con `upper`, `lower` o `trim` permite homogeneizar cadenas (por ejemplo, correos o identificadores) de forma reproducible en un paso previo a comparaciones o deduplicacion.
- Prototipado y docencia de MCP: el repositorio es deliberadamente pequeno y sirve como referencia para entender el ciclo de vida de un servidor MCP (inicializacion, listado de herramientas, invocacion) sin la complejidad de un SDK completo.
- Entornos con requisitos de auditabilidad: al no haber llamadas externas ni aleatoriedad, el comportamiento es inspeccionable linea a linea, adecuado para sistemas donde se exige trazabilidad criptografica y verificacion formal segun el metodo SnapKitty descrito en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplican metricas de MMLU, HumanEval o GSM8K porque el artefacto no es un modelo de lenguaje. Tampoco se documentan cifras de latencia o throughput del servidor.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia neuronal.
- GPU: no aplica; el servidor se ejecuta en CPU con un interprete AWK.
- Requisito real: un binario AWK compatible (AWK de Unix, `gawk`, `mawk` o el AWK de Git for Windows en `C:\Program Files\Git\usr\bin\awk.exe`).
- Ejecucion en Unix-like: `awk -f bin/ortho32-mcp.awk`.
- Ejecucion en Windows (checkout con Git for Windows): `& "C:\Program Files\Git\usr\bin\awk.exe" -f .\bin\ortho32-mcp.awk`.
- Tests: `npm test`, con la posibilidad de fijar el ejecutable mediante `AWK=/path/to/awk npm test`.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; no aplican. El despliegue es un proceso local conectado por stdio a un cliente MCP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros servidores MCP ni implementaciones comparables, y el artefacto no es un modelo de lenguaje, por lo que la comparacion por parametros, contexto o benchmarks no procede.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe codigo ni responde preguntas; solo ejecuta cinco transformaciones deterministas sobre texto.
- Cobertura de metodos MCP limitada: solo `initialize`, `notifications/initialized`, `tools/list` y `tools/call`; no hay soporte documentado para recursos, prompts ni otras extensiones del protocolo.
- Parser JSON de frontera propio y acotado: esta adaptado a las formas de peticion MCP soportadas, no es un parser JSON general; la integracion con `jq` se describe como trabajo futuro.
- Sin datos de idiomas ni localizacion: la model card no declara idiomas soportados.
- Licencia con restricciones: el codigo es AGPL-3.0 para uso open source; un producto o servicio comercial requiere licencia comercial propietaria de Snapkitty Collective LLC para evitar las obligaciones de comparticion de codigo y de uso en red de la AGPL.
- La model card impone una frontera de autoridad: leer el codigo o hacer fork no concede derechos de despliegue; la ejecucion requiere estado soberano no incluido en el repositorio. Conviene revisar `LICENSE`, `NOTICE` y `SOVEREIGN_METHOD.md` antes de cualquier uso en produccion.
- Metricas de comunidad nulas en el momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de validacion externa.
- Sin datos de latencia, throughput ni pruebas de carga; no hay garantias de rendimiento publicadas.
- Riesgo de sesgo y alucinacion: no aplica al no haber modelo generativo, pero si aplica el riesgo de comportamiento inesperado del parser ante entradas JSON fuera de las formas previstas.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/ortho32-mcp
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/ortho32-mcp
- Licencia: https://huggingface.co/Snapkitty/ortho32-mcp/blob/main/LICENSE
- Metodo soberano: https://huggingface.co/Snapkitty/ortho32-mcp/blob/main/SOVEREIGN_METHOD.md
- Aviso de propiedad intelectual: https://huggingface.co/Snapkitty/ortho32-mcp/blob/main/NOTICE
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
