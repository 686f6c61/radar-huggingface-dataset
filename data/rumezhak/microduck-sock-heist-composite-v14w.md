# rumezhak/microduck-sock-heist-composite-v14w

## Resumen

Microduck-sock-heist-composite-v14w es una política de control para robótica simulada publicada por el usuario rumezhak en Hugging Face. Se trata de una reentrada sin cambios del modelo composite v13, presentada bajo un nuevo nombre para el reto "6 m Sock Heist" de la Microduck Arena, un espacio de competición gestionado por Pollen Robotics. El modelo no es un modelo de lenguaje ni un transformer generativo: es un grafo ONNX con tablas de búsqueda (lookup) que mapean observaciones y acciones para ejecutar una trayectoria de locomoción en un simulador MuJoCo.

El artefacto logra un tiempo medio de 4,757 segundos sobre las cinco semillas oficiales del reto, con las cinco completadas, medido con el scorer propio de la Arena en una máquina x86-64. La relevancia es acotada y muy específica: compite en una tabla de clasificación de simulación con márgenes de milisegundos frente a entradas de otros autores (jrubiosainz, GinDuck y el propio v13). No tiene aplicación fuera del simulador de la Arena.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no declara licencia a nivel de repositorio. La model card es explícita al señalar que el modelo está ajustado en muestra (in-sample) sobre las cinco semillas oficiales y que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con tablas de búsqueda de observación (`L_obs`) y acción (`L_act`) sobre una red de respaldo (fallback) heredada de lphatnguyen v3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | No declarada a nivel de repositorio; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`), según `LICENSE-apache-2.0.txt` y `NOTICE` |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal entrenada de forma convencional. La model card describe un grafo ONNX que combina una red de respaldo (la de lphatnguyen `sock-heist-6m-v3`) con tablas de búsqueda que registran observaciones y acciones para las cinco secuencias oficiales. Las claves de búsqueda no incluyen el comando, por lo que la puntuación es idéntica a cualquier comando y la Arena la evalúa a 0,20 m/s. Respecto a composite v13 solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas, 1317 filas nuevas) y los metadatos de aviso de modificación; el grafo, la red de respaldo y el resto de tensores son idénticos.

El proceso de generación de las secuencias se basa en CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reprodujo en el runner de la Arena. Las semillas 2 y 5 cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms, un margen muy fino que depende del redondeo de la física del Space.

## Capacidades

- Ejecución de una trayectoria de locomoción de 6 metros en el simulador de la Microduck Arena (reto Sock Heist).
- Reproducción determinista de las cinco secuencias oficiales en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- Puntuación independiente del comando recibido (las claves de lookup no incluyen el comando).
- Red de respaldo para observaciones fuera de las cinco secuencias registradas (comportamiento de lphatnguyen v3).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio.

## Casos de uso

- Competición en la Microduck Arena: el modelo se envía como entrada al reto "6 m Sock Heist" y se evalúa con el scorer del Space sobre las cinco semillas oficiales, donde obtiene 4,757 s de media.
- Reproducción de resultados en investigación: sirve para replicar la tabla de tiempos por semilla (4,610 / 5,065 / 4,650 / 4,675 / 4,785 s) en una máquina x86-64 con las versiones de software fijadas.
- Estudio de métodos de búsqueda de trayectorias: el artefacto documenta el uso de CMA-ES separable, búsqueda por coordenadas y pulido de ramas de contacto, útil como referencia metodológica.
- Comparación de políticas en simulación: permite contrastar tiempos frente a entradas de jrubiosainz (`sock-ca3-n19b`, 4,758 s), GinDuck (`gin-sock-c19`, 4,759 s) y el propio composite v13 (4,760 s).
- Análisis de robustez al redondeo numérico: las semillas 2 y 5 quedan a menos de 0,0014 pasos de un tick, lo que lo convierte en un caso de estudio sobre sensibilidad a la física del simulador.
- Docencia sobre control en robótica simulada: ilustra cómo una política basada en lookup puede sobreajustarse a un conjunto cerrado de condiciones iniciales.

## Benchmarks y rendimiento

Resultados por semilla en segundos (tiempo exacto de cruce en pasos de física entre paréntesis; un tick son 5 ms), medidos con el scorer de la Arena en x86-64:

| Semilla | Composite v13 | Este archivo |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con entradas de la Arena citadas en la model card: jrubiosainz `sock-ca3-n19b` 4,758 s; GinDuck `gin-sock-c19` 4,759 s; composite v13 4,760 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto se ejecuta en CPU con onnxruntime, no se documenta uso de GPU.
- GPU recomendadas: no aplica; la model card especifica ejecución en x86-64 con onnxruntime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0.
- Cabe en cualquier CPU consumer x86-64; en Mac los números difieren ligeramente y el lookup puede fallar.
- Opciones de despliegue: runner de la Microduck Arena (Space de Pollen Robotics) y librería `microduck`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el cómputo de generación de secuencias requirió varias horas en una máquina de 32 núcleos.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (5 semillas) | Semillas completadas | Licencia | Formato |
|---|---|---|---|---|---|
| microduck-sock-heist-composite-v14w | rumezhak | 4,757 s | 5/5 | no declarada (Apache-2.0 parcial) | ONNX |
| sock-ca3-n19b | jrubiosainz | 4,758 s | no disponible | no declarada | no disponible |
| gin-sock-c19 | GinDuck | 4,759 s | no disponible | no declarada | no disponible |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 s | 5/5 | no declarada | ONNX |

## Limitaciones y advertencias

- Ajuste en muestra: fuera de las cinco semillas oficiales el archivo se comporta como la red de lphatnguyen v3; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las reproducciones dependen de x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU podría romper alguna semilla (dos quedan a menos de 0,0014 pasos de un tick).
- Margen competitivo mínimo: unos pocos milisegundos de ventaja pueden igualarse o superarse fácilmente puliendo las colas de las trayectorias.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servos reales; la model card prohíbe cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 solo cubre el layout del grafo y el mecanismo de lookup de a1rb4Ck, y las partes de HlibPlakhtii, jrubiosainz y lphatnguyen no se relicencian.
- Riesgo de retirada: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; si alguno objeta, la entrada se retirará.
- Sin datos de sesgo, alucinación o idioma aplicables, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14w
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii `sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen `sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen `sock-heist-6m-v3` (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck `microduck-heist` (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
