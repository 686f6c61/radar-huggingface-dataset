# rumezhak/microduck-sock-heist-composite-v14ae

## Resumen

microduck-sock-heist-composite-v14ae es una entrada de competición para la prueba de 6 metros "Sock Heist" de la Microduck Arena, un entorno de simulación de robótica organizado por Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un artefacto de control compuesto por una red neuronal de respaldo (heredada de la línea v13) más tablas de búsqueda (`lookup`) que reproducen trayectorias de movimiento grabadas para cinco semillas oficiales. El autor, rumezhak, lo publica como reentrada sin cambios de su composite v13, con solo las filas de lookup reconstruidas.

El modelo resuelve un problema muy acotado: minimizar el tiempo de cruce de una meta a 6 metros en el simulador de la Arena. Según la model card, completa las cinco semillas oficiales en una media de 4,757 s, frente a 4,758 s de `sock-ca3-n19b` (jrubiosainz), 4,759 s de `gin-sock-c19` (GinDuck) y 4,760 s de su propio v13. La relevancia es, por tanto, exclusivamente competitiva y de simulación: márgenes de milisegundos sobre rivales directos.

Arquitectónicamente es un grafo ONNX con una red de respaldo y mecanismo de lookup de observaciones, empaquetado con la librería `microduck`. El repositorio es de 0,0 GB y no declara licencia global ni idiomas. El propio autor advierte que el modelo es "in-sample", determinista solo en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy, y que no debe cargarse en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de lookup de observacion/accion (mecanismo de `a1rb4Ck/microduck-heist`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robotico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | sin licencia global declarada; Apache-2.0 solo en las partes que la portan (layout de grafo y mecanismo de lookup) |
| Formato de pesos | ONNX (libreria `microduck`) |

## Arquitectura y entrenamiento

El artefacto combina un grafo ONNX con una red de respaldo (la red v3 de lphatnguyen) y dos tablas de lookup, `L_obs` y `L_act`, que mapean observaciones a acciones grabadas. Respecto a composite v13 solo cambian esas dos tablas (todas las filas reconstruidas, 1317 filas nuevas) y los metadatos de aviso de modificacion; el grafo, la red de respaldo y el resto de tensores son idénticos.

El "entrenamiento" no es un entrenamiento neuronal convencional: las trayectorias se optimizan con CMA-ES separable sobre las ultimas filas, una busqueda de coordenadas por articulacion (metodo publicado por HlibPlakhtii) y una busqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen, con varias horas de computo en una maquina x86-64 de 32 nucleos. Cada candidato se reproduce en el runner de la Arena. Las secuencias continuan las de v13, que a su vez partian de trayectorias de lphatnguyen (semillas 1-4) y de Hlib (semilla 5).

## Capacidades

- Control de locomotion simulado para la tarea concreta de "Sock Heist" a 6 metros en la Microduck Arena.
- Reproduccion determinista de cinco trayectorias grabadas (semillas 1 a 5) con tiempos de cruce entre 4,610 s y 5,065 s.
- Red de respaldo funcional fuera de las cinco semillas oficiales (la red v3 de lphatnguyen), con rendimiento no optimizado.
- Inferencia via ONNX con la libreria `microduck`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Competicion en la Microduck Arena: enviar la entrada a la prueba de 6 m "Sock Heist" para competir por el mejor tiempo medio en las cinco semillas oficiales, aprovechando los 4,757 s declarados.
- Reproduccion de resultados: verificar en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 los tiempos por semilla publicados en la model card.
- Estudio de optimizacion de trayectorias: usar las filas de lookup y el metodo de busqueda (CMA-ES separable, busqueda por coordenadas, ramas de contacto) como referencia para pulir nuevas secuencias.
- Benchmark de infraestructura de simulacion: comparar el comportamiento del runner de la Arena entre CPUs, dado que el autor advierte que el redondeo de otra CPU puede romper alguna semilla.
- Base para experimentos de "fine-tuning" de trayectorias: partir de estas cinco secuencias y repulir las colas para intentar batir el tiempo.
- Docencia sobre artefactos de competicion: ejemplo de empaquetado ONNX con lookup y de gestion de atribuciones y licencias en modelos derivados.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer propio de la Arena en su maquina x86-64 (tiempo en segundos; paso fisico entre parentesis):

| Semilla | composite v13 | este archivo |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparativa de medias citada en la model card: 4,757 s (este archivo), 4,758 s (`sock-ca3-n19b`), 4,759 s (`gin-sock-c19`) y 4,760 s (composite v13). La puntuacion es identica a cualquier comando porque las claves de lookup no incluyen el comando; la Arena lo puntua a 0,20 m/s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (artefacto ONNX de control; el repositorio ocupa 0,0 GB).
- GPU recomendadas: no aplica; la evaluacion se realiza en CPU x86-64.
- Cabe en GPU consumer: no aplica; el autor reporta ejecucion en CPU.
- Despliegue: runner de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; libreria `microduck` para carga del artefacto.
- Latencia y throughput: no disponibles; el autor menciona que la busqueda de trayectorias requirio varias horas en una maquina x86-64 de 32 nucleos, pero no publica metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Tiempo medio (5 semillas) | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sock-heist-composite-v14ae (este) | 4,757 s | Composite ONNX + lookup, in-sample | Sin licencia global; Apache-2.0 parcial | Hugging Face (rumezhak) |
| jrubiosainz/sock-ca3-n19b | 4,758 s | Entrada de la Arena | no disponible | Hugging Face (jrubiosainz) |
| GinDuck/gin-sock-c19 | 4,759 s | Entrada de la Arena | no disponible | Hugging Face (GinDuck) |
| rumezhak/microduck-sock-heist-composite-v13 | 4,760 s | Composite ONNX + lookup, predecesor | Sin licencia global; Apache-2.0 parcial | Hugging Face (rumezhak) |

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rapidas.
- Determinismo fragil: las reproducciones solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otra CPU puede romper alguna semilla (dos quedan a 0,0014 y 0,0003 pasos de un tick). Un Mac da numeros ligeramente distintos y su lookup puede fallar.
- Margen minimo: unos pocos milisegundos de ventaja pueden igualarse o superarse facilmente por quien tome estas filas y pula las colas.
- Licencia ambigua: el repositorio no esta etiquetado como Apache-2.0 en su conjunto; varias fuentes (HlibPlakhtii, jrubiosainz, lphatnguyen) no declaran licencia y sus partes no se relicencian. Apache-2.0 solo cubre el layout de grafo y el mecanismo de lookup de a1rb4Ck, y las modificaciones propias segun su licencia.
- Atribucion sin permiso: el autor no consulto a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; ofrece retirar la entrada si alguno se opone.
- No apto para robot real: las acciones grabadas estan muy fuera de lo que pedirian servomotores reales; no debe cargarse en un MicroDuck fisico.
- Sin datos de sesgo, alucinacion ni idioma: no aplica al no ser un modelo linguistico, pero tampoco hay evaluacion de robustez fuera del simulador.
- Repositorio de 0,0 GB y sin descargas ni likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ae
- Predecesor composite v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/sock-heist-6m-v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck/microduck-heist (layout de grafo): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
