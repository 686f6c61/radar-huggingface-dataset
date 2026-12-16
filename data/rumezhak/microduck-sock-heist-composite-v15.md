# rumezhak/microduck-sock-heist-composite-v15

## Resumen

`rumezhak/microduck-sock-heist-composite-v15` es una entrada para la prueba de 6 metros "Sock Heist" de la Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics en Hugging Face Spaces. No es un modelo de lenguaje ni una red neuronal entrenada de forma convencional: es un artefacto compuesto por un grafo de inferencia ONNX, una red de respaldo (fallback) y un mecanismo de búsqueda por vecino más cercano sobre 1316 filas de observaciones y acciones grabadas.

El autor, `rumezhak`, lo describe explícitamente como un "remix" que no añade nada nuevo: combina sus propias cuatro semillas del modelo `composite-v14` con la secuencia de la semilla 5 publicada por `jrubiosainz/microduck-sock-heist-ca3-d13s5`, obteniendo una media de 4.753 s con 5 de 5 ejecuciones completadas, idéntica a la del líder actual del ranking. Su relevancia es acotada: sirve como ejemplo de ingeniería de "replay" determinista en un benchmark de simulación y como caso de estudio de linaje de merges y atribución de autoría en el ecosistema de la Arena.

El modelo declara la librería `microduck`, pipeline `robotics`, formato ONNX y una licencia mixta y ambigua: Apache-2.0 solo para el diseño de grafo y el mecanismo de búsqueda heredados de `a1rb4Ck/microduck-heist`, mientras que el repositorio en su conjunto no está etiquetado como Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de inferencia ONNX con tabla de búsqueda por vecino más cercano (`L_obs`, `L_act`) y red de respaldo (fallback) de `lphatnguyen` v3 |
| Parametros totales | No disponible (no es un modelo de parametros en el sentido habitual; el artefacto tiene 1316 filas almacenadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; 61 entradas por paso, 48 de ellas observación grabada) |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no aplica; salida de acciones de control) |
| Licencia | Mixta: Apache-2.0 solo para el layout de grafo y el mecanismo de búsqueda de `a1rb4Ck/microduck-heist@94cd2cfe`; el repositorio en conjunto no está etiquetado Apache-2.0 y las partes heredadas no declaran licencia |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Pipeline | robotics |
| Libreria | microduck |
| Modelos base | `rumezhak/microduck-sock-heist-composite-v14`, `jrubiosainz/microduck-sock-heist-ca3-d13s5` (relación: merge) |

## Arquitectura y entrenamiento

El artefacto no entrena una política desde cero. Reutiliza el grafo, la red de respaldo y el mecanismo de búsqueda de `composite-v14`: `L_obs` almacena la observación grabada de cada paso de las ejecuciones de las cinco semillas oficiales (48 de las 61 entradas) y `L_act` la acción que debe reproducirse. En inferencia, si la fila almacenada más cercana está a distancia menor que 1e-7, se devuelve su acción; en caso contrario actúa la red de respaldo de `lphatnguyen` v3. El total es de 1316 filas.

Las semillas 1 a 4 provienen sin cambios de `composite-v14` (4.610 s, 5.065 s, 4.650 s y 4.675 s respectivamente). La semilla 5 (4.765 s) es la secuencia de acciones grabada de `jrubiosainz/microduck-sock-heist-ca3-d13s5`, revisión `032694ed0454`, sin modificar. La media resultante es 4.753 s. El autor indica que intentó mejorar esa secuencia con CMA-ES separable encadenado sobre sus últimas filas y no encontró margen: la describe como un óptimo afilado, a 0.0007 de un paso de 5 ms por debajo de su tick.

La puntuación es la misma a cualquier velocidad de comando; la Arena la evalúa a 0.20 m/s. No hay datos de entrenamiento en tokens, ni RLHF, ni DPO, ni innovaciones de decodificación especulativa: el mecanismo es esencialmente una tabla de replay determinista con red de respaldo.

## Capacidades

- Reproducción determinista de secuencias de control para la prueba Sock Heist de 6 m en la Microduck Arena.
- Búsqueda por vecino más cercano sobre 1316 filas de observaciones y acciones grabadas.
- Red de respaldo para observaciones fuera de la tabla (fuera de las cinco semillas oficiales).
- Ejecución en formato ONNX con `onnxruntime`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (etiquetas think) ni de ninguna capacidad cognitiva.

## Casos de uso

- Evaluación de políticas de control en la Microduck Arena: el artefacto sirve para reproducir la marca de 4.753 s en las cinco semillas oficiales y comparar contra otras entradas del ranking.
- Estudio de linaje de merges en Hugging Face: permite trazar cómo se compone un artefacto a partir de cuatro semillas propias y una secuencia ajena, y cómo se atribuye la autoría en la model card.
- Referencia de replay determinista: útil como ejemplo de diseño de un sistema de búsqueda por vecino más cercano con umbral 1e-7 y red de respaldo para entornos de simulación con física fija.
- Pruebas de reproducibilidad de entornos: el autor documenta que los replays son deterministas en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1, por lo que el artefacto puede usarse para validar que un contenedor reproduce exactamente los tiempos publicados.
- Benchmarking de robustez fuera de muestra: al ejecutarse sobre semillas no oficiales, el comportamiento depende íntegramente de la red de respaldo, lo que permite medir la degradación de un sistema de replay puro frente a una política general.
- Docencia sobre evaluación en simulación: ilustra los riesgos de optimizar contra un scorer concreto (la física del Space decide) y de publicar resultados in-sample.
- No es adecuado para robótica física: el propio autor advierte de que las acciones grabadas están muy fuera de lo que pedirían a servos reales y pide no cargarlo en un MicroDuck físico.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4.610 | `composite-v14` propio, sin cambios |
| 2 | 5.065 | `composite-v14` propio, sin cambios |
| 3 | 4.650 | `composite-v14` propio, sin cambios |
| 4 | 4.675 | `composite-v14` propio, sin cambios |
| 5 | 4.765 | secuencia de `jrubiosainz/microduck-sock-heist-ca3-d13s5` (revisión `032694ed0454`), sin cambios |
| Media | 4.753 | 5/5 ejecuciones completadas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de artefacto. La única métrica reportada es el tiempo medio de la prueba Sock Heist de 6 m en la Microduck Arena a 0.20 m/s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB según los metadatos, y el artefacto es un grafo ONNX con una tabla de 1316 filas, por lo que la huella es mínima.
- GPU recomendadas: no disponible; el autor no especifica GPU y el replay se valida en CPU x86-64 Linux.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto es previsible que quepa en cualquier GPU de consumo, pero no hay dato publicado.
- Opciones de despliegue: `onnxruntime` (versión validada 1.24.4) sobre MuJoCo 3.10.0 y numpy 2.4.1, dentro del runner de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de la prueba (4.753 s de media) y advierte de que el redondeo de otra CPU puede romper el replay.

## Comparativa con modelos similares

| Modelo | Tipo | Semilla 5 (s) | Media (s) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `rumezhak/microduck-sock-heist-composite-v15` | Replay + fallback ONNX | 4.765 | 4.753 | Mixta (Apache-2.0 parcial) | Pública en HF, 0 descargas, 0 likes |
| `jrubiosainz/microduck-sock-heist-ca3-d13s5` | Política de la Arena | 4.765 | No disponible en la información | No declarada | Pública en HF; líder del ranking según la model card |
| `rumezhak/microduck-sock-heist-composite-v14` | Replay + fallback ONNX | No disponible | No disponible | No declarada | Pública en HF; base de las semillas 1 a 4 |
| `alinalabaz/microduck-sock-heist-tape-v3` | Secuencia grabada | No disponible | No disponible | No declarada | Pública en HF; contribuyente de la semilla 5 |
| `GinDuck/microduck-gin-sock-d12` | Política de la Arena | No disponible | No disponible | No declarada | Pública en HF; contribuyente de la semilla 5 |

La comparativa se limita a las entradas citadas en la model card; no hay datos de parámetros, contexto ni benchmarks de lenguaje porque ninguno de estos artefactos es un modelo de lenguaje.

## Limitaciones y advertencias

- Evaluación in-sample: solo las cinco ejecuciones grabadas son rápidas; fuera de las semillas oficiales actúa la red de respaldo, con rendimiento no documentado.
- Determinismo frágil: los replays son deterministas en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU puede romper una ejecución. Solo la física del Space decide la puntuación.
- No apto para robot real: las acciones grabadas están muy fuera de lo que pedirían a servos físicos; el autor pide explícitamente no cargarlo en un MicroDuck físico.
- Licencia ambigua: Apache-2.0 aplica solo a las partes que lo llevan (layout de grafo y mecanismo de búsqueda de `a1rb4Ck/microduck-heist@94cd2cfe`); el repositorio en conjunto no está etiquetado Apache-2.0 y las partes heredadas de `jrubiosainz`, `alinalabaz`, `GinDuck`, `lphatnguyen` y `HlibPlakhtii` no declaran licencia.
- Autorizaciones no solicitadas: el autor reconoce que no pidió permiso a `jrubiosainz`, `alinalabaz`, `GinDuck`, `lphatnguyen`, `HlibPlakhtii` ni `a1rb4Ck`, y ofrece retirar el repositorio si algún autor se opone.
- Sin datos de sesgo, alucinación ni cobertura idiomática: no aplican a un artefacto de control, pero tampoco se documentan.
- Uso comercial: no recomendado sin aclarar antes la licencia de las partes heredadas.
- Advertencia de autoría: el autor indica que un asistente de IA ayudó con algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v15
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `composite-v14`: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Modelo base `ca3-d13s5` (líder del ranking): https://huggingface.co/jrubiosainz/microduck-sock-heist-ca3-d13s5
- Contribuyente `GinDuck`: https://huggingface.co/GinDuck
- Contribuyente `alinalabaz`: https://huggingface.co/alinalabaz
- Contribuyente `jrubiosainz`: https://huggingface.co/jrubiosainz
- Contribuyente `lphatnguyen`: https://huggingface.co/lphatnguyen
- Contribuyente `HlibPlakhtii`: https://huggingface.co/HlibPlakhtii
- Contribuyente `a1rb4Ck`: https://huggingface.co/a1rb4Ck
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
