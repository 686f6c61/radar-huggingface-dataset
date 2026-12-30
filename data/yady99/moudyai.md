# yady99/MoudyAI

## Resumen

MoudyAI es un repositorio publicado en Hugging Face por el usuario yady99 bajo el identificador `yady99/MoudyAI`. La model card no describe un modelo de lenguaje entrenado, sino una aplicación de escritorio para agentes de programación, construida con Electron, TypeScript y React. La aplicación integra un editor de código, un explorador de archivos, una terminal PowerShell, un navegador embebido y un agente capaz de leer, editar y mover archivos, además de ejecutar comandos.

El proyecto actúa como cliente orquestador: se conecta a modelos externos mediante dos proveedores, Ollama (local, configuración por defecto) y Anthropic (en línea). Incluye herramientas de sistema de archivos, ejecución de comandos con control de procesos, herramientas para interactuar con Gemini a través del navegador integrado, lectura de respuestas por voz (TTS) y detección de herramientas de desarrollo instaladas (VS Code, Python, Node.js, Blender, Unity, PHP).

Su relevancia es limitada desde el punto de vista de la evaluación de modelos: no hay pesos, arquitectura, datos de entrenamiento ni benchmarks publicados. El repositorio ocupa 0,0 GB, no tiene descargas ni likes y carece de licencia declarada, por lo que debe tratarse como un proyecto de software en fase temprana más que como un modelo desplegable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene una aplicación de escritorio, no pesos de un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible a nivel de modelo; la interfaz configura `num_ctx` en Ollama con valor por defecto de 16384 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la interfaz y la documentación están en indonesio; incluye voces TTS en indonesio) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se publican pesos; el repo contiene código fuente Electron/TypeScript/React) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red neuronal ni sobre entrenamiento, porque el repositorio no aloja un modelo entrenado. Lo que describe la model card es la arquitectura de una aplicación de escritorio: proceso principal de Electron (`src/main/index.ts`) para ventana, menú, bandeja del sistema e IPC; un bucle de agente con gestión de contexto y eventos en `src/main/agent.ts`; y una interfaz React con barra de actividad, explorador, editor CodeMirror, terminal y panel de chat del agente.

El agente se apoya en proveedores externos y expone un conjunto amplio de herramientas: `fs_list/read/write/edit/move/copy/mkdir/delete/search` para archivos, `run_command` sobre PowerShell con `-EncodedCommand` y timeout de hasta 30 minutos, `run_background` con `bg_read/bg_stop/bg_list` para procesos largos, `gemini_open/gemini_send/gemini_read` para operar sesiones de Gemini en el navegador embebido, y `devtools_scan`, `vscode_open`, `vscode_extensions_list`, `vscode_extension_install` y `app_launch` para herramientas de desarrollo.

Incluye mecanismos de control de contexto y estabilidad: compactación automática del historial antes de superar la ventana, `num_ctx` configurable (16384 por defecto), `keep_alive` de 30 minutos, `num_predict` de 8192, un watchdog que cancela peticiones sin datos tras 240 segundos por defecto, detección de bucles cuando tres llamadas a herramienta idénticas se repiten consecutivamente y un interruptor para desactivar el modo de razonamiento de Ollama (se muestra el texto de las etiquetas think).

## Capacidades

- Edición de código asistida por agente: lectura, escritura, edición con tolerancia a CRLF y `replace_all`, movimiento, copia, borrado y búsqueda en el árbol de archivos del proyecto.
- Ejecución de comandos de shell mediante PowerShell en Windows, con salida en directo y terminación del árbol de procesos completo desde el botón de parada.
- Gestión de procesos en segundo plano para servidores de desarrollo y watchers.
- Control de aprobaciones por nivel: preguntar siempre, auto-edición y auto completo, además de permiso total por sesión.
- Navegador embebido con herramientas dedicadas para abrir Gemini, enviar prompts y leer respuestas desde la sesión del usuario (limitadas a `gemini.google.com`).
- Detección y lanzamiento de herramientas de desarrollo: VS Code (apertura de archivo o carpeta, listado e instalación de extensiones), Python, Node.js, npm, Git, PHP, Blender y Unity Hub/Editor.
- Síntesis de voz para las respuestas: voces del sistema de Windows y voces neuronales en indonesio (Gadius, Ardi, Wibowo, Juminten-Java, Asep-Sunda) que se instalan mediante `uv` con PyTorch CPU 2.5.1 y coqui-tts 0.27.1.
- Soporte de proveedores: Ollama local como opción por defecto y Anthropic en línea.
- Atajos de teclado y gestión de tabs de archivo y de navegador.

## Casos de uso

- Asistente de refactorización local: el agente lee, edita y mueve archivos del proyecto desde el explorador con herramientas `fs_*`, mostrando tarjetas de diferencia para revisión y aplicación de cambios.
- Automatización de tareas de build y pruebas: `run_command` ejecuta scripts de PowerShell con salida en directo y timeout configurable de hasta 30 minutos, adecuado para pipelines locales de compilación.
- Levantar servidores de desarrollo: `run_background` y `bg_*` permiten arrancar un dev server o un watcher y consultar o detener su salida sin bloquear el agente.
- Flujos con modelos remotos desde el navegador: las herramientas `gemini_open`, `gemini_send` y `gemini_read` permiten delegar prompts a Gemini usando la sesión ya autenticada del usuario, útil cuando no se dispone de API propia.
- Puesta a punto de entornos de desarrollo: `devtools_scan` detecta versiones y rutas de VS Code, Python, Node.js, Git, PHP, Blender y Unity, y `app_launch` abre archivos `.blend` o proyectos Unity seleccionando la versión de editor indicada en `ProjectVersion.txt`.
- Accesibilidad y revisión mediante voz: la lectura automática de respuestas con voces locales de Windows o neuronales en indonesio permite escuchar resúmenes de código y limpiar bloques de código y Markdown antes de la locución.
- Operación de proyectos en Windows con restricciones de quoting: el uso de `-EncodedCommand` en PowerShell evita problemas de escapado en comandos complejos lanzados por el agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No hay requisitos de VRAM del repositorio, ya que no distribuye pesos; el consumo depende del modelo elegido en Ollama o Anthropic.
- Con Ollama, el tamaño de modelo recomendado dependerá del equipo; la model card advierte de que un contexto de 4096 tokens es demasiado pequeño para el agente y fija 16384 como valor por defecto.
- El TTS neuronal en indonesio descarga Python 3.11 mediante `uv`, instala PyTorch CPU 2.5.1 y coqui-tts 0.27.1 y descarga un modelo de 330 MB; funciona sin GPU dedicada.
- El resto de la aplicación se ejecuta como proceso Electron en escritorio Windows; no se especifican GPU recomendadas ni throughput o latencia medidos.
- Despliegue: instalador Windows generado con `npm run dist` (electron-builder) y ejecución en desarrollo con `npm run dev` o `npm run build && npm run start`.
- Compatibilidad de proveedor: Ollama (local) y Anthropic (en línea); no se documentan integraciones con vLLM, llama.cpp, TGI ni otros servidores de inferencia.

## Comparativa con modelos similares

No disponible. El repositorio no expone un modelo comparable por parámetros, contexto o rendimiento; sus equivalentes funcionales serían aplicaciones de agentes de programación de escritorio, no modelos de lenguaje.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni documentación de modelo: no puede evaluarse ni desplegarse como un LLM independiente.
- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial ni redistribución.
- La model card advierte de que el modelo de TTS neuronal en indonesio tiene licencia no comercial.
- Repositorio sin descargas ni likes, creado y actualizado en diciembre de 2026 con un tamaño de 0,0 GB: el nivel de mantenimiento y madurez es incierto.
- Dependencia de proveedores externos: las capacidades del agente dependen de Ollama o Anthropic y de la calidad del modelo que el usuario instale.
- Riesgo de alucinación en las acciones del agente: la model card reconoce que el agente puede afirmar capacidades que no tiene, y recomienda que informe cuando una herramienta no está instalada en lugar de simular que la usa.
- Ejecución de comandos en PowerShell con acceso opcional a rutas fuera de la carpeta de trabajo: es una superficie de riesgo si se habilita el acceso total y el nivel de aprobación automático.
- Las herramientas de navegador para Gemini dependen de la sesión y del login manual del usuario en Google, y solo operan sobre `gemini.google.com`.
- La interfaz y la documentación están en indonesio; no se documentan otros idiomas de interfaz.
- El control de contexto de 4096 tokens se señala explícitamente como insuficiente para el uso como agente.

## Enlaces

- Hugging Face: https://huggingface.co/yady99/MoudyAI
- TTS-Indonesia-Gratis: https://github.com/drat/TTS-Indonesia-Gratis
- uv (gestor de entornos de Python): https://github.com/astral-sh/uv
