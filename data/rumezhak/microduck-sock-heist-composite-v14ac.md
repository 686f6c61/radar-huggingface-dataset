# rumezhak/microduck-sock-heist-composite-v14ac

## Resumen

Microduck-sock-heist-composite-v14ac es una política de control para robótica presentada como entrada en la competición Sock Heist de 6 metros de la Microduck Arena, un entorno de simulación organizado por Pollen Robotics. Lo desarrolla el usuario rumezhak y se publica como un grafo ONNX con tablas de búsqueda (lookup) que reproducen trayectorias previamente optimizadas. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de control de bajo nivel cuyo objetivo es minimizar el tiempo que tarda un robot MicroDuck simulado en recorrer una distancia fija.

El modelo es una nueva entrada de la versión v13 sin cambios en la red: según la model card, se reutilizan el grafo, la red de respaldo y todos los tensores, y solo se reconstruyen las tablas de observación y acción (`L_obs` y `L_act`) con 1317 filas derivadas de cinco secuencias. El resultado declarado es un tiempo medio de 4.757 s sobre las cinco semillas oficiales, con las cinco ejecuciones finalizadas, medido con el scorer propio de la Arena en una máquina x86-64.

Su relevancia es acotada y muy específica: sirve como referencia de rendimiento dentro de la Arena y como ejemplo de optimización de trayectorias mediante CMA-ES separable y búsqueda coordenada por articulación. La propia model card advierte de que el artefacto es solo para simulación, no debe cargarse en un robot físico y su ventaja sobre otros participantes es de milisegundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de control con tablas de búsqueda (lookup) de observación y acción sobre una red de respaldo (linaje lphatnguyen v3) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | No declarada como conjunto; Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Tamaño del repositorio | 0.0 GB (según Hugging Face) |
| Fecha de creación | 2026-12-07 |

## Arquitectura y entrenamiento

El artefacto no entrena una red neuronal desde cero. Sobre el grafo de la versión v13 (que a su vez hereda el layout de observación de a1rb4Ck y una red de respaldo de lphatnguyen v3) se sustituyen únicamente las tablas `L_obs` y `L_act`, que actúan como memoria de trayectorias: para las observaciones registradas se recupera la acción correspondiente y, fuera de esos casos, se delega en la red de respaldo. La model card indica que el grafo, la red de respaldo y el resto de tensores permanecen sin cambios.

La generación de las nuevas filas se realizó con CMA-ES separable sobre las últimas filas, una búsqueda coordenada por articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un kick de un ulp y se repulen. Cada candidato se reprodujo en el runner de la Arena. El proceso consumió varias horas en una máquina x86-64 de 32 núcleos. El resultado son 1317 filas de lookup nuevas; no se documenta ningún proceso de RLHF, DPO ni ajuste con datos a gran escala, porque el paradigma es distinto.

## Capacidades

- Control de locomoción de un robot MicroDuck simulado en la tarea Sock Heist de 6 metros.
- Reproducción determinista de cinco trayectorias optimizadas (semillas 1 a 5) sobre física MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64.
- Recuperación por lookup de acciones a partir de observaciones registradas, con red de respaldo para observaciones fuera de muestra.
- Ejecución en el scorer oficial de la Microduck Arena con un tiempo medio declarado de 4.757 s.
- No soporta tool calling, function calling, agentes, razonamiento multietapa, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No apto para transferencia a hardware físico según la propia model card.

## Casos de uso

- Referencia de rendimiento en la Microduck Arena: sirve para comparar el tiempo de recorrido de 6 m frente a otras entradas como sock-ca3-n19b (4.758 s), gin-sock-c19 (4.759 s) o composite v13 (4.760 s), usando el scorer oficial.
- Reproducción de experimentos de optimización de trayectorias: al ser determinista en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy, permite replicar los resultados y auditar las diferencias por semilla.
- Estudio de métodos de búsqueda: las secuencias documentan el uso de CMA-ES separable, búsqueda coordenada por articulación y repulido de ramas de contacto, útiles como base para investigar optimización de políticas de control.
- Punto de partida para participantes de la Arena: las filas de lookup y las trayectorias publicadas pueden reutilizarse para pulir las colas y mejorar los tiempos, como reconoce el propio autor.
- Análisis de sensibilidad numérica: dos semillas cruzan su tick con márgenes de 0.0014 y 0.0003 de paso de 5 ms, lo que permite estudiar cómo el redondeo de la CPU afecta a la reproducibilidad.
- Docencia sobre simulación robótica: ilustra el flujo completo de una entrada en una competición de simulación, desde la optimización hasta la validación con el scorer oficial, sin necesidad de hardware.

## Benchmarks y rendimiento

Los datos disponibles son los tiempos por semilla declarados por el autor con el scorer de la Arena en x86-64:

| Semilla | Composite v13 (s) | v14ac (s) | Cruce exacto v14ac (pasos) |
|---|---|---|---|
| 1 | 4.615 | 4.610 | 921.967 |
| 2 | 5.070 | 5.065 | 1012.999 |
| 3 | 4.650 | 4.650 | 929.551 |
| 4 | 4.675 | 4.675 | 934.728 |
| 5 | 4.790 | 4.785 | 957.000 |
| Media | 4.760 | 4.757 | no disponible |

Comparación con otras entradas de la misma competición, según la model card: jrubiosainz `sock-ca3-n19b` 4.758 s, GinDuck `gin-sock-c19` 4.759 s, composite v13 4.760 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un grafo ONNX con tablas de lookup, por lo que la inferencia es en CPU.
- GPU recomendadas: no aplica; la model card describe ejecución en CPU x86-64 con onnxruntime.
- Cabe en cualquier CPU de consumo: el autor cita una máquina x86-64 de 32 núcleos para el proceso de optimización, no para la inferencia.
- Opciones de despliegue: onnxruntime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, versiones fijadas por la Arena; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es el tiempo de recorrido de la tarea (4.757 s de media), no la latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Semillas finalizadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14ac | Política de control ONNX con lookup | 4.757 | 5/5 | No declarada (Apache-2.0 parcial) | Hugging Face |
| jrubiosainz/microduck-sock-counter-s1s5 | Entrada de la Arena | 4.758 | no disponible | No declarada | Hugging Face |
| GinDuck/gin-sock-c19 | Entrada de la Arena | 4.759 | no disponible | No declarada | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | Política de control ONNX con lookup | 4.760 | 5/5 | No declarada | Hugging Face |
| lphatnguyen/microduck-sock-heist-6m-v5 | Trayectorias base y red de respaldo | no disponible | no disponible | No declarada | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste a las semillas oficiales: fuera de las cinco semillas, el archivo se comporta como la red de respaldo de lphatnguyen v3 y solo las cinco trayectorias registradas son rápidas.
- Reproducibilidad frágil: los replays son deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otra CPU puede romperlos y dos semillas cruzan su tick con márgenes de 0.0014 y 0.0003 pasos. En Mac los números difieren y el lookup puede fallar.
- Ventaja mínima: la mejora sobre v13 es de 3 ms de media; cualquier participante que tome las filas y pula las colas puede igualarla o superarla.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servomotores reales; la model card prohíbe cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; solo las partes que portan esa licencia (layout del grafo y mecanismo de lookup de a1rb4Ck) la conservan, y las contribuciones de otros autores no se relicencian.
- Riesgo de disputa: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Sin idiomas, sesgos ni alucinación aplicables: al no ser un modelo de lenguaje, esas categorías no son pertinentes, pero tampoco ofrece garantías de generalización fuera del entorno simulado.
- Asistencia de IA: el autor declara que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ac
- Modelo base v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii, sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen, sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen, v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- jrubiosainz, sock-sock-counter-s1s5: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- a1rb4Ck, microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
