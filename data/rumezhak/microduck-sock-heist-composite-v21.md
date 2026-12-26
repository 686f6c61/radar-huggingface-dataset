# rumezhak/microduck-sock-heist-composite-v21

## Resumen
`rumezhak/microduck-sock-heist-composite-v21` es una política de control para robots simulados MicroDuck, publicada por el usuario rumezhak como entrada para el evento "6 m Sock Heist" de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni de visión: es un grafo ONNX con tablas de búsqueda de observaciones y acciones que reproduce trayectorias optimizadas en el simulador MuJoCo de la Arena. El objetivo de la tarea es recorrer una distancia de 6 metros en el menor tiempo posible partiendo de una posición agachada dentro de un círculo, con salida y luz roja/verde como señal de inicio.

La versión v21 obtiene un tiempo medio de 4,480 s en las cinco semillas oficiales (5/5 completadas), medido con el scorer propio de la Arena (`microduck-arena 0.7.0`) sobre x86-64. Mejora ligeramente a su base inmediata v20 (4,619 s) y a la referencia `alinalabaz/microduck-sock-heist-tape-v15` (4,594 s). El modelo se construyó mediante búsqueda evolutiva de matrices de covarianza en paralelo y pasos de Gauss-Newton por conjuntos sobre objetivos articulares, con asistencia de IA (Claude) en la generación de herramientas y ejecución de las búsquedas.

Es relevante como ejemplo extremo de optimización de trayectorias *in-sample* en robótica simulada: solo las cinco trayectorias grabadas son rápidas y, fuera de esas semillas, la política recurre a la red de respaldo heredada de `lphatnguyen/sock-heist-6m-v3`. El modelo no está pensado para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con mecanismo de búsqueda de observaciones (`L_obs`/`L_act`) y red de respaldo |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control; no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (formato ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | No disponibles (no aplica) |
| Licencia | No disponible globalmente; Apache-2.0 solo en las partes heredadas que la llevan (`a1rb4Ck/microduck-heist@94cd2cfe` y modificaciones propias del autor) |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento
El modelo no sigue una arquitectura de transformer ni de red neuronal clásica de texto. Se trata de un grafo ONNX que implementa un mecanismo de búsqueda sobre observaciones registradas (`L_obs`/`L_act`), tomado de `a1rb4Ck/microduck-heist@94cd2cfe`, y una red de respaldo procedente de `lphatnguyen/sock-heist-6m-v3` que permite jugar fuera de las cinco semillas oficiales. Frente a la versión v20 solo cambian las tablas de búsqueda `L_obs` y `L_act` (1247 filas) y los metadatos `modification_notice`; el grafo, la red de respaldo y el resto de tensores permanecen sin cambios.

El entrenamiento consistió en cadenas paralelas de evolución de matriz de covarianza junto con pasos de Gauss-Newton por conjuntos sobre los objetivos articulares, en bloques de 20 a 40 pasos de control dentro del simulador de la Arena. La primera pierna de la marcha agachada sigue el movimiento de la semilla 1 del archivo `tape-v15` (procedente de `jrubiosainz/sock-heist-relay5-5c074b39` y, a su vez, de `dafrost22/rosscomp-shuffle-v1`); tras ello una búsqueda por etapas optimizó la distancia en un punto libre de la zancada. Durante la luz roja el pato retrocede hasta quedarse a unos 27 mm del borde, sin abandonar el círculo, lo que le da cerca de 6 cm de carrera previa al verde. Todas las semillas arrancan con el lanzamiento de DenRakEiw (`sockrates-v8-4612`), adelantado 40 ms respecto al verde y 35 mm más atrás; las semillas 1, 2 y 5 cambian después a las zancadas de `sockrates-v13-4596` en el punto donde ambas trayectorias encajan mejor. Todos los datos de entrenamiento son trayectorias simuladas en MuJoCo; no hubo RLHF ni DPO.

## Capacidades
- Control locomotor simulado en la tarea 6 m Sock Heist de la Microduck Arena: salida agachada desde círculo, reacción a luz roja/verde y carrera hasta meta.
- Optimización de tiempo por semilla: 5/5 semillas oficiales completadas con un promedio de 4,480 s.
- Ejecución determinista de las cinco trayectorias grabadas sobre x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Red de respaldo (`sock-heist-6m-v3`) para jugar fuera de las cinco semillas oficiales.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No dispone de *tool calling*, *function calling* ni soporte de agentes.

## Casos de uso
- Evaluación en la Microduck Arena: la política puede cargarse como entrada y puntuarse con `python -m arena.cli score` para medir tiempos en las cinco semillas oficiales.
- Línea base para comparación de trayectorias: sirve como referencia medible (4,480 s de media) contra la que evaluar otras políticas de Sock Heist en el mismo simulador.
- Reproducción reproducible de políticas sim→sim: el determinismo en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy permite repetir la evaluación bit a bit en máquinas equivalentes.
- Investigación en optimización de trayectorias articulares: las técnicas empleadas (cadenas de matriz de covarianza paralelas + Gauss-Newton por conjuntos en bloques de 20–40 pasos) son reutilizables como referencia metodológica para problemas de control continuo.
- Banco de pruebas de robustez a semilla: ejecutar la política fuera de las cinco semillas oficiales permite estudiar cómo degrada la red de respaldo cuando no hay trayectoria grabada.
- Análisis de cambios compositivos en el grafo: la variación entre v20 y v21 se limita a las tablas `L_obs`/`L_act` (1247 filas), lo que permite estudiar el efecto aislado del cambio de tabla sobre el tiempo del recorrido.

## Benchmarks y rendimiento

| semilla | v20 (s) | tape-v15 (s) | v21 (s) |
|---|---|---|---|
| 1 | 4,500 | 4,460 | 4,305 |
| 2 | 4,940 | 4,910 | 4,785 |
| 3 | 4,505 | 4,485 | 4,375 |
| 4 | 4,495 | 4,490 | 4,455 |
| 5 | 4,655 | 4,625 | 4,480 |
| media | 4,619 | 4,594 | 4,480 |

Datos medidos con el scorer de la Arena sobre x86-64 (`microduck-arena 0.7.0`). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM: no aplica. Es un modelo ONNX de un único grafo y tablas de búsqueda de 1247 filas; no requiere GPU.
- GPU recomendadas: no disponibles ni necesarias; el modelo se ejecuta en CPU.
- Caben en CPU de consumo: cualquier CPU x86-64 es suficiente para ejecutar la Arena y el scorer.
- Opciones de despliegue: simulador de MuJoCo 3.10.0 con onnxruntime 1.24.4 y numpy 2.4.1, dentro del entorno de `microduck-arena 0.7.0`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El determinismo de reproducción está verificado en x86-64 con las versiones concretas indicadas.

## Comparativa con modelos similares

| modelo | base | tiempo medio (5 semillas, s) | tipo | licencia |
|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v21` | v20 + tape-v15 | 4,480 | ONNX + lookup | no disponible (Apache-2.0 parcial) |
| `rumezhak/microduck-sock-heist-composite-v20` | tape-v15 | 4,619 | ONNX + lookup | no disponible |
| `alinalabaz/microduck-sock-heist-tape-v15` | no disponible | 4,594 | tape | no disponible |
| `lphatnguyen/microduck-sock-heist-6m-v3` | no disponible | no disponible | ONNX respaldo | no disponible |

## Limitaciones y advertencias
- Sobreajuste *in-sample*: fuera de las cinco semillas oficiales, la política recurre a la red de respaldo de su base y solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: las reproducciones son deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; los redondeos de otra CPU pueden romper la trayectoria.
- No apto para robot físico: las acciones grabadas están muy por encima de lo que podrían ejecutar servos reales; el propio autor indica que no se cargue en un MicroDuck físico.
- Estado de licencias incierto: múltiples modelos base (alinalabaz, DenRakEiw, HlibPlakhtii, jrubiosainz, lphatnguyen, GinDuck, a1rb4Ck) no declaran licencia; la sección Apache-2.0 solo cubre el mecanismo heredado de `a1rb4Ck` y las modificaciones propias. El autor advierte que retirará la entrada si algún autor original lo solicita.
- Uso comercial: no acreditado por la ambigüedad de licencias de los modelos de origen.
- Tarea estrecha: no hay capacidades de lenguaje, visión, tool calling ni multilingüismo; no es reutilizable fuera del simulador de la Arena.

## Enlaces
- Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v21
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
- Modelo base 2: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v15
- Mecanismo de lookup: https://huggingface.co/a1rb4Ck/microduck-heist
- Red de respaldo: https://huggingface.co/lphatnguyen/sock-heist-6m-v3
