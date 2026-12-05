# rumezhak/microduck-sock-heist-composite-v14s

## Resumen

microduck-sock-heist-composite-v14s es una política de control para robots articulados (actuadores de tipo servo) empaquetada en formato ONNX y publicada por el usuario rumezhak en Hugging Face. No se trata de un modelo de lenguaje: es una red neuronal de control con un mecanismo de búsqueda tabular (lookup) que genera secuencias de acciones para resolver la tarea "Sock Heist" de 6 metros en la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. El objetivo es que un robot MicroDuck recorra esa distancia en el menor tiempo posible dentro del simulador.

La relevancia de esta publicación es muy acotada: es una entrada de competición (leaderboard) que mejora marginalmente a su predecesor, composite v13, en 3 milisegundos de media sobre las cinco semillas oficiales (4.757 s frente a 4.760 s). El autor declara explícitamente que se trata de una reentrada sin cambios estructurales: la misma red, las mismas filas de lookup y las mismas secuencias, solo renombrada. La innovación técnica es prácticamente nula; el valor está en el ajuste fino de las tablas de observación y acción.

El modelo es de tamaño mínimo (el repositorio ocupa 0.0 GB según la ficha de Hugging Face), no dispone de licencia unificada declarada y está pensado exclusivamente para simulación. No debe cargarse en un robot físico, según advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de control con lookup tabular (grafo ONNX); sin arquitectura de lenguaje |
| Parametros totales | no disponible (repo de 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (formato ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible a nivel de repositorio; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck); el resto sin licencia |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una política de control compuesta por una red neuronal de respaldo (fallback network) heredada de lphatnguyen/microduck-sock-heist-6m-v3 y un mecanismo de lookup que mapea observaciones a acciones mediante tablas `L_obs` y `L_act`. El grafo ONNX y la red de respaldo son idénticos a los de composite v13; la única diferencia son las 1317 filas de lookup reconstruidas a partir de las cinco secuencias registradas.

El entrenamiento no es un entrenamiento neuronal convencional: las secuencias se optimizan mediante CMA-ES separable sobre las últimas filas, una búsqueda de coordenadas por articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen. El proceso requiere varias horas en una máquina x86-64 de 32 núcleos. Cada candidato se reproduce en el runner de la Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados.

## Capacidades

- Generación de secuencias de acción para control de un robot articulado en simulación (tarea Sock Heist de 6 m).
- Lookup determinista de observación a acción para las cinco semillas oficiales registradas.
- Red de respaldo para observaciones fuera de las secuencias registradas (la red v3 de lphatnguyen).
- Reproducibilidad determinista en x86-64 con las versiones de MuJoCo, onnxruntime y numpy fijadas por la Arena.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Participación en el leaderboard de la Microduck Arena: la entrada sirve para posicionarse en la clasificación de la tarea Sock Heist 6 m con un tiempo medio de 4.757 s sobre las cinco semillas oficiales.
- Reproducción de resultados en investigación sobre optimización de políticas: el paquete permite replicar exactamente las cinco trayectorias registradas en un entorno x86-64 con las versiones de software fijadas.
- Estudio de métodos de búsqueda (CMA-ES separable, búsqueda por coordenadas, ramas de historial de contacto): el modelo sirve como referencia de hasta dónde llega el ajuste de tablas de lookup sobre una red de respaldo.
- Benchmarking de infraestructura de simulación: útil para comparar el comportamiento de distintas CPUs o versiones de MuJoCo/onnxruntime frente al runner oficial de la Arena.
- Docencia sobre control robótico en simulación: ejemplo de política compuesta con lookup y red de respaldo, con advertencias explícitas sobre sus límites.
- Análisis de licencias en modelos derivados: caso práctico de composición de partes con licencias heterogéneas (Apache-2.0 parcial, partes sin licencia) y de la sección 4(b) de Apache-2.0 sobre cambios declarados.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer propio de la Arena en su máquina x86-64, sobre las cinco semillas oficiales (tiempo en segundos; pasos de física entre paréntesis; un tick equivale a 5 ms):

| Semilla | composite v13 | composite v14s |
|---|---|---|
| 1 | 4.615 (922.022) | 4.610 (921.967) |
| 2 | 5.070 (1013.925) | 5.065 (1012.999) |
| 3 | 4.650 (929.788) | 4.650 (929.551) |
| 4 | 4.675 (934.795) | 4.675 (934.728) |
| 5 | 4.790 (957.102) | 4.785 (957.000) |
| Media | 4.760 | 4.757 |

Comparativa con otras entradas de la Arena según el autor: 4.758 s para jrubiosainz/sock-ca3-n19b, 4.759 s para GinDuck/gin-sock-c19 y 4.760 s para composite v13. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo es de tamaño mínimo, por lo que la inferencia se realiza en CPU.
- GPU recomendadas: no aplica; el runner oficial de la Arena se ejecuta en CPU x86-64.
- Cabe en cualquier CPU de consumo; el autor cita una máquina x86-64 de 32 núcleos para el proceso de optimización (no para la inferencia).
- Opciones de despliegue: onnxruntime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 fijados por la Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; los tiempos de la tabla son tiempos de recorrido de la tarea, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14s | Política de control ONNX con lookup | 4.757 s | No disponible (Apache-2.0 parcial) | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | Política de control ONNX con lookup | 4.760 s | No disponible | Hugging Face |
| jrubiosainz/sock-ca3-n19b | Política de control para la Arena | 4.758 s | No disponible | Hugging Face |
| GinDuck/gin-sock-c19 | Política de control para la Arena | 4.759 s | No disponible | Hugging Face |

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales, el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Reproducibilidad frágil: los replays son deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otra CPU puede romperlos porque dos semillas quedan a 0.0014 pasos de un tick.
- En una Mac los números difieren ligeramente y el lookup puede fallar; solo decide la física x86 del Space.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servos reales; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias partes proceden de modelos sin licencia declarada y no se relicencian.
- Atribución incompleta: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; se ofrece retirar la entrada si algún autor se opone.
- Ventaja marginal: unos pocos milisegundos de diferencia pueden igualarse o superarse fácilmente por cualquiera que tome las filas y pula las colas.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14s
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/microduck-sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/microduck-sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/microduck-sock-heist-6m-v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck/microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
