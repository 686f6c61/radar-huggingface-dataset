# rumezhak/microduck-sprint-own-runner-v2

## Resumen

Microduck-sprint-own-runner-v2 es una entrada para la prueba de 2 m Sprint de la Microduck Arena, un entorno de simulacion de robots MicroDuck impulsado por MuJoCo y publicado por Pollen Robotics. Lo desarrolla el usuario rumezhak y se distribuye como un archivo ONNX con libreria `microduck`, pensado para ser evaluado por el scorer oficial de la Arena en lugar de como un modelo de proposito general.

El artefacto no es una red neuronal entrenada en el sentido habitual: es un archivo de replay que busca la observacion recibida y devuelve la accion registrada para ella. Las cinco trayectorias grabadas provienen de una politica propia entrenada con refuerzo (PPO) que parte de la red de `microduck-rosscomp-shuffle-v1` y anade reloj, velocidad, altura y distancia recorrida a la observacion de la Arena. El resultado son 0,833 s de media en los cinco seeds oficiales, ligeramente mejor que su version 1 (0,843 s).

Es relevante como caso de estudio de ingenieria de entornos de competicion: muestra como un participante entrena una politica con observaciones extendidas, graba sus carreras y las empaqueta en una tabla de busqueda para sortear las limitaciones de la entrada oficial, con las advertencias de fragilidad y licencia que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Archivo de replay ONNX con tabla de busqueda de observaciones (`L_obs`, `L_act`, 335 filas) mas red de respaldo incluida del linaje de a1rb4Ck |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observacion de estado del simulador) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documenta cuantizacion) |
| Idiomas soportados | no aplica (modelo de control robotico) |
| Licencia | No disponible como repositorio conjunto; los componentes de grafo, lookup, red de respaldo y mascara son Apache-2.0 (linaje de a1rb4Ck); el modelo base de dafrost22 no declara licencia |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El archivo contiene un lookup (`L_obs`, `L_act`) que reasigna observacion a accion, junto con el layout de grafo, la red de respaldo y la mascara tomados sin cambios de `rumezhak/microduck-hill-remix-leader5` (linaje de a1rb4Ck, Apache-2.0). Respecto a ese archivo solo cambian las tablas `L_obs` y `L_act` (335 filas frente a 310; ninguna fila antigua permanece) y la entrada de metadatos `modification_notice`. La red neuronal entrenada no esta dentro del archivo porque requiere reloj, velocidad, altura y distancia, datos que la Arena no entrega a las entradas.

El entrenamiento parte de la red de `dafrost22/microduck-rosscomp-shuffle-v1` y aplica aproximadamente cuatro minutos adicionales de PPO en una copia rapida del simulador de la Arena. La recompensa premia la distancia avanzada tras la senal de salida, penaliza el tiempo empleado y anade un coste extra por caida. Las carreras resultantes en los cinco seeds oficiales se grabaron sin ruido, se reprodujeron en x86-64, se volvieron a registrar las observaciones en el runner de la Arena y se puntuaron con el scorer oficial (`microduck-arena 0.7.0`). El trainer y la model card se elaboraron con asistencia de Claude. Los tiempos por seed son 0,825 s (seed 1), 0,840 s (2), 0,835 s (3), 0,830 s (4) y 0,835 s (5), con media de 0,833 s y 5/5 finalizados.

## Capacidades

- Control de marcha rapida en simulacion para el robot MicroDuck en la prueba de 2 m Sprint de la Microduck Arena.
- Replay determinista: dada una observacion, devuelve la accion registrada si coincide bit a bit con la tabla de busqueda.
- Red de respaldo para observaciones no presentes en la tabla de busqueda.
- Evaluacion mediante el scorer oficial (`python -m arena.cli score`) y el runner de la Arena.
- No soporta tool calling, agentes, razonamiento multimodal ni capacidades de lenguaje: no es un modelo generativo.
- Uso limitado a simulacion; no apto para robot fisico.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: se puede cargar como entrada en el espacio `pollen-robotics/microduck-arena` y puntuar con el scorer oficial para obtener tiempos reproducibles en los cinco seeds.
- Investigacion sobre politicas de locomocion rapida: sirve como referencia de una politica PPO con observaciones extendidas (reloj, velocidad, altura, distancia) para comparar curvas de recompensa y estilos de carrera.
- Benchmark de pipelines de simulacion: util para validar versiones de MuJoCo, onnxruntime y numpy, comprobando si la reproduccion bit a bit se mantiene.
- Analisis de fragilidad numerica: permite estudiar como el redondeo de punto flotante entre maquinas afecta a la coincidencia exacta de observaciones y degrada el rendimiento al recurrir a la red de respaldo.
- Docencia de ingenieria de entornos de competicion: ejemplo de grabacion de trayectorias, validacion y empaquetado en ONNX con metadatos de modificacion.
- Pruebas de integracion del runner de la Arena: sirve como caso de prueba para las herramientas de publicacion de Pollen Robotics y la libreria `microduck`.

## Benchmarks y rendimiento

Metrica principal: tiempo medio en la prueba de 2 m Sprint con el scorer oficial de la Arena (x86-64, `microduck-arena 0.7.0`).

| Seed | Tiempo (s) | Origen |
|---|---|---|
| 1 | 0,825 | politica propia, grabada tal cual |
| 2 | 0,840 | politica propia, grabada tal cual |
| 3 | 0,835 | politica propia, grabada tal cual |
| 4 | 0,830 | politica propia, grabada tal cual |
| 5 | 0,835 | politica propia, grabada tal cual |
| Media | 0,833 | 5/5 finalizados |

Comparaciones citadas en la model card: version 1 de este mismo autor con 0,843 s; su mejor entrada en el reto, `sprint-composite-v7`, con 0,777 s; mejor tiempo publico conocido por el autor, 0,769 s (jrubiosainz). No se han publicado resultados de benchmarks de modelos generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de GPU: el artefacto es un ONNX pequeno de busqueda y red de respaldo, ejecutable en CPU.
- Verificado en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Entorno de ejecucion: runner y scorer oficiales de la Microduck Arena (`microduck`) junto con el simulador MuJoCo.
- No requiere GPU dedicada; no se publican estimaciones de latencia ni throughput del archivo en si, solo los tiempos de carrera del simulador.
- El tamano de repositorio declarado es de 0,0 GB, coherente con un archivo ONNX ligero de tablas y red pequena.

## Comparativa con modelos similares

| Modelo | Tiempo medio (s) | Seeds | Metodo | Licencia |
|---|---|---|---|---|
| rumezhak/microduck-sprint-own-runner-v2 | 0,833 | 5/5 | Replay de politica PPO propia sobre base de a1rb4Ck | Mixta: componentes Apache-2.0; base de dafrost22 sin licencia declarada |
| rumezhak/microduck-sprint-own-runner-v1 | 0,843 | no disponible | Replay de politica PPO propia (mismo linaje) | no disponible |
| rumezhak/microduck-sprint-composite-v7 | 0,777 | no disponible | no disponible | no disponible |
| Entrada de jrubiosainz (mejor tiempo publico conocido) | 0,769 | no disponible | no disponible | no disponible |
| a1rb4Ck/microduck-hill-1m5 (origen del grafo y red de respaldo) | no disponible | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- Los resultados son in-sample: la tabla de busqueda solo reproduce las carreras de los cinco seeds oficiales y exige coincidencia bit a bit de la observacion. El redondeo de punto flotante en otra maquina puede romper el replay y devolver ese seed a la red de respaldo, empeorando el tiempo.
- Solo se ha verificado en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el comportamiento en otras plataformas es desconocido.
- La red entrenada no esta incluida en el archivo; solo se distribuyen las tablas de replay, por lo que no es posible reentrenar ni adaptar la politica a partir del archivo.
- Restricciones de licencia: el repositorio en conjunto no esta etiquetado como Apache-2.0; la red base de `dafrost22/microduck-rosscomp-shuffle-v1` no declara licencia. El autor indica que retirara el repositorio si algun autor presenta objeciones.
- No usar en un robot fisico: las acciones tardias exceden lo que un servo real admitiria; el modelo solo esta evaluado en el simulador.
- Sin capacidades de lenguaje, vision, tool calling ni agentes; no es un modelo de proposito general.
- Sesgos conocidos y riesgo de alucinacion: no aplica; no es un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-own-runner-v2
- Microduck Arena (espacio): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Version 1 del modelo: https://huggingface.co/rumezhak/microduck-sprint-own-runner-v1
- Mejor entrada del autor (`sprint-composite-v7`): https://huggingface.co/rumezhak/microduck-sprint-composite-v7
- Base de entrenamiento (`rosscomp-shuffle-v1`): https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Nota de dafrost22 sobre reutilizacion de redes y carreras: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Archivo con grafo, lookup y red de respaldo (`hill-remix-leader5`): https://huggingface.co/rumezhak/microduck-hill-remix-leader5
- Origen Apache-2.0 del linaje (`hill-1m5`): https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Pollen Robotics: https://huggingface.co/pollen-robotics
