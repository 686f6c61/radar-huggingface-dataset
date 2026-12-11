# rumezhak/microduck-sock-heist-composite-v14an

## Resumen

microduck-sock-heist-composite-v14an es una política de control para robótica publicada por el usuario rumezhak en Hugging Face, concebida exclusivamente para la competición Sock Heist de 6 metros de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni un sistema multimodal: es un grafo ONNX que combina una red neuronal de respaldo (heredada de la política v3 de lphatnguyen) con tablas de búsqueda de observaciones y acciones grabadas de cinco trayectorias concretas. Su único objetivo es minimizar el tiempo de cruce en cinco semillas oficiales del simulador.

La relevancia de esta ficha es acotada: se trata de una reentrada sin cambios de la versión v14 bajo un nombre nuevo, con un tiempo medio declarado de 4,757 s en las cinco semillas oficiales (5/5 completadas) usando el scorer propio de la Arena sobre una máquina x86-64. Compite en un margen de milisegundos con otras entradas de la comunidad (4,758 s de jrubiosainz, 4,759 s de GinDuck, 4,760 s de su propio composite v13).

El modelo es explícitamente in-sample: fuera de las cinco semillas oficiales el comportamiento cae en la red de respaldo, y las acciones registradas están muy alejadas de lo que un servo real podría ejecutar. La model card advierte que no debe cargarse en un MicroDuck físico y que solo tiene validez dentro del simulador de la Arena con versiones fijadas de MuJoCo, onnxruntime y numpy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo (política v3 de lphatnguyen) más tablas de búsqueda de observaciones (`L_obs`) y acciones (`L_act`); 1317 filas de búsqueda |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible como repositorio completo; Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe` y modificaciones propias) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Tamano del repo | 0.0 GB |
| Entorno de ejecucion fijado | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 (x86-64) |

## Arquitectura y entrenamiento

La política no se entrena mediante descenso de gradiente sobre un corpus. El autor describe un proceso de optimización de trayectorias: CMA-ES separable sobre las últimas filas de las tablas de búsqueda, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen posteriormente. El cómputo declarado es de varias horas en una máquina x86-64 de 32 núcleos, con cada candidato reproducido en el runner de la Arena.

Respecto a composite v13, solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas) y el metadato `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos. Las secuencias de las semillas 1 a 4 continúan las trayectorias de `sock-heist-6m-v5` de lphatnguyen, y la semilla 5 continúa la de `nov17-v3` de Hlib, según los créditos de la v13. La mejora frente a v13 es de una marca de reloj (5 ms) en las semillas 1, 2 y 5, y de cantidades sub-tick en las semillas 3 y 4.

## Capacidades

- Control de política para la tarea Sock Heist de 6 m en la Microduck Arena (simulación).
- Reproducción determinista de cinco trayectorias grabadas sobre semillas oficiales, con tiempos de cruce entre 4,610 s y 5,065 s.
- Red de respaldo (v3 de lphatnguyen) para observaciones fuera de las filas registradas.
- Mecanismo de búsqueda de observaciones y acciones (`L_obs`, `L_act`) que no depende del comando: la puntuación es la misma a cualquier velocidad, aunque la Arena puntúa a 0,20 m/s.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento. No es un modelo de lenguaje.

## Casos de uso

- Participación en la competición Sock Heist de 6 m de la Microduck Arena: el modelo se sube como entrada y se evalúa con el scorer propio de la Arena sobre las cinco semillas oficiales, donde declara 5/5 cruces completados.
- Reproducción de resultados en x86-64: sirve como referencia para verificar tiempos de cruce con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en la misma arquitectura de CPU.
- Estudio de técnicas de optimización de trayectorias: las tablas y el método (CMA-ES separable, búsqueda por coordenadas, ramas de historial de contacto) son material de referencia para investigar políticas de control basadas en lookup.
- Comparación de entradas de la comunidad: permite contrastar los tiempos por semilla con `sock-ca3-n19b` de jrubiosainz, `gin-sock-c19` de GinDuck y el composite v13 del mismo autor.
- Docencia sobre límites del overfitting en robótica simulada: el caso ilustra cómo una política puede ser rápida solo in-sample y degradarse a la red de respaldo fuera de las semillas registradas.
- Análisis de sensibilidad numérica: dos semillas cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms, lo que lo convierte en un caso útil para estudiar cómo el redondeo de la CPU afecta a la reproducibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer de la Arena sobre x86-64, en segundos (tiempo de cruce exacto en pasos de física entre paréntesis; un tick son 5 ms):

| Semilla | composite v13 | este archivo (v14an) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con entradas de la comunidad en las cinco semillas oficiales: 4,758 s para `sock-ca3-n19b` de jrubiosainz, 4,759 s para `gin-sock-c19` de GinDuck y 4,760 s para composite v13. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, porque el modelo no es de lenguaje.

## Requisitos de hardware

- No aplica VRAM en el sentido habitual: es un grafo ONNX con tablas de búsqueda de 1317 filas y una red de respaldo pequeña; el repositorio ocupa 0.0 GB.
- Entorno de referencia del autor: CPU x86-64 de 32 núcleos para el proceso de búsqueda; la inferencia se ejecuta en el runner de la Arena.
- Versiones fijadas para reproducibilidad: MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1.
- En macOS los números difieren ligeramente y la búsqueda puede fallar; solo la física x86-64 del Space decide el resultado.
- Opciones de despliegue: el runner de la Microduck Arena; no se documentan otras integraciones (vLLM, llama.cpp, Ollama, TGI no aplican).
- Latencia y throughput: no disponibles; el único dato de rendimiento es el tiempo de cruce en simulación.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (5 semillas) | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-composite-v14an | rumezhak | 4,757 s | Lookup + red de respaldo, in-sample | No disponible como repositorio completo; Apache-2.0 parcial | Hugging Face |
| microduck-sock-counter-s1s5 (sock-ca3-n19b) | jrubiosainz | 4,758 s | Política para Sock Heist | No declarada | Hugging Face |
| gin-sock-c19 | GinDuck | 4,759 s | Política para Sock Heist | No declarada | Hugging Face |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 s | Lookup + red de respaldo | No disponible como repositorio completo; Apache-2.0 parcial | Hugging Face |

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rápidas.
- Reproducibilidad frágil: dos semillas cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms; el redondeo de otra CPU puede romper la reproducción.
- Solo válido en el simulador de la Arena con las versiones fijadas; en macOS los números cambian y la búsqueda puede fallar.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servos reales; la model card prohíbe cargarlo en un MicroDuck real.
- Ventaja marginal: unos pocos milisegundos de diferencia pueden ser igualados o superados por cualquiera que tome estas filas y pula las colas.
- Estado de licencia ambiguo: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias dependencias (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas propias anteriores) no declaran licencia y sus partes no se relicencian aquí.
- El autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; se compromete a retirar la entrada si alguno objeta.
- Sin datos de sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje.
- La model card indica que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14an
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida, semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo (v3): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida, semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup: https://huggingface.co/a1rb4Ck/microduck-heist (commit 94cd2cfe)
- Entrada comparable de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- Pollen Robotics: https://huggingface.co/pollen-robotics
