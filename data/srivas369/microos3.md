# Srivas369/microOS3

## Resumen

MicroOS v1.0 no es un modelo de lenguaje, sino un sistema operativo x86_64 de 64 bits, independiente y arrancable, disenado para caber en un limite duro de 50 MB por imagen ISO. Lo desarrolla M. Srivas (USN 25BTRCL143) en el marco de la asignatura de Sistemas Operativos del Departamento de Inteligencia Artificial y Aprendizaje Automatico de la Jain University (FET AIML), bajo la direccion del Dr. Sujeet S Jagtap. Se distribuye a traves de un repositorio de Hugging Face con licencia MIT.

El proyecto entrega dos ediciones: una edicion de escritorio grafico (ISO de 3,63 MB y disco virtual VDI de 5,24 MB) con gestor de ventanas, compositor, barra de tareas, menu de inicio, panel de telemetria, descubrimiento de hardware y gestion de red Wi-Fi 6; y una edicion de terminal CLI (ISO de 12,77 MB) basada en el kernel Linux 6.6 LTS con shell BusyBox ash, arquitectura de gestor de paquetes APT compatible con Debian Bookworm y ocho juegos de arcade en C offline. El sistema renderiza directamente sobre un framebuffer lineal de 800x600 a 32 bits con rasterizador 2D de doble buffer propio, sin capas de navegador ni Electron.

Su relevancia es academica y de osdev: sirve como demostracion de ingenieria de sistemas operativos de tamano extremadamente reducido, con identidad de usuario autenticada, conjunto amplio de comandos de terminal y deteccion real de hardware inalambrico del anfitrion. Existe ademas una demo interactiva de escritorio web alojada en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | x86_64 (64 bits), kernel Linux 6.6 LTS en la edicion CLI |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible; artefactos en ISO arrancable y disco virtual VDI |

Datos adicionales del proyecto:

| Parametro | Valor |
|---|---|
| ID de repositorio | Srivas369/microOS3 |
| Tamano del repositorio | 0,4 GB |
| Edicion GUI | ISO de 3,63 MB (3.638.272 bytes) y VDI de 5,24 MB (5.242.880 bytes) |
| Edicion CLI | ISO de 12,77 MB (12.769.280 bytes) |
| Limite de tamano objetivo | 50 MB (50.000.000 bytes) por ISO |
| Resolucion de framebuffer | 800x600, 32 bits, rasterizador 2D de doble buffer |
| Descargas y likes en Hugging Face | 0 descargas, 1 like |
| Fecha de creacion | 2026-11-23 |
| Ultima actualizacion | 2026-11-24 |

## Arquitectura y entrenamiento

El sistema se compone de un kernel y un espacio de usuario propios en la edicion grafica, con un gestor de ventanas y un compositor que dibujan directamente sobre memoria de video lineal. La edicion CLI emplea el kernel Linux 6.6 LTS con BusyBox ash y un espacio de usuario glibc de Debian Bookworm sobre almacenamiento persistente, lo que permite la arquitectura de APT. El control de entrada es dual: navegacion con raton PS/2 mediante interrupciones del puerto auxiliar (STI) y navegacion completa por teclado como alternativa.

No se trata de un modelo entrenado, por lo que no hay datos de entrenamiento, tokens, composicion de dataset ni fases de RLHF o DPO. Las innovaciones tecnicas destacables segun la model card son el cumplimiento estricto del presupuesto de 50 MB, la ausencia total de sobrecoste de navegador o Electron, la deteccion real de hardware Wi-Fi 6 del anfitrion (Realtek RTL8852BE) con listado de SSID circundantes y gestion interactiva de conexiones, y la integracion de APT con glibc de Debian Bookworm sobre almacenamiento persistente.

## Capacidades

- Arranque nativo en hardware x86_64 y en Oracle VirtualBox, con imagen ISO y disco VDI preconfigurado.
- Escritorio grafico con gestor de ventanas, arrastre de ventanas flotantes, barra de tareas multitarea con menu de inicio, panel de telemetria en tiempo real y descubrimiento de hardware.
- Terminal Bash con prompt autenticado `srivas@microos:~$` y comando `whoami` que devuelve `srivas`.
- Conjunto amplio de comandos: `user`, `id`, `uname -a`, `hostname`, `pwd`, `cd`, `ls -la`, `cat`, `date`, `uptime`, `free`, `df`, `ps`, `top`, `sysinfo`, `hardware`, `disks`, `wifi`, `ping`, `apt`, `neofetch`, `clear`, `help`, `history`.
- Deteccion de hardware inalambrico real del anfitrion y listado de redes Wi-Fi 6 circundantes con conexion interactiva.
- Ocho juegos de arcade en C ejecutables sin conexion: `snake`, `tetris`, `pong`, `mines`, `2048`, `guess`, `tictactoe`, `spaceinvaders`.
- Gestion de paquetes con arquitectura APT compatible con Debian Bookworm.
- Demo de escritorio web interactiva accesible desde el navegador, con modo a pantalla completa.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia de sistemas operativos: el proyecto se usa como material de laboratorio con un registro practico de 118 paginas y evaluaciones continuas sobre estrategias de asignacion de memoria (first-fit, best-fit, worst-fit) y particionado contiguo dinamico sobre un arena mmap de 64 MB; su tamano reducido permite distribuirlo y arrancarlo en cualquier aula.
- Practica de osdev y desarrollo de kernel: el codigo y las imagenes arrancables permiten experimentar con arranque bare-metal, interrupciones PS/2, framebuffer lineal y rasterizacion 2D de doble buffer sin las dependencias de una distribucion completa.
- Virtualizacion ligera en VirtualBox: el VDI de 5,24 MB se importa directamente en Oracle VirtualBox y arranca en segundos, lo que lo hace adecuado para entornos de pruebas con recursos limitados.
- Demostracion de gestion de red inalambrica: el comando `wifi` detecta la tarjeta Realtek RTL8852BE del anfitrion y enumera SSID reales, util para practicar diagnostico de red y conexion interactiva desde un entorno minimo.
- Formacion en administracion Linux: la edicion CLI con kernel 6.6 LTS, BusyBox ash y APT sobre glibc de Debian Bookworm permite ensenar comandos basicos, gestion de paquetes y monitorizacion (`top`, `free`, `df`, `ps`) en una imagen de 12,77 MB.
- Entretenimiento y demostraciones en ferias o charlas: los ocho juegos de arcade en C y el escritorio web accesible desde el navegador sirven como demo sin instalacion para presentar el proyecto.
- Evaluacion de presupuestos de tamano en ingenieria de sistemas: el limite duro de 50 MB y las cifras de 3,63 MB y 12,77 MB sirven como referencia para estudiar tecnicas de reduccion de imagenes y ausencia de capas pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de rendimiento, latencia, throughput ni comparativas cuantitativas con otros sistemas operativos.

## Requisitos de hardware

- VRAM estimada: no aplica; el sistema renderiza sobre un framebuffer de 800x600 a 32 bits, lo que supone unos 1,92 MB de memoria de video (800 x 600 x 4 bytes).
- GPU recomendadas: no aplica; no se requiere GPU. El sistema funciona con framebuffer lineal y no menciona aceleracion grafica por GPU.
- Cabe en hardware consumer: si, en cualquier maquina x86_64 con al menos el espacio de la imagen (3,63 MB para la ISO GUI, 12,77 MB para la ISO CLI, 5,24 MB para el VDI). No se especifican requisitos minimos de RAM ni de CPU.
- Opciones de despliegue: arranque bare-metal desde ISO, Oracle VirtualBox mediante el VDI preconfigurado y demo web en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un sistema operativo.
- Latencia y throughput: no disponibles. La model card no publica tiempos de arranque ni metricas de rendimiento.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otras distribuciones ni sistemas operativos minimos, y no se dispone de datos de terceros en la busqueda. A modo de referencia estructural, el proyecto se posiciona frente a distribuciones Linux convencionales por su presupuesto de 50 MB y la ausencia de navegador o Electron, pero no hay cifras comparativas publicadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no ejecuta tool calling ni soporta agentes; cualquier evaluacion como modelo de IA es improcedente.
- La deteccion Wi-Fi 6 se describe para el hardware del anfitrion (Realtek RTL8852BE) y los SSID listados corresponden al entorno del autor (`Jain_Student`, `Jain_Guest`, `Revanth`, `OnePlus 13R Rahul`); no hay evidencia de soporte generalizado para otros adaptadores.
- No se especifican requisitos minimos de CPU, RAM ni firmware (UEFI o BIOS), lo que dificulta planificar despliegues en hardware distinto al probado.
- El repositorio registra 0 descargas y 1 like, y las fechas de creacion y actualizacion son muy recientes; no hay historial de mantenimiento ni comunidad que valide la estabilidad en produccion.
- La edicion CLI depende de un espacio de usuario glibc de Debian Bookworm sobre almacenamiento persistente; el comportamiento de APT fuera de ese entorno no esta documentado.
- El proyecto tiene origen academico y esta vinculado a entregas de asignatura; no se declara soporte a largo plazo ni ciclo de parches de seguridad.
- La licencia MIT permite uso comercial, pero no se documentan garantias ni responsabilidades del autor.
- No se publican benchmarks, pruebas de estres ni auditorias de seguridad del codigo del kernel o del gestor de ventanas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Srivas369/microOS3
- Demo de escritorio web interactiva: https://huggingface.co/spaces/Srivas369/microOS3
- Modo a pantalla completa: https://srivas369-microos3.hf.space
- Guia de acceso y comandos: https://huggingface.co/Srivas369/microOS3/blob/main/DESKTOP_ACCESS.md
- Descarga de la ISO GUI: https://huggingface.co/Srivas369/microOS3/resolve/main/release/microos-gui.iso
- Descarga del disco virtual VDI: https://huggingface.co/Srivas369/microOS3/resolve/main/release/microos-gui.vdi
- Descarga de la ISO CLI: https://huggingface.co/Srivas369/microOS3/resolve/main/release/microos.iso
- Registro practico de laboratorio (PDF): https://huggingface.co/Srivas369/microOS3/blob/main/academic_records/1_OS_Lab_Record_Practical_Record_Srivas_M_25BTRCL143.pdf
- Evaluacion continua CA-2 (PDF): https://huggingface.co/Srivas369/microOS3/blob/main/academic_records/2_OS_Continuous_Assessment_2_Performance_Investigation_Srivas.pdf
- Evaluacion continua CA-3 (PDF): https://huggingface.co/Srivas369/microOS3/blob/main/academic_records/3_OS_Continuous_Assessment_3_Memory_Allocation_Challenge_Srivas.pdf
- Evaluacion continua CA-5 (PDF): https://huggingface.co/Srivas369/microOS3/blob/main/academic_records/4_OS_Continuous_Assessment_5_Linux_Systems_Engineering_Srivas.pdf
- Hoja de entrega en Google Classroom (PDF): https://huggingface.co/Srivas369/microOS3/blob/main/academic_records/MicroOS_GitHub_Submission_GCR_MSrivas.pdf
