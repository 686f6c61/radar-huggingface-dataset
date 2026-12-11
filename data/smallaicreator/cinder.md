# SmallAICreator/cinder

## Resumen

Cinder no es un modelo de lenguaje, sino una aplicación Android de código abierto que actúa como cliente móvil del CLI oficial de Claude Code. Desarrollada por SmallAICreator, permite ejecutar el binario `claude` de Anthropic dentro de un sandbox Linux autocontenido (proot con rootfs Alpine de 4 MB) sobre teléfonos arm64-v8a, con una interfaz Jetpack Compose que renderiza la salida como un transcript conversacional. El binario no se distribuye con la app: se descarga en tiempo de ejecución desde los servidores de Anthropic y se autentica mediante el OAuth propio del CLI.

Su relevancia radica en la ingeniería de portabilidad: hacer funcionar un binario Linux de aproximadamente 250 MB enlazado dinámicamente contra musl en Android, sin root, requirió fijar `targetSdk = 28` (porque API 29+ prohíbe ejecutar binarios desde el directorio de datos escribible de la app), resolver el renombrado silencioso de assets `.gz` por parte de aapt y construir un puente JNI PTY para flujos interactivos. Es una pieza de infraestructura de cliente, no un modelo entrenado, por lo que las secciones de arquitectura de red neuronal, benchmarks y cuantización no aplican.

La ficha se redacta con la información disponible en la model card y en los metadatos de Hugging Face; los campos no cubiertos se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (aplicación Android cliente; UI Jetpack Compose sobre sandbox proot + Alpine aarch64) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la ventana real se lee del CLI de Claude Code y se rastrea por conversación) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (la UI y el CLI dependen de Claude Code; la model card no especifica idiomas) |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay pesos; el binario `claude` se descarga en runtime desde npm/Anthropic) |
| Tamano del repositorio | 0,6 GB |
| Plataforma | Android arm64-v8a, instalación por sideload |
| `targetSdk` | 28 (deliberado, para permitir ejecución de binarios desde el directorio de datos) |
| Sandbox | proot + rootfs Alpine musl aarch64 de 4 MB en almacenamiento privado de la app |
| Puente con el CLI | `claude --print --input-format stream-json --output-format stream-json` + PTY JNI |
| Autenticación | OAuth del propio CLI; la app no introduce ni almacena claves API |
| Descargas en Hugging Face | 0 |
| Likes | 0 |
| Fecha de creación | 2026-09-02 |
| Última actualización | 2026-11-03 |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal implicada. La arquitectura del proyecto se organiza en cinco capas: interfaz en Jetpack Compose (transcript, tarjetas de herramientas, diffs, canvas de código, terminal y pantalla de configuración); puente que invoca el CLI de Anthropic en modo stream-json más un PTY JNI para flujos interactivos; sandbox basado en proot con un rootfs Alpine musl aarch64 de 4 MB; motor, que es el binario `claude` descargado en tiempo de ejecución y nunca empaquetado; y autenticación delegada al OAuth del CLI.

Las decisiones técnicas documentadas por el autor son las siguientes. El binario de Claude Code para `linux-arm64-musl` es dinámico y su intérprete es `/lib/ld-musl-aarch64.so.1`, una ruta absoluta que Android no expone y que no se puede crear sin root, de ahí el uso de proot con Alpine (4 MB frente a los aproximadamente 400 MB de una imagen Debian). Se fija `targetSdk = 28` porque las apps con API 29 o superior no pueden ejecutar binarios desde su propio directorio de datos escribible, lo que explica que la distribución sea solo por sideload (Play Store exige un target API actual). Además, aapt descomprime y renombra assets `.gz`, por lo que `assets/rootfs.tar.gz` llega como `assets/rootfs.tar` y provoca FileNotFoundException al abrirlo; el bootstrap debe contemplar ese comportamiento.

## Capacidades

- Ejecución del CLI real de Claude Code en el teléfono dentro de un sandbox Linux incluido en la app.
- Transcript de chat al estilo de Claude Code con tarjetas de herramientas, diffs de edición y resultados colapsables.
- Canvas de código: los bloques cercados se renderizan como paneles desplazables con botón de copia.
- Estado de archivo en vivo por operación: creación, edición con recuento de líneas añadidas y eliminadas, append y borrado.
- Marcador de turno en vivo con estados `working…`, `thinking… ~N tokens` y `responding… ~N tokens`, reloj y nivel de esfuerzo.
- Parada por agente: los subagentes muestran spinner mientras corren y tick al terminar, con parada individual conectada a `stop_task`.
- Renderizado de Markdown y LaTeX (encabezados, listas, tablas, citas, enlaces, código en línea y matemáticas en `$…$`, `$$…$$` y `\(…\)`) sin WebView ni KaTeX.
- Prompts de permiso en el móvil con el comando o la ruta reales y tarjeta de permitir/denegar; los seis modos del CLI (`plan`, `manual`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`) son seleccionables.
- Lectura real de la ventana de contexto desde el CLI, rastreada por conversación.
- Panel de subagentes colapsable con nombres y salida acumulada.
- Toggle de "ultracode" con resaltado al escribir la palabra clave y omisión de un solo turno.
- Entrada por voz, con envío opcional al terminar el reconocimiento.
- Búsqueda dentro de la conversación y pantalla de ajustes con buscador.
- Supervivencia en segundo plano: servicio en primer plano y wake lock mantienen el proceso mientras hay un turno en vuelo, ya que el CLI es hijo de ese proceso.
- Actualizador del CLI que comprueba la versión instalada y actualiza en el sitio.
- Navegación atrás por capas (vista previa, cajón, búsqueda, chat) y, en la raíz, paso a segundo plano en lugar de finalizar.
- Marcadores de despertar para turnos iniciados por monitor en segundo plano, tarea finalizada o disparo programado.
- Inicio de sesión con cuenta de Anthropic mediante `/login` en el chat (OAuth del CLI sobre PTY real).
- Historial de sesiones en cajón lateral con reanudación mediante `--resume`.
- Selector de modelo en vivo que consulta `/v1/models` con la credencial OAuth almacenada.
- Terminal integrado, subida de archivos y descarga con un toque de los archivos creados por el agente.
- Limpieza de workspace con un toque sobre `/workspace`, sin tocar el CLI, el rootfs musl ni las toolchains instaladas.
- Gestión de paquetes sin root: `apk add`, `npm -g`, `pip install` y herramientas de compilación/descompilación de APK.

## Casos de uso

- Desarrollo asistido desde el móvil: revisar y aplicar cambios de código en un repositorio mientras se está fuera del escritorio, aprovechando el transcript con diffs y el canvas de código con botón de copia.
- Revisión de parches en movilidad: usar los estados de archivo en vivo (`file edited · +12 −3 lines`) para validar qué tocó exactamente el agente antes de confirmar el cambio en el repositorio.
- Automatización de tareas programadas: lanzar turnos desde un monitor en segundo plano o una tarea programada y distinguirlos por los marcadores de despertar, útil para informes periódicos o comprobaciones de estado.
- Orquestación de subagentes: supervisar varios agentes en el panel de subagentes y detener individualmente el que se desvíe mediante `stop_task`, sin abortar el turno completo.
- Flujos con aprobación humana: emplear los modos `manual` o `acceptEdits` para que cada comando o ruta quede aparcado con su tarjeta de permitir/denegar antes de ejecutarse, adecuado para entornos donde no se quiere autonomía total.
- Preparación de toolchains en el dispositivo: instalar dependencias con `apk add`, `npm -g` o `pip install` y compilar o descompilar APK sin root, útil para pruebas rápidas de builds Android.
- Dictado de prompts con entrada por voz y envío automático al terminar el reconocimiento, práctico para capturar ideas o instrucciones sin teclear.
- Sesiones largas con reanudación: recuperar el contexto real de una conversación previa con `--resume` desde el historial lateral, manteniendo la ventana de contexto rastreada por conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Cinder no es un modelo evaluable con MMLU, HumanEval o GSM8K; el rendimiento depende del modelo de Claude Code que el usuario seleccione y de la cuenta de Anthropic empleada. Tampoco se documentan latencia ni throughput del cliente.

## Requisitos de hardware

- Dispositivo Android arm64-v8a; la distribución es solo por sideload, no hay versión para Play Store.
- `targetSdk = 28` en la app; el sandbox requiere ejecutar binarios desde el directorio de datos escribible de la aplicación.
- Espacio en almacenamiento privado de la app para el rootfs Alpine (4 MB), el binario `claude` descargado en runtime (aproximadamente 250 MB según la model card) y las toolchains que se instalen.
- No se especifican requisitos mínimos de RAM, CPU ni versión de Android más allá de arm64-v8a.
- No aplica VRAM ni GPU de escritorio: la inferencia ocurre en los servidores de Anthropic; el teléfono solo ejecuta el cliente y el sandbox.
- Despliegue: instalación del APK por sideload; el CLI se descarga y actualiza desde la propia app, con inicio de sesión OAuth mediante `/login`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Cinder no es un modelo de lenguaje y la información proporcionada no incluye clientes móviles comparables de Claude Code ni alternativas de sandbox Android con los que contrastar parámetros, contexto, rendimiento o disponibilidad. Como referencia cualitativa, el propio autor cita Termux como precedente del enfoque de `targetSdk = 28`, pero no se aportan datos comparativos de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo, sino que actúa como front-end del CLI de Anthropic.
- No oficial y sin afiliación con Anthropic; el binario `claude` pertenece a Anthropic y se descarga desde sus servidores en tiempo de ejecución.
- Requiere una cuenta propia de Anthropic y el inicio de sesión OAuth del CLI; la app no gestiona claves API.
- Solo arm64-v8a y solo sideload: no hay distribución en Play Store por el `targetSdk = 28` exigido por el sandbox.
- El CLI es un proceso hijo de la app; finalizar la actividad en la raíz la envía a segundo plano para no matar un turno en curso, lo que puede afectar a la gestión de batería y a la política del sistema sobre servicios en primer plano.
- La app depende de la estructura y del comportamiento del binario de Claude Code; los cambios en el CLI, en sus formatos stream-json o en los endpoints de autenticación pueden romper la integración.
- Los modos `auto`, `dontAsk` y `bypassPermissions` reducen o eliminan las confirmaciones humanas y elevan el riesgo de ejecutar comandos o modificar archivos sin revisión.
- Riesgo de alucinación y sesgos: heredados del modelo de Claude Code subyacente y de la cuenta utilizada; no se documentan evaluaciones propias.
- Idiomas soportados no especificados en la información disponible.
- Licencia MIT para el código de Cinder; las licencias de los componentes incluidos (proot, rootfs Alpine, bibliotecas de Termux) se acreditan por separado en la model card y deben respetarse en una redistribución.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/SmallAICreator/cinder
- Repositorio o descarga del APK: no disponible en la información proporcionada
- Paper, blog técnico o demo: no disponible en la información proporcionada
- Claude Code (Anthropic): no disponible en la información proporcionada
- proot: no disponible en la información proporcionada
- Alpine Linux: no disponible en la información proporcionada
