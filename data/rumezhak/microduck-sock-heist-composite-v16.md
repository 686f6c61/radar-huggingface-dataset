# rumezhak/microduck-sock-heist-composite-v16

## Resumen

`rumezhak/microduck-sock-heist-composite-v16` es una entrada para la prueba de 6 metros "Sock Heist" de la Microduck Arena, un entorno de simulacion de robotica mantenido por Pollen Robotics. No es un modelo de lenguaje ni una red neuronal entrenada de forma convencional: es un artefacto compuesto por tablas de busqueda de observaciones y acciones (`L_obs` y `L_act`) junto con una red de respaldo, empaquetado en formato ONNX y consumido por la libreria `microduck`. El autor es el usuario de Hugging Face `rumezhak` y el archivo deriva por finetune de `rumezhak/microduck-sock-heist-composite-v14`.

El objetivo del artefacto es minimizar el tiempo de finalizacion en cinco semillas oficiales del simulador. Segun la model card, logra una media de 4,756 s (5/5 semillas completadas) con el scorer propio de la Arena sobre x86-64, mejorando en 1 ms a su predecesor v14 mediante una nueva secuencia de acciones en la semilla 3 (929 ticks frente a 930, con ticks de 5 ms). El autor indica explicitamente que no es el archivo publico mas rapido: `jrubiosainz/sock-heist-ca3-d13s5` (4,753 s) y `alinalabaz/tape-v4` (4,754 s) estan por delante.

Su relevancia es limitada fuera del ambito de la competicion: es un artefacto de investigacion sobre busqueda de trayectorias en simulacion, con advertencia explicita de que no debe cargarse en un MicroDuck fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con tablas de busqueda de observaciones (`L_obs`) y acciones (`L_act`) de 1317 filas, mas red de respaldo (fallback network) heredada de `lphatnguyen/microduck-sock-heist-6m-v3` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Mixta y no unificada: Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`, y modificaciones propias de los contribuyentes); el repositorio en su conjunto no esta etiquetado como Apache-2.0 |
| Formato de pesos | ONNX (libreria `microduck`) |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `rumezhak/microduck-sock-heist-composite-v14` (relacion: finetune) |
| Pipeline | robotics |
| Entorno de ejecucion | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 (versiones fijadas por la Arena) |

## Arquitectura y entrenamiento

El artefacto no sigue un esquema de entrenamiento por gradiente. Segun la model card, se construye mediante una busqueda local de trayectorias sobre las filas de la semilla 3 de v14: perturbaciones y optimizacion numerica restringida de los comandos articulares registrados, ordenados por tiempo de finalizacion interpolado. Las observaciones de lookup se regrabaron reproduciendo las acciones elegidas en el runner de la Arena. Un asistente de IA ejecuto esa busqueda y ayudo a redactar la model card.

Respecto a v14, solo cambian las tablas `L_obs` y `L_act` (mismas 1317 filas; unicamente las filas de la semilla 3) y el metadato `modification_notice`. El grafo, la red de respaldo y el resto de tensores son identicos. Las semillas 1, 2, 4 y 5 conservan las trayectorias de v14 sin cambios. El nombre salta v15 porque ese archivo era un compuesto con la semilla 5 de otro jugador y no es el padre de este.

## Capacidades

- Ejecucion de una politica de control en simulacion para la tarea "Sock Heist" de 6 metros de la Microduck Arena.
- Reproduccion determinista de cinco trayectorias grabadas (una por semilla oficial) mediante lookup de observaciones y acciones.
- Red de respaldo (fallback) para observaciones fuera de las cinco trayectorias registradas, heredada del modelo base.
- Inferencia en ONNX con onnxruntime sobre CPU x86-64.
- No es un modelo de lenguaje: carece de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes o capacidades multilingues.

## Casos de uso

- Competicion en la Microduck Arena: el archivo se sube como entrada a la prueba de 6 m Sock Heist y se evalua con el scorer oficial sobre las cinco semillas; su proposito es mejorar la media de tiempo de finalizacion.
- Investigacion en busqueda de trayectorias: sirve como ejemplo reproducible de optimizacion numerica restringida sobre comandos articulares registrados, con perturbaciones y ranking por tiempo de finalizacion interpolado.
- Estudio de artefactos compuestos por lookup: permite analizar como se combinan tablas de observaciones y acciones con una red de respaldo para obtener politicas de control en simulacion.
- Reproduccion de experimentos de la Arena: con las versiones fijadas de MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 sobre x86-64, las reproducciones son deterministas y validan pipelines de evaluacion.
- Benchmarking de entradas de la comunidad: permite comparar tiempos por semilla frente a otras entradas publicas como `sock-heist-ca3-d13s5` (4,753 s) o `tape-v4` (4,754 s).
- Analisis de sensibilidad numerica: la semilla 3 cruza la meta 0,003 pasos de fisica (menos de 0,1 mm) dentro de su tick, lo que lo convierte en un caso de estudio sobre fragilidad numerica en simuladores fisicos.
- No debe emplearse en robotica fisica ni en aplicaciones fuera del simulador.

## Benchmarks y rendimiento

Tiempos por semilla publicados por el autor en la model card (scorer de la Arena, x86-64):

| Semilla | v14 (s) | v16 (s) |
|---|---|---|
| 1 | 4,610 | 4,610 |
| 2 | 5,065 | 5,065 |
| 3 | 4,650 | 4,645 |
| 4 | 4,675 | 4,675 |
| 5 | 4,785 | 4,785 |
| Media | 4,757 | 4,756 |

Resultado global: 5/5 semillas completadas, media de 4,756 s. La mejora respecto a v14 es de 1 ms en la media y de 5 ms en la semilla 3 (929 ticks de 5 ms frente a 930).

No se han publicado resultados de benchmarks de modelos de lenguaje en la informacion disponible (no aplica a este tipo de artefacto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto se ejecuta en CPU con onnxruntime y el tamano del repositorio figura como 0,0 GB en Hugging Face.
- GPU recomendadas: no aplica; el pipeline declarado es robotics y el entorno de ejecucion es CPU x86-64.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: runner de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; libreria `microduck`.
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo de finalizacion de la tarea por semilla (entre 4,610 s y 5,065 s).

## Comparativa con modelos similares

| Modelo | Tiempo medio (s) | Semillas completadas | Licencia | Notas |
|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v16` | 4,756 | 5/5 | Mixta (Apache-2.0 parcial) | Este archivo |
| `rumezhak/microduck-sock-heist-composite-v14` | 4,757 | 5/5 | Mixta (Apache-2.0 parcial) | Modelo base; difiere solo en la semilla 3 |
| `jrubiosainz/sock-heist-ca3-d13s5` | 4,753 | no disponible | no disponible | Mas rapido que este archivo segun la model card |
| `alinalabaz/tape-v4` | 4,754 | no disponible | no disponible | Mas rapido que este archivo segun la model card |
| `GinDuck/gin-sock-d12` | 4,756 | no disponible | no disponible | Mismo tiempo medio segun la model card |

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red de respaldo de su modelo base; solo las cinco trayectorias grabadas son rapidas.
- Determinismo fragil: las reproducciones son deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU podria romper alguna trayectoria.
- Margen minimo en la semilla 3: cruza la meta 0,003 pasos de fisica (menos de 0,1 mm) dentro de su tick, por lo que pequenos cambios numericos pueden alterar el resultado.
- No apto para robotica real: las acciones registradas estan muy fuera de lo que se pediria a servos fisicos; el autor prohibe explicitamente cargarlo en un MicroDuck fisico.
- Licencia no unificada: el repositorio no esta etiquetado como Apache-2.0 en su conjunto; varias fuentes (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas previas del propio autor) no declaran licencia y sus partes no se relicencian.
- Riesgo de retirada: el autor no pidio permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, el archivo se retirara.
- Sin datos de sesgo, alucinacion ni cobertura idiomatica porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v16
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `HlibPlakhtii/microduck-sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- `lphatnguyen/microduck-sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- `lphatnguyen/microduck-sock-heist-6m-v3`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- `a1rb4Ck/microduck-heist@94cd2cfe`: https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
