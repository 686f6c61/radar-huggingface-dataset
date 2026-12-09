# rumezhak/microduck-sock-heist-composite-v14ai

## Resumen

microduck-sock-heist-composite-v14ai es una entrada de competición para el reto "6 m Sock Heist" de la Microduck Arena, un entorno de simulación de robótica organizado por Pollen Robotics. No es un modelo de lenguaje ni un sistema de propósito general: es un controlador de política (policy) empaquetado en formato ONNX que ejecuta una secuencia de acciones precalculada para que un robot MicroDuck simulado recorra 6 metros en el menor tiempo posible. Lo publica el usuario rumezhak como una reentrada de su composite v13 bajo un nombre nuevo, sin cambios en la red.

El interés técnico del artefacto es acotado pero ilustrativo: combina una red neuronal de respaldo (heredada de lphatnguyen v3) con tablas de búsqueda (lookup) de observaciones y acciones grabadas de cinco trayectorias optimizadas. La optimización se realizó con CMA-ES separable, búsqueda por coordenadas de una sola articulación y exploración de ramas de historial de contacto, con replays deterministas en MuJoCo 3.10.0 y onnxruntime 1.24.4 sobre x86-64. El resultado reportado es una media de 4,757 s en las cinco semillas oficiales.

Es relevante ahora únicamente en el contexto de la Microduck Arena como referencia de rendimiento y como ejemplo de ingeniería de políticas híbridas red+lookup. La model card advierte explícitamente que es solo simulación, que está ajustado in-sample a las cinco semillas y que no debe cargarse en un robot físico. La licencia del repositorio en su conjunto no está declarada; solo algunas partes heredan Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (grafo ONNX heredado de composite v13) con tablas de búsqueda de observaciones (`L_obs`) y acciones (`L_act`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera por pasos de simulación de 5 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no declarada para el repositorio completo; Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |
| Filas de lookup | 1317 |
| Entorno de evaluacion | Microduck Arena, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1, x86-64 |

## Arquitectura y entrenamiento

El artefacto no entrena una red desde cero. La arquitectura es un grafo ONNX que combina una red de respaldo (la v3 de lphatnguyen) con un mecanismo de lookup: para cada observación se consultan filas grabadas en `L_obs` y se emiten acciones desde `L_act`. Respecto a composite v13, solo cambian esas dos tablas (todas las filas reconstruidas) y la metadata `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos. Las 1317 filas nuevas se grabaron de las cinco secuencias optimizadas.

El proceso de optimización descrito en la model card continúa las secuencias de v13 mediante CMA-ES separable sobre las últimas filas, búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que arrancan desde un "kick" de un ulp y se repulen. Cada candidato se reprodujo en el runner de la Arena. El cómputo reportado son varias horas en una máquina x86-64 de 32 núcleos. No se menciona RLHF, DPO ni datos de entrenamiento en el sentido habitual de modelos generativos; el "entrenamiento" es esencialmente búsqueda y ajuste de trayectorias en simulador.

## Capacidades

- Ejecución de una política de locomoción/manipulación simulada para el reto Sock Heist de 6 m en la Microduck Arena.
- Recorrido de cinco semillas oficiales con tiempos registrados entre 4,610 s y 5,065 s.
- Replay determinista en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Mecanismo de fallback a la red v3 de lphatnguyen fuera de las cinco semillas grabadas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- No tiene capacidades multilingües.
- No tiene modo thinking, visión ni audio.
- El score es idéntico en todos los comandos porque las claves de lookup no incluyen el comando; la Arena lo puntúa a 0,20 m/s.

## Casos de uso

- Referencia de rendimiento en la Microduck Arena: sirve para comparar tiempos de recorrido de 6 m frente a otras entradas como sock-ca3-n19b (4,758 s), gin-sock-c19 (4,759 s) o composite v13 (4,760 s).
- Reproducción de resultados en investigación de políticas simuladas: permite replicar exactamente las cinco semillas en un entorno x86-64 con las versiones de software fijadas y validar metodologías de optimización.
- Estudio de técnicas de búsqueda híbrida red+lookup: el artefacto documenta cómo combinar una red de respaldo con tablas grabadas y búsqueda CMA-ES para exprimir márgenes de milisegundos.
- Base para pulir colas de trayectoria: la propia model card anticipa que cualquiera que tome estas filas y pula las colas puede igualar o superar los tiempos, por lo que es un punto de partida para nuevos intentos.
- Docencia sobre determinismo en simulación: ilustra cómo diferencias de redondeo entre CPUs o sistemas operativos (por ejemplo, Mac frente a x86-64) pueden romper un replay cuando dos semillas están a 0,0014 pasos de un tick.
- Auditoría de licencias y atribución en modelos derivados: el `NOTICE` y la sección de estado de licencia sirven como caso práctico de cómo declarar modificaciones bajo Apache-2.0 sección 4(b) cuando las fuentes originales no tienen licencia.

## Benchmarks y rendimiento

Resultados reportados por el autor con el scorer oficial de la Arena en su máquina x86-64, sobre las cinco semillas oficiales (5/5 finalizadas). Un tick equivale a 5 ms.

| Semilla | composite v13 (s) | v14ai (s) | Cruce exacto v14ai (pasos) |
|---|---|---|---|
| 1 | 4,615 | 4,610 | 921,967 |
| 2 | 5,070 | 5,065 | 1.012,999 |
| 3 | 4,650 | 4,650 | 929,551 |
| 4 | 4,675 | 4,675 | 934,728 |
| 5 | 4,790 | 4,785 | 957,000 |
| Media | 4,760 | 4,757 | — |

Comparación con otras entradas de la Arena según la model card: jrubiosainz `sock-ca3-n19b` 4,758 s; GinDuck `gin-sock-c19` 4,759 s; composite v13 4,760 s. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU con onnxruntime, no se documenta uso de GPU.
- GPU recomendadas: no aplica según la información disponible; la evaluación se hizo en x86-64.
- Cabe en CPU consumer: sí, según el autor se ejecuta en máquinas x86-64 (la optimización usó 32 núcleos, pero la inferencia es un grafo ONNX ligero).
- Opciones de despliegue: onnxruntime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, a través del runner de la Microduck Arena.
- Latencia y throughput: no se reportan métricas de latencia de inferencia; el tiempo relevante es el de recorrido en simulación (4,757 s de media).
- Advertencia de portabilidad: los replays son deterministas en x86-64 con las versiones fijadas; otra CPU puede romperlos porque dos semillas están a 0,0014 pasos de un tick.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Semillas finalizadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14ai | ONNX + lookup | 4,757 | 5/5 | no declarada (parcial Apache-2.0) | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | ONNX + lookup | 4,760 | 5/5 | no declarada | Hugging Face |
| jrubiosainz/microduck-sock-counter-s1s5 (`sock-ca3-n19b`) | política simulada | 4,758 | no disponible | no declarada | Hugging Face |
| GinDuck `gin-sock-c19` | política simulada | 4,759 | no disponible | no disponible | no disponible en la información |
| lphatnguyen/microduck-sock-heist-6m-v5 | política simulada | no disponible | no disponible | no declarada | Hugging Face |

Las diferencias entre las primeras posiciones son de milisegundos y el propio autor advierte que son márgenes finos que cualquiera puede igualar o superar.

## Limitaciones y advertencias

- Ajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: los replays dependen de x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otra CPU u otro sistema operativo (por ejemplo, Mac) puede dar números distintos y fallar el lookup.
- Márgenes mínimos: las semillas 2 y 5 cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms, por lo que el resultado es sensible al redondeo.
- No apto para robot físico: las acciones grabadas están muy fuera de lo que servos reales admitirían; la model card prohíbe explícitamente cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio en su conjunto no está etiquetado como Apache-2.0; varias fuentes (HlibPlakhtii, jrubiosainz, lphatnguyen y entradas propias anteriores) no declaran licencia y sus partes no se relicencian aquí. Apache-2.0 solo cubre el layout del grafo y el mecanismo de lookup de a1rb4Ck.
- Riesgo de retirada: el autor no consultó a los autores de las trayectorias de origen y ofrece retirar la entrada si alguno objeta mediante una discusión en el repositorio.
- Sin datos de sesgo, alucinación ni rendimiento multilingüe: no aplican a este artefacto, pero tampoco se documentan métricas de robustez fuera del entorno de la Arena.
- Descargas y likes a cero en el momento de la consulta, lo que limita la validación independiente del resultado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ai
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii, sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen, sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen, sock-heist-6m-v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- jrubiosainz, sock-counter-s1s5: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- a1rb4Ck, microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
