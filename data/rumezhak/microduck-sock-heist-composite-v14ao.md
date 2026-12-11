# rumezhak/microduck-sock-heist-composite-v14ao

## Resumen

Microduck-sock-heist-composite-v14ao es una política de control para robótica simulada, publicada por el usuario rumezhak en Hugging Face, concebida como entrada para la prueba "Sock Heist 6 m" de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: se trata de un grafo ONNX que combina una red neuronal de respaldo con tablas de búsqueda (lookup) de observaciones y acciones, y que ejecuta una trayectoria pregrabada para cinco semillas oficiales del simulador. El modelo reporta un tiempo medio de 4,757 s sobre esas cinco semillas, con las cinco completadas, medido con el scorer propio de la Arena sobre una máquina x86-64.

El repositorio es, según su propia model card, una reentrada sin cambios de la versión v14 bajo un nombre nuevo: misma red, mismas filas de lookup y mismas secuencias. La relevancia es por tanto muy acotada: sirve como referencia de rendimiento en un benchmark de manipulación robótica simulado y como ejemplo de ingeniería de búsqueda de trayectorias (CMA-ES separable, búsqueda por coordenadas y exploración de ramas de historial de contacto), no como componente para producción.

El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que indica que se trata de un artefacto muy ligero (grafo ONNX más tablas). No se declara licencia, idiomas ni parámetros en la información disponible. La model card advierte explícitamente de que el modelo es solo para simulación y no debe cargarse en un robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de lookup de observación (`L_obs`) y acción (`L_act`); no es un transformer |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación definida por el grafo, no disponible |
| Tipos de cuantización | no disponible (artefacto ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible como repositorio; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe` y modificaciones propias); el conjunto no se etiqueta como Apache-2.0 |
| Formato de pesos | ONNX (librería `microduck`); incluye ficheros `LICENSE-apache-2.0.txt` y `NOTICE` |
| Tamaño del repositorio | 0,0 GB |
| Pipeline | robotics |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Entorno de ejecución | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 (versiones fijadas por la Arena) |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal entrenada de forma convencional, sino un grafo ONNX que contiene una red de respaldo (la red v3 de lphatnguyen) y un mecanismo de lookup que recupera filas de observación y acción. Para las cinco semillas oficiales, el lookup devuelve trayectorias pregrabadas; fuera de esas semillas, el comportamiento cae en la red de respaldo. El grafo, la red de respaldo y el mecanismo de lookup son idénticos a los de composite v13; lo único que cambia en esta versión son las 1317 filas de lookup registradas a partir de las cinco secuencias, además del metadato `modification_notice`.

La generación de las trayectorias se hizo con CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que arrancan desde un "kick" de un ulp y se repulen después, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reprodujo en el runner de la Arena. Las secuencias continúan las de v13, que a su vez partían de las trayectorias de lphatnguyen (`sock-heist-6m-v5`, semillas 1 a 4) y de Hlib (`nov17-v3`, semilla 5). No se documenta entrenamiento con RLHF, DPO ni datos de texto.

## Capacidades

- Control de una política de manipulación robótica en simulación para la tarea "Sock Heist 6 m" de la Microduck Arena.
- Reproducción determinista de cinco trayectorias pregrabadas (semillas 1 a 5) bajo el entorno fijado por la Arena.
- Fallback a una red neuronal (v3 de lphatnguyen) cuando la observación no coincide con las filas de lookup.
- Ejecución de acciones con resolución temporal de 5 ms por tick (200 Hz).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión, audio ni generación de texto.
- Solo simulación: no apto para hardware físico.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia para medir tiempos en la prueba "Sock Heist 6 m" con el scorer oficial y comparar con otras entradas como `sock-ca3-n19b`, `gin-sock-c19` o composite v13.
- Reproducción de resultados en investigación: permite replicar exactamente las cinco trayectorias en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy, lo que facilita la verificación de experimentos de búsqueda de trayectorias.
- Estudio de métodos de optimización de políticas: el repositorio documenta CMA-ES separable, búsqueda por coordenadas y exploración de ramas de contacto, y puede usarse como caso práctico para analizar su eficacia.
- Benchmark de robustez numérica: al situarse dos semillas a 0,0014 y 0,0003 de un tick de 5 ms, el artefacto es útil para estudiar cómo el redondeo de coma flotante entre CPUs afecta a la reproducibilidad.
- Referencia para el diseño de artefactos ONNX ligeros en robótica simulada: el tamaño de 0,0 GB y el uso de tablas de lookup ilustran una alternativa a políticas puramente neuronales cuando el entorno es fijo.
- Docencia sobre evaluación en simulación: permite mostrar la diferencia entre rendimiento in-sample y generalización, ya que fuera de las cinco semillas el modelo recurre a la red de respaldo.

## Benchmarks y rendimiento

Resultados reportados por el autor con el scorer de la Arena en x86-64, sobre las cinco semillas oficiales (tiempo en segundos; entre paréntesis, el cruce exacto en pasos de física, con tick de 5 ms):

| Semilla | Composite v13 | Este fichero (v14ao) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con otras entradas de la Arena citadas en la model card: `sock-ca3-n19b` de jrubiosainz, 4,758 s; `gin-sock-c19` de GinDuck, 4,759 s; composite v13, 4,760 s. La puntuación es la misma en cualquier comando, ya que las claves de lookup no incluyen el comando; la Arena la puntúa a 0,20 m/s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el grafo ONNX es muy ligero, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se documentan; el autor ejecuta en CPU x86-64 de 32 núcleos.
- GPU de consumo: no se especifica compatibilidad; al ser un artefacto ONNX de pequeño tamaño, en principio cabría en cualquier GPU de consumo, pero no hay datos publicados.
- Despliegue: onnxruntime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, versiones fijadas por la Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el coste relevante es el tiempo de simulación por tick (5 ms), no el de inferencia del grafo.
- Reproducibilidad: los replays son deterministas en x86-64 con las versiones fijadas; en Mac los números difieren ligeramente y el lookup puede fallar.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (media 5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14ao | Grafo ONNX con lookup | no disponible | no aplica | 4,757 s | No disponible como repositorio; Apache-2.0 parcial | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | Grafo ONNX con lookup | no disponible | no aplica | 4,760 s | No disponible como repositorio; Apache-2.0 parcial | Hugging Face |
| jrubiosainz/microduck-sock-counter-s1s5 (`sock-ca3-n19b`) | Política para la Arena | no disponible | no aplica | 4,758 s | No declara licencia | Hugging Face |
| GinDuck/`gin-sock-c19` | Política para la Arena | no disponible | no aplica | 4,759 s | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no aplica en el sentido habitual; el sesgo relevante es el sobreajuste a las cinco semillas oficiales (in-sample).
- Riesgo de alucinación: no aplica; el riesgo equivalente es que el lookup falle y el modelo caiga en la red de respaldo, con un rendimiento mucho peor.
- Generalización: fuera de las cinco semillas oficiales, el fichero se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Reproducibilidad frágil: los replays son deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romperlos, y dos semillas están a 0,0014 y 0,0003 de un tick de 5 ms. En Mac los números difieren y el lookup puede fallar.
- Margen mínimo: la ventaja frente a otras entradas es de milisegundos y puede igualarse o superarse fácilmente tomando estas filas y puliendo las colas.
- Licencia: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias fuentes (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas propias anteriores) no declaran licencia y sus partes no se relicencian aquí. El uso comercial queda por tanto sin una base clara.
- Atribución y consentimiento: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Uso físico: las acciones registradas están muy fuera de lo que se pediría a servos reales; no debe cargarse en un MicroDuck físico.
- Idiomas: no disponible; no es un modelo lingüístico.
- Asistencia de IA: el autor indica que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ao
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida, semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida, semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup (Apache-2.0): https://huggingface.co/a1rb4Ck/microduck-heist
- Entrada comparable de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
