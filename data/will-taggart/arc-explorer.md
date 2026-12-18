# will-taggart/ARC-Explorer

## Resumen

ARC Explorer v0.3 no es un modelo de inteligencia artificial, sino una aplicacion de escritorio nativa para macOS (Apple Silicon) que actua como interfaz grafica para Virginia Tech Advanced Research Computing (ARC). El proyecto lo mantiene el usuario will-taggart y no es un proyecto oficial de Virginia Tech. Su proposito es unificar en un solo espacio de trabajo la conexion SSH con los clusters TinkerCliffs, Falcon y Owl, la gestion de recursos y cuotas, el envio y monitorizacion de trabajos Slurm, la edicion de codigo y el acceso a terminales interactivas.

La aplicacion integra el editor Monaco con soporte de Python via Pyright, un cliente OpenCode para agentes de codigo y acceso opcional a modelos alojados en ARC (la model card menciona DeepSeek-V4.1-Flash) mediante claves API almacenadas en un fichero `.env`. El paquete distribuido ocupa aproximadamente 109 MiB comprimidos e incluye Monaco, Pyright, Node.js y OpenCode, pero no incluye pesos de ningun modelo.

Es relevante ahora porque el repositorio de Hugging Face se esta utilizando como espejo de distribucion de software de escritorio (no de pesos), y porque la aplicacion aborda un flujo de trabajo concreto de investigacion en HPC: autenticacion con Duo, gestion de particiones GPU y lanzamiento de trabajos Slurm desde un entorno local sin requerir Python local ni navegador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es una aplicacion de escritorio nativa (Apple frameworks y cliente SSH del sistema), no un modelo de IA |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo) |
| Longitud de contexto | No disponible (no es un modelo) |
| Tipos de cuantizacion | No disponible (no es un modelo) |
| Idiomas soportados | Ingles (etiqueta `en` en el repositorio) |
| Licencia | MIT |
| Formato de pesos | No aplica; el repositorio distribuye un binario `.zip` para macOS arm64 (aproximadamente 109 MiB comprimidos) |

## Arquitectura y entrenamiento

No procede. ARC Explorer es una aplicacion de escritorio compilada para macOS 15 o superior en Apple Silicon, firmada con Developer ID y notarizada por Apple. Utiliza frameworks nativos de Apple y el cliente SSH del sistema. El paquete incluye Monaco, Pyright, Node.js y OpenCode como componentes embebidos. No hay proceso de entrenamiento, dataset ni pesos de modelo asociados.

El repositorio de Hugging Face (tamano aproximado de 0,5 GB) se emplea como espejo de descarga del binario y de los ficheros de release, no como repositorio de un modelo. La model card indica explicitamente que no se incluyen pesos de LLM y que el software se distribuye como aplicacion de escritorio.

## Capacidades

- Conexion SSH a clusters ARC (TinkerCliffs, Falcon, Owl) con perfiles guardados, autenticacion por clave/agente o contrasena mas Duo, y prompts nativos.
- Consulta de disponibilidad en vivo, informes de asignacion y cuota, contabilidad de trabajos filtrada por fecha y paneles de ARC.
- Navegador de ficheros remoto con subida y descarga (limite de 8 MiB por fichero) y editor ligero de UTF-8 hasta 1 MiB con comprobacion de cambios remotos antes de guardar.
- Envio y monitorizacion de trabajos Slurm con solicitudes explicitas de GPU, CPU, memoria, tiempo y cuenta; scripts editables; visualizacion de logs y cancelacion.
- Generacion de scripts revisables de recuperacion desde GitHub y Hugging Face, con comprobacion del origen del checkout.
- Editor Monaco con sintaxis Python, autocompletado, hover y diagnosticos via Pyright.
- Cliente OpenCode embebido que usa modelos alojados en ARC (menciona DeepSeek-V4.1-Flash) y herramientas Slurm revisables.
- Terminal interactiva de nodo de login a pantalla completa y terminal local separada en macOS.
- Vistas embebidas de Web/Jupyter, marcadores y tuneles SSH loopback hacia servicios de nodos de computo.
- Asistencia con LLM alojado en ARC desde la seccion Help, con almacenamiento privado de claves API en `.env`.

## Casos de uso

- Gestion de trabajos Slurm desde el escritorio: el investigador define cuenta, particion GPU, wall time, GPUs, CPUs y memoria, revisa el script y lo envia sin salir de la aplicacion. Es adecuado porque la interfaz separa la configuracion de recursos del texto del script y permite monitorizar logs y cancelar trabajos.
- Edicion y depuracion de codigo Python en remoto: Monaco con Pyright ofrece autocompletado, hover y diagnosticos sobre ficheros remotos de hasta 1 MiB, evitando abrir sesiones SSH manuales para cambios pequenos.
- Asistencia de codigo con agentes: OpenCode embebido, conectado a un proveedor de ARC, puede proponer cambios y generar comandos Slurm revisables antes de ejecutarlos.
- Consulta de cuotas y contabilidad: la seccion Resources muestra disponibilidad en vivo, informes de asignacion y contabilidad filtrada por fecha, util para planificar el uso de horas GPU.
- Recuperacion reproducible de repositorios: los controles de GitHub y Hugging Face generan scripts de descarga revisables que comprueban el origen del checkout y el uso de Git LFS.
- Acceso a servicios de nodos de computo: los tuneles SSH loopback permiten abrir en el navegador o en vistas embebidas servicios (por ejemplo Jupyter) que corren en nodos de computo, sin exponerlos publicamente.
- Terminal de login para tareas ligeras: la terminal integrada permite ejecutar comandos de gestion en el nodo de login, con controles de recuperacion ("Force quit terminal") si la sesion se cuelga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Mac con Apple Silicon y macOS 15 o superior; no se incluyen binarios para Intel.
- Aproximadamente 109 MiB comprimidos para el paquete de la aplicacion (incluye Monaco, Pyright, Node.js y OpenCode).
- No requiere instalacion local de Python ni navegador externo para el espacio de trabajo nativo; el navegador externo queda como alternativa para servicios web.
- Requiere cuenta de ARC y acceso de red (VPN de VT cuando corresponda), ademas de asignacion y acceso a particiones Slurm para lanzar trabajos.
- Python 3 remoto para el helper de gestion acotado; Git y Git LFS remotos para operaciones de repositorio.
- Clave API de ARC opcional para la asistencia con LLM.
- No se distribuyen pesos de modelo; no hay requisitos de VRAM asociados al paquete.
- No se dispone de datos de latencia o throughput.

## Comparativa con modelos similares

No disponible. ARC Explorer no es un modelo de IA, por lo que no existe una comparativa directa con modelos de lenguaje. Como referencias funcionales del mismo tipo de herramienta (clientes SSH/escritorio para HPC) podrian citarse clientes SSH genericos o interfaces web de Slurm, pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un proyecto oficial de Virginia Tech ni de VT ARC; no debe contactarse a esas entidades para soporte.
- Solo funciona en macOS 15 o superior sobre Apple Silicon; no hay binarios para Intel ni para Windows o Linux.
- El editor de ficheros esta limitado a UTF-8 de hasta 1 MiB y la subida/descarga a 8 MiB por fichero; no es un cliente de transferencia masiva.
- El nodo de login no debe usarse para trabajos intensivos en computo; la terminal integrada no solicita GPU y la politica del sitio prevalece.
- Guardar un script no lo envia; cerrar la aplicacion no cancela trabajos Slurm; "Force quit terminal" solo termina el proceso SSH local de la terminal.
- Cerrar un tunel SSH no detiene el servicio subyacente ni la asignacion.
- El editor rechaza enlaces y metadatos no soportados en lugar de descartarlos silenciosamente.
- La asistencia con LLM depende de una clave API de ARC y de la disponibilidad de los modelos alojados en ARC; las claves se guardan en `.env` solo al pulsar "Save .env".
- El repositorio de Hugging Face se usa como espejo de software; no contiene pesos de modelo y no debe interpretarse como un modelo descargable.
- La licencia MIT permite uso comercial, pero no se ofrecen garantias sobre el software ni sobre los servicios de ARC con los que interactua.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/will-taggart/ARC-Explorer
- Descarga directa desde Hugging Face: https://huggingface.co/will-taggart/ARC-Explorer/resolve/main/downloads/ARC-Explorer-v0.3-macOS-arm64.zip?download=true
- Release v0.3 en GitHub: https://github.com/FL2744/ARC-Explorer/releases/tag/v0.3
- Descarga del binario macOS arm64: https://github.com/FL2744/ARC-Explorer/releases/download/v0.3/ARC-Explorer-v0.3-macOS-arm64.zip
- Checksums: https://github.com/FL2744/ARC-Explorer/releases/download/v0.3/SHA256SUMS.txt
- Documentacion de uso de ARC: https://www.docs.arc.vt.edu/usage/abuse.html
