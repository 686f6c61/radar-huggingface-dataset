# ScAGI/meshdirect-portable

## Resumen

MeshDirect Portable no es un modelo de lenguaje, sino una consola de chat local y autoalojada (source release) para un perfil dedicado de OpenClaw, con un endpoint MCP de SG opcional en modo solo lectura y acciones opcionales sobre un workspace de OpenShell. La publica el usuario ScAGI en Hugging Face con las etiquetas software, openclaw, mcp y openshell, y el propio autor aclara de forma explicita que el repositorio no contiene pesos de modelo ni una aplicacion alojada.

El paquete resuelve la orquestacion segura entre un cliente de chat, un gateway compatible con Chat Completions y un conjunto muy restringido de herramientas: solo acciones fijas de solo lectura (git status, estadisticas de diff, cinco commits recientes y listado de workspace) y herramientas MCP sin argumentos y de solo lectura enumeradas por nombre exacto. No ejecuta texto de comandos generado por el modelo, no ofrece fallback a shell del host, no hace reintentos automaticos y no incorpora credenciales ni endpoints en la distribucion.

Su relevancia es acotada pero concreta: es un ejemplo de integracion de agentes con superficie de ataque minima, pensada para demos y evaluaciones reproducibles. El unico dato de modelo mencionado en la documentacion es que las pruebas de humo verificaron un turno de chat privado de solo chat sobre Qwen3, sin especificar version ni tamanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: software de consola de chat en Node.js 22 o superior, sin dependencias npm; no es un modelo de lenguaje |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; la ventana depende del backend OpenClaw y del modelo configurado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible; la interfaz y el dictado dependen del navegador y de los recursos de idioma instalados |
| Licencia | no disponible |
| Formato de pesos | No aplica: distribucion de codigo fuente, sin pesos; la configuracion se gestiona con `settings.local.json` y `settings.example.json` |

## Arquitectura y entrenamiento

El componente es un servidor HTTP local (puerto de ejemplo 8878) que expone una interfaz de chat y actua como cliente de tres integraciones: un endpoint `/v1/chat/completions` de OpenClaw, un endpoint MCP streamable sobre HTTPS o loopback HTTP, y la CLI de OpenShell dentro de un sandbox Linux dedicado. La comunicacion con OpenClaw requiere un perfil de chat dedicado con todas las herramientas nativas del lado del servidor desactivadas y un endpoint Chat Completions habilitado de forma explicita; el modelo se referencia con un alias del tipo `openclaw/<agent-id>` o `openclaw:<agent-id>` en versiones antiguas.

No hay entrenamiento ni ajuste de pesos: no existe modelo propio. Las garantias de seguridad se implementan en el codigo, no en el modelo. MeshDirect envia una lista limitada de definiciones de funciones al cliente; si el gateway las elimina, el usuario puede iniciar la peticion con `/agent` y enviar la transcripcion, y la aplicacion acepta una solicitud de accion valida y exacta solo para un identificador configurado explicitamente. El texto normal de chat nunca se interpreta como accion. Las propuestas en modo manual pertenecen a la sesion del navegador, caducan a los 90 segundos y son de un solo uso. Las herramientas MCP no permitidas o no verificadas se rechazan, no se redirigen. El repositorio excluye nombres de maquinas, endpoints activos, credenciales, configuracion OAuth, perfiles de escritorio, logs de produccion y ficheros del propietario.

## Capacidades

- Chat multi-turno local contra un perfil de OpenClaw, con transcripcion de voz a texto mediante el boton de microfono, edicion de la transcripcion antes del envio y respuestas habladas desactivadas por defecto.
- Modo demo de solo lectura accesible en la pestana correspondiente o anadiendo `/demo` a la direccion local, sin claves de API ni conexion a modelo; muestra dos ejecuciones medidas de Checkpoint Watch con datos sinteticos.
- Llamada a herramientas MCP de solo lectura y sin argumentos, habilitadas por nombre exacto (por ejemplo `current_time` o `lor_rpv16_work_status`), siempre que el servidor publique anotaciones adecuadas.
- Ejecucion de un catalogo fijo de acciones de solo lectura en un sandbox de OpenShell: git status, estadisticas de diff en staging, cinco commits recientes y listado de workspace.
- Flujo de aprobacion manual con caducidad de 90 segundos y uso unico por propuesta, o ejecucion automatica opcional de las acciones de solo lectura listadas.
- Revocacion inmediata al desactivar OpenShell: se invalidan las propuestas no ejecutadas y se desactiva la CLI, pero el chat y las llamadas MCP de solo lectura elegibles siguen disponibles.
- No soporta ejecucion de cadenas de shell arbitrarias, SSH, automatizacion de login, reintentos automaticos ni dispatch generico de backend.
- No se declaran capacidades de razonamiento, generacion de codigo, matematicas o vision propias: dependen por completo del modelo que sirva el backend configurado.

## Casos de uso

- Auditoria rapida de repositorios en local: el usuario pregunta por el estado del arbol de trabajo y el modelo puede proponer la accion fija `git_status`, que se ejecuta en el sandbox sin que el texto generado por el modelo se convierta en comando. Aporta trazabilidad porque cada propuesta pertenece a la sesion del navegador y caduca en 90 segundos.
- Revision de cambios antes de un commit: la accion `git_diff_stat` devuelve estadisticas del diff en staging y `git_recent_commits` muestra los cinco ultimos commits, lo que permite al asistente contextualizar una revision sin acceso de escritura al repositorio.
- Demostraciones de agentes seguras para evaluadores: la pestana de demo de solo lectura funciona sin claves de API ni modelo conectado, usando dos ejecuciones medidas de Checkpoint Watch con datos sinteticos, lo que evita depender de una inferencia en vivo durante una presentacion.
- Integracion de herramientas MCP acotadas: conectando un endpoint MCP que publique anotaciones de solo lectura, el asistente puede consultar herramientas concretas como `current_time` o el estado de un recurso interno, con una lista de permitidos por nombre exacto y sin acceso a dispatch genericos ni escrituras.
- Consola de operador con separacion de privilegios: al apuntar a un perfil de chat dedicado de OpenClaw con herramientas nativas del servidor desactivadas, se limita lo que el gateway puede hacer internamente y se controla que la consola no pueda inspeccionar esos permisos.
- Captura de notas por voz en escritorio: el dictado con revision previa del texto resulta adecuado para documentar incidencias o pedir consultas de estado sin escribir, con la garantia de que el audio no se envia silenciosamente a otro destino cuando el reconocimiento en dispositivo no esta disponible.
- Entorno de pruebas de politicas de sandbox: las pruebas automatizadas (`npm test`) ejercitan las mismas rutas HTTP locales con servicios de prueba controlados, lo que sirve para validar cambios de configuracion antes de llevarlos a un entorno real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica, ademas, en el sentido habitual: el repositorio no distribuye pesos ni un modelo entrenado, por lo que no existen metricas como MMLU, HumanEval o GSM8K. La unica verificacion reportada es cualitativa: pruebas de humo separadas comprobaron un endpoint MCP real de solo lectura y un turno privado de solo chat en OpenClaw sobre Qwen3; no se verificaron el hardware de microfono del navegador ni el funcionamiento en vivo en todas las configuraciones.

## Requisitos de hardware

- No requiere VRAM propia: el repositorio no contiene pesos. Los requisitos son Node.js 22 o superior y un navegador con acceso a `localhost`.
- La memoria y la GPU las determina el backend que sirva el modelo configurado en el campo `model` de la configuracion; no se especifican GPU recomendadas, modelos de tarjeta ni tamanos de cuantizacion en la documentacion.
- El despliegue se realiza como servicio HTTP local iniciado con `npm start`, sin dependencias npm, y con la configuracion en `settings.local.json` y los secretos en variables de entorno del sistema operativo.
- OpenShell requiere la instalacion previa de su CLI y la creacion de un sandbox Linux dedicado con montajes de solo lectura, sin secretos en el workspace y sin salida a red.
- No se publican cifras de latencia ni de throughput; la latencia percibida dependera del gateway de OpenClaw y del modelo subyacente.
- El servidor no debe exponerse mediante proxy inverso, tunel remoto ni redireccion de puertos a Internet; el uso esta pensado para la sesion local del usuario.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la informacion proporcionada, porque MeshDirect Portable es una aplicacion cliente y no un modelo de lenguaje. La unica referencia de modelo aparece en la verificacion de pruebas: Qwen3 fue el modelo usado en un turno de solo chat a traves de OpenClaw, pero no se indica version, tamano ni configuracion alguna.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse el permiso de uso comercial ni la redistribucion del codigo.
- No hay pesos ni modelo propio: todas las capacidades de generacion dependen del backend OpenClaw configurado y su calidad no esta caracterizada.
- Inseguro por diseno si se configura mal: si se apunta a un gateway generalista o compartido, o a un perfil con herramientas nativas habilitadas, la consola no puede inspeccionar los permisos concedidos internamente por otro gateway.
- El repositorio no incluye credenciales, endpoints ni configuracion OAuth; hasta que el usuario no la aporte, la aplicacion no puede conectarse a nada, y no automatiza el login OAuth interactivo ni la renovacion de tokens.
- La salida de las herramientas conectadas debe tratarse como no confiable.
- El dictado depende del navegador y de los recursos de idioma instalados; donde no exista reconocimiento en dispositivo, la aplicacion no envia audio a otro destino, pero tampoco transcribe automaticamente.
- No se ha verificado el hardware de microfono del navegador ni el funcionamiento en vivo en todas las configuraciones; tampoco se incluye una contribucion de concurso.
- Las pruebas reportadas se limitan a servicios de prueba controlados, un endpoint MCP real de solo lectura y un turno de solo chat en OpenClaw; el analisis de seguridad se apoya en dichas pruebas y en el diseno del codigo, no en una auditoria externa publicada.
- Riesgo de interpretacion erronea del texto de chat como accion: mitigado por diseno, ya que las acciones solo se aceptan con el prefijo `/agent` y un identificador configurado explicitamente, pero conviene documentar ese flujo para los operadores.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/meshdirect-portable
- Configuracion del estandar Chat Completions de OpenClaw: https://docs.openclaw.ai/gateway/openai-http-api
- Comandos de sandbox de OpenShell (documentacion de NVIDIA): https://docs.nvidia.com/openshell/dev/how-it-works/sandboxes/overview#execute-commands
