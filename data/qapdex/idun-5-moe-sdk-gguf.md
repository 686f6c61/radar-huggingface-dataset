# Qapdex/Idun-5-MoE-sdk-GGUF

## Resumen

Idun-5-MoE-sdk-GGUF es un paquete de integración y agente de herramientas (tool-agent) local publicado por Qapdex bajo licencia MIT. No se trata de un modelo de lenguaje entrenado desde cero, sino de un SDK en Python que orquesta un modelo GGUF servido mediante Ollama, exponiendo una interfaz compatible con OpenAI, una CLI, un cliente Python y un servidor MCP (JSON-RPC). El repositorio de Hugging Face actúa como punto de distribución del paquete `idun-gguf`, que replica 1:1 el patrón del proyecto `idun-sdk` original, sustituyendo Azure Cloud por inferencia local.

El modelo por defecto que utiliza el SDK es `qwen3:8b` en cuantización Q4_K_M (~5,2 GB), aunque la arquitectura permite intercambiarlo por alternativas como `qwen3:14b`, `llama3.1:8b` o `mistral-nemo:12b`. El sistema incorpora un registro de siete herramientas (búsqueda web vía DuckDuckGo, memoria vectorial con ChromaDB, operaciones de fichero y ejecución de código Python) y devuelve la trayectoria completa del agente (`.text` con la respuesta final y `.steps` con los pasos intermedios).

Su relevancia actual radica en que ofrece un patrón reproducible para desplegar agentes con function calling en local, sin dependencia de APIs en la nube, con requisitos modestos (~8 GB de RAM y ~5,2 GB de disco) y compatible con MCP, el protocolo emergente para conectar modelos con herramientas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDK/agente de herramientas sobre modelo GGUF servido por Ollama (modelo por defecto: qwen3:8b) |
| Parametros totales | no disponible (depende del modelo subyacente; por defecto 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo por defecto); otras según el GGUF elegido en Ollama |
| Idiomas soportados | en, de |
| Licencia | MIT |
| Formato de pesos | GGUF (servido vía Ollama) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo propio ni documenta un proceso de entrenamiento. Se trata de un paquete de software (`idun-gguf`) cuya arquitectura se organiza en capas: una CLI basada en Click (`cli.py`), un servidor MCP con JSON-RPC (`mcp_server.py`), un cliente (`client.py`) que expone `IdunLocalClient.complete()` devolviendo un objeto `Response` con `.text` y `.steps`, y un registro de herramientas que ejecuta las llamadas decididas por el modelo. La capa de inferencia se delega en Ollama en `localhost:11434`, que expone una API compatible con OpenAI.

El flujo de datos es: el usuario envía un prompt por CLI, Python o MCP; el cliente envía el prompt junto con las definiciones de herramientas a Ollama; el modelo decide responder o invocar una herramienta; el registro ejecuta la llamada y devuelve el resultado al modelo, que continúa el bucle hasta producir la respuesta final. No se documentan datos de entrenamiento, tokens procesados ni técnicas de RLHF/DPO, ya que el comportamiento del agente depende del modelo GGUF subyacente seleccionado.

## Capacidades

- Orquestación de agentes con bucle multi-paso y trayectoria completa expuesta al usuario (`.steps`).
- Function calling / tool calling sobre modelos GGUF con soporte nativo en Ollama.
- Siete herramientas integradas: `web_search` (DuckDuckGo), `memory_search` y `memory_save` (memoria vectorial con ChromaDB), `file_read`, `file_write`, `file_list` y `code_executor` (ejecución de Python con timeout).
- Interfaz compatible con OpenAI para integración con clientes existentes.
- Servidor MCP con métodos `tools/list` y `tools/call` (herramienta `idun_chat`), apto para integrarse en ecosistemas de agentes que hablan MCP.
- Salida en texto plano o JSON (`--json`) tanto en modo `chat` como en modo `trace`.
- Soporte de system prompt personalizado y selección de modelo alternativo por línea de comandos (`--model`).
- Idiomas declarados: inglés y alemán.

## Casos de uso

- Atención al cliente automatizada en local: el agente puede gestionar conversaciones multi-turno con acceso a memoria vectorial (`memory_save`/`memory_search`) para recordar el contexto del cliente entre sesiones, sin enviar datos a la nube.
- Automatización de investigación: combinación de `web_search` con `memory_save` permite construir un pipeline que busca en DuckDuckGo, indexa resultados y responde con citas, útil para informes técnicos recurrentes.
- Asistente de desarrollo en estación de trabajo: `file_read`, `file_write` y `code_executor` permiten al agente leer código, proponer parches y ejecutar tests de Python en un entorno controlado con timeout.
- Integración en IDE o editor vía MCP: el servidor JSON-RPC expone `idun_chat` como herramienta consumible por clientes MCP, lo que facilita incorporar el agente a flujos de edición asistida.
- Procesamiento de documentos locales con privacidad: al ejecutarse sobre Ollama en `localhost`, el agente puede indexar y consultar ficheros sensibles sin salida de datos a servicios externos.
- Prototipado de agentes con function calling: el SDK sirve como plantilla reproducible para evaluar modelos GGUF (qwen3:8b, llama3.1:8b, mistral-nemo:12b) en tareas de tool use antes de migrar a producción.
- Despliegue en hardware modesto: con ~8 GB de RAM y ~5,2 GB de disco, es viable en portátiles y mini-PC para tareas de automatización personal o entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: ~8 GB libres para el modelo por defecto (`qwen3:8b`); mayor si se usa `qwen3:14b` o `mistral-nemo:12b`.
- Disco: ~5,2 GB para `qwen3:8b` en Q4_K_M.
- GPU: no se especifican modelos recomendados; el diagrama de la model card indica inferencia en CPU. Ollama puede acelerar por GPU si está disponible, pero no se documentan requisitos de VRAM.
- Consumer GPU: no confirmado; el diseño apunta a CPU como opción válida.
- Software: Python ≥ 3.10, Ollama, dependencias `duckduckgo-search`, `chromadb` y `click`.
- Despliegue: Ollama (`ollama serve`, `ollama pull qwen3:8b`), CLI `idun-gguf`, cliente Python `IdunLocalClient` y servidor MCP `python3 -m idun_gguf.mcp_server`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelo subyacente | Herramientas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Idun-5-MoE-sdk-GGUF (idun-gguf) | SDK/agente local | GGUF vía Ollama (qwen3:8b por defecto) | 7 integradas + MCP | MIT | Local (Ollama) |
| idun-sdk (proyecto original de Qapdex) | SDK/agente cloud | Azure Cloud | no disponible | no disponible | Cloud |
| Frameworks de agentes genéricos (p. ej. LangChain) | Librería de orquestación | Cualquiera | Configurables por el usuario | Varía | Local o cloud |

La comparación con frameworks genéricos es cualitativa: idun-gguf aporta un conjunto de herramientas predefinido y un servidor MCP listo para usar, mientras que las librerías de orquestación exigen mayor configuración pero ofrecen más flexibilidad. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado propio: las capacidades reales dependen del GGUF seleccionado en Ollama (por defecto `qwen3:8b`).
- Idiomas declarados limitados a inglés y alemán; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo subyacente; las herramientas de búsqueda y memoria pueden mitigarlo, pero no lo eliminan.
- `code_executor` ejecuta código Python arbitrario: requiere aislamiento (contenedor, sandbox) antes de exponerlo en producción.
- `file_read`/`file_write` operan sobre el sistema de ficheros local; deben restringirse a directorios controlados.
- `web_search` depende de DuckDuckGo, sujeto a límites de tasa y cambios de interfaz.
- El repositorio registra 0 descargas y 1 like, lo que sugiere adopción muy temprana y escasa validación comunitaria.
- No se documentan benchmarks, latencias ni límites de contexto; la evaluación en producción requiere pruebas propias.
- Licencia MIT permite uso comercial, pero las licencias de los modelos GGUF subyacentes (qwen3, llama3.1, mistral-nemo) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Qapdex/Idun-5-MoE-sdk-GGUF
- Repositorio idun-sdk (referencia del autor): https://github.com/qapdex-maker/idun-sdk
- Ollama: https://ollama.com/install.sh
- Modelo por defecto qwen3:8b (vía Ollama): `ollama pull qwen3:8b`
