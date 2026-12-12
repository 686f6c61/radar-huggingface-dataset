# rumezhak/microduck-sock-heist-composite-v14ar

## Resumen

`microduck-sock-heist-composite-v14ar` es una política de control para robótica simulada, publicada por el usuario rumezhak en Hugging Face, concebida como entrada para la prueba "Sock Heist 6 m" de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un grafo ONNX con una red neuronal de respaldo y unas tablas de búsqueda (`L_obs` y `L_act`) que reproducen trayectorias de control precalculadas para cinco semillas oficiales del simulador.

El modelo es, según su propia model card, una reentrada sin cambios de la versión anterior v14 bajo un nombre nuevo: la misma red, las mismas filas de búsqueda y las mismas secuencias. Su rendimiento declarado es de 4,757 s de media en las cinco semillas oficiales (5/5 completadas), medido con el scorer de la Arena en una máquina x86-64. La relevancia es acotada: se trata de un artefacto de competición, no de un componente reutilizable para robótica real ni para tareas generales.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,0 GB y licencia no disponible como conjunto. La model card advierte explícitamente de que el modelo es solo para simulación y de que no debe cargarse en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de búsqueda de observación/acción (`L_obs`, `L_act`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible como conjunto; Apache-2.0 solo en las partes que la declaran (disposición del grafo y mecanismo de búsqueda de observación de `a1rb4Ck/microduck-heist@94cd2cfe`) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política combina un grafo ONNX (cuya disposición y mecanismo de búsqueda de observación proceden de `a1rb4Ck/microduck-heist@94cd2cfe`) con una red de respaldo heredada de `lphatnguyen/microduck-sock-heist-6m-v3` y dos tablas de búsqueda, `L_obs` y `L_act`, que contienen 1317 filas registradas a partir de las cinco secuencias. Fuera de las cinco semillas oficiales, el modelo recurre a la red de respaldo, de modo que solo las cinco trayectorias grabadas son rápidas.

El "entrenamiento" no es un entrenamiento neuronal convencional: las secuencias se optimizan con CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de articulación única (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de una patada de un ulp y se repulen después, con varias horas de cómputo en una máquina x86-64 de 32 núcleos y replicación de cada candidato en el runner de la Arena. Respecto a la versión v13 solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas) y los metadatos `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos.

## Capacidades

- Control de una política de locomoción y manipulación en el simulador de la Microduck Arena para la prueba Sock Heist de 6 m.
- Reproducción determinista de cinco trayectorias oficiales (semillas 1 a 5) bajo MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64.
- Puntuación idéntica en todos los comandos, ya que las claves de búsqueda no incluyen el comando; la Arena la evalúa a 0,20 m/s.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Competición en la Microduck Arena: el modelo se sube como entrada a la prueba Sock Heist 6 m y se evalúa con el scorer oficial de la Arena en las cinco semillas.
- Reproducción de resultados de referencia: sirve para verificar tiempos de cruce concretos (por ejemplo, 4,610 s en la semilla 1 o 5,065 s en la semilla 2) en un entorno x86-64 con las versiones de software fijadas.
- Estudio del método de búsqueda: las tablas y el procedimiento descritos (CMA-ES separable, búsqueda por coordenadas, ramas de historial de contacto) pueden analizarse como técnica de ajuste fino de trayectorias en simulación.
- Línea base para comparativas: al ser una reentrada idéntica de v14, permite contrastar cómo afectan los cambios de nombre y metadatos a la trazabilidad de una entrada, sin alterar el resultado.
- Docencia sobre artefactos de competición: ilustra los riesgos de las políticas in-sample, la dependencia del redondeo de CPU y la gestión de licencias en modelos derivados.
- No es adecuado para robótica física, atención al cliente, generación de código ni ninguna tarea de propósito general.

## Benchmarks y rendimiento

Resultados declarados por el autor en las cinco semillas oficiales, con el scorer de la Arena en x86-64 (tiempo en segundos; entre paréntesis, el tiempo de cruce exacto en pasos de física, con tick de 5 ms):

| Semilla | Composite v13 | Este archivo |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparativa de referencia citada por el autor: 4,758 s para `sock-ca3-n19b` de jrubiosainz, 4,759 s para `gin-sock-c19` de GinDuck y 4,760 s para su propio composite v13. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el grafo ONNX es de pequeño tamaño, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponibles; el autor reporta ejecuciones en CPU x86-64 de 32 núcleos.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: onnxruntime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, que son las versiones fijadas por la Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es el tiempo de cruce por semilla (entre 4,610 s y 5,065 s).

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (s) | Enfoque | Licencia |
|---|---|---|---|---|
| `microduck-sock-heist-composite-v14ar` | rumezhak | 4,757 | Grafo ONNX con tablas de búsqueda y red de respaldo | No disponible como conjunto |
| `sock-ca3-n19b` | jrubiosainz | 4,758 | Política para la misma prueba | No disponible |
| `gin-sock-c19` | GinDuck | 4,759 | Política para la misma prueba | No disponible |
| `microduck-sock-heist-composite-v13` | rumezhak | 4,760 | Versión anterior de la misma línea | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está ajustado in-sample a las cinco semillas oficiales; fuera de ellas recurre a la red de respaldo y solo las cinco trayectorias grabadas son rápidas.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe el riesgo de que el rendimiento no se generalice a otras condiciones del simulador.
- Dependencia del entorno: las repeticiones son deterministas solo en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; en un Mac los números difieren y la búsqueda puede fallar. Dos semillas cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms, un margen muy fino que solo decide la física x86 del Space.
- Restricciones de licencia: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 se aplica solo a las partes que la declaran. Varios modelos de origen no declaran licencia y sus partes no se relicencian aquí. El autor no pidió permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck, y se compromete a retirar la entrada si alguno objeta.
- Uso físico prohibido: las acciones registradas están muy fuera de lo que se pediría a servomotores reales; no debe cargarse en un MicroDuck físico.
- Trazabilidad: al ser una reentrada idéntica de v14 bajo otro nombre, no aporta mejoras técnicas y puede confundir en comparativas si no se revisa la model card.
- La model card indica que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ar
- Modelo base (v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Red de respaldo (lphatnguyen v3): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectorias iniciales (lphatnguyen v5): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Trayectoria inicial semilla 5 (HlibPlakhtii): https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Disposición del grafo y mecanismo de búsqueda (a1rb4Ck): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
