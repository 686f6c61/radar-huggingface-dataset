# rumezhak/microduck-sock-heist-composite-v14aw

## Resumen

`rumezhak/microduck-sock-heist-composite-v14aw` es una política de control para robótica de simulación, publicada por el usuario rumezhak en Hugging Face y diseñada específicamente para la prueba "6 m Sock Heist" de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un grafo ONNX de una política de control por aprendizaje por refuerzo y búsqueda de trayectorias que compite en un entorno simulado de MuJoCo, y su pipeline declarado es `robotics`.

El modelo es una reentrada de la versión v13 bajo un nombre nuevo: el grafo, la red de respaldo y el mecanismo de lookup son idénticos a los de v13, y solo cambian las tablas de lookup `L_obs` y `L_act` (1317 filas nuevas) más el metadato `modification_notice`. Su rendimiento declarado es de 4.757 s de media en las cinco semillas oficiales (5/5 completadas), frente a 4.760 s de v13.

Su relevancia es acotada pero clara dentro de la comunidad de la Microduck Arena: documenta con precisión quirúrgica cómo se optimizan trayectorias mediante CMA-ES separable, búsqueda coordenada por articulación y búsqueda sobre ramas de historial de contacto, y advierte explícitamente de que es un artefacto in-sample, determinista en x86-64 y no apto para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red de respaldo (basada en `lphatnguyen/microduck-sock-heist-6m-v3`) y tablas de lookup de observación/acción (`L_obs`, `L_act`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantización declarada) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Mixta y no unitaria: Apache-2.0 solo para las partes que lo declaran (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`); el repositorio en su conjunto no se etiqueta Apache-2.0. Varias dependencias declaran "no licence" |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |
| Modelo base | `rumezhak/microduck-sock-heist-composite-v13` (relación: finetune) |
| Pipeline | robotics |
| Fecha de creacion | 2026-12-16 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX que combina una red neuronal de respaldo (la de `lphatnguyen/microduck-sock-heist-6m-v3`) con un mecanismo de lookup de observaciones y acciones. El layout del grafo y el mecanismo de lookup provienen de `a1rb4Ck/microduck-heist@94cd2cfe`; las tablas `L_obs` y `L_act` son las únicas modificaciones respecto a v13, con 1317 filas registradas a partir de las cinco trayectorias. La red de respaldo solo se activa fuera de las cinco semillas oficiales.

El entrenamiento no es un finetune clásico de pesos: las trayectorias se optimizan mediante CMA-ES separable sobre las últimas filas, una búsqueda coordenada de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de una patada de un ulp y se repulen. El proceso consumió varias horas en una máquina x86-64 de 32 núcleos, con cada candidato reproducido en el runner de la Arena. Las secuencias continúan las de v13, que a su vez partían de las trayectorias de `lphatnguyen/sock-heist-6m-v5` (semillas 1 a 4) y de `HlibPlakhtii/nov17-v3` (semilla 5). Los márgenes de mejora son sub-tick: la semilla 2 cruza su tick por 0.0014 de un paso de 5 ms y la semilla 5 por 0.0003.

## Capacidades

- Control robótico en simulación para la tarea "6 m Sock Heist" de la Microduck Arena (recorrido de 6 m).
- Ejecución determinista en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- Reproducción de cinco trayectorias optimizadas (semillas 1 a 5) con tiempos de cruce registrados: 4.610 s (921.967 pasos), 5.065 s (1012.999), 4.650 s (929.551), 4.675 s (934.728) y 4.785 s (957.000).
- Puntuación idéntica en todos los comandos (las claves de lookup no incluyen el comando); la Arena lo puntúa a 0.20 m/s.
- Red de respaldo para observaciones fuera de las cinco semillas oficiales (la red v3 de lphatnguyen).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Benchmark de control en la Microduck Arena: el modelo sirve como entrada de referencia para medir tiempos de cruce en la prueba de 6 m y comparar contra `sock-ca3-n19b`, `gin-sock-c19` y composite v13.
- Estudio de optimización de trayectorias: las secuencias y el método (CMA-ES separable, búsqueda coordenada por articulación, búsqueda sobre ramas de historial de contacto) son reproducibles y sirven para investigar cómo se pulen políticas de control en simulación.
- Reproducción de experimentos de física: con las versiones fijadas de MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64, las cinco trayectorias se reproducen de forma determinista y permiten validar pipelines de evaluación.
- Análisis de sensibilidad numérica: los márgenes sub-tick (0.0014 y 0.0003 de un paso de 5 ms) permiten estudiar cómo el redondeo de CPU afecta a la reproducibilidad de políticas de control.
- Docencia sobre artefactos in-sample: el modelo ilustra el riesgo de sobreajuste a semillas concretas y la diferencia entre generalización y memorización de trayectorias.
- Referencia de licenciamiento mixto en artefactos derivados: el repositorio documenta en `NOTICE` y `LICENSE-apache-2.0.txt` cómo se combinan partes con y sin licencia, útil como caso práctico de cumplimiento de la sección 4(b) de Apache-2.0.

## Benchmarks y rendimiento

Resultados declarados por el autor en las cinco semillas oficiales de la Microduck Arena (tiempo de cruce en segundos; entre paréntesis, tiempo exacto en pasos de física, con tick de 5 ms):

| seed | composite v13 | este archivo (v14aw) |
|---|---|---|
| 1 | 4.615 (922.022) | 4.610 (921.967) |
| 2 | 5.070 (1013.925) | 5.065 (1012.999) |
| 3 | 4.650 (929.788) | 4.650 (929.551) |
| 4 | 4.675 (934.795) | 4.675 (934.728) |
| 5 | 4.790 (957.102) | 4.785 (957.000) |
| media | 4.760 | 4.757 |

Comparación con otras entradas de la Arena (media en segundos): 4.757 s para este archivo, 4.758 s para `sock-ca3-n19b` de jrubiosainz, 4.759 s para `gin-sock-c19` de GinDuck y 4.760 s para composite v13. La puntuación es la misma en todos los comandos y la Arena la evalúa a 0.20 m/s. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0.0 GB de tamaño, por lo que el artefacto es muy pequeño y cabe en CPU.
- GPU recomendadas: no aplica; la evaluación oficial se ejecuta en CPU x86-64 con onnxruntime 1.24.4.
- Cabe en consumer GPU: sí, aunque el entorno de referencia es CPU; no se especifican requisitos de GPU.
- Opciones de despliegue: onnxruntime (versión fijada 1.24.4), MuJoCo 3.10.0 y numpy 2.4.1 en x86-64; el runner de la Microduck Arena.
- Latencia y throughput: no disponibles; el rendimiento relevante es el tiempo de cruce de la tarea (4.757 s de media en cinco semillas).
- Nota de reproducibilidad: en Mac los números varían ligeramente y el lookup puede fallar; solo la física x86 del Space decide.

## Comparativa con modelos similares

| Modelo | Autor | Media (s) | Semillas completadas | Licencia | Notas |
|---|---|---|---|---|---|
| microduck-sock-heist-composite-v14aw | rumezhak | 4.757 | 5/5 | Mixta (Apache-2.0 parcial) | Reentrada de v13 con tablas de lookup nuevas |
| microduck-sock-heist-composite-v13 | rumezhak | 4.760 | 5/5 | Mixta (Apache-2.0 parcial) | Modelo base de v14aw |
| sock-ca3-n19b | jrubiosainz | 4.758 | no disponible | no disponible | Entrada de la Arena |
| gin-sock-c19 | GinDuck | 4.759 | no disponible | no disponible | Entrada de la Arena |
| microduck-sock-heist-6m-v5 | lphatnguyen | no disponible | no disponible | no disponible | Trayectorias de partida de semillas 1 a 4 |
| microduck-sock-heist-nov18-v5 | HlibPlakhtii | no disponible | no disponible | no disponible | Trayectoria de partida de la semilla 5 |

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales, el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las reproducciones son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU puede romper una réplica (dos semillas están a menos de 0.0014 pasos de un tick) y en Mac los números varían.
- Ventaja marginal: pocos milisegundos de ventaja son irrelevantes y cualquiera que tome estas filas y pula las colas puede igualarlas o superarlas.
- No apto para robot físico: las acciones registradas quedan muy fuera de lo que se pediría a servos reales; no cargar en un MicroDuck físico.
- Licencia ambigua: el repositorio en su conjunto no está etiquetado Apache-2.0; varias dependencias (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas previas del autor) declaran "no licence" y sus partes no se relicencian.
- Riesgo de retirada: el autor no pidió permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Sin datos de sesgo, alucinación, idioma ni contexto: no aplican a este tipo de artefacto.
- Uso de asistente de IA: el autor declara que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14aw
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida (semillas 1 a 4): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida (semilla 5): https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup: https://huggingface.co/a1rb4Ck/microduck-heist (commit 94cd2cfe)
- Pollen Robotics: https://huggingface.co/pollen-robotics
- jrubiosainz: https://huggingface.co/jrubiosainz
- juicenv: https://huggingface.co/juicenv
