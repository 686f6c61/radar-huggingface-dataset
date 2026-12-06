# rumezhak/microduck-sock-heist-composite-v14z

## Resumen

microduck-sock-heist-composite-v14z es una entrada de competición para el entorno simulado Microduck Arena, concretamente para la prueba "6 m Sock Heist", desarrollada por el usuario rumezhak. No se trata de un modelo de lenguaje ni de un modelo fundacional de propósito general: es un artefacto de control robótico empaquetado en formato ONNX con una librería propia (`microduck`) que combina una red neuronal de respaldo con tablas de búsqueda (lookup tables) que mapean observaciones y acciones grabadas de trayectorias optimizadas. El repositorio ocupa 0.0 GB, lo que confirma que el artefacto es de tamano muy reducido.

El modelo es una reentrada sin cambios de la versión v14, que a su vez es un fine-tune de la composite v13. Su único propósito es minimizar el tiempo de recorrido en el simulador: registra 4.757 s de media en las cinco semillas oficiales, frente a 4.760 s de su predecesora v13 y tiempos muy ajustados de competidores como `sock-ca3-n19b` (4.758 s) o `gin-sock-c19` (4.759 s). La relevancia es, por tanto, exclusivamente de benchmarking dentro de una comunidad de optimización de trayectorias en simulación.

Es importante subrayar que el propio autor declara que el modelo es "in-sample": fuera de las cinco semillas oficiales, el sistema recurre a la red de respaldo de lphatnguyen v3, y solo las cinco trayectorias grabadas son rápidas. Además, el autor advierte explícitamente de que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de control con tablas de búsqueda (lookup) de observación y acción; grafo ONNX heredado de composite v13 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; opera por pasos de simulación de 5 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (control robótico, no procesamiento de lenguaje) |
| Licencia | Mixta y parcial: Apache-2.0 solo para las partes que la llevan (layout del grafo y mecanismo de lookup de a1rb4Ck); el repositorio en su conjunto no está etiquetado como Apache-2.0 |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Tamano del repositorio | 0.0 GB |
| Pipeline declarado | robotics |
| Filas de lookup | 1317 |

## Arquitectura y entrenamiento

El artefacto no entrena una red desde cero: parte del grafo ONNX y de la red de respaldo de composite v13 y solo sustituye las tablas de búsqueda `L_obs` y `L_act`, reconstruyendo todas sus filas (1317 en total) a partir de las cinco trayectorias grabadas. El mecanismo consiste en un lookup que mapea observaciones a acciones grabadas, con una red neuronal de respaldo (la v3 de lphatnguyen) que se activa cuando la observación no coincide con ninguna fila registrada. El grafo, la red de respaldo y el resto de tensores permanecen inalterados respecto a v13.

El proceso de generación de las secuencias combina CMA-ES separable sobre las últimas filas, una búsqueda de coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen. Todo candidato se reproduce en el runner de la Arena. El cómputo requirió varias horas en una máquina x86-64 de 32 núcleos. Las semillas 2 y 5 cruzan su tick por márgenes de 0.0014 y 0.0003 de un paso de 5 ms, lo que indica una optimización al límite de la precisión numérica del simulador.

## Capacidades

- Control de trayectoria en simulación para la prueba "6 m Sock Heist" de Microduck Arena.
- Reproducción determinista de cinco trayectorias optimizadas (semillas 1 a 5) bajo MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64.
- Fallback a la red de lphatnguyen v3 cuando la observación no coincide con las filas de lookup.
- Puntuación independiente del comando: las claves de lookup no incluyen el comando, por lo que la Arena lo puntúa a 0.20 m/s.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Benchmarking en Microduck Arena: sirve como referencia de tiempo (4.757 s de media) para comparar entradas de la prueba Sock Heist de 6 m dentro de la comunidad.
- Estudio de optimización de trayectorias: las secuencias y el método (CMA-ES separable más búsqueda de coordenadas) son reproducibles y sirven para investigar técnicas de búsqueda sobre historial de contacto.
- Análisis de sensibilidad numérica: los márgenes de 0.0014 y 0.0003 pasos permiten estudiar cómo el redondeo de CPU afecta a la reproducibilidad de políticas en simuladores de física.
- Reproducción de experimentos en x86-64: con el stack fijado (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1) se puede replicar el resultado de forma determinista para validación.
- Docencia sobre políticas híbridas lookup + red de respaldo: ilustra el patrón de memorizar trayectorias y delegar en una red para casos no vistos.
- Punto de partida para pulir colas de trayectoria: el propio autor anticipa que otros pueden tomar las filas y mejorar los tiempos, por lo que sirve como base para nuevas entradas.

## Benchmarks y rendimiento

Resultados en las cinco semillas oficiales con el scorer propio de la Arena, en x86-64 del autor (un tick = 5 ms):

| Semilla | composite v13 | este fichero | Cruce exacto (pasos) |
|---|---|---|---|
| 1 | 4.615 s | 4.610 s | 921.967 |
| 2 | 5.070 s | 5.065 s | 1012.999 |
| 3 | 4.650 s | 4.650 s | 929.551 |
| 4 | 4.675 s | 4.675 s | 934.728 |
| 5 | 4.790 s | 4.785 s | 957.000 |
| Media | 4.760 s | 4.757 s | — |

Comparativa de tiempos medios citada por el autor: este fichero 4.757 s, `sock-ca3-n19b` (jrubiosainz) 4.758 s, `gin-sock-c19` (GinDuck) 4.759 s, composite v13 4.760 s. Las cinco semillas finalizan (5/5). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el artefacto es ONNX de control, no un modelo de lenguaje.
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU. El autor validó en x86-64 de 32 núcleos.
- Cabe en cualquier CPU de consumo; no requiere GPU.
- Opciones de despliegue: onnxruntime (versión fijada 1.24.4) dentro del runner de Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles como métricas de inferencia; el rendimiento relevante es el tiempo de recorrido en simulación (4.757 s de media) y la dependencia de la física del simulador.

## Comparativa con modelos similares

| Modelo | Tiempo medio (5 semillas) | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sock-heist-composite-v14z (este) | 4.757 s | composite v13 | Mixta/parcial | Hugging Face (0 descargas, 0 likes) |
| composite v13 (rumezhak) | 4.760 s | — | no disponible | Hugging Face |
| sock-ca3-n19b (jrubiosainz) | 4.758 s | — | no disponible | Hugging Face |
| gin-sock-c19 (GinDuck) | 4.759 s | — | no disponible | Hugging Face |

Las diferencias entre las cuatro entradas son de milisegundos (1 a 3 ms), dentro del margen que el propio autor califica como insignificante y fácilmente superable por quien pula las colas de las trayectorias.

## Limitaciones y advertencias

- Sesgo in-sample: fuera de las cinco semillas oficiales el fichero se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rápidas.
- Reproducibilidad frágil: los replays son deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romperlos (dos semillas están a 0.0014 pasos de un tick). En Mac los números difieren y el lookup puede fallar.
- Licencia ambigua: Apache-2.0 se aplica solo a las partes que la llevan (layout del grafo y mecanismo de lookup de a1rb4Ck y modificaciones de los contribuyentes según su licencia); el repositorio en su conjunto no está etiquetado como Apache-2.0. Varios modelos de origen no declaran licencia, por lo que no se relicencian.
- Riesgo de reclamación de autoría: el autor no pidió permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; si alguno objeta, la entrada se retirará.
- No apto para robot físico: las acciones grabadas están muy fuera de lo que se pediría a servos reales; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- Solo simulación: los resultados no garantizan transferencia al mundo real.
- Ventaja marginal: unos pocos milisegundos de ventaja no son significativos y es probable que sean igualados o superados.
- Sin datos de benchmarks estándar de IA (no es un modelo de lenguaje) ni información sobre cuantización, idiomas o parámetros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14z
- Modelo base composite v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii, sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen, sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen, sock-heist-6m-v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck, microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
