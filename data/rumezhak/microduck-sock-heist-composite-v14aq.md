# rumezhak/microduck-sock-heist-composite-v14aq

## Resumen

`microduck-sock-heist-composite-v14aq` es una política de control para robótica presentada como entrada en la competición Sock Heist de 6 metros de la Microduck Arena, un entorno de simulación organizado por Pollen Robotics. Lo desarrolla el usuario de Hugging Face `rumezhak` y se distribuye como un grafo ONNX que combina una red neuronal de respaldo con tablas de búsqueda (`lookup`) grabadas a partir de trayectorias optimizadas. No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que produce acciones de control para un robot MicroDuck simulado.

El modelo es, según su propia model card, una reentrada sin cambios de la versión v13 bajo un nombre nuevo: la misma red, las mismas filas de búsqueda y las mismas secuencias. Su relevancia es puramente de competición: consigue un tiempo medio de 4,757 s sobre los cinco seeds oficiales, ligeramente por delante de las entradas rivales (4,758 s, 4,759 s y 4,760 s). La mejora es de milisegundos y depende de forma crítica de la física determinista del simulador en x86-64.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no declara licencia global ni idiomas. Está pensado exclusivamente para simulación y el propio autor advierte que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo (basada en `lphatnguyen/microduck-sock-heist-6m-v3`) y tablas de búsqueda de observación/acción (`L_obs`, `L_act`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Sin licencia global declarada; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`) |
| Formato de pesos | ONNX |
| Filas de lookup | 1317 filas registradas de las cinco secuencias |
| Libreria | microduck |
| Modelo base | `rumezhak/microduck-sock-heist-composite-v13` (finetune) |
| Tarea | robotics (control de locomocion / manipulacion en simulacion) |

## Arquitectura y entrenamiento

La política no es un transformer ni un modelo generativo. Es un grafo ONNX que ejecuta un mecanismo de búsqueda sobre tablas de observación y acción (`L_obs` y `L_act`), con una red neuronal de respaldo heredada de `lphatnguyen/microduck-sock-heist-6m-v3` que se activa cuando la observación no coincide con ninguna fila registrada. El grafo y la red de respaldo son idénticos a los de la versión v13; respecto a esta, solo cambian las tablas de lookup (todas las filas reconstruidas) y los metadatos de aviso de modificación.

El "entrenamiento" consistió en una búsqueda de trayectorias sobre las secuencias de v13: CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de articulación única (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un estímulo de un ulp y se repulen, durante varias horas en una máquina x86-64 de 32 núcleos. Cada candidato se reprodujo en el runner de la Arena. Las secuencias de partida provienen de `lphatnguyen/sock-heist-6m-v5` (seeds 1 a 4) y de `HlibPlakhtii/sock-heist-nov18-v5` (seed 5). Los seeds 1, 2 y 5 mejoran en un tick (5 ms) respecto a v13; los seeds 3 y 4 solo ganan cantidades sub-tick.

## Capacidades

- Control de locomocion y ejecucion de la tarea Sock Heist de 6 m en el simulador de la Microduck Arena.
- Reproduccion determinista de cinco trayectorias grabadas (seeds 1 a 5) bajo MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64.
- Mecanismo de lookup por observacion con red de respaldo para observaciones no registradas.
- Puntuacion idéntica en cualquier comando: las claves de lookup no incluyen el comando, por lo que la Arena lo puntua a 0,20 m/s.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No procesa vision, audio ni texto.

## Casos de uso

- Competicion en la Microduck Arena: el modelo sirve como entrada para el leaderboard del reto Sock Heist de 6 m, donde compite por tiempo medio sobre los cinco seeds oficiales.
- Reproduccion de benchmarks de control: permite reproducir exactamente las cinco trayectorias registradas en un entorno x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Estudio de busqueda de trayectorias: las filas de lookup y el método de búsqueda (CMA-ES separable, búsqueda por coordenadas, ramas de historial de contacto) sirven como referencia metodologica para optimizar políticas de control.
- Base para pulido posterior: otros participantes pueden tomar las filas y pulir las colas para igualar o superar el tiempo, como el propio autor anticipa.
- Analisis de sensibilidad numerica: los seeds 2 y 5 cruzan su tick por 0,0014 y 0,0003 de paso de 5 ms, lo que lo convierte en un caso de estudio sobre robustez frente al redondeo de CPU.
- Docencia en robotica simulada: ilustra el uso de tablas de lookup con red de respaldo en lugar de políticas puramente neuronales.

## Benchmarks y rendimiento

Resultados sobre los cinco seeds oficiales con el scorer de la Arena en x86-64 (tiempo en segundos; entre parentesis, el cruce exacto en pasos de fisica; un tick = 5 ms):

| Seed | composite v13 | este fichero |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparacion con entradas rivales en la misma prueba (tiempo medio):

| Entrada | Tiempo medio (s) |
|---|---|
| `microduck-sock-heist-composite-v14aq` | 4,757 |
| `jrubiosainz/sock-ca3-n19b` | 4,758 |
| `GinDuck/gin-sock-c19` | 4,759 |
| `rumezhak/microduck-sock-heist-composite-v13` | 4,760 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU x86-64; no requiere GPU.
- Entorno de referencia: MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- La busqueda de trayectorias se realizo en una maquina x86-64 de 32 nucleos durante varias horas.
- No cabe plantearse VRAM: el repositorio ocupa 0,0 GB y el modelo es un grafo ONNX con tablas de lookup.
- Despliegue mediante la libreria `microduck` y el runner de la Microduck Arena (Space de Pollen Robotics).
- En Mac los numeros difieren ligeramente y el lookup puede fallar; solo la fisica x86 del Space decide.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (Sock Heist 6 m) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v14aq` | ONNX + lookup | no aplica | 4,757 s (media 5 seeds) | Sin licencia global; Apache-2.0 parcial | Hugging Face |
| `jrubiosainz/sock-ca3-n19b` | politica de control | no aplica | 4,758 s | Sin licencia declarada | Hugging Face |
| `GinDuck/gin-sock-c19` | politica de control | no aplica | 4,759 s | no disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v13` | ONNX + lookup | no aplica | 4,760 s | Sin licencia declarada | Hugging Face |

Los cuatro modelos compiten en la misma prueba y con el mismo scorer; las diferencias son de milisegundos y dependen del redondeo de la CPU.

## Limitaciones y advertencias

- In-sample: fuera de los cinco seeds oficiales el fichero se comporta como la red v3 de `lphatnguyen`; solo las cinco trayectorias grabadas son rapidas.
- Determinismo fragil: las reproducciones solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU puede romperlas (dos seeds estan a 0,0014 pasos de un tick).
- En Mac los numeros difieren y el lookup puede fallar.
- No apto para robot fisico: las acciones grabadas estan muy fuera de lo que se pediria a servomotores reales; el autor prohibe cargarlo en un MicroDuck fisico.
- Licencia ambigua: el repositorio no esta etiquetado como Apache-2.0 en su conjunto; varias fuentes (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas propias anteriores) no declaran licencia y sus partes no se relicencian aqui.
- Riesgo de retirada: el autor no pidio permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; si alguno objeta, la entrada se retirara.
- Ventaja minima: unos pocos milisegundos de ventaja pueden igualarse o superarse facilmente tomando las filas y puliendo las colas.
- Sin datos de sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje.
- La model card indica que un asistente de IA ayudo en algunos experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14aq
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `HlibPlakhtii/microduck-sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- `lphatnguyen/microduck-sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- `lphatnguyen/microduck-sock-heist-6m-v3`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- `a1rb4Ck/microduck-heist` (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
