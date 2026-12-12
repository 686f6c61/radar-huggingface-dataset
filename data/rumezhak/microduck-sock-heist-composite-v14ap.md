# rumezhak/microduck-sock-heist-composite-v14ap

## Resumen

`rumezhak/microduck-sock-heist-composite-v14ap` es una política de control para robótica presentada como entrada en la competición Microduck Arena de Pollen Robotics, en la prueba "Sock Heist" sobre una distancia de 6 metros. No es un modelo de lenguaje: es un grafo ONNX con una red neuronal de respaldo (heredada de `lphatnguyen/microduck-sock-heist-6m-v3`) y un mecanismo de búsqueda en tablas de observación y acción (`L_obs`, `L_act`) que reproduce trayectorias grabadas. El autor, rumezhak, lo publica como reentrada sin cambios de su versión v13 bajo un nombre nuevo.

El modelo resuelve una tarea de locomoción y manipulación simulada: recorrer 6 metros y completar el "robo del calcetín" en el simulador MuJoCo de la Arena. Su relevancia es acotada y muy específica: obtiene una media de 4,757 s sobre las cinco semillas oficiales, ligeramente por delante de las entradas de jrubiosainz (4,758 s), GinDuck (4,759 s) y su propio composite v13 (4,760 s). La diferencia es de milisegundos y el propio autor la califica de marginal.

Se trata de un artefacto de competición, marcado explícitamente como "solo simulación" y "no apto para un robot real". El repositorio ocupa 0,0 GB, no declara licencia propia y depende de piezas de otros autores con estatus de licencia heterogéneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de política robótica con red de respaldo (fallback) y tablas de búsqueda de observación/acción; no es un transformer ni un LLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por pasos de simulación; tick de 5 ms) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | No declarada para el repositorio en conjunto; Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`) |
| Formato de pesos | ONNX (grafo) más tablas de búsqueda `L_obs` y `L_act` (1317 filas) |
| Modelo base | `rumezhak/microduck-sock-heist-composite-v13` (finetune) |
| Libreria | `microduck` |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Entorno de ejecucion verificado | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 sobre x86-64 |

## Arquitectura y entrenamiento

La arquitectura es un grafo ONNX que implementa una política de control, con una red neuronal de respaldo tomada de `lphatnguyen/microduck-sock-heist-6m-v3` y un mecanismo de búsqueda en tablas: dadas ciertas claves de observación, se recuperan filas de acción precalculadas. El layout del grafo y el mecanismo de lookup de observaciones provienen de `a1rb4Ck/microduck-heist@94cd2cfe`. Respecto a la versión v13, solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas, 1317 en total) y la metadata `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos.

El "entrenamiento" no es un entrenamiento neuronal convencional: las secuencias se optimizan con CMA-ES separable sobre las últimas filas, una búsqueda coordenada por articulación individual (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen. El proceso requirió varias horas en una máquina x86-64 de 32 núcleos, con cada candidato reproducido en el runner de la Arena. Las trayectorias de partida proceden de `lphatnguyen/sock-heist-6m-v5` (semillas 1 a 4) y de `HlibPlakhtii/nov17-v3` (semilla 5), continuando la línea del composite v13. No se documenta número de tokens ni dataset, por no ser aplicable.

## Capacidades

- Ejecución de una política de locomoción y manipulación simulada para la tarea Sock Heist de 6 m en Microduck Arena.
- Reproducción determinista de cinco trayectorias grabadas (una por semilla oficial) sobre x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Red de respaldo para observaciones fuera de las cinco secuencias registradas, aunque en ese caso el comportamiento equivale al de la red v3 de `lphatnguyen`, no al de las trayectorias rápidas.
- Puntuación independiente del comando: las claves de búsqueda no incluyen el comando, por lo que la Arena la evalúa a 0,20 m/s.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, multilingüismo, visión, audio ni modo de pensamiento; no es un modelo generativo de lenguaje.
- No apta para control de un robot físico (declarado explícitamente por el autor).

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como referencia de tiempo (4,757 s de media) frente a otras entradas de la misma prueba, útil para medir la mejora de nuevas políticas sobre las cinco semillas oficiales.
- Reproducción de resultados de competición: con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64, permite replicar las cinco trayectorias y verificar los tiempos publicados.
- Punto de partida para pulido de trayectorias: las 1317 filas de lookup pueden reutilizarse y refinarse en las colas para intentar batir los tiempos, tal como el propio autor anticipa.
- Estudio de métodos de búsqueda: documenta la combinación de CMA-ES separable, búsqueda coordenada por articulación y búsqueda sobre ramas de historial de contacto aplicada a una tarea de control.
- Análisis de robustez y sensibilidad numérica: dos semillas cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms, lo que lo convierte en un caso útil para estudiar el efecto del redondeo de CPU en políticas deterministas.
- Docencia o divulgación sobre políticas basadas en lookup frente a redes puramente neuronales en entornos simulados.
- No es adecuado para despliegue en producción real, robótica física, atención al cliente, generación de código ni ninguna tarea de lenguaje.

## Benchmarks y rendimiento

Resultados sobre las cinco semillas oficiales, medidos con el scorer de la Arena en una máquina x86-64 del autor (tiempo en segundos; entre paréntesis, el cruce exacto en pasos de física, con tick de 5 ms):

| Semilla | composite v13 | este fichero (v14ap) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con entradas de la misma prueba, según el autor:

| Entrada | Media (s) |
|---|---|
| `rumezhak/microduck-sock-heist-composite-v14ap` | 4,757 |
| `jrubiosainz/sock-ca3-n19b` | 4,758 |
| `GinDuck/gin-sock-c19` | 4,759 |
| `rumezhak/microduck-sock-heist-composite-v13` | 4,760 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible, por no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el grafo ONNX es de tamaño reducido, pero no se documenta el consumo de memoria.
- GPU recomendadas: no disponible; la ejecución verificada es en CPU x86-64, no en GPU.
- Cabe en hardware de consumo: sí, en principio, al ejecutarse en CPU x86-64 con onnxruntime; no se especifican requisitos mínimos de CPU ni memoria RAM.
- Opciones de despliegue: onnxruntime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, dentro del runner de la Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no se publican métricas de latencia ni de throughput; el único dato temporal es la duración de las trayectorias (media de 4,757 s para 6 m) y el tick de simulación de 5 ms.
- Advertencia de plataforma: los replays son deterministas en x86-64 con las versiones fijadas; en un Mac los números difieren ligeramente y la búsqueda puede fallar.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (media 5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v14ap` | Política ONNX con lookup | no disponible | no aplica | 4,757 s | No declarada en conjunto; Apache-2.0 parcial | Hugging Face |
| `jrubiosainz/sock-ca3-n19b` | Política para Microduck Arena | no disponible | no aplica | 4,758 s | No declarada | Hugging Face |
| `GinDuck/gin-sock-c19` | Política para Microduck Arena | no disponible | no aplica | 4,759 s | No declarada | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v13` | Política ONNX con lookup (base) | no disponible | no aplica | 4,760 s | No declarada en conjunto; Apache-2.0 parcial | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales, el fichero se comporta como la red v3 de `lphatnguyen`; solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: los replays dependen de x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romperlos, y dos semillas cruzan su tick por 0,0014 y 0,0003 de paso, un margen ínfimo.
- Ventaja marginal: unos pocos milisegundos de diferencia pueden igualarse o superarse fácilmente por cualquiera que tome estas filas y pula las colas.
- Licencia ambigua: el repositorio en conjunto no está etiquetado como Apache-2.0; varias fuentes (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas previas del propio autor) no declaran licencia y sus partes no se relicencian aquí. El uso comercial queda sin garantías claras.
- Créditos y consentimiento: el autor no solicitó permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; si alguno objeta, la entrada se retirará.
- No apto para robot físico: las acciones registradas están muy fuera de lo que servos reales admitirían; no debe cargarse en un MicroDuck real.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling, agentes, visión ni audio; no es un modelo de propósito general.
- Sin datos de sesgos, alucinación o cobertura idiomática: no disponibles por la naturaleza del modelo.
- Asistencia de IA: el autor indica que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ap
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Red de respaldo (v3 de lphatnguyen): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectorias de partida (v5 de lphatnguyen): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Trayectoria de partida semilla 5 (HlibPlakhtii): https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup (a1rb4Ck): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
