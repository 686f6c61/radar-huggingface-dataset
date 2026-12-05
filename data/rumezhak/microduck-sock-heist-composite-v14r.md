# rumezhak/microduck-sock-heist-composite-v14r

## Resumen

Microduck Sock Heist Composite v14r es un artefacto de control para robótica simulado, publicado por el usuario rumezhak en Hugging Face. No es un modelo de lenguaje: se trata de un grafo ONNX con tablas de búsqueda (lookup) que genera secuencias de acciones articulares para resolver la prueba "6 m Sock Heist" de la Microduck Arena, un entorno de competición basado en MuJoCo para el robot cuadrúpedo MicroDuck de Pollen Robotics. El modelo se ejecuta únicamente en simulación y su objetivo es completar el recorrido en el menor tiempo posible sobre cinco semillas oficiales.

El artefacto es una reentrada sin cambios de la versión v14 (misma red, mismas filas de lookup y mismas secuencias), comercializada bajo un nombre nuevo. Alcanza un tiempo medio de 4,757 s sobre las cinco semillas oficiales, frente a los 4,758 s de `sock-ca3-n19b` de jrubiosainz, los 4,759 s de `gin-sock-c19` de GinDuck y los 4,760 s de su predecesor composite v13. La relevancia es, por tanto, muy acotada: compite en un ranking de simulación con márgenes de milisegundos y no tiene aplicación fuera de ese entorno.

El modelo deriva por fine-tuning de `rumezhak/microduck-sock-heist-composite-v13`, que a su vez encadena trayectorias de lphatnguyen, HlibPlakhtii y jrubiosainz. El repositorio ocupa 0,0 GB, no declara licencia global y no especifica idiomas ni parámetros en el sentido habitual de un modelo de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red de respaldo y tablas de lookup de observación (`L_obs`) y acción (`L_act`); no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB; no se publica recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no procesa texto; opera sobre observaciones del simulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible como licencia global; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`), según `LICENSE-apache-2.0.txt` y `NOTICE` |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

La arquitectura no es una red neuronal de propósito general, sino un grafo ONNX que combina una red de respaldo (la de `lphatnguyen/microduck-sock-heist-6m-v3`) con un mecanismo de lookup que indexa observaciones para recuperar acciones previamente grabadas. Las claves de lookup no incluyen el comando, de modo que la puntuación es idéntica a cualquier velocidad de comando; la Arena la evalúa a 0,20 m/s. Respecto a composite v13 solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas, 1317 filas nuevas) y el metadato `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos.

El "entrenamiento" consistió en una búsqueda de secuencias sobre las trayectorias de v13: CMA-ES separable sobre las últimas filas, búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "kick" de un ulp y se repulen. El proceso requirió varias horas en una máquina x86-64 de 32 núcleos y cada candidato se reprodujo en el runner de la Arena. Las semillas 1 a 4 continúan las trayectorias de `lphatnguyen/sock-heist-6m-v5` y la semilla 5 la de `HlibPlakhtii/nov17-v3`. No hay RLHF, DPO ni datos de texto: el ajuste es puramente numérico sobre física simulada.

## Capacidades

- Generación de secuencias de acciones articulares para el robot MicroDuck en el simulador de la Arena.
- Resolución de la prueba "6 m Sock Heist" sobre las cinco semillas oficiales, con 5/5 finalizaciones.
- Tiempo medio de 4,757 s sobre las cinco semillas (4,610 s, 5,065 s, 4,650 s, 4,675 s y 4,785 s para las semillas 1 a 5).
- Ejecución determinista en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión, audio ni modo de pensamiento; no es un modelo de lenguaje.
- Fuera de las cinco semillas oficiales, el artefacto recurre a la red de respaldo de lphatnguyen v3 y no presenta la velocidad registrada.

## Casos de uso

- Competición en la Microduck Arena: enviar el artefacto como entrada para la prueba de 6 m Sock Heist y obtener una puntuación de 4,757 s de media sobre las semillas oficiales, con margen de milisegundos frente a las entradas rivales.
- Reproducción de resultados de investigación: verificar en una máquina x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy que las trayectorias registradas se reproducen de forma determinista.
- Estudio de métodos de búsqueda de trayectorias: usar las secuencias y las tablas de lookup como referencia para comparar CMA-ES separable, búsqueda por coordenadas y búsqueda sobre ramas de historial de contacto.
- Análisis de sensibilidad numérica: examinar cómo dos semillas con márgenes de 0,0014 y 0,0003 de paso de 5 ms pueden romperse por diferencias de redondeo entre CPUs.
- Docencia sobre simulación robótica: ilustrar el encadenamiento de artefactos derivados (v13, v14, v14r) y la trazabilidad de créditos entre autores en un repositorio de competición.
- Auditoría de licencias en artefactos derivados: estudiar el caso de un repositorio que combina partes sin licencia declarada con secciones Apache-2.0 y un `NOTICE` que documenta los cambios según la sección 4(b).

## Benchmarks y rendimiento

Resultados sobre las cinco semillas oficiales de la prueba 6 m Sock Heist, en segundos, con el tiempo de cruce exacto en pasos de física entre paréntesis (un tick equivale a 5 ms):

| Semilla | Composite v13 | Este archivo (v14r) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con entradas rivales en la misma prueba: 4,758 s para `sock-ca3-n19b` de jrubiosainz y 4,759 s para `gin-sock-c19` de GinDuck. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto es un grafo ONNX de tamaño despreciable (repositorio de 0,0 GB) que se ejecuta en CPU.
- GPU recomendadas: no aplica; la ejecución de referencia es en CPU x86-64.
- Cabe en cualquier CPU de consumo; no requiere GPU dedicada.
- Despliegue: runner de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; la métrica relevante es el tiempo de recorrido en simulación (4,757 s de media), no la latencia de inferencia.
- El proceso de búsqueda que generó el artefacto requirió varias horas en una máquina x86-64 de 32 núcleos, pero la inferencia es trivial.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (5 semillas) | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-composite-v14r | rumezhak | 4,757 s | ONNX con lookup | No disponible (Apache-2.0 parcial) | Hugging Face |
| sock-ca3-n19b | jrubiosainz | 4,758 s | Artefacto de la Arena | No disponible | Hugging Face |
| gin-sock-c19 | GinDuck | 4,759 s | Artefacto de la Arena | No disponible | Hugging Face |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 s | ONNX con lookup | No disponible (Apache-2.0 parcial) | Hugging Face |

Las diferencias entre las cuatro entradas son de 1 a 3 ms, dentro del margen de una o dos ticks de simulación. No se dispone de comparación con modelos de propósito general porque la categoría es específica de la Microduck Arena.

## Limitaciones y advertencias

- Sobreajuste a las semillas oficiales: fuera de las cinco semillas, el artefacto es la red de lphatnguyen v3 y solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: las repeticiones solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romper una repetición, y dos semillas quedan a 0,0014 y 0,0003 pasos de un tick. En un Mac los números difieren y el lookup puede fallar.
- Margen competitivo mínimo: unos pocos milisegundos de ventaja pueden igualarse o superarse fácilmente tomando las filas y puliendo las colas.
- No apto para robot real: las acciones registradas están muy fuera de lo que se pediría a servomotores físicos; no debe cargarse en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 solo cubre el layout del grafo y el mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`, y las partes de HlibPlakhtii, jrubiosainz, lphatnguyen y las entradas propias anteriores no declaran licencia. El uso comercial no está claro.
- Riesgo de retirada: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Sin datos de sesgo, alucinación o limitaciones idiomáticas aplicables, al no ser un modelo de lenguaje.
- Un asistente de IA participó en algunos experimentos, según declara el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14r
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida, semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida, semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup (Apache-2.0): https://huggingface.co/a1rb4Ck/microduck-heist
- Perfil de Pollen Robotics: https://huggingface.co/pollen-robotics
