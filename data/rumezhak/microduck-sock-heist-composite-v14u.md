# rumezhak/microduck-sock-heist-composite-v14u

## Resumen

microduck-sock-heist-composite-v14u es una política de control para robótica simulada, publicada por el usuario rumezhak en Hugging Face, que resuelve la prueba de 6 metros denominada Sock Heist dentro del entorno Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un grafo ONNX con una red neuronal de respaldo y tablas de búsqueda (lookup) que reproducen trayectorias articulares optimizadas para conseguir el mejor tiempo de recorrido en el simulador.

El modelo es una reentrada sin cambios de la versión v13 bajo un nombre nuevo, con las mismas redes y secuencias, y solo se diferencian las filas de las tablas de observación y acción. Registra una media de 4,757 segundos sobre las cinco semillas oficiales, con las cinco pruebas finalizadas, lo que lo sitúa en el primer puesto del marcador de la Arena por delante de propuestas como sock-ca3-n19b (4,758 s), gin-sock-c19 (4,759 s) y su propio predecesor composite v13 (4,760 s).

La relevancia es acotada y muy específica: se trata de un artefacto de optimización numérica para un benchmark de robótica simulada, con licencia ambigua y sin validez fuera del simulador. Su interés práctico reside en la metodología de búsqueda (CMA-ES separable, búsqueda por coordenadas y exploración de ramas de historial de contacto) y en la documentación explícita de sus limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de búsqueda de observación y acción |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible como repositorio; Apache-2.0 solo en las partes que la declaran (disposición del grafo y mecanismo de lookup de a1rb4Ck) |
| Formato de pesos | ONNX |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Librería | microduck |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La política combina un grafo ONNX que define el flujo de inferencia con una red neuronal de respaldo heredada de lphatnguyen/microduck-sock-heist-6m-v3 y un mecanismo de lookup que mapea observaciones a acciones registradas. Las claves del lookup no incluyen el comando, por lo que la puntuación es idéntica en cualquier comando y la Arena la evalúa a 0,20 m/s. Respecto a v13 solo cambian las tablas L_obs y L_act, reconstruidas con 1317 filas nuevas, y los metadatos de aviso de modificación; el grafo, la red de respaldo y el resto de tensores permanecen intactos.

El entrenamiento no es un entrenamiento neuronal convencional: las secuencias se obtienen mediante CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un estímulo de un ulp y se repulen durante varias horas en una máquina x86-64 de 32 núcleos, con cada candidato reproducido en el runner de la Arena. Las trayectorias iniciales proceden de lphatnguyen/sock-heist-6m-v5 para las semillas 1 a 4 y de HlibPlakhtii/nov17-v3 para la semilla 5.

## Capacidades

- Ejecución de la prueba Sock Heist de 6 metros en el simulador Microduck Arena con las cinco semillas oficiales completadas.
- Reproducción determinista de trayectorias en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- Inferencia mediante lookup de observación a acción con red neuronal de respaldo para observaciones no registradas.
- Optimización de tiempos de cruce a resolución de tick (5 ms), con márgenes registrados de hasta 0,0003 de paso en la semilla 5.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Benchmark de optimización de políticas: sirve como referencia de tiempo a batir en la prueba Sock Heist de la Microduck Arena para comparar métodos de búsqueda de trayectorias.
- Estudio de metodologías de búsqueda: las secuencias y el proceso documentado (CMA-ES separable, búsqueda por coordenadas, ramas de contacto) permiten reproducir y analizar la técnica en un entorno controlado.
- Docencia sobre evaluación en simulación: ilustra cómo se puntúa una política con el scorer oficial de la Arena y cómo se interpretan los tiempos por semilla y los cruces exactos en pasos de física.
- Investigación sobre sensibilidad numérica: los márgenes de 0,0014 y 0,0003 de paso permiten estudiar cómo el redondeo de la CPU afecta a la reproducibilidad de una política.
- Análisis de linaje y atribución de artefactos: el repositorio documenta créditos, avisos de modificación y estado de licencias, útil como caso práctico de gobernanza en modelos derivados.
- Verificación de pipelines de inferencia ONNX: permite validar configuraciones de onnxruntime y versiones de dependencias frente a resultados publicados.
- No es adecuado para control de robots físicos ni para tareas fuera del simulador.

## Benchmarks y rendimiento

| Semilla | composite v13 (s) | v14u (s) | Cruce exacto v14u (pasos) |
|---|---|---|---|
| 1 | 4,615 | 4,610 | 921,967 |
| 2 | 5,070 | 5,065 | 1012,999 |
| 3 | 4,650 | 4,650 | 929,551 |
| 4 | 4,675 | 4,675 | 934,728 |
| 5 | 4,790 | 4,785 | 957,000 |
| Media | 4,760 | 4,757 | no disponible |

Comparación con otras entradas de la Arena según la model card: sock-ca3-n19b de jrubiosainz 4,758 s; gin-sock-c19 de GinDuck 4,759 s; composite v13 de rumezhak 4,760 s. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU x86-64; el autor reporta resultados en una máquina de 32 núcleos y dependencias fijadas (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1).
- No se especifican requisitos de VRAM ni de GPU; el formato ONNX permite ejecución en CPU.
- No hay datos publicados sobre idoneidad en GPU de consumo, latencia ni throughput.
- Opciones de despliegue: el runner de la Microduck Arena y el runtime de la librería microduck; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Advertencia del autor: en Mac los números difieren ligeramente y el lookup puede fallar; solo la física x86 del Space decide.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (s) | Semillas completadas | Formato | Licencia |
|---|---|---|---|---|---|
| composite v14u | rumezhak | 4,757 | 5/5 | ONNX | no disponible (parcial Apache-2.0) |
| sock-ca3-n19b | jrubiosainz | 4,758 | no disponible | no disponible | no disponible |
| gin-sock-c19 | GinDuck | 4,759 | no disponible | no disponible | no disponible |
| composite v13 | rumezhak | 4,760 | 5/5 | ONNX | no disponible |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Reproducibilidad frágil: depende de x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU puede romper una repetición, y dos semillas quedan a 0,0014 pasos de un tick.
- Ventaja mínima: milisegundos de diferencia pueden igualarse o superarse fácilmente puliendo las colas de las trayectorias.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias fuentes declaran ausencia de licencia y sus partes no se relicencian.
- Riesgo de atribución: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de la entrada y ofrece retirarla si algún autor objeta.
- No apto para robot físico: las acciones registradas exceden lo que se pediría a servomotores reales; no debe cargarse en un MicroDuck real.
- Sin datos sobre sesgos, alucinación o cobertura idiomática, por no ser un modelo de lenguaje.
- El autor indica que un asistente de IA colaboró en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14u
- Modelo base composite v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/microduck-sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/microduck-sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/microduck-sock-heist-6m-v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- jrubiosainz/microduck-sock-counter-s1s5: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- a1rb4Ck/microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
