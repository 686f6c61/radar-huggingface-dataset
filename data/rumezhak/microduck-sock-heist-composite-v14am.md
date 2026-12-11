# rumezhak/microduck-sock-heist-composite-v14am

## Resumen

microduck-sock-heist-composite-v14am es una política de control para robótica simulada, publicada por el usuario rumezhak en Hugging Face, que resuelve la tarea "Sock Heist 6 m" dentro de Microduck Arena, el entorno de simulación de Pollen Robotics. No es un modelo de lenguaje: se trata de un grafo ONNX de inferencia con una red neuronal de respaldo más un mecanismo de búsqueda tabular (lookup) que reproduce trayectorias de articulaciones pregrabadas para cinco semillas concretas. El modelo base es rumezhak/microduck-sock-heist-composite-v13, del que esta versión es un reajuste fino.

La relevancia es acotada y muy específica: la ficha declara un tiempo medio de 4,757 s sobre las cinco semillas oficiales del Arena (5/5 completadas), frente a 4,758 s de sock-ca3-n19b, 4,759 s de gin-sock-c19 y 4,760 s de su predecesor composite v13. Se trata, por tanto, de una entrada competitiva de un benchmark de simulación, no de un modelo de propósito general.

El autor advierte explícitamente de que el archivo es una reentrada sin cambios de v14 bajo un nombre nuevo ("the same network, lookup rows and sequences, nothing changed"), que está pensado solo para simulación y que no debe cargarse en un MicroDuck físico. El repositorio ocupa 0,0 GB y no declara licencia global ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de inferencia con red neuronal de respaldo y tablas de búsqueda (lookup) de observación y acción; no es un transformer |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible a nivel de repositorio; Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck/microduck-heist@94cd2cfe) |
| Formato de pesos | ONNX (librería microduck) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo de lenguaje, sino una política de control compuesta por un grafo ONNX con una red neuronal de respaldo (la red v3 de lphatnguyen) y dos tablas de búsqueda, `L_obs` y `L_act`, que mapean observaciones a acciones registradas. Las claves del lookup no incluyen el comando, por lo que la puntuación es idéntica en cualquier comando; el Arena la evalúa a 0,20 m/s.

El "entrenamiento" es en realidad una búsqueda de trayectorias: CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de una patada de un ulp y se repulen, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reproduce en el runner del Arena. Respecto a composite v13 solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas, 1317 filas) y el metadato `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos.

## Capacidades

- Control de articulaciones para la tarea Sock Heist 6 m en el simulador Microduck Arena.
- Reproducción determinista de cinco trayectorias pregrabadas (semillas 1 a 5) sobre física x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Red de respaldo (v3 de lphatnguyen) para observaciones fuera de las cinco semillas registradas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No incluye modo de pensamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como entrada de referencia para medir tiempos en la tarea Sock Heist 6 m frente a otras políticas del espacio de Pollen Robotics.
- Reproducción de resultados en investigación: permite replicar las cinco trayectorias registradas en hardware x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Estudio de métodos de búsqueda de trayectorias: el archivo documenta la aplicación de CMA-ES separable, búsqueda por coordenadas y búsqueda sobre ramas de contacto, útil para comparar técnicas de optimización de políticas.
- Análisis de robustez y determinismo: al situarse dos semillas a 0,0014 y 0,0003 pasos de un tick de 5 ms, es un caso de estudio sobre sensibilidad al redondeo de CPU.
- Docencia sobre límites del sobreajuste: ilustra el caso "in-sample", donde solo las cinco trayectorias registradas son rápidas y fuera de ellas se usa la red de respaldo.
- Referencia de linaje y atribución: el NOTICE y la model card documentan la cadena de modelos base (v13, v14, nov18-v5, sock-heist-6m-v5), útil para estudiar procedencia en modelos derivados.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer del Arena en su máquina x86-64 (tiempo en segundos; tick de 5 ms entre paréntesis):

| Semilla | composite v13 | composite v14am |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con entradas del Arena según la model card:

| Modelo | Tiempo medio (s) |
|---|---|
| composite v14am (este) | 4,757 |
| sock-ca3-n19b (jrubiosainz) | 4,758 |
| gin-sock-c19 (GinDuck) | 4,759 |
| composite v13 (rumezhak) | 4,760 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni serían aplicables a una política de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un grafo ONNX de pequeño tamaño, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; la inferencia se ha validado en CPU x86-64 con onnxruntime 1.24.4, no en GPU.
- Cabe en cualquier GPU de consumo y en CPU; no requiere acelerador dedicado.
- Opciones de despliegue: onnxruntime (versión fijada 1.24.4) con numpy 2.4.1 y MuJoCo 3.10.0, a través del runner de Microduck Arena; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de tarea (media de 4,757 s) y advierte de que un Mac da números ligeramente distintos y su lookup puede fallar.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio en Sock Heist 6 m (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| composite v14am (este) | Política ONNX + lookup | 4,757 | No disponible a nivel de repositorio | Hugging Face (rumezhak) |
| sock-ca3-n19b (jrubiosainz) | Política para el Arena | 4,758 | No declarada | Hugging Face (jrubiosainz) |
| gin-sock-c19 (GinDuck) | Política para el Arena | 4,759 | No declarada | Hugging Face (GinDuck) |
| composite v13 (rumezhak) | Política ONNX + lookup | 4,760 | No disponible a nivel de repositorio | Hugging Face (rumezhak) |

No se dispone de datos de parámetros, contexto ni rendimiento general para estos modelos comparables, ya que son políticas de control específicas del Arena y no modelos de lenguaje.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo es la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las repeticiones solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romper una repetición (dos semillas están a 0,0014 y 0,0003 pasos de un tick).
- En Mac los números difieren ligeramente y el lookup puede fallar; solo la física x86 del Space decide.
- Ventaja marginal: unos pocos milisegundos de diferencia pueden igualarse o superarse fácilmente puliendo las colas de las trayectorias.
- No apto para robot real: las acciones registradas están muy fuera de lo que se pediría a servomotores reales; no debe cargarse en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 solo cubre el layout del grafo y el mecanismo de lookup de a1rb4Ck, y varias fuentes no declaran licencia.
- Riesgo de atribución: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Es una reentrada sin cambios de v14 bajo un nombre nuevo, lo que puede inducir a error si se busca una versión distinta.
- No hay información sobre sesgos ni alucinación porque no es un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14am
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- sock-heist-nov18-v5 (HlibPlakhtii): https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- sock-heist-6m-v5 (lphatnguyen): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- sock-heist-6m-v3 (red de respaldo, lphatnguyen): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Layout del grafo y mecanismo de lookup (a1rb4Ck): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
