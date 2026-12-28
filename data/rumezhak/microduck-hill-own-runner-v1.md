# rumezhak/microduck-hill-own-runner-v1

## Resumen

`rumezhak/microduck-hill-own-runner-v1` es una entrada para el desafio de 1,5 m de escalada ("Hill Climb") de la Microduck Arena, un entorno de simulacion de robots MicroDuck impulsado por MuJoCo y publicado por Pollen Robotics. El modelo no es una red neuronal de proposito general: es un fichero ONNX que reproduce por busqueda en tablas una serie de carreras pregrabadas, obtenidas con una politica entrenada por el autor mediante refuerzo (PPO) durante aproximadamente 12 minutos.

El resultado declarado es de 0,829 s de media sobre las cinco semillas oficiales, con 5/5 ejecuciones completadas, medido con el scorer de la propia Arena en x86-64. La politica subyacente se obtuvo partiendo de la red de `dafrost22/microduck-rosscomp-shuffle-v1` y fue entrenada sobre pendientes de 5, 6,5 y 7,5 grados, generalizando a los 8 grados del reto sin haber entrenado con ellos.

Su relevancia es acotada pero instructiva: muestra un caso extremo de evaluacion "in-sample" en competiciones de agentes simulados, donde la red entrenada no se incluye en el fichero porque necesita observaciones (reloj, velocidad, altura, distancia) que la Arena no proporciona a las entradas. El autor advierte explicitamente de que el fichero no debe cargarse en un robot fisico y de que la situacion de licencia del repositorio en conjunto no esta resuelta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con tablas de busqueda de observacion (`L_obs`, `L_act`) y red de respaldo (*fallback network*); la red entrenada con PPO no se incluye en el fichero |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica / no disponible (tarea de control continuo en simulacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robotica, no de lenguaje) |
| Licencia | no disponible en conjunto; componentes del grafo, lookup, red de respaldo y mascara son Apache-2.0 (linea de a1rb4Ck). El repositorio completo no esta etiquetado como Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La politica entrenada es una red de control que recibe la observacion de la Arena mas variables adicionales: reloj, velocidad, altura y distancia recorrida. Se entreno con PPO en una copia rapida del simulador de la Arena, sobre pendientes de 5, 6,5 y 7,5 grados, con una recompensa de distancia ganada corregida por tiempo y con penalizacion extra por caida. El autor indica que el entrenamiento partio de la red de `dafrost22/microduck-rosscomp-shuffle-v1` y duro unos 12 minutos con un asistente de IA (Claude) que escribio y ejecuto el trainer.

El artefacto publicado, sin embargo, no contiene esa red. Contiene un grafo ONNX que hace busqueda exacta de la observacion en tablas (`L_obs` y `L_act`) y devuelve la accion registrada para ella; si la observacion no coincide bit a bit, recurre a una red de respaldo. El grafo, el lookup, la red de respaldo y la mascara proceden sin cambios de `rumezhak/microduck-hill-remix-leader5`, que a su vez toma esos componentes de `a1rb4Ck/microduck-hill-1m5` (Apache-2.0). Respecto a `hill-remix-leader5` solo cambian las tablas `L_obs` y `L_act` (334 filas frente a 310 anteriores, sin ninguna fila antigua conservada) y la entrada de metadatos `modification_notice`.

Las carreras se registraron sin ruido sobre las cinco semillas oficiales y se reprodujeron en la Arena. Resultados por semilla: 0,815 s (semilla 1), 0,815 s (semilla 2), 0,905 s (semilla 3), 0,795 s (semilla 4), 0,815 s (semilla 5); media 0,829 s. Las semillas 1, 4 y 5 corresponden a la politica al final del entrenamiento; las semillas 2 y 3, a su mejor estado sobre 7,5 grados.

## Capacidades

- Control de locomotion simulada para el robot MicroDuck en la tarea Hill Climb de 1,5 m de la Microduck Arena.
- Reproduccion de carreras sobre las cinco semillas oficiales mediante busqueda exacta de observacion y accion.
- Red de respaldo para observaciones no presentes en las tablas `L_obs`.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ejecucion unicamente en simulador; no apta para hardware fisico.

## Casos de uso

- Evaluacion de entradas en la Microduck Arena: el fichero puede puntuarse directamente con `python -m arena.cli score` (microduck-arena 0.7.0) para comprobar el tiempo declarado de 0,829 s sobre las cinco semillas oficiales.
- Referencia para experimentos de PPO en simulacion: sirve como linea base documentada de un entrenamiento corto (~12 minutos) sobre pendientes de 5 a 7,5 grados que generaliza a 8 grados.
- Estudio de generalizacion fuera de distribucion: permite analizar el comportamiento de una politica entrenada a 7,5 grados al enfrentarse a una pendiente mayor no vista durante el entrenamiento.
- Analisis de fragilidad numerica en evaluaciones reproducidas: util para ilustrar como un convenio de busqueda exacta bit a bit (dependiente de redondeo en coma flotante, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1) puede degradar el rendimiento al cambiar de maquina.
- Investigacion sobre evaluacion "in-sample" en competiciones de agentes: caso practico para discutir la diferencia entre una politica real y un registro de carreras indexado por observaciones.
- Docencia sobre licenciamiento y atribucion en modelos derivados: el repositorio documenta cambios bajo la seccion 4(b) de Apache-2.0 en `NOTICE`, y sirve de ejemplo de trazabilidad de componentes de terceros.
- Integracion en pipelines de experimentacion en robotica simulada: carga en ONNX Runtime dentro de entornos Linux x86-64 con las dependencias indicadas para reproducir las carreras.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre las cinco semillas oficiales de la Arena, medidos con `python -m arena.cli score` (microduck-arena 0.7.0, x86-64):

| Semilla | Tiempo (s) | Origen de la carrera |
|---|---|---|
| 1 | 0,815 | Politica al final del entrenamiento, registrada tal cual |
| 2 | 0,815 | Mejor estado sobre 7,5 grados, registrada tal cual |
| 3 | 0,905 | Mejor estado sobre 7,5 grados, registrada tal cual |
| 4 | 0,795 | Politica al final del entrenamiento, registrada tal cual |
| 5 | 0,815 | Politica al final del entrenamiento, registrada tal cual |
| Media | 0,829 | 5/5 carreras finalizadas |

Referencias citadas por el autor en el propio modelo: su mejor entrada en el reto es `rumezhak/microduck-hill-remix-leader5` con 0,735 s, y el mejor tiempo publico conocido a la fecha de redaccion es de 0,694 s (jrubiosainz). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,0 GB y el modelo es un ONNX de control, por lo que el requisito de memoria es muy bajo, aunque no se publican cifras.
- GPU recomendadas: no disponible; el autor solo valido en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Compatibilidad con GPU de consumo: no se indica; la carga se describe en ejecucion x86-64.
- Opciones de despliegue: ONNX Runtime dentro del runner de la Microduck Arena; libreria declarada `microduck`. No se documenta soporte de vLLM, llama.cpp, TGI ni Ollama (son herramientas de modelos de lenguaje y no aplican).
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo de carrera (0,829 s de media), que no es una medida de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Hill Climb (s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rumezhak/microduck-hill-own-runner-v1` | no disponible | no aplica | 0,829 (media, 5/5) | No disponible en conjunto; componentes Apache-2.0 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| `rumezhak/microduck-hill-remix-leader5` | no disponible | no aplica | 0,735 | no disponible | Hugging Face |
| `a1rb4Ck/microduck-hill-1m5` | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Entrada de jrubiosainz | no disponible | no aplica | 0,694 (mejor publico citado) | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluacion in-sample: la busqueda solo reproduce las carreras de las cinco semillas oficiales. Cualquier observacion que no coincida bit a bit recurre a la red de respaldo.
- Fragilidad numerica: una diferencia de redondeo en coma flotante en otra maquina puede romper la reproduccion y devolver esa semilla a la red de respaldo, degradando el tiempo. Solo se valido en x86-64 Linux (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1).
- La red entrenada con PPO no esta en el fichero: necesita reloj, velocidad, altura y distancia, variables que la Arena no expone a las entradas.
- No usar en robot fisico: las acciones tardias quedan muy fuera de lo que se pediria a un servo real. El autor pide explicitamente no cargarlo en un MicroDuck fisico.
- Licencia ambigua: el grafo, lookup, red de respaldo y mascara son Apache-2.0, pero `dafrost22/microduck-rosscomp-shuffle-v1`, red sobre la que se entreno, no declara licencia conocida; el repositorio en conjunto no esta etiquetado Apache-2.0. El autor se compromete a retirar el modelo si algun autor se opone.
- Uso de carreras de terceros: no se emplean carreras registradas de otros jugadores; se pide no copiar, editar ni empalmar las carreras grabadas de dafrost22.
- Es una primera version y no es rapida: 0,829 s frente a su propia entrada de 0,735 s y al mejor publico de 0,694 s.
- Sin metricas de sesgo, robustez ni evaluacion fuera del simulador de la Arena.
- Repositorio sin descargas ni likes en el momento de la consulta; sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-hill-own-runner-v1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Politica base de Sprint: https://huggingface.co/rumezhak/microduck-sprint-own-runner-v1
- Mejor entrada del autor en Hill Climb: https://huggingface.co/rumezhak/microduck-hill-remix-leader5
- Red base de entrenamiento (dafrost22): https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Nota de dafrost22 sobre el uso de sus redes: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Componentes Apache-2.0 (a1rb4Ck): https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Pollen Robotics: https://huggingface.co/pollen-robotics
