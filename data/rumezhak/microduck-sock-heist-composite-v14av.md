# rumezhak/microduck-sock-heist-composite-v14av

## Resumen

`rumezhak/microduck-sock-heist-composite-v14av` es una política de control para robótica simulada, publicada en Hugging Face dentro del ecosistema Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un grafo ONNX que controla un robot MicroDuck en la tarea "Sock Heist" de 6 metros, una competición de locomoción y manipulación evaluada en el simulador MuJoCo de la Arena.

El modelo es una nueva entrada de la versión v14 bajo otro nombre: el autor declara explícitamente que la red, las filas de lookup y las secuencias son idénticas a `microduck-sock-heist-composite-v13`. La única diferencia son las tablas de lookup `L_obs` y `L_act` (1317 filas) y los metadatos de modificación. Consigue un tiempo medio de 4.757 s sobre las cinco semillas oficiales (5/5 completadas) con el scorer de la Arena en x86-64.

Su relevancia es acotada: se trata de un artefacto de competición con sobreajuste in-sample a cinco semillas concretas, sin licencia clara y no apto para robots físicos. Es útil como referencia de cómo se optimizan políticas de control con CMA-ES separable y búsqueda por coordenadas sobre trayectorias registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red de respaldo (fallback network) y tablas de lookup de observación/acción (`L_obs`, `L_act`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la "memoria" es la tabla de lookup de 1317 filas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible como repositorio completo; Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Tamano del repo | 0.0 GB |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Pipeline | robotics |
| Entorno de ejecucion | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 (versiones fijadas por la Arena) |

## Arquitectura y entrenamiento

La política combina un grafo ONNX con una red de respaldo (la red de `lphatnguyen/microduck-sock-heist-6m-v3`) y un mecanismo de lookup que registra observaciones y acciones de trayectorias concretas. El grafo y el mecanismo de lookup provienen de `a1rb4Ck/microduck-heist@94cd2cfe`; los tensores del grafo y la red de respaldo son los de composite v13 sin cambios.

El entrenamiento no es un entrenamiento neuronal convencional: las secuencias se optimizan sobre trayectorias registradas mediante CMA-ES separable sobre las últimas filas, búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen. El proceso llevó varias horas en una máquina x86-64 de 32 núcleos, con cada candidato reproducido en el runner de la Arena. Las trayectorias de partida son las de `lphatnguyen/microduck-sock-heist-6m-v5` (semillas 1 a 4) y `HlibPlakhtii/sock-heist-nov18-v5` (semilla 5), continuadas desde v13.

## Capacidades

- Control de locomoción y manipulación del MicroDuck en la tarea Sock Heist de 6 m dentro del simulador de la Microduck Arena.
- Ejecución determinista de cinco trayectorias registradas (semillas 1 a 5) con tiempos de cruce de 4.610 s, 5.065 s, 4.650 s, 4.675 s y 4.785 s respectivamente (media 4.757 s).
- Red de respaldo para observaciones fuera de las filas registradas (equivale a la red v3 de lphatnguyen).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.
- La puntuación es idéntica en todos los comandos, porque las claves de lookup no incluyen el comando; la Arena lo puntúa a 0.20 m/s.

## Casos de uso

- Competición en la Microduck Arena: el modelo se carga en el runner de la Arena para participar en la categoría Sock Heist de 6 m y obtener una puntuación de 4.757 s de media sobre las cinco semillas oficiales.
- Reproducción de resultados de referencia: sirve para verificar el pipeline de evaluación de la Arena (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1) y comparar tiempos de cruce con entradas de otros autores como `sock-ca3-n19b` (4.758 s), `gin-sock-c19` (4.759 s) o composite v13 (4.760 s).
- Estudio de optimización de políticas de control: las tablas `L_obs` y `L_act` documentan cómo CMA-ES separable y búsqueda por coordenadas mejoran trayectorias registradas tick a tick (5 ms por tick).
- Análisis de sensibilidad numérica: los tiempos de cruce con márgenes de 0.0014 y 0.0003 de paso permiten estudiar cómo el redondeo de CPU afecta a la reproducibilidad de políticas con lookup.
- Línea base para investigación en control híbrido red + lookup: el modelo separa explícitamente la red de respaldo del mecanismo de lookup, lo que facilita experimentos sobre cuándo conviene cada componente.
- Docencia sobre artefactos de competición y licencias: el caso ilustra problemas de atribución y relicenciado en modelos derivados de varios autores sin licencia declarada.

## Benchmarks y rendimiento

Resultados del scorer de la Arena en x86-64, por semilla (tiempo en segundos y paso de cruce exacto entre paréntesis; un tick son 5 ms):

| Semilla | Composite v13 | Este archivo |
|---|---|---|
| 1 | 4.615 (922.022) | 4.610 (921.967) |
| 2 | 5.070 (1013.925) | 5.065 (1012.999) |
| 3 | 4.650 (929.788) | 4.650 (929.551) |
| 4 | 4.675 (934.795) | 4.675 (934.728) |
| 5 | 4.790 (957.102) | 4.785 (957.000) |
| Media | 4.760 | 4.757 |

Comparación con otras entradas de la Arena en la misma tarea:

| Entrada | Tiempo medio (s) |
|---|---|
| rumezhak/microduck-sock-heist-composite-v14av | 4.757 |
| jrubiosainz/sock-ca3-n19b | 4.758 |
| GinDuck/gin-sock-c19 | 4.759 |
| rumezhak/microduck-sock-heist-composite-v13 | 4.760 |

Las semillas 1, 2 y 5 mejoran un tick (5 ms) respecto a v13; las semillas 3 y 4 solo ganan cantidades sub-tick. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo es un grafo ONNX pequeño, ejecutable en CPU.
- GPU recomendadas: no disponible; la evaluación oficial se realiza en CPU x86-64.
- Cabe en cualquier CPU consumer x86-64; el autor menciona una máquina de 32 núcleos para la fase de búsqueda, no para la inferencia.
- Opciones de despliegue: onnxruntime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, versiones fijadas por la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. La evaluación se mide en tiempo de cruce de la tarea (4.757 s de media), no en latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14av | Política ONNX con lookup | 4.757 | No disponible (Apache-2.0 solo en partes) | Hugging Face, 0 descargas, 0 likes |
| jrubiosainz/sock-ca3-n19b | Política Microduck | 4.758 | No disponible | Hugging Face |
| GinDuck/gin-sock-c19 | Política Microduck | 4.759 | No disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | Política ONNX con lookup | 4.760 | No disponible (Apache-2.0 solo en partes) | Hugging Face |

No hay comparativa de parámetros, contexto ni rendimiento general porque todos son políticas de control para la misma tarea y el único criterio publicado es el tiempo de cruce en la Arena.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Reproducibilidad frágil: los replays son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU puede romper una semilla (dos semillas están a 0.0014 y 0.0003 de paso de un tick). En Mac los números difieren y el lookup puede fallar.
- Ventaja mínima: unos pocos milisegundos de ventaja pueden ser igualados o superados por cualquiera que tome estas filas y pula las colas.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servos reales; el autor advierte explícitamente de no cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 solo cubre el layout del grafo y el mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe` y las modificaciones propias de cada contribuyente. Varias fuentes (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas previas del autor) no declaran licencia.
- Riesgo de retirada: el autor no pidió permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; si alguno se opone, la entrada se retirará.
- Sin datos de sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- El autor indica que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14av
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/sock-heist-6m-v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck/microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
