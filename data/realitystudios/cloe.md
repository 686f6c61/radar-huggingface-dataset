# RealityStudios/Cloe

## Resumen

Cloe es una distribucion de aplicacion de escritorio y agente autonomo de IA local desarrollada por Reality Studios (Mateo Mir), publicada en Hugging Face bajo el identificador RealityStudios/Cloe. No se distribuye como un unico modelo sino como un ecosistema que agrupa tres "expertos" independientes: Cloe Chats (IBM Granite 4.2 3B), Cloe Works (IBM Granite 4.2 8B) y Cloe Hacks (Foundation-Sec-8B-Instruct), cada uno con su propia ventana de contexto y especialidad.

El problema que resuelve es el de disponer de un asistente con capacidades de agente (navegacion web, lectura y creacion de archivos, ejecucion de comandos en terminal) ejecutandose de forma enteramente local en Windows, sin depender de la nube y con sandboxing por carpetas. Su relevancia radica en el enfoque de consumo: carga un solo experto en memoria segun la tarea elegida, de modo que la huella de RAM se mantiene acotada y el sistema puede funcionar incluso sobre graficos integrados (el autor cita pruebas en AMD Radeon Vega 11).

El repositorio ocupa 7,6 GB y no expone model card en el sentido convencional de un modelo unico, sino instrucciones de instalacion de un paquete todo-en-uno (instalador Inno Setup mas archivo .bin de datos). No hay informacion disponible sobre arquitectura, parametros, cuantizacion ni licencia dentro de los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (empaqueta tres modelos base: IBM Granite 4.2 3B, IBM Granite 4.2 8B y Foundation-Sec-8B-Instruct) |
| Parametros totales | no disponible (por experto: 3B en Cloe Chats; 8B en Cloe Works; 8B en Cloe Hacks, segun nombre de modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 3.000 tokens (Cloe Chats); 6.000 tokens (Cloe Works); 4.500 tokens (Cloe Hacks) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el paquete se distribuye como instalador Setup.exe mas archivo .bin; tamaño total del repo 7,6 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el proceso de entrenamiento, el volumen o composicion de los datos ni sobre tecnicas de alineacion como RLHF o DPO. El material disponible describe unicamente la orquestacion de la aplicacion: Cloe carga el modelo del experto seleccionado en RAM y delega el razonamiento en la GPU, integrada o dedicada, evitando mantener los tres modelos residentes a la vez.

Los unicos datos tecnicos verificables del empaquetado son el instalador Inno Setup, el archivo de datos .bin con SHA-256 declarado 406522efed6d87acd1b15b379991e1e177c43eac9ef7ed126b53d658b1ef4f21 y el tamaño total del repositorio de 7,6 GB. La model card menciona resumen automatico de sesion al alcanzar el limite de contexto, pero no detalla el mecanismo (contexto extendido, sumarizacion previa o truncado).

## Capacidades

- Navegacion web en tiempo real y busqueda de informacion durante la ejecucion de tareas.
- Creacion, lectura y manipulacion de archivos locales, restringida a las carpetas anadidas explicitamente a la lista de permisos (sandboxing por carpetas).
- Ejecucion de comandos en terminal.
- Modo autonomo: el usuario concede permiso para resolver una tarea completa de principio a fin sin confirmaciones intermedias.
- Gestion de memoria de sesion con resumen automatico al agotar el contexto, para abrir un chat nuevo conservando el hilo de trabajo.
- Perfil local de usuario con nombre y seleccion de experto en el primer arranque.
- Introspeccion de herramientas: el agente puede explicar en el chat que herramientas internas tiene disponibles.
- Especializacion por experto: conversacion general (Chats), productividad y analisis documental (Works), ciberseguridad, ingenieria inversa y operaciones Blue/Red Team (Hacks).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de oficina sobre documentos locales: Cloe Works, con 6.000 tokens de contexto, permite analizar documentos y generar informes dentro de las carpetas autorizadas, sin enviar datos a la nube.
- Asistencia tecnica en analisis de seguridad: Cloe Hacks, basado en Foundation-Sec-8B-Instruct, se orienta a tareas de ingenieria inversa y operaciones Blue/Red Team con 4.500 tokens de contexto y acceso a terminal bajo sandbox.
- Asistente de consulta cotidiana con requisitos minimos: Cloe Chats (3B, 3.000 tokens) funciona con 8 GB de RAM y graficos integrados, indicado para equipos sin GPU dedicada.
- Ejecucion de flujos autonomos de investigacion web: el agente busca informacion en internet y la sintetiza en la conversacion o la materializa en archivos, con permiso explicito por carpeta.
- Entornos con requisitos de privacidad local: al ejecutarse integramente en la maquina del usuario y sin dependencia de la nube, encaja en escenarios donde los datos no pueden salir del dispositivo.
- Sesiones de trabajo largas con continuidad: el resumen automatico de sesion permite mantener el contexto de un proyecto a lo largo de multiples chats sin saturar la RAM.
- Scripting asistido desde terminal: la combinacion de ejecucion de comandos y lectura/escritura de archivos permite delegar tareas repetitivas de mantenimiento dentro de las carpetas habilitadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento declarados por el autor son de velocidad de generacion sobre graficos integrados (AMD Radeon Vega 11): 5-7 tokens por segundo para Cloe Chats y 2-3 tokens por segundo para Cloe Works y Cloe Hacks. No se reportan latencias, throughput con GPU dedicada ni medidas de calidad.

## Requisitos de hardware

- Sistema operativo: Windows 10 u 11 de 64 bits.
- Almacenamiento: al menos 15 GB libres, preferentemente en SSD.
- RAM: 8 GB como minimo para Cloe Chats (3B); no compatible con equipos de 4 GB. 16 GB o mas recomendado para Cloe Works y Cloe Hacks (8B).
- GPU: funciona con graficos integrados modernos (el autor cita AMD Radeon Vega 11) o con cualquier GPU dedicada NVIDIA o AMD para mayor velocidad. No se ofrecen cifras de VRAM por modelo.
- Rendimiento observado en graficos integrados: 5-7 tokens por segundo en Cloe Chats y 2-3 tokens por segundo en Cloe Works y Cloe Hacks.
- Opciones de despliegue: paquete propietario todo-en-uno (Setup.exe mas .bin) para Windows. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Carga: el modelo tarda unos segundos en cargarse al seleccionar un experto, con mayor latencia en el primer mensaje por la inicializacion del entorno de herramientas.

## Comparativa con modelos similares

| Aspecto | Cloe | Ollama (stack de agentes) | LM Studio / llama.cpp | Frameworks de agentes sobre modelo local (p. ej. OpenHands) |
|---|---|---|---|---|
| Parametros | 3B y 8B segun experto | Variable segun modelo | Variable segun modelo | Variable segun modelo |
| Contexto | 3.000 / 4.500 / 6.000 tokens | Limitado por el modelo elegido | Limitado por el modelo elegido | Depende del modelo y del contexto ampliado |
| Tool calling y ejecucion en terminal | Integrado en la aplicacion | Si, mediante integracion externa | No de forma nativa | Si, por diseno del framework |
| Licencia | no disponible | MIT (proyecto) | Propietaria y codigo abierto segun componente | MIT en el caso citado |
| Disponibilidad | Instalador Windows en Hugging Face | Multiplataforma, codigo abierto | Multiplataforma | Repositorios publicos |

Nota: la comparativa se limita a la categoria de "aplicacion local con capacidad de agente". Los datos de rendimiento de las alternativas no se han incluido porque no forman parte de la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- No hay informacion sobre licencia: se desconoce si el uso comercial, la redistribucion o la modificacion estan permitidos. Es un riesgo directo para cualquier despliegue en produccion.
- No se publican datos de entrenamiento, arquitectura, cuantizacion ni evaluacion de calidad; no es posible estimar fiabilidad, sesgos ni tasas de alucinacion.
- El instalador no esta firmado digitalmente y el autor advierte de falsos positivos en Windows SmartScreen y antivirus, con detecciones heuristicas en 4 de 69 motores segun su comprobacion en VirusTotal. Para produccion, conviene verificar el SHA-256 publicado y auditar el binario antes de desplegarlo.
- La ejecucion en modo autonomo con acceso a terminal implica riesgo de acciones destructivas: el sandboxing por carpetas es el unico control descrito, y no se detallan mecanismos adicionales como registro de auditoria, aislamiento de procesos o limites de recursos.
- Las ventanas de contexto son reducidas (3.000, 4.500 y 6.000 tokens), lo que limita tareas sobre documentos extensos o repositorios completos; el resumen automatico de sesion mitiga la perdida de hilo pero no la falta de contexto puntual.
- Solo Windows 10/11 de 64 bits: no hay soporte declarado de Linux ni macOS.
- El enlace al archivo .bin de datos no estaba disponible en el momento del analisis; segun el autor se publicaria el 01/01/2027, por lo que la instalacion puede no ser completable.
- No se especifican los idiomas soportados ni si el modelo esta optimizado para espanol.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RealityStudios/Cloe
- Analisis del instalador en VirusTotal: no disponible (el autor menciona la comprobacion sin enlazar el informe)
