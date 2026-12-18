# rumezhak/microduck-hill-remix-leader4

## Resumen

`rumezhak/microduck-hill-remix-leader4` es una entrada para el desafio "1.5 m Hill Climb" de la Microduck Arena, un entorno de simulacion gestionado por Pollen Robotics para el robot cuadrupedo MicroDuck. No es un modelo de lenguaje: es un artefacto de control robotico en formato ONNX que combina una red neuronal con tablas de busqueda (lookup tables) para ejecutar trayectorias de escalada en simulacion. El autor es `rumezhak`, y el modelo deriva por fine-tuning de `rumezhak/microduck-hill-remix-leader3`, que a su vez parte de `a1rb4Ck/microduck-hill-1m5`.

Su relevancia es acotada y muy especifica: mejora el tiempo medio de finalizacion en las cinco semillas oficiales de 0,739 s a 0,737 s, al reemplazar las secuencias de accion de las semillas 2 y 4 por otras que cruzan la meta un tick de 5 ms antes. El resto de la estructura (grafo, red, mascara y tolerancia) permanece identica a la version anterior. La ficha se publica bajo licencia Apache-2.0 y esta pensada exclusivamente para simulacion, no para un robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal combinada con tablas de busqueda (`L_obs`, `L_act`) sobre grafo ONNX; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecutado con onnxruntime 1.24.4) |

## Arquitectura y entrenamiento

El artefacto hereda de `a1rb4Ck/microduck-hill-1m5` el grafo, la red neuronal, la mascara y la tolerancia. Sobre esa base, `leader3` reemplazo filas de las tablas de busqueda y `leader4` sustituye unicamente las filas correspondientes a las semillas 2 y 4 en `L_obs` y `L_act`, pasando de 311 a 310 filas. Las semillas 1, 3 y 5 conservan las secuencias de `leader3` sin cambios.

El proceso de generacion fue una busqueda local de trayectorias sobre el propio fichero de `leader3`: se variaron secuencias de objetivos articulares, se estimo el tiempo de finalizacion entre los pasos de 5 ms del simulador y se usaron distancias de contacto y limites articulares para seleccionar los cambios. Las observaciones de la tabla de busqueda se regrabaron reproduciendo las acciones elegidas en el runner de la Arena. Un asistente de IA ejecuto la busqueda y ayudo a redactar la model card. No se documenta ningun proceso de RLHF, DPO ni entrenamiento con datos adicionales.

## Capacidades

- Control de locomocion en simulacion para la tarea concreta de "1.5 m Hill Climb" de la Microduck Arena.
- Reproduccion determinista de trayectorias mediante tablas de busqueda indexadas por observacion exacta.
- Replay de las cinco semillas oficiales con tiempos de finalizacion de 0,735 s, 0,740 s, 0,740 s, 0,730 s y 0,740 s respectivamente (media de 0,737 s).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades multilingues.
- No dispone de modo de pensamiento ni de ninguna capacidad cognitiva: es un controlador de bajo nivel.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: el modelo sirve como entrada de referencia para medir tiempos de escalada en las cinco semillas oficiales dentro del simulador de Pollen Robotics.
- Investigacion en busqueda de trayectorias: las tablas `L_obs` y `L_act` y el metodo de busqueda local documentado pueden reutilizarse como punto de partida para explorar variaciones de secuencias articulares en tareas de locomocion simulada.
- Benchmarking de pipelines de inferencia ONNX: al ejecutarse con onnxruntime sobre MuJoCo 3.10.0, permite validar reproducibilidad numerica y latencia de inferencia en entornos x86-64 Linux.
- Estudio de sensibilidad numerica: el hecho de que la coincidencia de observacion sea bit a bit permite analizar como el redondeo en coma flotante entre maquinas afecta al replay de politicas con lookup.
- Docencia en robotica simulada: ilustra el patron de combinar una red neuronal con tablas de busqueda para tareas de control en entornos de simulacion reproducibles.
- Base para futuras entradas de la Arena: al mantener intacta la estructura de `leader3`, cualquier investigador puede sustituir filas adicionales de las tablas para probar nuevas secuencias sin reentrenar la red.

## Benchmarks y rendimiento

| Semilla | leader3 | leader4 |
|---|---|---|
| 1 | 0,735 s | 0,735 s |
| 2 | 0,745 s | 0,740 s |
| 3 | 0,740 s | 0,740 s |
| 4 | 0,735 s | 0,730 s |
| 5 | 0,740 s | 0,740 s |
| Media | 0,739 s | 0,737 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje. La model card indica que 0,740 s en la semilla 2 ya existia en otras entradas publicas, mientras que 0,730 s en la semilla 4 no estaba en el tablero antes. El autor senala que no es una media mas rapida que la mejor publica: `HV3x-678af340` de `jrubiosainz` logro 0,737 s el 4 de noviembre con un reparto distinto por semilla.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo no es un LLM y su huella depende del grafo ONNX y de las tablas de busqueda, no de parametros de lenguaje.
- GPU recomendadas: no se especifican; la ejecucion documentada es en CPU sobre x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Cabe en GPU de consumo: no disponible como dato explicito; al ser un controlador de robotica de bajo nivel, no requiere GPU dedicada para el replay documentado.
- Opciones de despliegue: runner de la Microduck Arena y `microduck-challenges`; ejecucion via onnxruntime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los tiempos reportados (0,730-0,740 s) son tiempos de finalizacion de la tarea en simulacion, no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-hill-remix-leader4` | Controlador ONNX + lookup | 0,737 s | Apache-2.0 | Hugging Face |
| `rumezhak/microduck-hill-remix-leader3` | Controlador ONNX + lookup | 0,739 s | Apache-2.0 | Hugging Face |
| `jrubiosainz/HV3x-678af340` | Entrada de la Arena | 0,737 s (4 nov) | no disponible | Hugging Face |
| `a1rb4Ck/microduck-hill-1m5` | Controlador base | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a entradas de la misma Arena; no existen modelos de lenguaje comparables porque la tarea es control de locomocion simulada.

## Limitaciones y advertencias

- Los resultados son in-sample: el lookup solo reproduce las cinco semillas oficiales y exige coincidencia bit a bit de la observacion. El redondeo en coma flotante de otra maquina puede romper el replay y degradar esa semilla a la red neuronal.
- La semilla 4 cruza la meta a menos de 0,01 mm dentro de su tick, lo que hace el resultado extremadamente fragil.
- Solo se ha verificado en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- No debe cargarse en un MicroDuck fisico: las acciones tardias quedan muy fuera de lo que un servo real admitiria.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni multilingues, ni sesgos o alucinaciones en el sentido habitual.
- La licencia Apache-2.0 permite uso comercial, pero la seccion 4(b) obliga a documentar los cambios respecto a la obra derivada; el autor incluye un fichero `NOTICE`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; su adopcion fuera de la Arena es nula.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-hill-remix-leader4
- Modelo base: https://huggingface.co/rumezhak/microduck-hill-remix-leader3
- Modelo original: https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics: https://huggingface.co/pollen-robotics
- Perfil de jrubiosainz: https://huggingface.co/jrubiosainz
- Perfil de a1rb4Ck: https://huggingface.co/a1rb4Ck
