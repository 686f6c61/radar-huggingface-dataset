# SathapanaC/thailand-pm25-models

## Resumen

`SathapanaC/thailand-pm25-models` es un repositorio de modelos de aprendizaje automatico clasico para el pronostico horario de PM2.5 en Tailandia, desarrollado por el usuario SathapanaC y publicado bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal profunda: contiene un conjunto de modelos de regresion (Ridge, LightGBM y una hibridacion Ridge + LightGBM) entrenados por ciudad y por horizonte temporal para predecir la mediana horaria de PM2.5 de las estaciones de la red del Departamento de Control de la Contaminacion de Tailandia a 6 y 24 horas vista.

El repositorio cubre siete ciudades (Bangkok, Chiang Mai, Chiang Rai, Hat Yai, Khon Kaen, Nan y Rayong) y dos horizontes (+6h y +24h), lo que da 14 combinaciones ciudad-horizonte. Para cada una se guarda un `model.json` con las caracteristicas, los resultados de validacion cruzada, las anchuras de los intervalos calibrados y la ventana de entrenamiento; los modelos LightGBM se serializan ademas en `model.lgb.txt`, el formato de texto nativo de LightGBM. El autor destaca que no se incluyen ficheros pickle, de modo que cargar el repositorio no ejecuta codigo arbitrario.

Su relevancia practica radica en que ofrece predicciones horarias servidas mediante un job de GitHub Actions y en que compara sistematicamente contra lineas base (persistencia, naive estacional, CAMS en bruto) con validacion de ventana expansiva y un hueco igual al horizonte, lo que evita fugas de informacion temporal. La limitacion principal es la escasez de historico: las ventanas de entrenamiento abarcan solo semanas (del 1 de octubre al 22 de diciembre de 2026), sin datos de la temporada de quemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular y de series temporales: Ridge, LightGBM (residuos sobre CAMS) e hibrido Ridge + LightGBM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el pronostico usa ventanas de caracteristicas historicas definidas en `model.json` y horizontes de +6h y +24h |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `model.json` (caracteristicas, resultados de CV, intervalos, ventana de entrenamiento) y `model.lgb.txt` (texto nativo de LightGBM) |
| Pipeline | `time-series-forecasting` |
| Cobertura geografica | 7 ciudades de Tailandia: Bangkok, Chiang Mai, Chiang Rai, Hat Yai, Khon Kaen, Nan, Rayong |
| Horizontes de prediccion | +6h y +24h |
| Ficheros prohibidos | Sin pickle; no se ejecuta codigo al cargar |

## Arquitectura y entrenamiento

Cada celda ciudad-horizonte ejecuta una seleccion de campeon entre seis candidatos: persistencia, naive estacional, CAMS en bruto, regresion Ridge, y dos variantes de LightGBM. El campeon es el de menor MAE fuera de pliegue (out-of-fold) obtenido con validacion cruzada de ventana expansiva y un hueco temporal igual al horizonte, una precaucion estandar para evitar que caracteristicas del futuro inmediato filtren informacion al conjunto de entrenamiento.

La hibridacion Ridge + LightGBM, que gana en buena parte de las celdas, combina un componente lineal con regularizacion L2 y un arbol de decision reforzado por gradiente que modeliza los residuos. En algunas celdas (Hat Yai +24h, Khon Kaen +24h) el campeon es un LightGBM puro entrenado sobre el residuo de CAMS; en otras (Bangkok +24h, Nan +24h) se emplea un Ridge agrupado con variables regionales. Las filas de entrenamiento oscilan entre 1890 y 1989 cuando el modelo es por ciudad, y entre 13446 y 13605 cuando el Ridge agrupado compartido entre ciudades. Todos los modelos se entrenaron con datos entre el 1 de octubre de 2026 y el 22 de diciembre de 2026.

## Capacidades

- Pronostico horario de PM2.5 a 6 y 24 horas vista para la mediana de ciudad de siete estaciones urbanas de Tailandia.
- Calibracion de intervalos de prediccion al 80 por ciento (bandas de incertidumbre en microgramos por metro cubico).
- Seleccion automatica del modelo campeon entre seis candidatos segun el MAE fuera de pliegue.
- Integracion con datos satelitales de CAMS como caracteristica o como base residual.
- Serializacion en formatos seguros (JSON y texto de LightGBM) sin deserializacion de objetos ejecutables.
- Servicio horario automatizado mediante un job de GitHub Actions en el repositorio fuente.
- No ofrece capacidades linguisticas, de generacion de texto, de razonamiento, de vision, ni tool calling.

## Casos de uso

- Cuadro de mando de calidad del aire para municipalidades: cargar el `model.json` de Bangkok y el `model.lgb.txt` correspondiente para actualizar cada hora el pronostico a +6h y +24h y cruzar con umbrales regulatorios.
- Avisos tempranos a poblacion sensible: usar las bandas de confianza del 80 por ciento (por ejemplo, ±7,01 µg/m³ en Bangkok +6h) para decidir si se notifica a escuelas o personas con patologias respiratorias.
- Investigacion sobre la mejora aportada por CAMS: el autor reporta MAE simultaneos de los modelos campeones y de CAMS en bruto (por ejemplo, 3,78 frente a 7,26 µg/m³ en Chiang Mai +6h), lo que permite cuantificar el valor anadido del postprocesado.
- Planificacion de actividades al aire libre en instalaciones deportivas: consultar el pronostico a +6h de la ciudad correspondiente para programar entrenamientos en las horas de menor concentracion.
- Prototipado rapido de modelos de aire en otros paises: la estructura de carpetas por ciudad y horizonte y la ausencia de pickle facilitan portar el pipeline con datos locales de sensores.
- Evaluacion de metodologias de seleccion de modelos: la validacion de ventana expansiva con hueco igual al horizonte y las seis lineas base son un banco de pruebas reutilizable para tareas de prediccion de series cortas.
- Educacion y aprendizaje practico: caso didactico de hibridacion de modelos lineales y arboles con cuantificacion de incertidumbre sobre datos reales de contaminacion.

## Benchmarks y rendimiento

Resultados de validacion fuera de pliegue reportados en la model card (MAE en µg/m³, menor es mejor). Las columnas de CAMS y persistencia sirven de linea base.

| Ciudad | Horizonte | Campeon | CV MAE | CAMS MAE | Persistencia MAE | Banda 80 % | Filas de entrenamiento |
|---|---|---|---|---|---|---|---|
| bangkok | +6h | Pooled Ridge + LightGBM hybrid | 5,46 | 7,78 | 6,85 | ±7,01 | 13605 |
| bangkok | +24h | Pooled Ridge (+ regional) | 6,43 | 7,98 | 8,47 | ±15,26 | 13446 |
| chiang_mai | +6h | Ridge regression | 3,78 | 7,26 | 5,73 | ±6,86 | 1989 |
| chiang_mai | +24h | Pooled Ridge + LightGBM hybrid | 4,30 | 7,05 | 4,96 | ±7,52 | 13446 |
| chiang_rai | +6h | Pooled Ridge + LightGBM hybrid | 5,35 | 9,80 | 7,92 | ±11,48 | 13605 |
| chiang_rai | +24h | Pooled Ridge + LightGBM hybrid | 5,72 | 9,23 | 6,54 | ±12,98 | 13446 |
| hat_yai | +6h | Ridge regression | 1,84 | 2,58 | 2,21 | ±2,97 | 1923 |
| hat_yai | +24h | LightGBM (CAMS residual) | 1,85 | 2,52 | 2,13 | ±3,23 | 1890 |
| khon_kaen | +6h | Ridge regression | 8,27 | 16,07 | 12,64 | ±10,41 | 1956 |
| khon_kaen | +24h | LightGBM (CAMS residual) | 8,47 | 16,34 | 10,99 | ±12,92 | 1938 |
| nan | +6h | Ridge regression | 5,62 | 18,03 | 8,00 | ±10,59 | 1905 |
| nan | +24h | Pooled Ridge (+ regional) | 6,22 | 18,34 | 6,54 | ±5,66 | 13446 |
| rayong | +6h | Ridge regression | 6,16 | 13,12 | 10,70 | ±7,04 | 1970 |
| rayong | +24h | Pooled Ridge + LightGBM hybrid | 6,97 | 13,31 | 9,20 | ±20,04 | 13446 |

En todos los casos el campeon supera a CAMS en bruto y a las lineas base de persistencia y naive estacional. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ya que la tarea no es de lenguaje natural.

## Requisitos de hardware

- Inferencia en CPU: los modelos Ridge y LightGBM de este tamano (hasta 13605 filas de entrenamiento y caracteristicas tabulares) se ejecutan en CPU en milisegundos; no se publican mediciones de latencia ni de throughput.
- VRAM: no se requiere GPU; la huella de memoria en RAM es del orden de megabytes, propia de un `model.json` y un `model.lgb.txt`.
- GPU recomendadas: no aplican; cualquier CPU moderna es suficiente.
- Compatibilidad con GPU de consumo: irrelevante, no necesita aceleracion GPU para inferencia en produccion.
- Opciones de despliegue: carga directa de `model.json` y `model.lgb.txt` con la biblioteca LightGBM y con el codigo del repositorio fuente; orquestacion mediante el job de GitHub Actions del propio repositorio. No hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI, que son incompatibles con este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el autor solo indica que el servicio emite pronosticos cada hora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SathapanaC/thailand-pm25-models (este) | No aplica (modelos tabulares) | No aplica; horizontes +6h y +24h | 1,84 a 8,47 µg/m³ segun ciudad y horizonte | MIT | Hugging Face, 0 descargas, 0 likes |
| CAMS en bruto (referencia del propio autor) | No disponible | No aplica | 2,52 a 18,34 µg/m³ | Servicio Copernicus, no es un modelo abierto en HF | Datos de CAMS |
| Persistencia (linea base) | 0 | No aplica | 2,13 a 12,64 µg/m³ | No aplica | Implementacion trivial |
| Naive estacional (linea base) | 0 | No aplica | No disponible en la model card | No aplica | Implementacion trivial |

No se dispone de otros modelos comparables en la informacion proporcionada; cualquier comparacion con modelos de forecasting neuronal de contaminacion no estaria respaldada por datos.

## Limitaciones y advertencias

- Historico de entrenamiento corto: las ventanas abarcan semanas (del 1 de octubre al 22 de diciembre de 2026), no anos. El rendimiento en regimenes estacionales no vistos, especialmente la temporada de quemas, no esta validado.
- Sin datos de la temporada de quemas salvo que la ventana de entrenamiento lo incluya, segun indica el propio autor.
- Las predicciones son la mediana a escala de ciudad, no un valor a nivel de calle; no deben usarse para decisiones precisas por distrito.
- No es un aviso oficial: el propio repositorio advierte de que sus salidas no constituyen una recomendacion regulatoria.
- Los intervalos del 80 por ciento son anchos en algunas celdas (por ejemplo, ±20,04 µg/m³ en Rayong +24h), lo que limita su utilidad como alerta fina.
- La incertidumbre crece claramente al pasar de +6h a +24h en varias ciudades (Nan: ±10,59 a ±5,66; Bangkok: ±7,01 a ±15,26), sin patron explicito de calibracion por horizonte.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de adopcion publica y de revision independiente.
- La licencia MIT permite uso comercial sin restricciones, pero la seccion de idiomas figura como no disponible y el modelo no genera texto, por lo que no debe presentarse como un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SathapanaC/thailand-pm25-models
- Repositorio fuente con el job de GitHub Actions: no disponible como URL en la informacion proporcionada
- Documentacion de CAMS: no disponible como URL en la informacion proporcionada
- Paper o blog del autor: no disponible
