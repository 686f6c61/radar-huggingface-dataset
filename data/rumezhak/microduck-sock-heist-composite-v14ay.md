# rumezhak/microduck-sock-heist-composite-v14ay

## Resumen

`microduck-sock-heist-composite-v14ay` es una entrada de competición para la prueba **6 m Sock Heist** de la Microduck Arena, un espacio de simulación gestionado por Pollen Robotics sobre el robot MicroDuck. Lo publica el usuario de Hugging Face `rumezhak` como un *finetune* de su propia entrada anterior, `microduck-sock-heist-composite-v13`, y consiste en una red neuronal pequeña en formato ONNX acompañada de tablas de búsqueda (*lookup tables*) que memorizan trayectorias concretas.

El modelo no es un modelo de lenguaje ni un modelo fundacional: es una política de control para un robot simulado de 6 grados de libertad (6 m) que debe recorrer una distancia de 6 metros en el menor tiempo posible. La versión `v14ay` es, según el propio autor, **idéntica a v14 salvo por el nombre**: misma red, mismas filas de búsqueda y mismas secuencias. Su relevancia es exclusivamente de competición: marca un tiempo medio de 4,757 s sobre los cinco *seeds* oficiales, frente a 4,758 s de `sock-ca3-n19b`, 4,759 s de `gin-sock-c19` y 4,760 s de su propio `composite-v13`.

El interés técnico está en su metodología: optimización evolutiva (CMA-ES separable) sobre las últimas filas de la tabla de búsqueda, búsqueda coordenada por articulación y exploración de ramas de historial de contacto, todo revalidado en el *runner* de la Arena. La ficha se redacta con la información disponible en la model card; muchos campos estándar (licencia, idiomas, parámetros) no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (política de control) con tablas de búsqueda de observación y acción; grafo ONNX heredado de `composite-v13` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es una política de control, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en ONNX |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | No declarada de forma global. Apache-2.0 se aplica solo a las partes que la portan (layout del grafo y mecanismo de *observation-lookup* de `a1rb4Ck/microduck-heist@94cd2cfe`); el repositorio en su conjunto no está etiquetado como Apache-2.0 |
| Formato de pesos | ONNX (grafo) más tablas de búsqueda `L_obs` y `L_act` |
| Libreria | `microduck` |
| Pipeline | robotics |
| Modelo base | `rumezhak/microduck-sock-heist-composite-v13` (finetune) |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| Filas de búsqueda | 1317 filas nuevas respecto a v13 |

## Arquitectura y entrenamiento

La política combina una red neuronal de respaldo (*fallback network*, heredada de `lphatnguyen/microduck-sock-heist-6m-v3`) con un mecanismo de búsqueda por observación: el grafo incluye tablas `L_obs` y `L_act` que indexan acciones para observaciones concretas. Respecto a `composite-v13`, el autor indica que **solo cambian las tablas `L_obs` y `L_act`** (todas las filas reconstruidas) y la metadata `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos.

El entrenamiento no es un entrenamiento neuronal convencional: es una búsqueda de trayectorias. Las secuencias parten de las de v13, que a su vez arrancaron de trayectorias de `lphatnguyen/sock-heist-6m-v5` (seeds 1 a 4) y `HlibPlakhtii/nov17-v3` (seed 5). Sobre esas secuencias se aplica CMA-ES separable en las últimas filas, una búsqueda coordenada por articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un *kick* de un ulp y se repulen; cada candidato se reproduce en el *runner* de la Arena. El cómputo empleado fue de varias horas en una máquina x86-64 de 32 núcleos. El resultado son 1317 filas de búsqueda nuevas.

## Capacidades

- Control de locomoción para el robot simulado MicroDuck en la prueba 6 m Sock Heist de la Microduck Arena.
- Ejecución determinista de cinco trayectorias memorizadas (una por *seed* oficial) con tiempos de cruce de 921,967; 1012,999; 929,551; 934,728 y 957,000 pasos de física (un *tick* = 5 ms).
- Mecanismo de *lookup* por observación que selecciona acciones a partir de las tablas `L_obs` y `L_act`.
- Red de respaldo para observaciones fuera de las filas memorizadas (la red v3 de `lphatnguyen`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control numérica.
- Solo funciona en simulación; el autor advierte explícitamente que no debe cargarse en un MicroDuck físico.

## Casos de uso

- **Competición en la Microduck Arena (6 m Sock Heist):** la entrada está pensada para ser evaluada en el *scorer* oficial de la Arena sobre los cinco *seeds* oficiales, donde obtiene 4,757 s de media. Es su único uso previsto.
- **Reproducción de resultados de referencia:** sirve como *baseline* reproducible para comparar nuevas políticas contra 4,757 s en el mismo entorno (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1, x86-64).
- **Estudio de optimización de trayectorias:** las tablas `L_obs`/`L_act` y las secuencias registradas permiten analizar cómo CMA-ES separable y la búsqueda coordenada por articulación mejoran tiempos *sub-tick* respecto a v13.
- **Investigación sobre búsqueda en historial de contacto:** las ramas que parten de un *kick* de un ulp y se repulen son un caso de estudio de optimización de precisión numérica en simulación física.
- **Validación de determinismo entre plataformas:** útil para comprobar cómo el redondeo de CPU (x86-64 frente a Mac) afecta a la reproducción de trayectorias con márgenes de 0,0014 y 0,0003 pasos.
- **Punto de partida para *finetunes* de la línea composite:** al ser un *finetune* de v13 con tablas nuevas, otros autores pueden partir de él para pulir las colas de las trayectorias, tal y como sugiere el propio autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en los cinco *seeds* oficiales (tiempo en segundos; entre paréntesis, tiempo exacto de cruce en pasos de física; un *tick* = 5 ms):

| Seed | composite v13 | este archivo (v14ay) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con otras entradas de la Arena (media en segundos, según el autor):

| Entrada | Media (s) |
|---|---|
| `rumezhak/microduck-sock-heist-composite-v14ay` | 4,757 |
| `jrubiosainz/sock-ca3-n19b` | 4,758 |
| `GinDuck/gin-sock-c19` | 4,759 |
| `rumezhak/microduck-sock-heist-composite-v13` | 4,760 |

La puntuación es la misma en todos los comandos (las claves de búsqueda no incluyen el comando); la Arena lo puntúa a 0,20 m/s. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM:** no disponible; el artefacto es un grafo ONNX pequeño con tablas de búsqueda y el repositorio ocupa 0,0 GB según los metadatos. La inferencia es en CPU.
- **GPU recomendadas:** no aplica; el autor ejecuta en CPU x86-64. No se mencionan GPUs (A100, H100, RTX 4090 ni consumer).
- **Consumer GPU:** no aplica; el modelo está pensado para ejecutarse en CPU.
- **Opciones de despliegue:** el *runner* de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 sobre x86-64. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- **Latencia y throughput:** no disponible. El cómputo de entrenamiento fue de varias horas en un x86-64 de 32 núcleos; la inferencia por paso es de un *tick* de 5 ms en la simulación.
- **Determinismo:** las reproducciones son deterministas en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy; otra CPU puede romper alguna trayectoria (dos *seeds* están a 0,0014 y 0,0003 pasos de un *tick*). En Mac los números difieren ligeramente y el *lookup* puede fallar.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (media 6 m Sock Heist) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v14ay` | Política de control ONNX + lookup | no disponible | no aplica | 4,757 s | No declarada globalmente; Apache-2.0 solo en partes | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v13` | Política de control ONNX + lookup | no disponible | no aplica | 4,760 s | No declarada | Hugging Face |
| `jrubiosainz/sock-ca3-n19b` | Política de control | no disponible | no aplica | 4,758 s | No declarada | Hugging Face |
| `GinDuck/gin-sock-c19` | Política de control | no disponible | no aplica | 4,759 s | No declarada | Hugging Face |
| `lphatnguyen/microduck-sock-heist-6m-v5` | Política de control | no disponible | no aplica | no disponible | No declarada | Hugging Face |
| `HlibPlakhtii/microduck-sock-heist-nov18-v5` | Política de control | no disponible | no aplica | no disponible | No declarada | Hugging Face |

Las diferencias entre las cuatro primeras entradas son de milisegundos (1 a 3 ms), dentro del margen de un *tick* de 5 ms.

## Limitaciones y advertencias

- **Sobreajuste in-sample:** fuera de los cinco *seeds* oficiales, el archivo se comporta como la red v3 de `lphatnguyen`; solo las cinco trayectorias registradas son rápidas.
- **Margen numérico muy fino:** los *seeds* 2 y 5 cruzan su *tick* por 0,0014 y 0,0003 de un paso de 5 ms; el redondeo de otra CPU puede romper la reproducción. Solo la física x86 del Space decide.
- **Determinismo dependiente de versiones:** requiere MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64. En Mac los números difieren y el *lookup* puede fallar.
- **No apto para robot real:** las acciones registradas están muy fuera de lo que se pediría a servos reales; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- **Ventaja efímera:** el propio autor advierte que unos milisegundos de ventaja se igualarán o superarán en cuanto alguien tome estas filas y pula las colas.
- **Licencia ambigua:** el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 cubre solo el layout del grafo y el mecanismo de *observation-lookup* de `a1rb4Ck/microduck-heist@94cd2cfe` y las modificaciones de los contribuyentes según las licencien. Varias entradas de las que derivan (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5`) no declaran licencia y sus partes no se relicencian aquí.
- **Consentimiento de terceros:** el autor no pidió permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; si alguno se opone, la entrada se retirará mediante discusión en el repositorio.
- **Uso comercial:** no disponible; la ausencia de licencia global impide asumir permisos de uso comercial.
- **Asistencia de IA:** el autor indica que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ay
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `HlibPlakhtii/microduck-sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- `lphatnguyen/microduck-sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- `lphatnguyen/microduck-sock-heist-6m-v3` (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- `jrubiosainz/microduck-sock-counter-s1s5`: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- `a1rb4Ck/microduck-heist` (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
