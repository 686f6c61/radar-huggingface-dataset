# rumezhak/microduck-sock-heist-composite-v14az

## Resumen

`rumezhak/microduck-sock-heist-composite-v14az` es una entrada de política de control para la prueba "Sock Heist" de 6 metros de la Microduck Arena, un entorno de simulación de robótica impulsado por MuJoCo. No es un modelo de lenguaje ni una red neuronal entrenada de forma convencional: es un artefacto compuesto por un grafo ONNX heredado de una entrada anterior (composite v13), una red de respaldo (procedente de `lphatnguyen/microduck-sock-heist-6m-v3`) y una tabla de búsqueda (`L_obs`, `L_act`) con 1317 filas grabadas a partir de cinco trayectorias optimizadas.

El autor lo declara explícitamente como una reentrada sin cambios de v14 bajo otro nombre: misma red, mismas filas de búsqueda y mismas secuencias. El rendimiento medio declarado en los cinco seeds oficiales es de 4,757 s (5/5 finalizados), con una mejora de milisegundos respecto a v13 (4,760 s) y frente a otras entradas públicas como `sock-ca3-n19b` (4,758 s) o `gin-sock-c19` (4,759 s).

Su relevancia es acotada: sirve como referencia de cómo se construyen políticas de búsqueda tabular sobre controladores ligeros en simulación, y como ejemplo de las limitaciones de este enfoque (sobreajuste a los seeds oficiales y dependencia crítica de la física determinista de x86-64). El repositorio ocupa 0,0 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red de respaldo y tablas de búsqueda (`L_obs`, `L_act`) para selección de acciones por observación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Mixta y no declarada globalmente: Apache-2.0 solo en las partes que la portan (layout del grafo y mecanismo de búsqueda de `a1rb4Ck/microduck-heist@94cd2cfe`); el repositorio en su conjunto no está etiquetado como Apache-2.0 |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

La política combina tres componentes: un grafo ONNX que define el layout de observación y el mecanismo de búsqueda (heredado de `a1rb4Ck/microduck-heist@94cd2cfe`), una red de respaldo (la de `lphatnguyen/microduck-sock-heist-6m-v3`) y dos tablas de búsqueda, `L_obs` y `L_act`, que mapean observaciones a acciones. El grafo, la red de respaldo y el mecanismo de búsqueda son idénticos a los de composite v13; la única diferencia son las 1317 filas de las tablas, reconstruidas por completo, más el campo `modification_notice` en los metadatos.

El "entrenamiento" no es un entrenamiento de pesos: las secuencias se obtienen mediante CMA-ES separable sobre las últimas filas, búsqueda coordinada de una sola articulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen. El proceso requiere varias horas en una máquina x86-64 de 32 núcleos y cada candidato se reproduce en el runner de la Arena. Las trayectorias iniciales proceden de `lphatnguyen/microduck-sock-heist-6m-v5` (seeds 1 a 4) y de `HlibPlakhtii/microduck-sock-heist-nov18-v5` (seed 5), continuando las secuencias de v13.

## Capacidades

- Control de locomoción en simulación para la prueba Sock Heist de 6 m de la Microduck Arena.
- Selección de acciones por búsqueda tabular sobre observaciones (`L_obs` -> `L_act`), con red de respaldo fuera de las observaciones registradas.
- Reproducción determinista en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No soporta etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: permite medir el tiempo de cruce en los cinco seeds oficiales (media de 4,757 s, 5/5 finalizados) frente a otras entradas públicas como `sock-ca3-n19b`, `gin-sock-c19` o composite v13, usando el scorer propio de la Arena.
- Estudio de políticas tabulares en robótica simulada: sirve para analizar cómo una tabla de búsqueda de 1317 filas sobre un controlador ligero puede igualar o superar ligeramente a redes de respaldo en un conjunto fijo de seeds.
- Reproducción de experimentos de optimización: las secuencias se generaron con CMA-ES separable, búsqueda coordinada y búsqueda sobre ramas de contacto, y pueden reutilizarse como punto de partida para pulir las colas de las trayectorias.
- Docencia en métodos de búsqueda de trayectorias: el repositorio documenta el método de HlibPlakhtii y los scripts asociados, útiles para ilustrar optimización de control en simulación con validación en el runner oficial.
- Análisis de sensibilidad numérica: dos seeds cruzan su tick con márgenes de 0,0014 y 0,0003 de un paso de 5 ms, lo que convierte al modelo en un caso práctico para estudiar cómo el redondeo de CPU afecta a la reproducibilidad de políticas deterministas.
- Referencia de cumplimiento de licencias en modelos derivados: el `NOTICE` y `LICENSE-apache-2.0.txt` documentan qué partes llevan Apache-2.0 y cuáles no, útil como ejemplo de trazabilidad en repositorios con herencia de varios autores.

## Benchmarks y rendimiento

| Seed | Composite v13 (s) | Este archivo (s) |
|---|---|---|
| 1 | 4,615 (922,022 pasos) | 4,610 (921,967 pasos) |
| 2 | 5,070 (1013,925 pasos) | 5,065 (1012,999 pasos) |
| 3 | 4,650 (929,788 pasos) | 4,650 (929,551 pasos) |
| 4 | 4,675 (934,795 pasos) | 4,675 (934,728 pasos) |
| 5 | 4,790 (957,102 pasos) | 4,785 (957,000 pasos) |
| Media | 4,760 | 4,757 |

Comparativa declarada por el autor en los cinco seeds oficiales: 4,757 s frente a 4,758 s de `sock-ca3-n19b` (jrubiosainz), 4,759 s de `gin-sock-c19` (GinDuck) y 4,760 s de composite v13. La puntuación es la misma en todos los comandos porque las claves de búsqueda no incluyen el comando; la Arena lo puntúa a 0,20 m/s. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un grafo ONNX con tablas de búsqueda, no un transformer.
- GPU recomendadas: no disponible; la ejecución de referencia es en CPU x86-64.
- Cabe en cualquier CPU consumer x86-64; el autor ejecutó la búsqueda en una máquina de 32 núcleos y la validación en su máquina x86-64.
- Opciones de despliegue: runner de la Microduck Arena (Space de Pollen Robotics) con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible; los tiempos reportados son de simulación (4,757 s de media para recorrer 6 m), no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 seeds) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v14az` | Política ONNX + búsqueda tabular | 4,757 s | Mixta, no declarada globalmente | Hugging Face (0 descargas) |
| `rumezhak/microduck-sock-heist-composite-v13` | Política ONNX + búsqueda tabular | 4,760 s | No disponible | Hugging Face |
| `jrubiosainz/microduck-sock-counter-s1s5` (`sock-ca3-n19b`) | Política de la Arena | 4,758 s | No declara licencia | Hugging Face |
| `GinDuck/gin-sock-c19` | Política de la Arena | 4,759 s | No disponible | Hugging Face |

Los cuatro compiten en la misma prueba y con diferencias de milisegundos; el autor advierte que cualquiera que tome estas filas y pula las colas puede igualarlas o superarlas.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de los cinco seeds oficiales el archivo se comporta como la red v3 de `lphatnguyen`; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las reproducciones son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romperlas, ya que dos seeds cruzan su tick con márgenes de 0,0014 y 0,0003 de paso. En Mac los números cambian ligeramente y la búsqueda puede fallar.
- Ventaja marginal: unos pocos milisegundos de diferencia son despreciables y fácilmente superables.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 aplica solo a las partes que la portan. Varias entradas de las que deriva (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5`) no declaran licencia y sus partes no se relicencian.
- Riesgo de retirada: el autor no pidió permiso a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; si alguno objeta, la entrada se retirará.
- No apto para robot real: las acciones grabadas están muy fuera de lo que pedirían servos reales; no debe cargarse en un MicroDuck físico.
- Solo simulación: evaluado únicamente en el simulador de la Arena.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican por no ser un modelo de lenguaje.
- El autor indica que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14az
- Entrada anterior composite v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `lphatnguyen/microduck-sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- `lphatnguyen/microduck-sock-heist-6m-v3`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- `HlibPlakhtii/microduck-sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- `jrubiosainz/microduck-sock-counter-s1s5`: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- `a1rb4Ck/microduck-heist@94cd2cfe`: https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
