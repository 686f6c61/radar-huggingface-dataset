# yady99/MoudyAI

## Resumen

MoudyAI (identificador `yady99/MoudyAI`) es un repositorio alojado en Hugging Face por el usuario `yady99` que, segun su model card, corresponde a una aplicacion de escritorio denominada "Moudy AI by MOUDYNET" en su version 0.2.0. No se trata de un modelo de lenguaje con pesos publicados, sino de una aplicacion cliente que actua como agente de IA de escritorio: ofrece chat, navegador integrado, herramientas MCP (Model Context Protocol), sintesis de voz (text-to-speech) y utilidades de desarrollo.

La aplicacion es un agregador multi-proveedor: segun la model card, puede conectarse a Ollama en local, a un modo hibrido local mas nube, a Google AI Studio (Gemini), OpenRouter, NVIDIA NIM, Anthropic (Claude), OmniRoute y llama.cpp mediante una API compatible con OpenAI. Su relevancia radica en que ejemplifica el patron de clientes de agentes que orquestan modelos de terceros en lugar de distribuir pesos propios; sin embargo, el repositorio no aporta informacion tecnica sobre ningun modelo subyacente.

No hay datos sobre arquitectura, numero de parametros, longitud de contexto ni licencia del supuesto modelo. La model card describe unicamente la aplicacion y sus instrucciones de compilacion con `npm`. Cualquier evaluacion tecnica del "modelo" queda, por tanto, limitada a la naturaleza del repositorio como software de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio describe una aplicacion de escritorio Electron + React + TypeScript + Vite, no una arquitectura de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos; el repositorio contiene codigo de aplicacion) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo ni sobre datos de entrenamiento, ya que la model card no describe un modelo propio. Lo que si documenta es la arquitectura del software cliente: una aplicacion de escritorio construida con Electron, React, TypeScript y Vite (mediante `electron-vite`), que integra bibliotecas como `@anthropic-ai/sdk`, `@modelcontextprotocol/sdk`, `@huggingface/transformers`, CodeMirror 6 y Three.js.

Respecto a las innovaciones tecnicas, la model card destaca la capacidad de conectar multiples proveedores de inferencia (Ollama, Google AI Studio, OpenRouter, NVIDIA NIM, Anthropic, OmniRoute y llama.cpp), el soporte de servidores MCP externos, un navegador embebido, un editor de codigo basado en CodeMirror 6 y ejecucion de terminal (PowerShell, CMD y Git Bash). No se menciona proceso alguno de RLHF, DPO ni preentrenamiento con tokens supervisados.

## Capacidades

- Generacion de texto mediante proveedores de terceros; el repositorio no incluye un modelo propio, por lo que las capacidades dependen completamente del proveedor seleccionado.
- Tool calling y function calling a traves del protocolo MCP (Model Context Protocol) mediante el SDK `@modelcontextprotocol/sdk`.
- Funcionalidad de agente de escritorio: control de workspace, lectura y escritura de ficheros y ejecucion de comandos en terminal.
- Navegador integrado dentro de la aplicacion y editor de codigo basado en CodeMirror 6.
- Text-to-speech (sintesis de voz) y utilidades multimedia.
- Capacidades multilingues: no disponibles para el modelo; la documentacion de la aplicacion esta en indonesio e ingles.
- Capacidades especiales: modo hibrido local mas nube mediante Ollama, y conexion a llama.cpp como backend compatible con OpenAI.
- No se documentan capacidades de vision, audio-ingesta ni modo de razonamiento explicito.

## Casos de uso

- Asistente de desarrollo local: la aplicacion permite leer y escribir ficheros del workspace y ejecutar comandos en PowerShell, CMD o Git Bash, integrándose con Ollama o llama.cpp para no depender de un servicio en la nube en sesiones de depuracion o prototipado.
- Orquestacion de agentes con MCP: mediante `@modelcontextprotocol/sdk` se pueden conectar servidores MCP externos y exponer herramientas al modelo elegido, un escenario util para automatizar tareas repetitivas de consulta de ficheros o ejecucion de scripts.
- Chat multi-proveedor con conmutacion: la aplicacion permite alternar entre Gemini, Claude, modeles de OpenRouter o NVIDIA NIM segun coste, latencia o requisitos de privacidad; resulta adecuado para investigacion comparativa de respuestas entre modelos sin cambiar de interfaz.
- Edicion asistida de codigo: con CodeMirror 6 embebido y acceso a ficheros del workspace, se puede usar un modelo local para sugerencias o editor de texto con asistencia de un agente que modifica directamente los ficheros.
- Navegacion web asistida: el navegador integrado permite consultar paginas mientras el agente ejecuta tareas de extraccion o analisis de contenido en una unica ventana de escritorio.
- Accesibilidad y voz: la funcionalidad de text-to-speech permite leer respuestas generadas en voz alta, util en entornos de escritorio donde se necesita interaccion manos libres.
- Despliegue hibrido con privacidad: la opcion "Hybrid" combina un modelo local (Ollama) con uno en nube, permitiendo mantener datos sensibles en la maquina y delegar tareas complejas a un proveedor en la nube.
- Integracion en flujos de desarrollo interno: al soportar llama.cpp como backend compatible con OpenAI, puede conectarse a servidores locales o desplegados en la intranet, encajando en pipelines de CI/CD que necesiten un asistente consultable desde la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible para un modelo concreto, ya que la aplicacion delega la inferencia en proveedores externos o en Ollama/llama.cpp ejecutados por el usuario.
- GPU recomendadas: no disponible; depende enteramente del modelo elegido en Ollama o llama.cpp (modelos de 3B a 70B requieren, en fases habituales, entre 4 y 48 GB de VRAM segun cuantizacion, pero el repositorio no especifica ningun modelo concreto).
- Ejecucion en GPU de consumo: no disponible como requisito de la aplicacion, aunque al no requerir GPU propia la aplicacion en si puede ejecutarse en CPU; la inferencia dependera del backend local elegido.
- Opciones de despliegue: aplicacion de escritorio Electron; backend de inferencia a traves de Ollama, llama.cpp, Google AI Studio, OpenRouter, NVIDIA NIM, Anthropic o OmniRoute. No se documentan despliegues con vLLM, TGI ni OVHcloud AI Endpoints.
- Comandos de compilacion: `npm install`, `npm run typecheck`, `npm run build`, `npm start`; modo desarrollo con `npm run dev`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | MoudyAI (yady99/MoudyAI) | Open WebUI (u otro cliente de agentes) | LM Studio | Msty |
|---|---|---|---|---|
| Tipo | Aplicacion de escritorio con agregador multi-proveedor | Interfaz web autohospedada para Ollama y APIs OpenAI-compatibles | Escritorio para modelos locales | Escritorio multi-proveedor |
| Licencia | no disponible | MIT (para Open WebUI) | Propietaria | Propietaria |
| Modelos propios | no | no | no | no |
| Soporte MCP | si (via SDK) | no disponible en la informacion | no disponible | no disponible |
| Pesos publicados | no | no | no | no |
| Informacion en este repositorio | muy escasa; sin datos de arquitectura ni benchmarks | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos suficientes para comparar con modelos de la misma categoria (modelos de lenguaje con pesos), porque MoudyAI no publica pesos ni metricas de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni model card de un modelo de lenguaje; es una aplicacion cliente que depende de servicios de terceros.
- Sesgos conocidos: no disponibles, al no existir un modelo propio.
- Riesgo de alucinacion: depende del modelo seleccionado en cada proveedor (Gemini, Claude, modelos locales, etc.); la aplicacion no documenta filtros, verificacion de fuentes ni mitigaciones.
- Limitaciones de contexto e idioma: no disponibles; dependen del backend elegido.
- Licencia: no disponible. Antes de usar en produccion es imprescindible verificar la licencia del repositorio y la de las bibliotecas empaquetadas (`@anthropic-ai/sdk`, `@modelcontextprotocol/sdk`, `@huggingface/transformers`, CodeMirror 6, Three.js, Electron, entre otras).
- La ejecucion de comandos en terminal (PowerShell, CMD, Git Bash) y la escritura de ficheros en el workspace implican riesgos de seguridad: es recomendable aislar la aplicacion en un entorno controlado y revisar las acciones del agente.
- No hay evidencia de pruebas (descargas: 0, likes: 0) ni de versiones publicadas; el proyecto podria encontrarse en fase muy temprana.
- La documentacion de la model card esta fundamentalmente en indonesio; la terminologia西班牙 ha sido interpretada a partir del texto publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yady99/MoudyAI
- No se han proporcionado en la busqueda web otros enlaces (paper, blog, repositorio de codigo, demo ni documentacion adicional) para MoudyAI.
