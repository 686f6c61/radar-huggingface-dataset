# Sujay-1631/VyronOS

## Resumen

VyronOS no es un modelo de inteligencia artificial, sino un sistema operativo de 64 bits publicado en Hugging Face bajo el identificador `Sujay-1631/VyronOS`. Lo desarrolla el usuario Sujay-1631 y se distribuye como una imagen ISO híbrida arrancable por UEFI de 35,2 MB, con un microkernel escrito en Rust `no_std` y un bootloader de doble arquitectura (x86-64 y ARM64). El repositorio incluye el código fuente completo del kernel, el payload UEFI y scripts de análisis de trazas.

El proyecto resuelve el problema de disponer de un núcleo de sistema operativo mínimo, verificable y portable entre arquitecturas, con componentes de IPC por capacidades, planificador apropiativo y sistema de ficheros virtual basado en objetos-capacidad. Es relevante en el contexto de la enseñanza de sistemas operativos, la investigación en microkernels y la experimentación con Rust en entornos `no_std` sin dependencias de runtime.

Al tratarse de un artefacto de sistema y no de un modelo lingüístico, no dispone de parámetros, ventana de contexto, tokenizador ni pesos en formato safetensors o GGUF. Las secciones siguientes adaptan la ficha técnica a la naturaleza real del artefacto y marcan como "no disponible" todo aquello que no aplica o no se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Microkernel en Rust `no_std`; bootloader UEFI de doble arquitectura (x86-64 y ARM64) |
| Parametros totales | no disponible (no es un modelo de IA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible; se distribuye como ISO híbrida UEFI (`Vyron-Micro-OS.iso`, 35,2 MB) y código fuente Rust |
| Tamano del repositorio | 0,1 GB |
| Arquitecturas de arranque | x86-64 (`BOOTX64.EFI`) y ARM64 (`BOOTAA64.EFI`) |
| Verificacion declarada | 41/41 puertas de verificación superadas (100 %) según la model card |
| Entorno de prueba recomendado | VirtualBox 7.2+, QEMU (x86_64 y aarch64), VMware o hardware real con UEFI |

## Arquitectura y entrenamiento

El núcleo está escrito en Rust `no_std` sin dependencias de runtime externas y se organiza en módulos especializados. El subsistema de IPC implementa un rendezvous síncrono basado en capacidades con transferencia de mensajes sin copia. El planificador es apropiativo, con colas multinivel de prioridad estricta, reparto de tiempo round-robin y mecanismos de prevención de inanición. El VFS sigue un modelo de objetos-capacidad en el que el acceso a ficheros, dispositivos y canales IPC exige manejadores de capacidad no falsificables.

Los controladores de hardware incluyen un enumerador de bus PCI con acceso al espacio de configuración, un driver de red VirtIO moderno y un driver para el adaptador Realtek RTL8139 con buffers en anillo de recepción y transmisión. La gestión de memoria cubre un asignador de marcos físicos, manipulación recursiva de tablas de páginas y mapeo de memoria virtual de grano fino. No existe fase de entrenamiento: el proyecto no emplea datasets, RLHF ni DPO, y su validación se apoya en pruebas unitarias, de integración y benchmarks de planificador incluidos en el repositorio.

## Capacidades

- Arranque UEFI en dos arquitecturas: genera binarios `BOOTX64.EFI` y `BOOTAA64.EFI` a partir de una única ISO híbrida.
- Interfaz gráfica mediante el protocolo GOP (Graphics Output Protocol) del firmware UEFI.
- Comunicación entre procesos mediante IPC síncrono por rendezvous con transferencia sin copia.
- Planificación apropiativa con prioridades estrictas, round-robin y prevención de inanición.
- Sistema de ficheros virtual con control de acceso por capacidades no falsificables.
- Gestión de memoria física y virtual con paginación y mapeo de grano fino.
- Soporte de red mediante drivers VirtIO Net y RTL8139.
- Ejecución en máquinas virtuales (VirtualBox, QEMU, VMware) y en hardware real con UEFI.
- Inspección del código fuente sin arrancar el sistema: la ISO incluye `rust_source/kernel/` y `rust_source/uefi-payload/` en su sistema de ficheros raíz.

## Casos de uso

- Docencia de sistemas operativos: el código fuente completo del microkernel y los informes técnicos permiten estudiar IPC, planificación y gestión de memoria en un código base pequeño y legible.
- Investigación en microkernels: sirve como banco de pruebas para experimentar con modelos de capacidades, rendezvous síncrono y planificadores de prioridad estricta sin partir de un kernel monolítico.
- Desarrollo y depuración de drivers en Rust: los drivers PCI, VirtIO Net y RTL8139 actúan como referencia para escribir controladores `no_std` con buffers en anillo.
- Validación de cadenas de arranque UEFI: la ISO híbrida y los binarios de doble arquitectura permiten probar firmware, hipervisores y configuraciones de arranque GPT/UEFI.
- Formación en Rust de bajo nivel: el proyecto ejemplifica el uso de `no_std`, spinlocks, context switching y manipulación de tablas de páginas sin runtime.
- Análisis de rendimiento de planificadores: los benchmarks y scripts de análisis de trazas incluidos en `kernel/results/` y `kernel/scripts/` permiten reproducir mediciones de fairness y latencia.
- Evaluación de hipervisores: al arrancar en VirtualBox 7.2+, QEMU o VMware, se puede comparar el comportamiento del mismo kernel bajo distintos hipervisores y arquitecturas.

## Benchmarks y rendimiento

La model card menciona benchmarks de planificador y gráficas de fairness en `kernel/results/`, así como 41/41 puertas de verificación superadas, pero no publica cifras concretas de latencia, throughput ni comparaciones numéricas. No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- Memoria: la invocación de QEMU documentada en la model card reserva 512 MB (`-m 512M`), suficiente para el arranque del sistema en máquina virtual.
- Almacenamiento: la ISO ocupa 35,2 MB; el repositorio completo, 0,1 GB.
- Firmware: requiere UEFI. En VirtualBox es necesario activar la opción "Enable EFI (special OSes only)".
- GPU: no requiere GPU dedicada; utiliza el protocolo GOP del firmware UEFI para la salida gráfica.
- Virtualización: VirtualBox 7.2 o superior, QEMU con OVMF (`/usr/share/ovmf/OVMF.fd`) para x86_64 o `QEMU_EFI.fd` con `-M virt -cpu cortex-a72` para ARM64, o VMware.
- Hardware real: cualquier equipo moderno con arranque UEFI; la ISO se escribe en USB con Rufus (esquema GPT, destino UEFI) o BalenaEtcher.
- Opciones de despliegue: arranque directo desde ISO en hipervisor o USB; no aplica despliegue con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Lenguaje | Arquitecturas | Licencia | Distribucion |
|---|---|---|---|---|---|
| VyronOS | Microkernel con bootloader UEFI | Rust `no_std` | x86-64 y ARM64 | MIT | ISO híbrida y código fuente |
| Redox OS | Sistema operativo tipo Unix con kernel en Rust | Rust | x86-64 (soporte ARM en desarrollo) | MIT | Imágenes y código fuente |
| SerenityOS | Sistema operativo tipo Unix con kernel propio | C++ | x86-64 | BSD-2-Clause | Imágenes y código fuente |
| Hubris | RTOS para sistemas embebidos | Rust `no_std` | ARM Cortex-M | MPL-2.0 | Código fuente |

La comparación se limita a proyectos de sistemas operativos o kernels, ya que no existen modelos de IA comparables. Los datos de los proyectos alternativos provienen de conocimiento general y no de la información proporcionada; conviene verificarlos en sus repositorios oficiales.

## Limitaciones y advertencias

- No es un modelo de inteligencia artificial: no genera texto, no razona, no soporta tool calling ni dispone de capacidades lingüísticas. Cualquier uso en ese sentido es inviable.
- Madurez temprana: el repositorio registra 0 descargas y 0 likes, y la fecha de creación indicada (2026-11-21) resulta anómala, lo que sugiere que el artefacto no ha sido validado por terceros.
- Cobertura de hardware limitada: los drivers documentados se reducen a PCI, VirtIO Net y RTL8139; no se detallan soporte de almacenamiento, USB, audio ni gráficos acelerados.
- Entorno de ejecución restringido: el arranque exige firmware UEFI; no se documenta soporte de BIOS legacy ni de plataformas sin GOP.
- Verificación no reproducible de forma independiente: la cifra de 41/41 puertas superadas procede de la propia model card y no se acompaña de resultados detallados en la información disponible.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el software se entrega sin garantías; para producción exige auditoría propia de seguridad y estabilidad.
- Idiomas soportados y sesgos: no aplica al no existir componente de lenguaje natural; los campos correspondientes figuran como no disponibles.
- Riesgo de seguridad: un microkernel con IPC por capacidades reduce la superficie de ataque, pero la ausencia de auditorías publicadas impide asumir garantías de aislamiento en entornos no controlados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sujay-1631/VyronOS
- Descarga directa de la ISO: https://huggingface.co/Sujay-1631/VyronOS/resolve/main/Vyron-Micro-OS.iso
- Árbol de ficheros del repositorio: https://huggingface.co/Sujay-1631/VyronOS/tree/main
- Código fuente del kernel Rust: https://huggingface.co/Sujay-1631/VyronOS/tree/main/kernel
- Código fuente del payload UEFI: https://huggingface.co/Sujay-1631/VyronOS/tree/main/uefi-payload
- VirtualBox: https://www.virtualbox.org/
- Rufus: https://rufus.ie/
- BalenaEtcher: https://etcher.balena.io/
