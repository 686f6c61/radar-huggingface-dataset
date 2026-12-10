# rumezhak/microduck-sock-heist-composite-v14al

## Resumen

Microduck-sock-heist-composite-v14al es una política de control robótico en formato ONNX desarrollada por el usuario rumezhak para la competición Sock Heist de 6 metros de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. No se trata de un modelo de lenguaje: es una política de control que genera secuencias de acciones articulares para un robot cuadrúpedo MicroDuck simulado, con el objetivo de recorrer la mayor distancia posible en el menor tiempo. El modelo logra un tiempo medio de 4,757 segundos sobre los cinco seeds oficiales, con las cinco ejecuciones completadas.

Técnicamente, el artefacto es una reentrada sin cambios del modelo composite v13 bajo un nombre nuevo: la red, las filas de búsqueda (lookup) y las secuencias son idénticas, salvo las tablas `L_obs` y `L_act` reconstruidas con 1317 filas nuevas. La arquitectura combina un grafo ONNX con un mecanismo de lookup de observaciones y una red de respaldo (fallback) heredada de lphatnguyen/microduck-sock-heist-6m-v3. El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición in-sample, sin licencia clara y explícitamente no apto para un robot físico. Sirve como ejemplo de optimización de trayectorias mediante CMA-ES separable y búsqueda por coordenadas sobre un simulador con física fijada (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1), pero no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con lookup de observaciones y red de respaldo (fallback); política de control robótico |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible como repositorio completo; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La política se compone de un grafo ONNX que integra un mecanismo de lookup de observaciones (tablas `L_obs` y `L_act`) y una red de respaldo. El grafo, la red de respaldo y el mecanismo de lookup son los del composite v13; la única diferencia en v14al son las 1317 filas de lookup nuevas registradas a partir de las cinco secuencias. Las claves del lookup no incluyen el comando, por lo que la puntuación es idéntica en cualquier comando y la Arena la evalúa a 0,20 m/s.

El entrenamiento no es un entrenamiento neuronal convencional: las secuencias se optimizan mediante CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un kick de un ulp y se repulen. El proceso requirió varias horas en una máquina x86-64 de 32 núcleos, con cada candidato reproducido en el runner de la Arena. Las secuencias de v13 continúan las trayectorias de lphatnguyen (seeds 1 a 4) y de HlibPlakhtii (seed 5).

## Capacidades

- Generación de secuencias de acciones articulares para un robot cuadrúpedo MicroDuck simulado en la tarea Sock Heist de 6 metros.
- Ejecución determinista en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- Completado de los cinco seeds oficiales (5/5) con un tiempo medio de 4,757 s.
- Lookup de observaciones con 1317 filas registradas de las cinco secuencias.
- Red de respaldo para observaciones fuera de las cinco trayectorias registradas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Competición en la Microduck Arena: el modelo se carga en el runner de la Arena para la prueba Sock Heist de 6 m y compite por el mejor tiempo medio sobre los cinco seeds oficiales.
- Reproducción de resultados en simulación: sirve para verificar tiempos de cruce exactos (por ejemplo, 921,967 pasos de física en el seed 1) en una máquina x86-64 con las versiones de software fijadas.
- Estudio de optimización de trayectorias: las secuencias y el método (CMA-ES separable más búsqueda por coordenadas) pueden analizarse como referencia para técnicas de búsqueda sobre historial de contacto.
- Benchmarking de infraestructura de simulación: permite comprobar la reproducibilidad de la física de la Arena en distintos entornos x86-64.
- Análisis de sensibilidad numérica: los seeds 2 y 5 cruzan su tick con márgenes de 0,0014 y 0,0003 de un paso de 5 ms, lo que resulta útil para estudiar el impacto del redondeo en simuladores.
- Docencia sobre artefactos in-sample: ejemplifica los riesgos de sobreajuste a seeds concretos y la diferencia entre rendimiento registrado y generalización.
- No es adecuado para control de un robot físico: las acciones registradas están muy fuera de lo que se pediría a servomotores reales.

## Benchmarks y rendimiento

Los únicos datos disponibles son los tiempos de la propia Arena sobre los cinco seeds oficiales, comparados con el composite v13 del mismo autor:

| Seed | Composite v13 (s) | v14al (s) | Cruce exacto v14al (pasos) |
|---|---|---|---|
| 1 | 4,615 | 4,610 | 921,967 |
| 2 | 5,070 | 5,065 | 1.012,999 |
| 3 | 4,650 | 4,650 | 929,551 |
| 4 | 4,675 | 4,675 | 934,728 |
| 5 | 4,790 | 4,785 | 957,000 |
| Media | 4,760 | 4,757 | — |

Comparación con otras entradas públicas citadas en la model card: 4,758 s para sock-ca3-n19b de jrubiosainz, 4,759 s para gin-sock-c19 de GinDuck y 4,760 s para el composite v13. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; la model card indica ejecución en CPU x86-64 con onnxruntime.
- ¿Cabe en GPU de consumo? No aplica; el artefacto está pensado para CPU.
- Opciones de despliegue: onnxruntime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, versiones fijadas por la Arena; el runner de la Microduck Arena es el entorno de referencia.
- Latencia y throughput: no disponibles; el autor reporta varias horas de búsqueda en una máquina de 32 núcleos, pero no tiempos de inferencia.
- Reproducibilidad: los replays son deterministas en x86-64 con las versiones fijadas; una Mac da números ligeramente distintos y su lookup puede fallar.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (s) | Seeds completados | Licencia | Formato |
|---|---|---|---|---|---|
| microduck-sock-heist-composite-v14al | rumezhak | 4,757 | 5/5 | no disponible (parcial Apache-2.0) | ONNX |
| sock-ca3-n19b | jrubiosainz | 4,758 | no disponible | no disponible | no disponible |
| gin-sock-c19 | GinDuck | 4,759 | no disponible | no disponible | no disponible |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 | 5/5 | no disponible (parcial Apache-2.0) | ONNX |

## Limitaciones y advertencias

- In-sample: fuera de los cinco seeds oficiales, el archivo es la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Replays deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro CPU puede romper un replay porque dos seeds están a menos de 0,0014 pasos de un tick.
- El margen de milisegundos es frágil: cualquiera que tome estas filas y pula las colas puede igualarlo o superarlo.
- No apto para un robot físico: las acciones registradas están muy fuera de lo que se pediría a servomotores reales; no cargar en un MicroDuck real.
- Licencia ambigua: el repositorio completo no está etiquetado como Apache-2.0; solo las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck) tienen esa licencia, y las partes de HlibPlakhtii, jrubiosainz, lphatnguyen y las entradas propias anteriores no declaran licencia.
- Riesgo de objeción de autoría: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de la entrada; si alguno objeta, la entrada se retirará.
- Sin datos de sesgos, alucinación o idioma: no aplica al no ser un modelo de lenguaje, pero tampoco hay información sobre robustez fuera de la simulación.
- Asistencia de IA: el autor indica que un asistente de IA ayudó con algunos experimentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14al
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/microduck-sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/microduck-sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/microduck-sock-heist-6m-v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- jrubiosainz/microduck-sock-counter-s1s5: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- a1rb4Ck/microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
