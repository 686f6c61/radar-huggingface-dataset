# Snapkitty/sovereign-ada-rtx

## Resumen

Sovereign Ada RTX es un proyecto publicado en Hugging Face por el usuario Snapkitty que no es un modelo de lenguaje, sino un ordenador determinista completo reimplementado en Ada 2022 desde primeros principios. El autor lo describe explícitamente como "un ordenador, no una librería ni un framework": incluye un sistema de tipos que modela registros de CPU y anchos de bus, una ALU con detección de desbordamiento, memoria de capacidad fija con comprobación de límites, un decodificador de instrucciones, una máquina de estados de ciclo fetch-decode-execute, un motor de integridad CRC/ECC y un procesador de tensores de 256 dimensiones denominado Resonant Tensor Exchange (RTX).

El paquete se distribuye como código fuente Ada (43 ficheros, 132 KB) que se compila con `gnatmake`, e incorpora un REPL de arranque en frío, 40 pruebas de autodiagnóstico (POST) y 9 benchmarks. La relevancia del proyecto es más pedagógica y de verificación formal que práctica para inferencia: demuestra cómo construir una pila de computación fail-closed sin dependencias del sistema operativo, sin asignación dinámica de memoria, sin recolector de basura y sin llamadas al sistema.

Conviene subrayar que el repositorio tiene 0.0 GB de tamaño y 0 descargas, no declara pipeline de Hugging Face ni idiomas soportados, y su licencia es una licencia de código propietaria denominada "sovereign-source-license". No hay evidencia de que sea un modelo entrenado con pesos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pila de computación determinista en Ada 2022 (registros, ALU, memoria, decodificador, máquina de estados, motor tensorial de 256 dimensiones); no es un transformer |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sovereign-source-license (etiqueta "other") |
| Formato de pesos | no disponible (se distribuye código fuente Ada, no pesos) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es una recreación de un procesador determinista organizada en capas: `Core_Types` (registros y bus), `Math_Utils` (ALU con aritmética saturante), `Memory_Structures` (RAM de capacidad fija), `Config` (registros tipo BIOS/UEFI), `Validation` (detección de fallos), `Integrity` (CRC/ECC), `Serialization` (protocolo binario de bus), `Parser` (decodificador de opcodes), `State_Machine` (unidad de control), `Dispatcher` (motor de ejecución), `Errors` (excepción de machine check con parada fail-closed), `Self_Test` (POST de 40 pruebas) y `Benchmark` (9 pruebas). Sobre esa base se añaden tres componentes de cómputo neural: `RTX_Sovereign_Driver` (procesador tensorial de 256 dimensiones), `CNN_Engine` (pasada forward de convolución 2D) y `SVM_Margin` (optimizador de margen de máquina de vectores soporte).

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO. El proyecto no entrena un modelo: implementa primitivas de cómputo en Ada con comportamiento acotado y verificado en tiempo de compilación. La innovación declarada es el enfoque fail-closed sin asignaciones ocultas, sin aliasing de punteros, sin condiciones de carrera y sin comportamiento indefinido, apoyado en el sistema de tipos de Ada 2022 y en el compilador como mecanismo de garantía. La model card menciona además un calculador de dimensión VC en Python y aserciones formales en SystemVerilog, aunque no se detalla su alcance.

## Capacidades

- Ejecución de un REPL de arranque en frío (`main.adb`) que inicializa la máquina, ejecuta el POST y queda a la espera de entrada.
- Autodiagnóstico de encendido con 40 pruebas (POST) y suite de 9 benchmarks de rendimiento.
- Aritmética entera con detección de desbordamiento y matemáticas saturantes.
- Gestión de memoria de capacidad fija con comprobación de límites en tiempo de ejecución.
- Detección y clasificación de fallos de hardware mediante registros de estado y traps fail-closed.
- Protección de integridad de memoria mediante CRC/ECC.
- Serialización binaria con protocolo de bus definido.
- Decodificación y despacho de instrucciones (ciclo fetch-decode-execute).
- Cómputo tensorial de 256 dimensiones, convolución 2D forward y optimización de margen SVM.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Docencia de arquitectura de computadores: el código Ada sirve como material de estudio reproducible para ilustrar registros, ALU, decodificador y unidad de control sin depender de un simulador externo.
- Verificación formal y sistemas críticos: el enfoque fail-closed y la ausencia de asignación dinámica lo hacen útil como referencia para diseñar componentes con comportamiento acotado en entornos air-gapped.
- Prototipado de motores tensoriales embebidos: el driver RTX de 256 dimensiones y el motor CNN permiten experimentar con primitivas de cómputo neural en un entorno sin recolector de basura.
- Evaluación de técnicas de integridad de memoria: los módulos de CRC/ECC y de validación de rangos sirven para comparar estrategias de detección de corrupción en memoria de capacidad fija.
- Formación en Ada 2022: el repositorio es un ejemplo extenso de uso de tipos, subtipos y comprobaciones en tiempo de compilación en un proyecto de 21 paquetes.
- Pruebas de concepto de arranque y POST: el REPL y las 40 pruebas permiten reproducir un ciclo de encendido y diagnóstico en un entorno controlado.
- No se recomienda su uso para generación de texto, atención al cliente, generación de código en producción ni ninguna tarea propia de un modelo de lenguaje, porque no es un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una suite de 9 benchmarks y 40 pruebas de autodiagnóstico, pero no incluye cifras de rendimiento, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de modelo que cargar en GPU.
- GPU recomendadas: no aplica; el proyecto se compila y ejecuta como binario Ada nativo.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: compilación con `gnatmake` y ejecución del binario resultante; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign Ada RTX | Pila de computación determinista en Ada 2022 | no disponible | no disponible | sovereign-source-license | Repositorio de 0.0 GB, 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos o proyectos comparables de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas y no puede usarse como sustituto de un LLM.
- El repositorio tiene 0.0 GB y 0 descargas, lo que sugiere que el contenido publicado puede ser incompleto o meramente descriptivo.
- No se declaran idiomas soportados ni pipeline de Hugging Face, por lo que las herramientas estándar del ecosistema no podrán cargarlo.
- La licencia "sovereign-source-license" es propietaria y no estándar; debe revisarse el fichero LICENSE antes de cualquier uso comercial o redistribución.
- No hay información sobre sesgos, alucinación o limitaciones de contexto porque el artefacto no es un modelo entrenado.
- La model card está truncada en la información disponible, por lo que pueden existir componentes o advertencias no recogidos aquí.
- El término "RTX" en el nombre puede inducir a confusión con las GPU de NVIDIA; no guarda relación con ellas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/sovereign-ada-rtx
- Licencia: https://huggingface.co/Snapkitty/sovereign-ada-rtx/blob/main/LICENSE
- Ada 2022 (AdaIC): https://www.adaic.org/
