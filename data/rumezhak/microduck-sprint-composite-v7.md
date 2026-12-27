# rumezhak/microduck-sprint-composite-v7

## Resumen

`rumezhak/microduck-sprint-composite-v7` es una entrada para la prueba de 2 m Sprint de la Microduck Arena, un entorno de simulación de robótica. No es un modelo de lenguaje: es un paquete de control (grafo ONNX más tablas de consulta de observaciones y acciones) que reproduce secuencias de control articular para el robot MicroDuck en el simulador de la Arena. El autor es el usuario de Hugging Face `rumezhak`, y el modelo se presenta como un ajuste fino sobre `jrubiosainz/microduck-sprint-d28-5b9a2122` y `rumezhak/microduck-sprint-composite-v6`.

La relevancia es acotada y experimental: la ficha documenta una búsqueda automática, asistida por un asistente de IA (Claude), que mejora el tiempo medio de 0,784 s a 0,777 s en las cinco semillas oficiales del simulador, con las cinco ejecuciones finalizadas. El paquete se apoya en el estilo de carrera y el arranque en cuclillas de entradas anteriores de otros autores, aunque el autor indica que ninguna fila de acción de esos archivos está incluida en este.

El repositorio ocupa 0,0 GB, no declara licencia y advierte explícitamente de que los resultados son in-sample y frágiles, y de que el modelo no debe cargarse en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal de lenguaje: grafo ONNX con tablas de consulta de observaciones (`L_obs`) y acciones (`L_act`), más red y máscara heredadas de `microduck-sprint-composite-v6` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (artefacto ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible a nivel de repositorio; partes heredadas bajo Apache-2.0 según `NOTICE` y `LICENSE-apache-2.0.txt` |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto no emplea un transformer ni un modelo generativo. Consiste en un grafo ONNX que, dada una observación del simulador, selecciona una acción mediante tablas de consulta. Respecto a `microduck-sprint-composite-v6`, el autor indica que solo cambian las tablas `L_obs` y `L_act` (321 filas frente a 330 antes) y la entrada de metadatos `modification_notice`; el grafo, la red, la máscara, la tolerancia y el resto de tensores permanecen sin cambios. El layout del grafo, la consulta de observaciones, la red y la máscara proceden de la línea Apache-2.0 de entradas anteriores del mismo autor.

El "entrenamiento" es en realidad una búsqueda por etapas en el simulador de la Arena. Primero se sigue una carrera de referencia (ángulos articulares, postura y velocidades; los primeros 16 pasos de control y después 4 más cada vez, dejando libres los últimos 18) con optimización por matrices de covarianza y pasos de Gauss-Newton cuyas derivadas provienen de un conjunto aleatorio de rollouts, para suavizar los saltos de contacto del pie. Después se prueban los finales de las cinco carreras de referencia desde distintos momentos, corregidos por los retrasos de servo de cada arranque, y se aplican búsquedas de covarianza cortas en paralelo clasificadas por el tiempo de cruce interpolado entre pasos del simulador. Las secuencias se reprodujeron en x86-64 y se puntuaron con el scorer de la Arena (microduck-arena 0.7.0).

## Capacidades

- Reproducción de secuencias de control articular para la prueba de 2 m Sprint en el simulador de la Microduck Arena.
- Consulta de observaciones mediante tablas (`L_obs`) con coincidencia bit a bit para activar la reproducción de una carrera.
- Generación de acciones (`L_act`) para los cinco seeds oficiales del simulador.
- Ejecución en formato ONNX con `onnxruntime`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de entradas en la Microduck Arena: el paquete se sube como participante y se puntúa con `python -m arena.cli score` sobre los cinco seeds oficiales para obtener el tiempo medio.
- Reproducción de resultados en x86-64 Linux: sirve para verificar la reproductibilidad de las secuencias con las mismas versiones de MuJoCo (3.10.0), onnxruntime (1.24.4) y numpy (2.4.1), teniendo en cuenta la fragilidad por redondeo en coma flotante.
- Estudio de técnicas de optimización en simulación: la búsqueda por matrices de covarianza y Gauss-Newton con derivadas de rollouts aleatorios puede replicarse como método de referencia para otras pruebas de la Arena.
- Análisis de finales de carrera: el enfoque de combinar finales de distintas carreras corregidos por retrasos de servo es aplicable como ejemplo de búsqueda sobre el tiempo de finalización.
- Banco de pruebas de pipelines de robótica simulada: permite evaluar el paso ONNX dentro de un runner de Arena antes de desarrollar controladores propios.
- Referencia académica sobre estilos de arranque y carrera: el arranque en cuclillas y el estilo de carrera provienen de entradas anteriores de otros autores y pueden usarse como base documental para nuevos experimentos en simulación.

## Benchmarks y rendimiento

Resultados de tiempo de finalización en la prueba de 2 m Sprint (segundos, scorer de microduck-arena 0.7.0, x86-64):

| Seed | sprint-composite-v6 (s) | sprint-d28 (s) | este archivo (s) |
|---|---|---|---|
| 1 | 0.810 | 0.785 | 0.775 |
| 2 | 0.810 | 0.785 | 0.785 |
| 3 | 0.815 | 0.780 | 0.770 |
| 4 | 0.810 | 0.790 | 0.780 |
| 5 | 0.805 | 0.780 | 0.775 |
| Media | 0.810 | 0.784 | 0.777 |

Las cinco ejecuciones finalizaron (5/5). El autor señala que dos entradas más nuevas (`rosscomp-shuffle-v2`, 0.779 s, y `sprint-d29-remix`, 0.778 s) aparecieron durante la búsqueda y no se usaron. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- Al tratarse de un artefacto ONNX de robótica con tablas de consulta, no se dispone de estimaciones de VRAM publicadas.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Despliegue: `onnxruntime` (versión probada 1.24.4) sobre Linux x86-64, con MuJoCo 3.10.0 y numpy 2.4.1 para el simulador de la Arena.
- Latencia y throughput: no disponibles; el único dato de rendimiento es el tiempo de simulación por carrera (0,770–0,785 s según seed).

## Comparativa con modelos similares

| Modelo | Tiempo medio (s) | Seed 2 (s) | Rol | Licencia |
|---|---|---|---|---|
| microduck-sprint-composite-v7 (este) | 0.777 | 0.785 | Entrada de sprint | No declarada en el repo; partes Apache-2.0 |
| microduck-sprint-d28-5b9a2122 | 0.784 | 0.785 | Referencia y modelo base | No declareda por el autor del artefacto |
| microduck-sprint-composite-v6 | 0.810 | 0.810 | Versión anterior del mismo autor | Apache-2.0 en sus partes |
| rosscomp-shuffle-v2 | 0.779 | no disponible | Entrada competidora | No disponible |
| sprint-d29-remix | 0.778 | no disponible | Entrada competidora | No disponible |

## Limitaciones y advertencias

- Los resultados son in-sample: la consulta solo reproduce las carreras de los cinco seeds oficiales y exige coincidencia bit a bit de la observación, por lo que un redondeo en coma flotante distinto puede romper la reproducción y devolver ese seed a la red.
- Solo se ha comprobado en Linux x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no hay verificación en otras plataformas.
- No es apto para un robot físico: las acciones tardías están muy fuera de lo que se pediría a un servo real; el autor pide expresamente no cargarlo en un MicroDuck físico.
- Estado de licencias ambiguo: las entradas de referencia (`jrubiosainz/microduck-sprint-d28-5b9a2122`, `DenRakEiw/microduck-quacktum-leap-v4-0785`, `alinalabaz/microduck-sprint-tape-v5`, `dafrost22/microduck-rosscomp-shuffle-v1`) no declaran licencia según el autor; este repositorio no está etiquetado como Apache-2.0 en su conjunto.
- El autor no pidió permiso a los autores de las entradas de referencia y ofrece retirar el repositorio si alguno presenta objeción.
- Sesgos conocidos: no disponible; no aplica a un modelo de lenguaje.
- Riesgo de alucinación: no aplica; el riesgo relevante es la no reproducibilidad por diferencias numéricas.

## Enlaces

- Repositorio: https://huggingface.co/rumezhak/microduck-sprint-composite-v7
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sprint-d28-5b9a2122
- Entrada previa del autor: https://huggingface.co/rumezhak/microduck-sprint-composite-v6
- Créditos de estilo: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Créditos: https://huggingface.co/alinalabaz/microduck-sprint-tape-v5
- Créditos: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v4-0785
- Créditos: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Créditos: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Créditos: https://huggingface.co/jrubiosainz/microduck-g
