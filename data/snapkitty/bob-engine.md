# Snapkitty/bob-engine

## Resumen

BOB Engine es un motor de mundo virtual 3D al estilo DOOM escrito en 961 líneas de ensamblador x86 NASM, publicado por el usuario Snapkitty en Hugging Face. No es un modelo de lenguaje: es un motor de juego en formato COM de DOS que se ejecuta en modo real y utiliza VGA Modo 13h (320x200, 256 colores). Modela un mundo con un agente soberano controlado por el jugador y agentes enemigos con máquinas de estado acotadas a sectores, renderizado mediante raycasting DDA sobre un árbol BSP de 16x16 celdas.

El interés técnico del proyecto reside en su enfoque de sistemas: tablas de seno y coseno en coma fija 16.16, hook directo de la interrupción INT 9 para el teclado, buffer trasero de 64.000 bytes y una cadena WORM basada en SHA-256 que serializa el estado del mundo cada 64 fotogramas con un bloque génesis de magia `"BOB"` (0x424F42). La etiqueta de Hugging Face lo clasifica como recurso para agentes, con etiquetas de Haskell, Prolog y Python, aunque el código descrito es exclusivamente ensamblador.

Es relevante ahora como pieza de artefacto para investigación en agentes soberanos y entornos simulados de bajo nivel, no como componente de inferencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia es propietaria ("sovereign-source-license"), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de juego en ensamblador x86 NASM (modo real, formato COM, `ORG 0x100`); árbol BSP y raycasting DDA |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sovereign-source-license (propietaria, enlace en el repositorio) |
| Formato de pesos | no disponible; el artefacto es código fuente `.asm` (961 líneas) |

## Arquitectura y entrenamiento

El motor se organiza en una secuencia de inicialización (tablas trigonométricas, VGA Modo 13h con paleta de 8 colores, hook de INT 9, construcción del BSP a partir de un mapa de 16x16 celdas, inicialización del jugador en x=5.5, y=5.5, aparición de 3 agentes enemigos y bloque génesis WORM) seguida de un bucle de juego con actualización de entrada, movimiento del jugador, tick de las máquinas de estado de IA, limpieza del buffer, raycast de 320 columnas, proyección de sprites, HUD de salud y volcado del buffer trasero a `A000:0000` mediante `rep movsw`.

La IA de los agentes se implementa como máquinas de estado por sector con el ciclo `PATROL → CHASE → ATTACK → DEAD`: en patrulla hay una cuenta atrás que invierte el ángulo, la proximidad al jugador dispara la persecución, y la muerte se alcanza al agotar la salud. La cadena WORM serializa posición, ángulo, salud del jugador y los estados de los agentes cada 64 fotogramas, con un bloque terminal de magia `0xDEAD`. No se describe ningún proceso de entrenamiento, dataset, RLHF ni DPO, ya que no es un modelo entrenado.

## Capacidades

- Renderizado 3D en tiempo real por software: raycasting DDA por columna con sombreado por distancia (cerca, medio, lejos) en 320x200.
- Gestión de mundo mediante árbol BSP de 16x16 celdas con nodos de 16 bytes.
- Simulación de agentes con máquinas de estado acotadas a sectores y transiciones por proximidad y temporizadores.
- Entrada de teclado de baja latencia mediante hook directo de INT 9, sin sondeo de BIOS.
- Registro de estado del mundo con cadena de integridad SHA-256 (WORM) cada 64 fotogramas.
- Trigonometría en coma fija 16.16 con tablas de 1024 entradas para seno y coseno.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Investigación en agentes soberanos: el motor sirve como banco de pruebas mínimo para estudiar cómo un agente principal (jugador) interactúa con agentes restringidos por sector, útil en trabajos sobre autonomía y límites de acción.
- Docencia de programación de bajo nivel: las 961 líneas en un único archivo permiten recorrer en un curso la inicialización de VGA, el hook de interrupciones y el raycasting sin dependencias externas.
- Estudio de integridad de estado: la cadena WORM con SHA-256 cada 64 fotogramas es un ejemplo didáctico de registro append-only aplicado a la traza de un mundo simulado.
- Emulación y preservación: al ser un COM de DOS en modo real, se ejecuta en DOSBox y sirve para experimentos de compatibilidad y análisis de binarios retro.
- Prototipado de lógica de IA ligera: las máquinas de estado PATROL/CHASE/ATTACK/DEAD son un patrón reutilizable en prototipos de comportamiento de enemigos sin motor comercial.
- Artefacto de referencia para investigación en entornos: el mapa de 16x16 y el formato de snapshot de 64 bytes pueden servir de base para definir entornos mínimos reproducibles en papers de agentes.
- Análisis de seguridad de binarios: el hook de INT 9 y el acceso directo a memoria de vídeo son casos de estudio para técnicas de instrumentación en emuladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- CPU x86 en modo real o emulador compatible (DOSBox, QEMU con arranque DOS); no requiere GPU.
- Memoria: buffer trasero de 64.000 bytes más estructuras del BSP (64 nodos de 16 bytes), agentes (8 estructuras de 20 bytes), mapa de 16x16 y tablas trigonométricas de 1024 entradas; el conjunto encaja holgadamente en el segmento de 64 KB de un COM.
- Salida de vídeo: VGA Modo 13h (320x200, 256 colores) con paleta de 8 colores definida por el motor.
- Entrada: teclado PS/2 o emulado con hook de INT 9.
- Despliegue: ejecución directa como COM de DOS; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el bucle declara un raycast de 320 columnas por fotograma y un volcado de buffer por `rep movsw`, sin cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada motores comparables de la misma categoría (motores 3D en ensamblador para agentes) ni modelos neuronales con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un sistema de inferencia: no genera texto, no razona y no procesa lenguaje natural.
- La licencia "sovereign-source-license" es propietaria y no está estandarizada; debe revisarse el archivo LICENSE antes de cualquier uso, incluido el comercial.
- El proyecto tiene 0 descargas y 0 likes, sin evidencia de adopción ni mantenimiento por terceros.
- El alcance del mundo es fijo: mapa de 16x16 celdas y 3 agentes enemigos, sin escalado documentado.
- La compatibilidad depende del modo real y de VGA Modo 13h; no funciona de forma nativa en sistemas operativos modernos sin emulación.
- Las etiquetas de Haskell, Prolog y Python en Hugging Face no se corresponden con el contenido descrito (ensamblador), lo que puede inducir a error en la búsqueda.
- No hay datos de benchmarks, idiomas ni cuantización; cualquier evaluación de rendimiento requiere ejecución propia.
- Riesgo de alucinación no aplicable al no ser un modelo generativo; el riesgo relevante es la integridad de la cadena WORM, cuya verificación depende de la implementación SHA-256 incluida.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/bob-engine
- Repositorio en GitHub: https://github.com/SNAPKITTYWEST/bob-engine
- Licencia: https://huggingface.co/Snapkitty/bob-engine/blob/main/LICENSE
