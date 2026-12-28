# rumezhak/microduck-sprint-own-runner-v1

## Resumen

`rumezhak/microduck-sprint-own-runner-v1` es una entrada de la competicion Microduck Arena (prueba de 2 m Sprint) publicada por el usuario rumezhak. No es un modelo de lenguaje, sino un artefacto ONNX que repliega (replay) trayectorias de control para el robot simulado MicroDuck de Pollen Robotics. Se distribuye con la libreria `microduck` y la pipeline `robotics`, y su unica finalidad es obtener una marca en el simulador de la Arena, no operar un robot real.

El archivo obtiene un tiempo medio de 0.843 s en las cinco semillas oficiales (5/5 finalizadas), medido con el scorer propio de la Arena en x86-64. El autor lo califica explicitamente como una primera version y no como su mejor resultado: su mejor entrada en el mismo reto es `sprint-composite-v7`, con 0.777 s, y la mejor marca publica conocida es 0.769 s.

La relevancia es acotada y metodologica: sirve como ejemplo de como se empaqueta una politica entrenada con PPO (unos 10 minutos de RL en una copia rapida del simulador) en una tabla de busqueda de observaciones y acciones que la Arena puede ejecutar sin acceso al reloj, la velocidad, la altura ni la distancia recorrida. La red entrenada no viaja dentro del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de busqueda de observaciones y acciones (`L_obs`, `L_act`) con red de respaldo (fallback) y mascara heredadas; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (sin cuantizacion declarada; ejecucion en onnxruntime) |
| Idiomas soportados | no aplica (modelo de control robotico, no de texto) |
| Licencia | no disponible como repositorio completo; componentes Apache-2.0 (grafo, lookup, red de respaldo y mascara) y red base sin licencia declarada |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto no contiene el modelo de politica entrenado. Contiene una tabla de busqueda (`L_obs`, `L_act`) con 338 filas (frente a las 310 de la version de partida) que devuelve, para cada observacion, la accion registrada para ella. El grafo, el lookup, la red de respaldo, la mascara y la tolerancia proceden sin cambios de `rumezhak/microduck-hill-remix-leader5`, a su vez derivado de la linea de archivos Apache-2.0 de a1rb4Ck.

El entrenamiento se hizo con PPO durante unos 10 minutos en una copia rapida del simulador de la Arena, sobre las cinco salidas oficiales. La politica observa la observacion de la Arena y ademas reloj, velocidad, altura y distancia cubierta; tras la senal de salida recibe recompensa por la distancia ganada y penalizacion por el tiempo empleado, con coste extra si se cae. Las cinco carreras se grabaron sin ruido y sin busqueda ni edicion posterior, se repitieron en x86-64 y se puntuaron con el scorer de la Arena (microduck-arena 0.7.0, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1). La red de partida es `dafrost22/microduck-rosscomp-shuffle-v1`.

Resultados por semilla: 0.835 s (semilla 1), 0.845 s (2), 0.840 s (3), 0.845 s (4) y 0.850 s (5), todas procedentes de la politica propia y grabadas tal como se ejecutaron.

## Capacidades

- Control locomotor simulado del MicroDuck en la prueba de 2 m Sprint de la Arena, con cinco ejecuciones registradas.
- Reproduccion exacta de las cinco carreras oficiales cuando la observacion coincide bit a bit.
- Red de respaldo heredada que asume la accion si la observacion no coincide con ninguna fila de la tabla.
- Mascara y tolerancia heredadas de la linea de archivos de a1rb4Ck.
- Sin capacidad de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- Sin soporte multilingue ni agentes: es un artefacto de control dentro de un simulador.
- Ejecucion solo en el simulador de la Arena; no apta para robot fisico.

## Casos de uso

- Competicion en Microduck Arena: enviar el archivo como entrada en la prueba de 2 m Sprint y obtener una puntuacion con `python -m arena.cli score` (microduck-arena 0.7.0), comparandola con el resto de marcas publicadas.
- Analisis de rendimiento en simulacion: revisar las marcas por semilla (0.835-0.850 s) para estudiar la variabilidad de un mismo artefacto entre salidas oficiales.
- Demostracion de empaquetado de politicas RL: ensenar como una politica entrenada con PPO y observaciones privadas (reloj, velocidad, altura, distancia) se convierte en tabla de busqueda para un entorno que no las proporciona.
- Reproduccion reproducible de un experimento minimo: el artefacto permite verificar en x86-64 Linux que las decisiones registradas se reproducen con las versiones concretas de MuJoCo, onnxruntime y numpy indicadas.
- Estudio de fragilidad numerica: medir como el redondeo en coma flotante de otra maquina rompe la coincidencia bit a bit y devuelve la semilla a la red de respaldo.
- Base para experimentos derivados de `rosscomp-shuffle-v1`: reutilizar su red como punto de partida respetando la peticion de su autor de no copiar, editar ni empalmar sus carreras grabadas.
- Referencia bibliografica tecnica sobre arquitectura de un runner competitivo de bajo coste de entrenamiento (10 minutos de PPO) en el entorno Microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.); el modelo no es de lenguaje. Se incluyen las marcas del reto, medidas con el scorer de la Arena en x86-64 Linux (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1). El autor advierte de que son resultados in-sample y fragiles.

| Semilla | Tiempo (s) | Origen de la carrera |
|---|---|---|
| 1 | 0.835 | politica propia, grabada tal como se ejecuto |
| 2 | 0.845 | politica propia, grabada tal como se ejecuto |
| 3 | 0.840 | politica propia, grabada tal como se ejecuto |
| 4 | 0.845 | politica propia, grabada tal como se ejecuto |
| 5 | 0.850 | politica propia, grabada tal como se ejecuto |
| Media | 0.843 | cinco semillas oficiales, 5/5 finalizadas |

| Entrada | Tiempo medio (s) |
|---|---|
| `rumezhak/microduck-sprint-own-runner-v1` | 0.843 |
| `rumezhak/microduck-sprint-composite-v7` (mejor del autor) | 0.777 |
| Mejor marca publica conocida (jrubiosainz) | 0.769 |

## Requisitos de hardware

- No se dispone de datos de VRAM especificos: el tamano del repositorio es de 0.0 GB y el artefacto es un grafo ONNX de busqueda con 338 filas mas red de respaldo y mascara.
- El autor solo ha verificado el archivo en x86-64 Linux, con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no documenta GPU concretas (A100, H100, RTX 4090) ni consumo de memoria.
- Por su tamano declarado y por su naturaleza de inferencia CPU con onnxruntime, todo apunta a que cabe en hardware de consumo, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue documentadas: runner y scorer de la Microduck Arena (`python -m arena.cli score`) con la libreria `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput estimados: no disponibles. La unica cifra temporal es la duracion de las carreras simuladas (0.835-0.850 s por semilla).

## Comparativa con modelos similares

| Modelo | Tipo | Marcas relevantes | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-sprint-own-runner-v1` | Runner ONNX de lookup para 2 m Sprint | 0.843 s de media (5/5) | Repositorio sin licencia declarada; componentes Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `rumezhak/microduck-sprint-composite-v7` | Entrada de mismo reto del mismo autor | 0.777 s | no disponible | Hugging Face |
| `rumezhak/microduck-hill-remix-leader5` | Entrada base del mismo autor (de donde se hereda grafo, lookup, red de respaldo y mascara) | no disponible | Componentes Apache-2.0 | Hugging Face |
| `a1rb4Ck/microduck-hill-1m5` | Entrada de la linea original a1rb4Ck | no disponible | Apache-2.0 | Hugging Face |
| `dafrost22/microduck-rosscomp-shuffle-v1` | Red base sobre la que se entreno | no disponible | Sin licencia declarada | Hugging Face |

## Limitaciones y advertencias

- Resultados in-sample: la tabla de busqueda solo repliega las carreras de las cinco semillas oficiales; no generaliza a otros entornos ni variaciones de la simulacion.
- Fragilidad numerica: la coincidencia exige la observacion bit a bit, de modo que el redondeo en coma flotante de otra maquina puede romper la reproduccion y devolver esa semilla a la red de respaldo, degradando la marca.
- Verificacion limitada a x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- No apta para robot real: las acciones tardias quedan muy fuera de lo que se pediria a un servo fisico; el autor indica explicitamente que no debe cargarse en un MicroDuck fisico.
- La red entrenada no esta en el archivo, porque necesita reloj, velocidad, altura y distancia que la Arena no facilita a las entradas.
- Estado de licencias ambiguo: el repositorio en conjunto no se etiqueta como Apache-2.0; la red base `dafrost22/microduck-rosscomp-shuffle-v1` no declara licencia y la seccion Apache-2.0 no cubre el artefacto completo. El autor se compromete a retirarlo si algun autor presenta una objecion.
- Requisito de atribucion y cumplimiento de la seccion 4(b) de Apache-2.0: consultar `NOTICE` y `LICENSE-apache-2.0.txt`. Solo difieren `L_obs`, `L_act` y `modification_notice`; grafo, red, mascara y tolerancia no se modifican.
- Restriccion etica del autor de la red base: `dafrost22` pide que no se copien, editen ni empalmen sus carreras grabadas; este repositorio declara no usarlas ni usar carreras de otros jugadores.
- Repositorio recien creado (27-12-2026) con 0 descargas y 0 likes, sin idiomas declarados y sin datos de cuantizacion, parametros ni contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-own-runner-v1
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Nota de dafrost22 sobre su politica: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Mejor entrada del autor en el reto: https://huggingface.co/rumezhak/microduck-sprint-composite-v7
- Predecesor directo del artefacto: https://huggingface.co/rumezhak/microduck-hill-remix-leader5
- Linea original Apache-2.0 de a1rb4Ck: https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Perfiles de autores: https://huggingface.co/dafrost22, https://huggingface.co/a1rb4Ck, https://huggingface.co/jrubiosainz, https://huggingface.co/pollen-robotics
