# rumezhak/microduck-sock-heist-composite-v14ad

## Resumen

microduck-sock-heist-composite-v14ad es una política de control para robótica simulada, publicada por el usuario rumezhak en Hugging Face, concebida como entrada para la competición Sock Heist de 6 metros de la Microduck Arena (Pollen Robotics). No es un modelo de lenguaje: es un artefacto ONNX con una librería propia denominada microduck que combina una red neuronal de respaldo con tablas de búsqueda (lookup) que reproducen trayectorias concretas grabadas en el simulador. El objetivo es que un robot cuadrúpedo MicroDuck recorra 6 metros en el menor tiempo posible dentro de la física de la Arena.

La relevancia de esta ficha es acotada y muy específica: se trata de una reentrada idéntica de la versión v13 bajo un nombre nuevo, con el mismo grafo, la misma red de respaldo y las mismas secuencias, y solo cambian las filas de las tablas de observación y acción (1317 filas). El autor reporta una media de 4,757 s sobre las cinco semillas oficiales, frente a 4,760 s de su v13, con márgenes de ventaja de milisegundos sobre otros participantes (jrubiosainz, GinDuck).

El modelo es explícitamente in-sample, determinista solo bajo el stack exacto del Space (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 sobre x86-64) y no está pensado para un robot real. Su interés técnico reside en el método de búsqueda (CMA-ES separable, búsqueda por coordenadas de una articulación y exploración de ramas de historial de contacto), no en capacidades generales de aprendizaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control en ONNX con red neuronal de respaldo y mecanismo de lookup de observaciones (grafo heredado de a1rb4Ck/microduck-heist) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | No declarada como conjunto; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck); el repositorio en su totalidad no está etiquetado Apache-2.0 |
| Formato de pesos | ONNX (librería microduck) |
| Tarea | robotics (control de locomoción en simulador) |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |
| Fecha de creación | 2026-12-08 |

## Arquitectura y entrenamiento

El artefacto no se entrena mediante descenso de gradiente sobre un corpus, sino que se construye por optimización de trayectorias. Según la model card, las secuencias continúan las de v13 mediante CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un «kick» de un ulp y se repulen, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reproduce en el runner de la Arena.

Estructuralmente, el modelo conserva el grafo, la red de respaldo (procedente de lphatnguyen/microduck-sock-heist-6m-v3) y el mecanismo de lookup de v13; lo único que cambia son las tablas `L_obs` y `L_act`, reconstruidas por completo con 1317 filas grabadas de las cinco secuencias. La política resultante es un híbrido entre una red neuronal genérica y una memorización de trayectorias: fuera de las cinco semillas oficiales, el fichero se comporta como la red v3 de lphatnguyen. No hay RLHF, DPO ni datos de texto; el «entrenamiento» es una búsqueda numérica sobre la dinámica del simulador.

## Capacidades

- Control de locomoción de un MicroDuck simulado para recorrer 6 metros en la Sock Heist de la Microduck Arena.
- Reproducción determinista de cinco trayectorias grabadas (semillas 1 a 5) bajo el stack exacto de la Arena.
- Mecanismo de lookup de observaciones que selecciona acciones en función del historial de contacto y del estado.
- Red de respaldo (v3 de lphatnguyen) para observaciones fuera de las trayectorias memorizadas.
- Inferencia en formato ONNX mediante la librería microduck.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Participación en la competición Sock Heist 6 m: el modelo se sube como entrada a la Microduck Arena y se evalúa con el scorer oficial sobre las cinco semillas; es su uso previsto y el único documentado.
- Reproducción de resultados en investigación: permite replicar la media de 4,757 s en una máquina x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1, útil para comparar métodos de búsqueda de trayectorias.
- Estudio de optimización de políticas en simulación: sirve como referencia de hasta dónde llega la memorización de trayectorias frente a políticas generalistas, al contrastar el rendimiento in-sample con el de la red de respaldo.
- Benchmark de robustez numérica: los márgenes de 0,0014 y 0,0003 de paso en las semillas 2 y 5 permiten estudiar la sensibilidad de los replays al redondeo de coma flotante entre CPUs.
- Base para pulido de colas por terceros: el autor anticipa que cualquiera puede tomar las filas y pulir los extremos para igualar o superar el tiempo, lo que lo convierte en material de partida para otros competidores.
- Docencia sobre métodos sin gradiente: el pipeline CMA-ES separable más búsqueda por coordenadas y exploración de ramas de contacto es un caso práctico para explicar optimización de políticas en simuladores físicos.

## Benchmarks y rendimiento

Resultados reportados por el autor con el scorer propio de la Arena en su máquina x86-64, sobre las cinco semillas oficiales (tiempo en segundos; pasos de física entre paréntesis; un tick = 5 ms):

| Semilla | composite v13 | este fichero |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con otras entradas de la Arena citadas en la model card: 4,758 s para sock-ca3-n19b de jrubiosainz y 4,759 s para gin-sock-c19 de GinDuck. La puntuación es idéntica en todos los comandos porque las claves del lookup no incluyen el comando; la Arena lo puntúa a 0,20 m/s. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no serían aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es una política ONNX de tamaño reducido, por lo que la inferencia es fundamentalmente de CPU.
- GPU recomendadas: no se documentan; el autor ejecuta la búsqueda y los replays en una máquina x86-64 de 32 núcleos.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: onnxruntime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, el stack fijado por la Microduck Arena; la librería microduck.
- Latencia y throughput: no disponibles; el coste relevante es el tiempo de simulación por episodio, no el throughput de inferencia.
- Advertencia de plataforma: los replays son deterministas en x86-64 con el stack fijado; otra CPU puede romperlos y un Mac da números ligeramente distintos con posible fallo del lookup.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (5 semillas) | Enfoque | Licencia |
|---|---|---|---|---|
| microduck-sock-heist-composite-v14ad | rumezhak | 4,757 s | Red de respaldo + lookup de trayectorias | No declarada en conjunto; Apache-2.0 parcial |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 s | Red de respaldo + lookup de trayectorias | No declarada en conjunto; Apache-2.0 parcial |
| sock-ca3-n19b | jrubiosainz | 4,758 s | No disponible en la información | No disponible |
| gin-sock-c19 | GinDuck | 4,759 s | No disponible en la información | No disponible |

No se dispone de datos de parámetros, contexto ni rendimiento fuera de la Arena para estos modelos comparables.

## Limitaciones y advertencias

- Sesgo in-sample: fuera de las cinco semillas oficiales, el fichero se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: los replays solo son fiables en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; dos semillas quedan a 0,0014 pasos de un tick y el redondeo de otra CPU puede romperlas.
- Ventaja mínima: unos pocos milisegundos de ventaja pueden igualarse o superarse fácilmente tomando las filas y puliendo las colas.
- Licencia ambigua: el repositorio en su conjunto no está etiquetado Apache-2.0; varias fuentes (HlibPlakhtii, jrubiosainz, lphatnguyen) no declaran licencia y sus partes no se relicencian aquí. El uso comercial queda sin garantías claras.
- Riesgo de retirada: el autor no consultó a los autores de las trayectorias de origen y ofrece retirar la entrada si alguno se opone.
- No apto para robot real: las acciones grabadas están muy fuera de lo que se pediría a servos físicos; no debe cargarse en un MicroDuck físico.
- Sin datos de idiomas ni de sesgos aplicables: no es un modelo de lenguaje, por lo que las advertencias habituales de alucinación o sesgo lingüístico no aplican, pero sí la de sobreajuste al simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ad
- Modelo base v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup: https://huggingface.co/a1rb4Ck/microduck-heist
- Perfil de Pollen Robotics: https://huggingface.co/pollen-robotics
