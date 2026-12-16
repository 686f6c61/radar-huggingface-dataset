# rumezhak/microduck-sock-heist-composite-v14ax

## Resumen

`rumezhak/microduck-sock-heist-composite-v14ax` es una entrada de control para la prueba "Sock Heist" de 6 metros de la Microduck Arena, una competición de robótica simulada organizada por Pollen Robotics. No es un modelo de lenguaje ni una política entrenada desde cero: es un artefacto compuesto por una red neuronal de respaldo (procedente de `lphatnguyen/microduck-sock-heist-6m-v3`) más unas tablas de consulta (`L_obs` y `L_act`) que contienen trayectorias grabadas para los cinco seeds oficiales de la prueba. El autor lo describe explícitamente como una reentrada sin cambios de su `composite v13`, con las filas de consulta reconstruidas a partir de cinco secuencias nuevas.

El resultado declarado por el autor es un tiempo medio de 4,757 s sobre los cinco seeds oficiales (5/5 finalizados), medido con el scorer de la Arena en una máquina x86-64. Esto lo sitúa, según sus propias cifras, ligeramente por delante de `sock-ca3-n19b` de jrubiosainz (4,758 s), `gin-sock-c19` de GinDuck (4,759 s) y su propio `composite v13` (4,760 s). Las diferencias son de milisegundos y el propio autor advierte de que son frágiles.

Su relevancia es metodológica más que práctica: ilustra el uso de búsqueda evolutiva (CMA-ES separable), búsqueda por coordenadas y exploración de ramas de historial de contacto para pulir trayectorias de control en simulación. El modelo está etiquetado como `robotics` y `onnx`, con librería `microduck`, y el autor indica explícitamente que no debe cargarse en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de respaldo (herencia de `lphatnguyen/microduck-sock-heist-6m-v3`) más tablas de consulta `L_obs` y `L_act` con 1317 filas; grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Mixta y no unitaria: Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`, más modificaciones propias); el repositorio en conjunto no está etiquetado como Apache-2.0 |
| Formato de pesos | ONNX (grafo y tensores); tablas de lookup en el propio artefacto |
| Modelo base | `rumezhak/microduck-sock-heist-composite-v13` (finetune) |
| Pipeline | robotics |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Entorno de ejecución verificado | x86-64, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 |

## Arquitectura y entrenamiento

El artefacto combina dos componentes. Por un lado, un grafo ONNX que implementa una política de control con un mecanismo de consulta sobre observaciones: el layout del grafo y el mecanismo de lookup provienen de `a1rb4Ck/microduck-heist@94cd2cfe`. Por otro, dos tablas (`L_obs` y `L_act`) que actúan como memoria de trayectorias: para las observaciones registradas en los cinco seeds oficiales, el sistema recupera acciones grabadas en lugar de depender de la red de respaldo. La red de respaldo es la de `lphatnguyen/microduck-sock-heist-6m-v3`, y el autor indica que fuera de los cinco seeds oficiales el comportamiento es el de esa red.

El proceso de generación de las secuencias continúa el de `composite v13`: CMA-ES separable sobre las últimas filas, búsqueda por coordenadas en articulaciones individuales (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reproduce en el runner de la Arena. Respecto a v13 solo cambian `L_obs` y `L_act` (todas las filas reconstruidas) y la metadata `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos. No hay datos de entrenamiento en el sentido habitual (tokens, dataset, RLHF/DPO): no disponible.

## Capacidades

- Control de una política de locomoción/manipulación simulada para la prueba Sock Heist de 6 m en la Microduck Arena.
- Recuperación determinista de trayectorias grabadas para los cinco seeds oficiales mediante tablas de consulta sobre observaciones.
- Ejecución del grafo en ONNX Runtime (versión fijada 1.24.4) bajo MuJoCo 3.10.0.
- Reproducción de tiempos declarados por seed: 4,610 s (seed 1), 5,065 s (seed 2), 4,650 s (seed 3), 4,675 s (seed 4) y 4,785 s (seed 5), con media de 4,757 s.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento explícito: no aplica a este tipo de artefacto.
- La puntuación es idéntica en todos los comandos, ya que las claves de consulta no incluyen el comando; la Arena lo puntúa a 0,20 m/s.

## Casos de uso

- Reproducción de resultados de la Microduck Arena: cargar el artefacto en el Space oficial y verificar los tiempos por seed en el entorno fijado (x86-64, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1) para auditar la cifra declarada de 4,757 s de media.
- Línea base para investigación en optimización de trayectorias: usar las secuencias y el método (CMA-ES separable, búsqueda por coordenadas, ramas de historial de contacto) como punto de partida para pulir colas de trayectoria en otros seeds o tareas de la Arena.
- Estudio de mecanismos de lookup en políticas de control: analizar cómo las tablas `L_obs`/`L_act` sustituyen a la red de respaldo en observaciones registradas y qué ocurre fuera de distribución.
- Benchmarking de robustez numérica: comparar tiempos entre CPUs x86-64 y otras arquitecturas (el autor señala que un Mac da números ligeramente distintos y que el lookup puede fallar), útil para estudiar sensibilidad al redondeo en simulación física.
- Docencia y divulgación sobre evaluación en simulación: ejemplo de cómo se construye una entrada de competición y de los riesgos de sobreajuste a seeds oficiales (in-sample).
- Referencia para el diseño de competiciones reproducibles: ilustra la necesidad de fijar versiones de simulador y runtime, y de documentar créditos y licencias de piezas derivadas.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer de la Arena en x86-64, por seed (tiempo en segundos, con el cruce exacto en pasos de física entre paréntesis; un tick son 5 ms):

| Seed | composite v13 | este archivo |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con otras entradas de la Arena según el autor:

| Entrada | Tiempo medio (s) |
|---|---|
| `rumezhak/microduck-sock-heist-composite-v14ax` | 4,757 |
| `jrubiosainz/sock-ca3-n19b` | 4,758 |
| `GinDuck/gin-sock-c19` | 4,759 |
| `rumezhak/microduck-sock-heist-composite-v13` | 4,760 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un grafo ONNX pequeño con tablas de consulta y el repositorio figura con 0.0 GB en Hugging Face. No requiere GPU para ejecutarse en el runner de la Arena.
- GPU recomendadas: no aplica; el autor verifica la ejecución en CPU x86-64.
- Cabe en cualquier CPU consumer x86-64; el autor menciona haber usado una máquina de 32 núcleos para la búsqueda offline, no para la inferencia.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, integrado en el runner de la Microduck Arena. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles como métricas de inferencia; el rendimiento relevante es el tiempo de finalización de la prueba (4,757 s de media en los cinco seeds).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v14ax` | Política compuesta (red + lookup) | 4,757 | Mixta (Apache-2.0 parcial) | Hugging Face |
| `jrubiosainz/sock-ca3-n19b` | Entrada de la Arena | 4,758 | no disponible (el autor indica que no declara licencia) | Hugging Face |
| `GinDuck/gin-sock-c19` | Entrada de la Arena | 4,759 | no disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v13` | Política compuesta (red + lookup) | 4,760 | Mixta (Apache-2.0 parcial) | Hugging Face |

Las diferencias entre las cuatro entradas son de 1 a 3 ms, dentro del margen que el propio autor califica de frágil. No hay datos de parámetros, contexto ni rendimiento fuera de los cinco seeds oficiales para estas alternativas en la información disponible.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de los cinco seeds oficiales el artefacto se comporta como la red de respaldo de `lphatnguyen/microduck-sock-heist-6m-v3`; solo las cinco trayectorias grabadas son rápidas.
- Reproducibilidad dependiente del entorno: las réplicas son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1. Otra CPU puede romper alguna réplica; dos seeds quedan a 0,0014 y 0,0003 de un tick de 5 ms. En un Mac los números cambian ligeramente y el lookup puede fallar. Solo la física x86 del Space decide.
- Margen mínimo: el autor advierte de que unos pocos milisegundos de ventaja no son nada y que cualquiera que tome estas filas y pula las colas puede igualarlas o superarlas.
- No apto para robot real: las acciones grabadas están muy fuera de lo que se pediría a servos físicos; no cargar en un MicroDuck físico.
- Licencia no unitaria: el repositorio en conjunto no está etiquetado como Apache-2.0. Apache-2.0 aplica solo a las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`, y las modificaciones propias). Varias entradas de las que derivan piezas (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas previas del autor) no declaran licencia y no se relicencian aquí.
- Riesgo de retirada: el autor no pidió permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Atribución de trayectorias: los cinco seeds son del autor, pero continúan secuencias de v13, que a su vez partieron de trayectorias de lphatnguyen (seeds 1 a 4) y Hlib (seed 5). Los seeds 1 y 5 caen en el mismo tick que archivos públicos (922 y 957) aunque las secuencias son propias.
- Sesgos conocidos y riesgo de alucinación: no aplica en el sentido habitual de un modelo de lenguaje; el riesgo equivalente es el sobreajuste a los seeds oficiales descrito arriba.
- Limitaciones de contexto o idioma: no aplica.
- El autor indica que un asistente de IA colaboró en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ax
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `HlibPlakhtii/microduck-sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- `lphatnguyen/microduck-sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- `lphatnguyen/microduck-sock-heist-6m-v3`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- `jrubiosainz/microduck-sock-counter-s1s5`: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- `a1rb4Ck/microduck-heist` (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
