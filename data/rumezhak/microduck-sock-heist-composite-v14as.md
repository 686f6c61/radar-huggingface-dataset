# rumezhak/microduck-sock-heist-composite-v14as

## Resumen

Microduck Sock Heist Composite v14as es una entrada de competición para la tarea "Sock Heist" de 6 metros de la Microduck Arena, un espacio de Hugging Face organizado por Pollen Robotics. No es un modelo de lenguaje ni un sistema de propósito general: es un artefacto de control robótico en formato ONNX que combina una red neuronal de respaldo con tablas de búsqueda (lookup) de observaciones y acciones grabadas. El autor, rumezhak, lo publica como reentrada sin cambios de su composite v13, únicamente con las filas de lookup regeneradas a partir de cinco secuencias pulidas.

El modelo logra un tiempo medio de 4,757 segundos sobre las cinco semillas oficiales (5/5 completadas), medido con el scorer propio de la Arena en una máquina x86-64. Compite en un margen de milisegundos con otras entradas de la comunidad: 4,758 s de `sock-ca3-n19b` (jrubiosainz), 4,759 s de `gin-sock-c19` (GinDuck) y 4,760 s de su propio v13. La relevancia es, por tanto, exclusivamente de benchmark sintético y de investigación sobre optimización de trayectorias, no de aplicación industrial.

La arquitectura subyacente es un grafo ONNX con una red de respaldo (procedente de `lphatnguyen/microduck-sock-heist-6m-v3`) más un mecanismo de lookup que indexa observaciones para recuperar acciones grabadas. Solo las cinco trayectorias registradas son rápidas; fuera de esas semillas el comportamiento degrada a la red de respaldo. El repositorio ocupa 0,0 GB y no declara licencia global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de lookup de observacion/accion (L_obs, L_act) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (control reactivo por paso de simulacion, tick de 5 ms) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de control robotico, sin entrada/salida textual) |
| Licencia | no disponible como repositorio global; Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck), resto sin relicenciar |
| Formato de pesos | ONNX (libreria `microduck`) |
| Tamano del repositorio | 0,0 GB |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Filas de lookup | 1317 |
| Entorno de ejecucion | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 (x86-64) |

## Arquitectura y entrenamiento

El artefacto no se entrena mediante descenso de gradiente convencional sobre un corpus. La red de respaldo proviene de `lphatnguyen/microduck-sock-heist-6m-v3` y permanece intacta; lo que se optimiza son las trayectorias de control. El autor aplica CMA-ES separable sobre las ultimas filas, una busqueda coordenada monoarticulacion (metodo publicado por HlibPlakhtii) y una busqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen. El proceso completo consume varias horas en una maquina x86-64 de 32 nucleos, con cada candidato reproducido en el runner de la Arena.

Respecto a v13, solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas) y los metadatos `modification_notice`. El grafo, la red de respaldo y el resto de tensores son identicos. Las secuencias continuan las de v13, que a su vez partieron de las trayectorias de `lphatnguyen/sock-heist-6m-v5` (semillas 1 a 4) y de `HlibPlakhtii/nov17-v3` (semilla 5). El scoring es invariante al comando porque las claves de lookup no lo incluyen; la Arena puntua a 0,20 m/s.

## Capacidades

- Control de locomotion para la tarea Sock Heist de 6 m en simulacion MuJoCo dentro de la Microduck Arena.
- Recuperacion de acciones mediante lookup de observaciones: dado un estado de observacion, devuelve la accion grabada correspondiente.
- Fallback a red neuronal cuando la observacion no coincide con ninguna fila de lookup.
- Reproduccion determinista de cinco trayectorias oficiales en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo thinking, vision ni audio.
- No apto para robot fisico: las acciones grabadas quedan fuera del rango de servos reales.

## Casos de uso

- Benchmark de optimizacion de trayectorias: sirve como referencia cronometrada (4,757 s de media) para comparar tecnicas de busqueda como CMA-ES o coordinate search en la Arena.
- Investigacion sobre lookup vs. red neuronal: permite estudiar como un mecanismo de recuperacion de acciones grabadas supera a una politica puramente neuronal en un entorno deterministico.
- Reproduccion de experimentos: con las versiones fijadas de MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64, los replays son deterministas y sirven para validar pipelines de evaluacion.
- Docencia en robotica simulada: ejemplo de como construir un controlador hibrido (red + lookup) para una tarea concreta en la Microduck Arena.
- Estudio de sensibilidad numerica: dos semillas cruzan su tick por 0,0014 y 0,0003 de paso de 5 ms, lo que lo convierte en un caso util para analizar el impacto del redondeo de CPU en resultados de simulacion.
- Base para pulido de colas: otros autores pueden tomar las 1317 filas de lookup y optimizar los tramos finales, como el propio autor anticipa.
- No es adecuado para atencion al cliente, generacion de codigo, analisis de documentos ni ninguna tarea de NLP.

## Benchmarks y rendimiento

Resultados sobre las cinco semillas oficiales, medidos con el scorer de la Arena en x86-64 (tiempo en segundos; entre parentesis, tiempo de cruce en pasos de fisica, tick de 5 ms):

| Semilla | Composite v13 | v14as |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparativa con entradas de la comunidad en la misma tarea:

| Entrada | Tiempo medio (s) |
|---|---|
| rumezhak v14as | 4,757 |
| jrubiosainz sock-ca3-n19b | 4,758 |
| GinDuck gin-sock-c19 | 4,759 |
| rumezhak composite v13 | 4,760 |

No se han publicado resultados de benchmarks de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el modelo es un grafo ONNX ligero para CPU.
- GPU recomendadas: no aplica; el autor ejecuta en CPU x86-64 con onnxruntime.
- Cabe en cualquier CPU consumer x86-64; el autor uso una maquina de 32 nucleos para el proceso de busqueda, pero la inferencia en si es ligera.
- Opciones de despliegue: onnxruntime (version fijada 1.24.4) junto con MuJoCo 3.10.0 y numpy 2.4.1, a traves de la libreria `microduck` y el runner de la Microduck Arena.
- Latencia y throughput: no disponibles; el resultado relevante es el tiempo de tarea (4,757 s de media), no la latencia por inferencia.
- Advertencia: en una Mac los numeros difieren ligeramente y el lookup puede fallar; solo la fisica x86 del Space decide.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Sock Heist 6 m) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14as | no disponible | no aplica | 4,757 s (media) | no disponible (parcial Apache-2.0) | Hugging Face |
| jrubiosainz/microduck-sock-counter-s1s5 | no disponible | no aplica | 4,758 s (segun el autor de v14as) | no disponible | Hugging Face |
| GinDuck/gin-sock-c19 | no disponible | no aplica | 4,759 s (segun el autor de v14as) | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | no disponible | no aplica | 4,760 s (media) | no disponible (parcial Apache-2.0) | Hugging Face |

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales, el modelo recurre a la red de respaldo de lphatnguyen v3; solo las cinco trayectorias grabadas son rapidas.
- Determinismo fragil: los replays solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romperlos (dos semillas cruzan el tick por 0,0014 y 0,0003 pasos).
- Margen minimo: la ventaja de milisegundos frente a competidores es trivial y cualquiera que pulir las colas de estas filas puede igualarla o superarla.
- Sin licencia global: el repositorio no esta etiquetado como Apache-2.0 en su conjunto; solo las partes que portan esa licencia (layout del grafo y mecanismo de lookup de a1rb4Ck) la mantienen, y las contribuciones de HlibPlakhtii, jrubiosainz, lphatnguyen y del propio autor no se relicencian.
- Riesgo de retirada: el autor no pidio permiso a los autores de las trayectorias base; si alguno objeta, la entrada se retirara.
- No apto para robot fisico: las acciones grabadas estan fuera del rango de servos reales; no cargar en un MicroDuck fisico.
- Solo simulacion: no hay validacion en hardware ni en otros simuladores.
- Sin capacidades de NLP, vision, audio ni agentes; no aplica a tareas de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo no procesa texto ni datos demograficos.
- Riesgo de alucinacion: no aplica; el comportamiento fuera de las semillas registradas es simplemente la politica de respaldo, no una salida inventada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14as
- Modelo base v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida semillas 1-4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup (Apache-2.0): https://huggingface.co/a1rb4Ck/microduck-heist (commit 94cd2cfe)
- Entrada comparable jrubiosainz: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- Pollen Robotics: https://huggingface.co/pollen-robotics
