# rumezhak/microduck-sock-heist-composite-v14au

## Resumen

`microduck-sock-heist-composite-v14au` es una política de control para robótica simulada publicada por el usuario rumezhak en Hugging Face, etiquetada como `robotics`, `onnx` y `microduck-arena`. No es un modelo de lenguaje: se trata de un artefacto de inferencia (grafo ONNX más tablas de búsqueda) que resuelve la tarea "Sock Heist" de 6 metros en la Microduck Arena, un entorno de simulación mantenido por Pollen Robotics para el robot cuadrúpedo MicroDuck. El modelo base declarado es `rumezhak/microduck-sock-heist-composite-v13`, del que esta versión es un fine-tune.

La contribución concreta de esta versión es marginal y así lo declara el propio autor: es una reentrada sin cambios estructurales de v14, con las mismas redes, filas de búsqueda y secuencias. La mejora respecto a v13 es de 3 milisegundos en la media de cinco semillas oficiales (4.760 s a 4.757 s), lo que sitúa al modelo en primer puesto por delante de `sock-ca3-n19b` (4.758 s), `gin-sock-c19` (4.759 s) y el propio v13 (4.760 s).

Es relevante únicamente como pieza de un ranking competitivo de la Arena y como ejemplo de optimización de trayectorias mediante búsqueda numérica (CMA-ES separable, búsqueda por coordenadas y exploración de ramas de historial de contacto). El repositorio pesa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de búsqueda (`L_obs` y `L_act`) para observación y acción |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos de simulación de 5 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Mixta: Apache-2.0 solo para el diseño de grafo y mecanismo de búsqueda de observación de `a1rb4Ck/microduck-heist@94cd2cfe`; el repositorio en su conjunto no está etiquetado como Apache-2.0 |
| Formato de pesos | ONNX (grafo) más tablas de búsqueda; librería `microduck` |
| Tarea | Sock Heist 6 m en Microduck Arena (simulación) |
| Modelo base | `rumezhak/microduck-sock-heist-composite-v13` |
| Filas de búsqueda | 1317 filas registradas de las cinco secuencias |
| Entorno de ejecución | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 sobre x86-64 |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

La política combina un grafo ONNX con una red neuronal de respaldo heredada de `lphatnguyen/microduck-sock-heist-6m-v3` y un mecanismo de búsqueda en tablas (`L_obs`, `L_act`) que mapea observaciones a acciones previamente registradas. Fuera de las cinco semillas oficiales, el sistema recurre a esa red de respaldo, de modo que el comportamiento rápido solo se manifiesta en las trayectorias memorizadas. Respecto a v13, solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas) y los metadatos de aviso de modificación; el grafo, la red de respaldo y el resto de tensores permanecen idénticos.

El "entrenamiento" no es un entrenamiento neuronal convencional: las secuencias continúan las de v13 mediante CMA-ES separable sobre las últimas filas, búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un estímulo de un ulp y se repulen posteriormente. El proceso consumió varias horas en una máquina x86-64 de 32 núcleos, con reproducción de cada candidato en el runner de la Arena. Las semillas 1, 2 y 5 mejoran un tick (5 ms) respecto a v13; las semillas 3 y 4 ganan cantidades sub-tick. Los márgenes de las semillas 2 y 5 son de 0.0014 y 0.0003 de paso de 5 ms, extremadamente ajustados.

## Capacidades

- Control locomotor de un robot cuadrúpedo simulado para completar la tarea Sock Heist de 6 m en la Microduck Arena.
- Ejecución determinista de cinco trayectorias registradas (semillas 1 a 5) bajo el stack fijado por la Arena.
- Recurrencia a una red de respaldo cuando la observación no coincide con ninguna fila de búsqueda.
- Puntuación estable en todos los comandos: las claves de búsqueda no incluyen el comando, por lo que la Arena la evalúa a 0.20 m/s.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Participación en el ranking de la Microduck Arena: el artefacto se sube tal cual y compite en la tarea Sock Heist 6 m, donde su media de 4.757 s le otorga la primera posición entre las entradas publicadas.
- Referencia de línea base para investigación en optimización de trayectorias: sirve para comparar el efecto de CMA-ES separable y la búsqueda por coordenadas frente a otras estrategias de ajuste de políticas.
- Estudio de robustez numérica en simulación: las semillas 2 y 5, con márgenes de 0.0014 y 0.0003 pasos, permiten analizar la sensibilidad de los resultados al redondeo de CPU y a la versión de MuJoCo.
- Reproducción de experimentos de contacto: las ramas de historial de contacto y el estímulo de un ulp documentados en la model card ofrecen un caso concreto para estudiar la propagación de perturbaciones mínimas.
- Docencia sobre artefactos ONNX en robótica: el repositorio ilustra el empaquetado de un grafo ONNX con tablas de búsqueda y metadatos de modificación bajo la sección 4(b) de Apache-2.0.
- Auditoría de licencias en modelos derivados: el caso muestra cómo se compone un artefacto a partir de contribuciones sin licencia declarada y qué partes conservan Apache-2.0.

## Benchmarks y rendimiento

Resultados por semilla en la Microduck Arena (tiempo en segundos; entre paréntesis, el tiempo de cruce exacto en pasos de física, con tick de 5 ms):

| Semilla | Composite v13 | Este modelo |
|---|---|---|
| 1 | 4.615 (922.022) | 4.610 (921.967) |
| 2 | 5.070 (1013.925) | 5.065 (1012.999) |
| 3 | 4.650 (929.788) | 4.650 (929.551) |
| 4 | 4.675 (934.795) | 4.675 (934.728) |
| 5 | 4.790 (957.102) | 4.785 (957.000) |
| Media | 4.760 | 4.757 |

Comparación con entradas de la Arena en las cinco semillas oficiales:

| Modelo | Media (s) |
|---|---|
| `rumezhak/microduck-sock-heist-composite-v14au` | 4.757 |
| `jrubiosainz/sock-ca3-n19b` | 4.758 |
| `GinDuck/gin-sock-c19` | 4.759 |
| `rumezhak/microduck-sock-heist-composite-v13` | 4.760 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible, ni aplican a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un grafo ONNX con tablas de búsqueda de tamaño reducido y se ejecuta en CPU.
- GPU recomendadas: no aplica; la evaluación se realizó en x86-64 con onnxruntime 1.24.4 sobre CPU.
- Cabe en hardware de consumo: sí, al tratarse de un artefacto de inferencia pequeño (repo de 0.0 GB); no se especifican requisitos mínimos.
- Opciones de despliegue: runner de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tiempo relevante es el de la tarea (4.757 s de media), no el de inferencia por paso.
- Máquina de referencia del autor: x86-64 de 32 núcleos para la fase de búsqueda.

## Comparativa con modelos similares

| Modelo | Tarea | Media (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v14au` | Sock Heist 6 m | 4.757 | Mixta (Apache-2.0 parcial) | Hugging Face |
| `jrubiosainz/sock-ca3-n19b` | Sock Heist 6 m | 4.758 | no disponible | Hugging Face |
| `GinDuck/gin-sock-c19` | Sock Heist 6 m | 4.759 | no disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v13` | Sock Heist 6 m | 4.760 | Mixta (Apache-2.0 parcial) | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las reproducciones solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romper alguna semilla, y en Mac los números difieren y la búsqueda puede fallar.
- Márgenes ínfimos: las semillas 2 y 5 cruzan su tick por 0.0014 y 0.0003 de paso, por lo que la ventaja es fácilmente superable.
- No apto para robot real: las acciones registradas quedan muy fuera de lo que se pediría a servomotores físicos; no debe cargarse en un MicroDuck físico.
- Licencia incompleta: varios componentes de origen (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5`) no declaran licencia y no se relicencian aquí; Apache-2.0 cubre solo el diseño de grafo y el mecanismo de búsqueda de observación de `a1rb4Ck`.
- Falta de consentimiento de los autores previos: el autor declara no haber consultado a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck, y ofrece retirar la entrada si alguno objeta.
- Sin datos de sesgo, alucinación ni cobertura idiomática: no aplican a este artefacto, pero tampoco se documentan métricas de robustez fuera del simulador.
- Asistencia de IA declarada en parte de los experimentos, lo que conviene tener en cuenta al auditar la reproducibilidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14au
- Modelo base v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida, semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida, semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Diseño de grafo y mecanismo de búsqueda de observación: https://huggingface.co/a1rb4Ck/microduck-heist
- Entrada competidora `sock-ca3-n19b`: https://huggingface.co/jrubiosainz/sock-ca3-n19b
- Entrada competidora `gin-sock-c19`: https://huggingface.co/GinDuck/gin-sock-c19
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
