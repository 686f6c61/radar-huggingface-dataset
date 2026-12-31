# tangata/orbitsift-d25-real-or-junk

## Resumen

OrbitSift-D25 real-or-junk es una red neuronal pequena (131.665 parametros, 0,5 MB) que clasifica detecciones astronomicas del catalogo OrbitSift-D25 y asigna a cada fila una puntuacion (logit) que indica si parece un objeto real (asteroide o cuerpo distante) o ruido instrumental (rayos cosmicos, picos de ruido, halos, pixeles defectuosos). Lo desarrolla Misha Sychoff (@TangataNui) en diciembre de 2026 y se publica bajo licencia CC BY 4.0 para los pesos y MIT para el codigo.

El modelo no procesa imagenes: trabaja exclusivamente con la tabla del catalogo, usando la deteccion, sus vecinos mas cercanos en la misma exposicion y lo observado en esa posicion en otras exposiciones. El catalogo subyacente contiene 1.800 millones de detecciones de DECam. Con 131.601 parametros y 0,5 MB, puede ejecutarse sin GPU, lo que lo hace relevante para filtrar grandes volumenes de detecciones astronomicas en hardware modesto.

La motivacion practica es sustituir el corte heuristico sugerido en el README del catalogo (`n_cov >= 2`, sin `gaia`, sin `ls`, sin flags 1, 2 u 8) por un filtro aprendido. Segun el autor, a igual porcentaje de cuerpos distantes conocidos conservados, la red deja 25 veces menos filas ajenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena (MLP sobre caracteristicas tabulares; arquitectura interna no detallada) |
| Parametros totales | 131.665 (131.601 segun la model card; 131.665 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular por fila) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de 0,5 MB; no se documenta cuantizacion) |
| Idiomas soportados | No disponible (no aplica: entrada tabular numerica) |
| Licencia | CC BY 4.0 (pesos y tabla); MIT (codigo) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Se trata de una red neuronal de 131.601 parametros que opera como clasificador tabular. La entrada no son imagenes sino caracteristicas derivadas del catalogo OrbitSift-D25: la propia deteccion, sus vecinos mas cercanos en la misma exposicion y lo observado en otras exposiciones en esa misma posicion del cielo. La model card no detalla el numero de capas ni la dimension de las representaciones intermedias.

El entrenamiento se construyo sobre orbitas de 1,5 millones de asteroides del JPL Small-Body Database, integradas con el Sol y los ocho planetas, incluyendo tiempo de luz y posicion del observatorio, hasta el instante de cada una de las 149.416 exposiciones. Una deteccion a menos de 0,6 arcosegundos de una posicion predicha en la misma exposicion se etiqueta como real: 9,8 millones de filas y 1,13 millones de asteroides. El desplazamiento medio es de 0,14 arcosegundos y las predicciones desplazadas indican que aproximadamente el 0,03 % de las coincidencias son casuales. De 12.762 mosaicos se tomaron 3.000, con 3,6 millones de filas reales y, para cada una, una fila no emparejada de la misma exposicion; ambos grupos se ponderaron a la misma distribucion de brillo relativo al limite de la exposicion para evitar que la red aprenda simplemente que "debil implica ruido". Cada quinta noche se reservo para prueba, dejando 5,7 millones de filas de entrenamiento. Todos los cuerpos mas alla de 30 au quedaron fuera del entrenamiento.

## Capacidades

- Clasificacion tabular de detecciones astronomicas: asigna a cada fila un logit (no una probabilidad).
- Puntuacion por lotes de mosaicos de un grado cuadrado (`Scorer.tile`) y de listas de filas propias (`Scorer.rows`) con columnas `ra`, `dec` y `expnum`.
- Filtrado de detecciones de asteroides de cualquier brillo.
- Filtrado de cuerpos distantes (mas alla de 30 au), con umbral recomendado de -1 en lugar de 0.
- Generacion de un catalogo auxiliar `distant_bodies_in_d25.csv` con 8.845 detecciones de 1.738 cuerpos conocidos mas alla de 30 au.
- Extraccion por mosaicos de un grado cuadrado mediante CLI (`python d25_score.py`) con umbral y `max_match`.
- Excluye explicitamente las filas que son promedios de varias exposiciones (`dt > 0`), que no reciben puntuacion.
- No utiliza la columna `gaia` por restricciones de licencia no comercial.

## Casos de uso

- Limpieza de catalogos astronomicos masivos: filtrar las 1.800 millones de detecciones de OrbitSift-D25 antes de trazar orbitas candidatas. La red reduce aproximadamente 25 veces las filas ajenas a igual tasa de recuperacion de cuerpos distantes conocidos respecto al corte heuristico del README.
- Busqueda de objetos transneptunianos: aplicar el umbral de -1 sobre mosaicos filtrados previamente con `max_match=1` para conservar en torno al 90 % de los cuerpos distantes conocidos con un 11 % de filas ajenas.
- Descubrimiento de asteroides en noches no usadas en entrenamiento: con el umbral 0,7 se conserva el 95 % de los asteroides conocidos y el 3,0 % de filas ajenas, lo que acelera las campanas de seguimiento.
- Reduccion de candidatos para inspeccion visual: al no necesitar GPU y tardar entre 1 y 7 segundos por mosaico (75 segundos en el caso mas denso, COSMOS con 1,5 millones de filas), puede ejecutarse en portatiles o nodos de calculo pequenos antes de revisar imagenes a mano.
- Analisis de campo (COSMOS y similares): procesar mosaicos densos con 3,4 GB de memoria y filtrar un 90 % del ruido estimado antes de los pasos de ajuste orbital.
- Construccion de catalogos derivados con valor cientifico: usar `distant_bodies_in_d25.csv` como base para estudios de objetos mas alla de 30 au, que incluye casos como Sedna, 2012 VP113 y Gonggong.
- Integracion en pipelines de investigacion reproducibles: el codigo MIT y los scripts de entrenamiento (`training_1_predict_positions.py` a `training_4_train.py`) permiten reentrenar o adaptar el filtro a otras campanas con requisitos distintos de falso positivo.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval, GSM8K ni benchmarks convencionales (no aplican). Si detalla metricas de recuperacion y contaminacion:

**Cuerpos distantes** (objetos conocidos mas alla de 30 au, a menos de 1,5 magnitudes del limite de la exposicion; 7.847 detecciones; ningun cuerpo mas alla de 30 au se uso en entrenamiento). "Otras filas" son filas no emparejadas de las mismas exposiciones y mismo brillo:

| Metodo | Cuerpos conocidos conservados | Otras filas conservadas |
|---|---|---|
| Corte sugerido | 51 % | 39 % |
| Red, score > 2,3 | 51 % | 1,5 % |
| Red, score > 0,36 | 80 % | 5,9 % |
| Red, score > -1,0 | 90 % | 11 % |
| Red, score > -2,3 | 95 % | 18 % |

**Asteroides** de cualquier brillo en noches no usadas en entrenamiento (711.637 detecciones). "Otras filas" son filas no emparejadas de esas noches:

| Metodo | Asteroides conocidos conservados | Otras filas conservadas |
|---|---|---|
| Corte sugerido | 80 % | 66 % |
| Red, score > 2,7 | 80 % | 0,9 % |
| Red, score > 0,7 | 95 % | 3,0 % |
| Red, score > -0,6 | 98 % | 5,4 % |

Las "otras filas" no son todas ruido: pueden incluir objetos no descubiertos, por lo que la ultima columna es un limite superior del ruido remanente. Tiempo de proceso: 1 a 7 segundos por mosaico; 75 segundos y 3,4 GB en el mosaico mas denso (COSMOS, 1,5 millones de filas).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la practica; el pack de pesos ocupa 0,5 MB y la model card indica "no GPU needed".
- GPU recomendadas: ninguna imprescindible. Cualquier CPU moderna sirve; el factor limitante es la memoria RAM y el tiempo de lectura de los Parquet.
- Memoria: menos de 2 GB para un mosaico tipico; 3,4 GB en el mosaico mas denso probado.
- Cabe en GPU consumer sin problema en terminos de memoria, pero el cuello de botella es el I/O, no el calculo.
- Opciones de despliegue: ejecucion directa con PyTorch (`d25_score.py`), tanto como API Python (`Scorer`) como por CLI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: 1 a 7 segundos por mosaico de un grado cuadrado; 75 segundos para 1,5 millones de filas en COSMOS.
- Dependencias: numpy, pandas, pyarrow, scipy, torch, safetensors.

## Comparativa con modelos similares

No se han documentado modelos comparables en la informacion disponible. La comparativa mas cercana es la que hace el propio autor frente al corte heuristico del catalogo (`n_cov >= 2`, sin `gaia`, sin `ls`, sin flags 1, 2 u 8): la red reduce las filas ajenas entre 25 y 80 veces segun el umbral, segun sus cifras.

## Limitaciones y advertencias

- La salida es un logit, no una probabilidad de que el objeto sea real ni de que sea nuevo.
- Entrenada sobre todo con asteroides, que se mueven. Los cuerpos distantes apenas se desplazan en una noche y sus detecciones repetidas parecen una fuente fija, por lo que reciben puntuaciones mas bajas que un asteroide de brillo equivalente; por eso hay que usar -1 como umbral en ese caso, no 0.
- Las filas que son promedio de varias exposiciones (`dt > 0`) no reciben puntuacion.
- Los ficheros `noisy_ra_*` no se usaron ni se probaron.
- No entrena con supernovas, flares u otros eventos reales que no se mueven; muchos puntuan bien, pero no se midio su frecuencia.
- Todos los cuerpos mas alla de 30 au quedaron fuera del entrenamiento, de modo que el rendimiento en esa poblacion se evalua solo por reserva, no por ejemplo visto.
- La columna `gaia` no se utiliza por su licencia no comercial; segun el autor su exclusion no afecto a los resultados.
- Uso comercial: los pesos y la tabla estan bajo CC BY 4.0; el codigo bajo MIT. La licencia no comercial de `gaia` puede afectar a quien integre esa columna por su cuenta.
- Los scripts de entrenamiento estan en ruso y contienen rutas locales, por lo que requieren adaptacion para reproduccion directa.
- Los scripts y la red no calculan incertidumbre calibrada; el umbral debe ajustarse a la proporcion de contaminacion aceptable en cada tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tangata/orbitsift-d25-real-or-junk
- Dataset OrbitSift-D25: https://huggingface.co/datasets/gioelecer/OrbitSift-D25
- DOI del catalogo (Zenodo): https://doi.org/10.5281/zenodo.25800843
- Articulo arXiv:2611.14330: https://arxiv.org/abs/2611.14330
- Articulo arXiv:2612.01499: https://arxiv.org/abs/2612.01499
- Perfil del autor: https://x.com/TangataNui
