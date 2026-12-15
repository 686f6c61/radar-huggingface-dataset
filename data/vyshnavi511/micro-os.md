# vyshnavi511/Micro-OS

## Resumen

VyshOS (publicado en el repositorio `vyshnavi511/Micro-OS`) es un sistema operativo grafico bare-metal de 64 bits para UEFI escrito integramente en Rust con `#![no_std]` y `#![no_main]`. Lo desarrolla Yeddula Vyshnavi (USN 25BTRCL294) en el marco de la asignatura 25PCCS201 Operating Systems de JAIN (Deemed-to-be University), FET Campus. No es un modelo de inteligencia artificial ni contiene pesos entrenados: es un proyecto academico de sistemas operativos empaquetado en un repositorio de Hugging Face junto con una imagen ISO arrancable de 4,60 MB.

El sistema arranca directamente desde firmware UEFI, inicializa un framebuffer lineal a 1920x1080 mediante el protocolo GOP, accede a puertos de E/S x86 por ensamblador en linea para el controlador PS/2 y ofrece un escritorio grafico multitarea con aplicaciones interactivas (terminal `vysh-sh`, calculadora cientifica, gestor de punto de acceso Wi-Fi, diagnostico de hardware y visor de articulos). Su relevancia es puramente formativa: sirve como ejemplo reproducible de kernel Rust sin dependencias del sistema, con build de ISO hibrida UEFI y soporte de VirtualBox, VMware y QEMU.

Al tratarse de un proyecto de sistemas y no de un modelo lingüistico, la ficha se adapta a ese contenido: no existen parametros, contexto ni benchmarks de IA, y todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Microkernel UEFI x86_64 en Rust (`no_std`, `no_main`), con framebuffer lineal via GOP y driver PS/2 nativo |
| Parametros totales | no disponible (no es un modelo de IA; no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz del sistema esta en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio distribuye `Micro-OS.iso` (ISO hibrida UEFI El Torito + FAT16, 4,60 MB) y `kernel.vdi` generado por el builder |
| Target de compilacion | `x86_64-unknown-uefi` |
| Modo de video | 1920x1080 via UEFI Graphics Output Protocol (GOP) |
| Entrada | Teclado PS/2 y raton/touchpad PS/2 (puertos `0x60` y `0x64`, paquetes de 3 bytes) |
| Reloj | RTC de hardware CMOS / UEFI Runtime Services `GetTime` |
| Tamano del repositorio | 0,0 GB segun metadatos de Hugging Face |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El proyecto implementa un kernel freestanding que invoca directamente los servicios de arranque y ejecucion de UEFI mediante punteros a funciones con ABI EFI nativa. La totalidad del codigo del kernel y de las aplicaciones reside en `src/main.rs`, mientras que `src/bin/builder.rs` construye una particion EFI FAT16, una imagen VDI y la ISO arrancable. No hay fase de entrenamiento: el "entrenamiento" es la compilacion cruzada con Cargo hacia el target `x86_64-unknown-uefi`.

Las innovaciones tecnicas destacables del proyecto son tres. Primero, un buffer de cursor por rectangulos sucios (`MouseCursorBuffer`, 256 pixeles guardados y restaurados bajo un puntero de 16x16) que repinta solo la region del cursor durante el movimiento, eliminando parpadeo y tearing sin redibujar el fondo de 2 millones de pixeles. Segundo, comunicacion directa con el controlador 8042 PS/2 mediante instrucciones `in al, dx` y `out dx, al` en ensamblador en linea, decodificando paquetes estandar de 3 bytes para desplazamiento `(dx, dy)` y clics. Tercero, sincronizacion del reloj de la barra de tareas con el RTC de hardware sin bloquear la interfaz.

## Capacidades

- Arranque bare-metal desde firmware UEFI en equipos fisicos y en VirtualBox, VMware y QEMU.
- Inicializacion de framebuffer grafico a 1920x1080 mediante UEFI GOP.
- Driver nativo de raton y touchpad PS/2 con decodificacion de paquetes de 3 bytes y soporte de clic izquierdo y derecho.
- Renderizado de cursor sin parpadeo mediante buffer de rectangulos sucios.
- Reloj de hardware en tiempo real integrado en la barra de tareas, con actualizacion cada minuto.
- Terminal interactiva `vysh-sh` con historial de comandos y utilidades: `help`, `wifi scan`, `wifi connect`, `wifi status`, `ping`, `ipconfig`, `whoami`, `ls`/`dir`, `time`, `date`, `uname -a` y `clear`.
- Calculadora cientifica de cuatro funciones con botones en pantalla y soporte de teclado numerico fisico.
- Centro de punto de acceso Wi-Fi 802.11 con conexion en un clic.
- Aplicacion de diagnostico de hardware con resumen de CPU y RAM.
- Visor de articulos de investigacion sobre planificacion de CPU y arquitectura de microkernel.
- Aplicacion de ajustes del sistema.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision por computador ni tool calling en el sentido de los modelos de lenguaje.

## Casos de uso

- Docencia de sistemas operativos: el proyecto permite a estudiantes de grado ejecutar un kernel Rust real sobre UEFI y estudiar en `src/main.rs` la inicializacion de GOP, los drivers PS/2 y la gestion de escritorio en un unico fichero legible.
- Practicas de arranque UEFI: la ISO hibrida El Torito + FAT16 sirve para experimentar con Secure Boot desactivado, orden de arranque en firmware y creacion de USB con Rufus.
- Laboratorio de virtualizacion: el VDI generado por `cargo run --bin builder` se carga en VirtualBox con `--mouse ps2`, lo que permite comparar el comportamiento del driver PS/2 frente al de un hipervisor.
- Base para un microkernel educativo: la estructura de servicios UEFI y el terminal `vysh-sh` ofrecen un punto de partida para anadir planificadores de CPU o llamadas al sistema sin partir de cero.
- Demostracion de rendimiento grafico en bare-metal: el buffer de cursor por rectangulos sucios es un caso de estudio concreto de optimizacion de repintado en un framebuffer de 2 millones de pixeles.
- Portfolio academico reproducible: los informes PDF incluidos (Linux, investigacion de SO, writeup de scheduling y memoria de laboratorio) documentan el proceso y pueden citarse como evidencia de trabajo de curso.
- Prototipo de interfaz grafica sin sistema operativo anfitrion: util para validar ideas de UI en entornos donde no se quiere depender de un kernel Linux completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica como modelo de IA; el framebuffer lineal a 1920x1080 en formato de 32 bits requiere aproximadamente 8,3 MB de memoria de video.
- GPU recomendadas: no disponible; el sistema usa el framebuffer proporcionado por UEFI GOP y no requiere aceleracion 3D.
- Compatibilidad con GPU de consumo: cualquier equipo x86_64 con firmware UEFI y salida grafica GOP; no se requieren tarjetas dedicadas.
- Memoria del sistema: no se especifica un minimo en la documentacion; la ISO ocupa 4,60 MB y el kernel es un binario Rust `no_std` de un unico fichero.
- Opciones de despliegue: VirtualBox (con `--mouse ps2`), VMware, QEMU, escritura a USB con Rufus y arranque en PC fisico con UEFI.
- Latencia y throughput: no disponible; el autor afirma eliminacion del 100 % de tearing y parpadeo mediante el buffer de cursor, sin cifras de FPS ni de latencia medidas.

## Comparativa con modelos similares

| Proyecto | Lenguaje | Tipo | Arranque | Licencia | Distribucion |
|---|---|---|---|---|---|
| VyshOS (`vyshnavi511/Micro-OS`) | Rust `no_std` | Microkernel UEFI con escritorio | UEFI x86_64 | MIT | ISO 4,60 MB + VDI |
| Blog OS / phil-opp | Rust `no_std` | Kernel didactico | BIOS y UEFI | MIT/Apache-2.0 | Codigo fuente |
| Redox OS | Rust | Sistema operativo tipo Unix | UEFI/BIOS | MIT | ISO y fuentes |
| SerenityOS | C++ | Sistema operativo de escritorio | BIOS/UEFI | BSD-2-Clause | ISO y fuentes |

La comparativa se establece frente a proyectos de sistemas operativos en Rust o C++ y no frente a modelos de lenguaje, dado que el repositorio no contiene pesos ni pipeline de inferencia. No hay datos publicados de rendimiento que permitan una comparacion cuantitativa con estos proyectos.

## Limitaciones y advertencias

- No es un modelo de inteligencia artificial: no hay parametros, tokenizador, ventana de contexto ni pesos; cualquier evaluacion como modelo lingüistico carece de sentido.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0,0 GB, lo que sugiere que los artefactos binarios pueden no estar completamente indexados o que el proyecto no ha sido validado por terceros.
- El proyecto es un trabajo academico de una asignatura; no consta soporte, mantenimiento ni hoja de ruta.
- La compatibilidad con hardware fisico depende de la implementacion GOP del firmware y del controlador PS/2; no se documentan pruebas en equipos concretos.
- El terminal anuncia comandos `wifi scan`, `wifi connect` y `ping`, pero la model card no detalla el driver de red subyacente ni el alcance real de esas funciones; conviene verificarlas antes de asumir conectividad funcional.
- El sistema no implementa aislamiento de procesos ni proteccion de memoria documentada; el termino microkernel se usa en sentido descriptivo del proyecto.
- La licencia MIT permite uso comercial y modificacion sin restricciones, pero no existe garantia alguna sobre el software.
- La interfaz esta en ingles y no se declara soporte multilingüe.
- Riesgo de alucinacion no aplica; el riesgo relevante es la posible discrepancia entre las funcionalidades anunciadas en la model card y las efectivamente implementadas en el binario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vyshnavi511/Micro-OS
- Descarga directa de la ISO: https://huggingface.co/vyshnavi511/Micro-OS/resolve/main/Micro-OS.iso
- Informe de Linux: https://huggingface.co/vyshnavi511/Micro-OS/blob/main/25BTRCL294_Y_Vyshnavi_Linux.pdf
- Informe de investigacion de SO: https://huggingface.co/vyshnavi511/Micro-OS/blob/main/25BTRCL294_Y.VYSHNAVI_investigation_report.pdf
- Writeup de investigacion sobre scheduling: https://huggingface.co/vyshnavi511/Micro-OS/blob/main/25BTRCL294_Y.VYSHNAVI_research_writeup.pdf
- Memoria de laboratorio: https://huggingface.co/vyshnavi511/Micro-OS/blob/main/25BTRCL294_Y.VYSHNAVI_lab%20report.pdf
