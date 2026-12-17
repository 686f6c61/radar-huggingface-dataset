# rumezhak/microduck-sock-heist-composite-v17

## Resumen

`rumezhak/microduck-sock-heist-composite-v17` es una entrada para la prueba de 6 metros "Sock Heist" de la Microduck Arena, un entorno de simulacion de robotica impulsado por MuJoCo. Lo publica el usuario rumezhak como un ajuste fino (finetune) de su propia entrada anterior, `microduck-sock-heist-composite-v14`, y se distribuye en formato ONNX bajo la libreria `microduck`.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un artefacto de politica de control para un robot simulado (MicroDuck) que combina tablas de busqueda de observaciones y acciones (`L_obs`, `L_act`) con una red de respaldo heredada de su modelo base. Su relevancia es acotada al ambito de la competicion: mejora marginalmente el tiempo medio de finalizacion en los cinco seeds oficiales (4,755 s frente a 4,757 s de v14), cruzando la linea un tick de 5 ms antes en los seeds 3 y 5.

El repositorio ocupa 0,0 GB y no declara licencia unificada, idiomas ni parametros. La model card advierte explicitamente que es solo para simulacion y que no debe cargarse en un MicroDuck fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto ONNX con tablas de busqueda `L_obs`/`L_act` y red de respaldo; no es un transformer) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible como licencia unificada; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe` y modificaciones propias) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX que contiene dos tablas de busqueda de 1316 filas (`L_obs` y `L_act`) y una red de respaldo heredada de `lphatnguyen/microduck-sock-heist-6m-v3`. Las tablas codifican trayectorias de acciones grabadas para cada uno de los cinco seeds oficiales de la prueba; la red de respaldo interviene cuando el estado observado no coincide con ninguna fila registrada.

El proceso de creacion fue una busqueda local de trayectorias sobre las filas de los seeds 3 y 5 de v14: se estimo el tiempo de finalizacion entre pasos del simulador, se ajustaron los objetivos articulares registrados bajo restricciones de contacto y se conservo un resultado solo tras reproducirlo a la resolucion oficial de 5 ms. Despues se regrabaron las observaciones de lookup reproduciendo las acciones elegidas en el runner de la Arena. Un asistente de IA ejecuto esa busqueda y ayudo con la model card. Respecto a v14 solo cambian `L_obs` y `L_act` (1316 filas en lugar de 1317) y la metadata `modification_notice`; el grafo, la red de respaldo y el resto de tensores son identicos.

## Capacidades

- Ejecucion de una politica de control para la tarea "Sock Heist" de 6 m en la Microduck Arena (simulacion).
- Reproduccion determinista de cinco trayectorias grabadas (seeds 1 a 5) con tiempos de finalizacion de 4,610 s, 5,065 s, 4,645 s, 4,675 s y 4,780 s respectivamente.
- Tiempo medio de 4,755 s en los cinco seeds oficiales, con 5/5 finalizados segun el scorer propio de la Arena en x86-64.
- Red de respaldo para estados fuera de las trayectorias registradas (heredada de v14).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: cargar el ONNX en el runner oficial para medir el tiempo medio en los cinco seeds y compararlo con otras entradas publicas de la misma prueba.
- Reproduccion de resultados de investigacion: el archivo permite replicar de forma determinista las trayectorias de los seeds 1 a 5 bajo MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64.
- Estudio de busqueda de trayectorias: sirve como caso de referencia para analizar como una busqueda local entre pasos del simulador y el ajuste de objetivos articulares bajo restricciones de contacto reducen el tiempo de finalizacion en un tick de 5 ms.
- Punto de partida para nuevos composites: al conservar intactos el grafo y la red de respaldo de v14, puede usarse como base para sustituir filas de `L_obs`/`L_act` de otros seeds.
- Analisis de sensibilidad numerica: util para estudiar como el redondeo de CPU afecta a trayectorias que cruzan la linea 0,003 y 0,009 pasos de fisica (aproximadamente 0,05 y 0,15 mm) dentro de su tick.
- Docencia sobre artefactos ONNX en robotica simulada: ejemplo de empaquetado de politicas de control como grafo ONNX con tablas de lookup y red de respaldo.

## Benchmarks y rendimiento

| seed | v14 | v16 | este archivo |
|---|---|---|---|
| 1 | 4,610 | 4,610 | 4,610 |
| 2 | 5,065 | 5,065 | 5,065 |
| 3 | 4,650 | 4,645 | 4,645 |
| 4 | 4,675 | 4,675 | 4,675 |
| 5 | 4,785 | 4,785 | 4,780 |
| media | 4,757 | 4,756 | 4,755 |

Datos en segundos, medidos con el scorer propio de la Arena en x86-64. La model card indica que este archivo no es el mas rapido publicado: `jrubiosainz/sock-heist-ca3-d13s5` (4,753 s) y `alinalabaz/tape-v4` (4,754 s) estan por delante. En el seed 5, el tiempo de 4,780 s iguala el de `GinDuck/gin-sock-d12` y queda por detras de los lideres (4,765 s).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX de tablas de lookup y red de respaldo pequena, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles ni necesarias segun la informacion proporcionada; la evaluacion oficial se realiza en CPU x86-64.
- Cabe en cualquier equipo consumer: si, al ser un ONNX de tamano despreciable y ejecutarse con onnxruntime en CPU.
- Opciones de despliegue: runner de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 (versiones fijadas para reproducibilidad).
- Latencia y throughput: no disponibles; los tiempos publicados (4,755 s de media) son tiempos de finalizacion de la tarea en simulacion, no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Tiempo medio (5 seeds) | Licencia | Notas |
|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v17` (este) | 4,755 s | No unificada; Apache-2.0 parcial | Finetune de v14; seeds 3 y 5 mejorados un tick |
| `rumezhak/microduck-sock-heist-composite-v14` | 4,757 s | No disponible | Modelo base de este archivo |
| `jrubiosainz/sock-heist-ca3-d13s5` | 4,753 s | No disponible | Mas rapido publicado segun la model card |
| `alinalabaz/tape-v4` | 4,754 s | No disponible | Segundo mas rapido publicado segun la model card |
| `GinDuck/gin-sock-d12` | 4,780 s en seed 5 | No disponible | Igualado en seed 5 por este archivo |

## Limitaciones y advertencias

- In-sample: fuera de los cinco seeds oficiales el archivo se comporta como la red de respaldo de su modelo base; solo las cinco trayectorias grabadas son rapidas.
- Reproducibilidad fragil: las repeticiones son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU podria romper alguna trayectoria. Los seeds 3 y 5 cruzan 0,003 y 0,009 pasos de fisica (aproximadamente 0,05 y 0,15 mm) dentro de su tick.
- No apto para robot real: las acciones grabadas quedan muy fuera de lo que se pediria a servos reales; no cargar en un MicroDuck fisico.
- Estado de licencia ambiguo: el repositorio no esta etiquetado como Apache-2.0 en conjunto; varias entradas de las que derivan partes del archivo no declaran licencia y no se relicencian aqui.
- Riesgo de retirada: el autor no pidio permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar y se compromete a retirar el archivo si alguno objeta.
- Ambito muy restringido: solo simulacion y solo la prueba Sock Heist de 6 m; no es un modelo de proposito general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v17
- Modelo base (composite v14): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Composite v16: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v16
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `HlibPlakhtii/microduck-sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- `lphatnguyen/microduck-sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- `lphatnguyen/microduck-sock-heist-6m-v3`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- `a1rb4Ck/microduck-heist` (commit `94cd2cfe`): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
