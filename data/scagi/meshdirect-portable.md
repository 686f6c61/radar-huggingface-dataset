# ScAGI/meshdirect-portable

## Resumen

ScAGI/meshdirect-portable no es un modelo de inteligencia artificial, sino una aplicacion de software publicada como release de codigo fuente en Hugging Face. Se trata de una consola de chat autoalojada y local para un perfil dedicado de OpenClaw, con integracion opcional de un endpoint MCP de solo lectura (SG MCP) y acciones opcionales de espacio de trabajo mediante OpenShell. El repositorio no contiene pesos de modelo, credenciales, endpoints activos ni configuracion de produccion.

El proyecto resuelve un problema de orquestacion y seguridad: permite conversar con un perfil de agente aislado, ejecutar un catalogo fijo de acciones de solo lectura y consultar herramientas MCP verificadas sin exponer acceso generico a shell, escrituras ni red. Requiere Node.js 22 o superior, no tiene dependencias npm y se ejecuta como servidor HTTP en localhost.

Su relevancia actual radica en el enfoque de superficie de ataque minima: no interpreta texto de chat como acciones, rechaza herramientas no verificadas, no ejecuta comandos arbitrarios y exige configuracion explicita del usuario antes de conectar con cualquier servicio. Es, por tanto, una ficha de software y no de modelo, y asi se refleja en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion web local (Node.js 22+, sin dependencias npm); no es un modelo de IA |
| Parametros totales | no disponible (no aplica: no contiene pesos) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo configurado en el gateway OpenClaw) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (interfaz y dictado dependen del navegador y los recursos de idioma instalados) |
| Licencia | no disponible |
| Formato de pesos | no aplica: release de codigo fuente, no pesos (se menciona safetensors/GGUF solo como ausencia) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado. MeshDirect Portable es un cliente/servidor HTTP local escrito para Node.js 22 o superior sin dependencias npm. Se compone de tres integraciones opcionales: un gateway OpenClaw al que envia peticiones a `/v1/chat/completions` con un alias de modelo del tipo `openclaw/<agent-id>`, un endpoint MCP streamable (HTTPS o HTTP en loopback) con una lista blanca de herramientas de solo lectura y cero argumentos, y la CLI de OpenShell para ejecutar un conjunto fijo de acciones de solo lectura dentro de un sandbox Linux dedicado.

El diseno tecnicamente destacable es la restriccion de superficie de accion: MeshDirect envia un conjunto limitado de definiciones de funciones cliente, no reintenta peticiones automaticamente, no interpreta texto de chat normal como accion y solo acepta una solicitud de accion valida y exacta para un ID configurado explicitamente. En modo manual, las propuestas de accion pertenecen a la sesion del navegador, caducan a los 90 segundos y son de un solo uso. No existe fallback a shell del host, ni SSH, ni automatizacion de login, ni ejecucion de cadenas de shell arbitrarias. La configuracion se gestiona con `npm run setup` (que crea `settings.local.json` sin sobrescribir configuraciones existentes) y con valores de token leidos de variables de entorno del sistema operativo.

## Capacidades

- Consola de chat local para un perfil dedicado de OpenClaw con herramientas nativas del servidor deshabilitadas.
- Envio de peticiones a un endpoint Chat Completions configurado explicitamente, con alias de modelo tipo `openclaw/<agent-id>` o `openclaw:<agent-id>`.
- Lista blanca de herramientas MCP de solo lectura y cero argumentos (por ejemplo `current_time` o `lor_rpv16_work_status`), con rechazo de herramientas no soportadas o no verificadas.
- Acciones de solo lectura mediante OpenShell: `git_status`, `git_diff_stat`, cinco commits recientes y listado del espacio de trabajo.
- Modo manual de propuestas de accion con caducidad de 90 segundos y uso unico, y modo opcional de ejecucion automatica de acciones de solo lectura.
- Dictado por microfono con revision previa de la transcripcion; no envia audio a terceros si la reconocimiento en dispositivo no esta disponible.
- Respuestas habladas opcionales con voz del navegador, desactivadas por defecto y sin activacion automatica del microfono.
- Soporte de modo agente mediante prefijo `/agent` o frase explicita del tipo "agent mode, show git status".
- Sin reintentos automaticos en las peticiones.

## Casos de uso

- Consola de chat privada para un agente dedicado: se configura un perfil OpenClaw aislado y el modelo se consulta desde localhost sin exponer el servidor a proxy inverso, tunel remoto o reenvio de puertos a Internet.
- Auditoria de repositorio en solo lectura: mediante OpenShell se consultan `git_status`, `git_diff_stat`, los cinco commits recientes y el listado del espacio de trabajo dentro de un sandbox Linux con montajes de solo lectura y sin egress.
- Consulta de estado de sistemas mediante MCP: se conecta un endpoint MCP dedicado con herramientas de solo lectura y cero argumentos, como `current_time` o `lor_rpv16_work_status`, y se rechaza cualquier herramienta fuera de la lista blanca.
- Flujo de aprobacion humana en acciones sensibles: en modo manual, cada propuesta de accion se generada en la sesion del navegador, caduca a los 90 segundos y solo puede ejecutarse una vez, lo que permite revision antes de ejecutar.
- Dictado de consultas en entornos locales: el boton de microfono transcribe y permite revisar el texto antes de enviarlo, util en sesiones donde no se quiere teclear o donde se prefiere reconocimiento en dispositivo.
- Base para integraciones controladas con agentes: el cliente envia un conjunto limitado de definiciones de funciones y no interpreta texto de chat como accion, lo que sirve como patron para construir consolas con superficie de ataque reducida.
- Verificacion automatizada de rutas HTTP locales: `npm test` ejercita las mismas rutas HTTP locales con servicios de prueba controlados, util en pipelines de integracion del propio proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto no es un modelo de IA y no reporta metricas de rendimiento de inferencia. La model card solo indica que se ejecutaron pruebas automatizadas (`npm test`) y pruebas de humo separadas contra un endpoint SG MCP real de solo lectura y un turno de chat privado de OpenClaw sobre Qwen3; no se verificaron microfono hardware del navegador ni la operacion en vivo en todas las configuraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al proyecto en si; el consumo de GPU depende del modelo servido por el gateway OpenClaw configurado.
- GPU recomendadas: no disponible; el proyecto no requiere GPU y se ejecuta en CPU como servidor Node.js.
- Cabe en consumer GPU: no aplica (es software de cliente/servidor, no un modelo).
- Runtime: Node.js 22 o superior, sin dependencias npm.
- Opciones de despliegue: ejecucion local con `npm start` y apertura del enlace localhost impreso; configuracion mediante `npm run setup` o `settings.example.json`. Se desaconseja explicitamente exponer el servidor HTTP con proxy inverso, tunel remoto o reenvio de puertos a Internet.
- Integraciones opcionales: gateway OpenClaw con endpoint Chat Completions habilitado, endpoint MCP streamable (HTTPS o HTTP en loopback) y CLI de OpenShell instalada con sandbox Linux dedicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la informacion proporcionada porque el artefacto es una aplicacion de software y no un modelo de lenguaje. Como referencia de categoria, se podria comparar con otros clientes de chat locales para gateways compatibles con OpenAI, pero no se dispone de datos de esos proyectos en la informacion suministrada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, y no genera texto por si mismo.
- Licencia no disponible: no se especifica licencia en la informacion proporcionada, por lo que el uso comercial queda sin determinar hasta consultar el repositorio.
- Requiere configuracion manual: no conecta con nada hasta que el usuario aporte sus propias URLs, alias de modelo, rutas de CLI y variables de entorno de token.
- Seguridad operativa: no debe exponerse el servidor HTTP mediante proxy inverso, tunel remoto o reenvio de puertos; la configuracion es privada a la sesion local del usuario.
- OpenClaw: debe usarse un perfil de chat dedicado con todas las herramientas nativas del servidor deshabilitadas; MeshDirect no puede inspeccionar accesos concedidos internamente por otro gateway.
- OpenShell: no hay fallback a shell del host, ni SSH, ni automatizacion de login, ni ejecucion de cadenas de shell arbitrarias; las acciones se limitan a un catalogo fijo de solo lectura.
- MCP: solo se aceptan herramientas de solo lectura y cero argumentos con nombres exactos; no se automatiza el login interactivo OAuth ni su refresco, y la salida de herramientas conectadas debe tratarse como no confiable.
- Voz: la disponibilidad del reconocimiento depende del navegador y de los recursos de idioma instalados; no se verifico hardware de microfono en navegador.
- Verificacion parcial: no se verifico la operacion en vivo en todas las configuraciones y no se incluye envio a concurso.
- Riesgo de alucinacion: no aplica al proyecto en si, pero si al modelo que se configure detras del gateway OpenClaw.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/meshdirect-portable
- Documentacion de configuracion de OpenClaw: https://docs.openclaw.ai/gateway/openai-http-api
- Comandos de sandbox de OpenShell: https://docs.nvidia.com/openshell/dev/how-it-works/sandboxes/overview#execute-commands
