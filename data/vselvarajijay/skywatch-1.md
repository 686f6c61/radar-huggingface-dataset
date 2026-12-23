# vselvarajijay/skywatch-1

## Resumen

Skywatch-1 es un modelo del mundo (world model) auto-supervisado del espacio aéreo alrededor de aeropuertos, publicado por vselvarajijay como vista previa de investigación. Lee las dos últimas horas de tráfico dentro de un radio de 60 millas náuticas de un aeropuerto junto con la meteorología más reciente y predice la posición de cada aeronave entre 1 y 15 minutos en el futuro; también genera embeddings por aeronave y del espacio aéreo completo.

Se trata de un JEPA (Joint-Embedding Predictive Architecture) de 47 millones de parámetros que aprende prediciendo el embedding de lo que viene después, en lugar de reconstruir los informes ADS-B en bruto. Como las entradas no incluyen nombres de aeropuerto, diseño de pistas ni procedimientos, el modelo puede ejecutarse en aeropuertos que nunca ha visto; los resultados publicados corresponden a Seattle, Boston y Honolulu.

Su relevancia actual radica en que aplica el paradigma JEPA a datos de vigilancia aeronáutica (ADS-B) y a series temporales geoespaciales, con código abierto, pesos de 189 MB y ejecución viable en CPU. No obstante, es un checkpoint temprano y el propio autor advierte explícitamente de que no debe usarse para vuelo, control de tráfico aéreo ni ninguna aplicación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint-Embedding Predictive Architecture), auto-supervisada, orientada a modelado del mundo |
| Parametros totales | 47.206.391 (47 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2 horas de historial de tráfico (8 ventanas de 15 minutos); horizontes de predicción de 1, 2, 5, 10 y 15 minutos, y predicción de embedding hasta 60 minutos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | other / research-preview |
| Formato de pesos | safetensors (librería PyTorch; pesos de 189 MB, repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

Skywatch-1 es un JEPA de 47 M de parámetros que trabaja sobre ventanas temporales de 15 minutos. Cada muestra contiene 12 ventanas: 8 pasadas, que son las que el modelo lee, y 4 futuras, que se usan para comparar el embedding observado con el predicho (`predicted` devuelve `[B, 4, 384]` para los horizontes de 15, 30, 45 y 60 minutos). El contexto global se resume en un vector de 384 dimensiones que codifica las dos horas previas. Además, el modelo produce embeddings por aeronave (`[M, 384]`) tras atender al resto del tráfico y a la meteorología, junto con un parche propio de 192 dimensiones correspondiente al último minuto de cada aeronave.

El entrenamiento es auto-supervisado sobre informes ADS-B y datos meteorológicos; el objetivo es predecir el embedding del futuro, no reconstruir los informes crudos. Los datos de test publicados abarcan del 14 de noviembre al 13 de diciembre de 2026. Como referencia interna, el autor menciona un «earlier model» entrenado con 22 regiones y 22 días. No se detallan en la información disponible el número exacto de tokens o muestras de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Una innovación práctica relevante es la mezcla probabilística (`mixture`, con 5 componentes a 5, 10 y 15 minutos) y la cabeza de resultado (`outcome`, con la probabilidad de estar en vuelo dentro del área, en tierra, fuera del área o fuera de cobertura), que añaden incertidumbre y estado a las predicciones puramente geométricas. Las entradas no contienen nombres de aeropuerto, pistas ni procedimientos, lo que permite la transferencia a aeropuertos no vistos.

## Capacidades

- Predicción de trayectoria por aeronave a 1, 2, 5, 10 y 15 minutos: posición (km este, km norte, altitud en miles de pies), velocidad respecto al suelo (`gs_kt`), rumbo (`track_deg`) y velocidad vertical (`vrate_kfpm`).
- Predicción de embedding del espacio aéreo a 15, 30, 45 y 60 minutos.
- Embeddings por aeronave con atención al resto del tráfico y a la meteorología, más el identificador ICAO (`hexid`).
- Embeddings de ventana de 15 minutos y de contexto de dos horas.
- Salida probabilística de estado: mezcla de 5 componentes y probabilidades de resultado (en vuelo, en tierra, fuera del área, fuera de cobertura).
- Indicador `fresh` para filtrar aeronaves cuyo último informe supera los 60 s respecto al corte.
- Transferencia a aeropuertos no vistos durante el entrenamiento.
- No incluye generación de texto, visión, tool calling ni capacidades de agentes.

## Casos de uso

- Investigación en predicción de trayectorias: uso directo de `own_forecasts` frente a una línea recta de referencia u otros baselines, con reproducción mediante `examples/evaluate.py`.
- Predicción de flujo de tráfico aeroportuario: los embeddings del espacio aéreo a 15-60 minutos permiten estimar cómo evolucionará la carga de tráfico en el entorno del aeropuerto.
- Transferencia a nuevos aeropuertos: como las entradas omiten pistas y procedimientos, el modelo puede evaluarse en aeropuertos no vistos (Seattle, Boston y Honolulu se usan como held-out).
- Detección de anomalías (go-arounds, esperas, trayectorias inusuales): el autor la señala como aplicación natural, aunque no se ha evaluado en este checkpoint.
- Análisis de embeddings para estudiar qué representa el modelo: comparación entre el parche propio de 192 dimensiones y el embedding contextual de 384 dimensiones para hallar patrones de interacción entre aeronaves.
- Investigación sobre JEPA en series temporales: base reproducible para comparar el paradigma predictivo-en-embedding frente a modelos reconstructivos sobre datos ADS-B.
- Prototipado rápido en CPU: los pesos (189 MB) y un día de datos de Seattle (35 MB) permiten una ejecución de segundos en CPU.

## Benchmarks y rendimiento

Error mediano de posición en aeropuertos no vistos durante el entrenamiento, frente a una línea recta desde el último informe de cada aeronave (todas las aeronaves escuchadas en el minuto previo al corte). Mes de test: 14 de noviembre a 13 de diciembre de 2026. Menor es mejor.

| Horizonte | Seattle (modelo) | Seattle (línea recta) | Boston (modelo) | Boston (línea recta) | Honolulu (modelo) | Honolulu (línea recta) |
|---|---|---|---|---|---|---|
| 1 min | 0,32 km | 0,33 km | 0,47 km | 0,52 km | 0,46 km | 0,53 km |
| 2 min | 0,90 km | 1,15 km | 1,14 km | 1,46 km | 1,26 km | 1,67 km |
| 5 min | 3,46 km | 7,77 km | 4,13 km | 8,26 km | 4,46 km | 9,03 km |
| 10 min | 8,70 km | 25,15 km | 9,27 km | 23,75 km | 10,74 km | 27,47 km |
| 15 min | 12,99 km | 42,35 km | 13,23 km | 37,99 km | 16,68 km | 43,84 km |

A 5 minutos el modelo reduce aproximadamente a la mitad el error de la línea recta. El propio autor advierte de que la línea recta es un baseline débil y remite a la sección de evaluación del repositorio para un baseline más estricto y para conocer los puntos débiles. La model card se corta al indicar que las puntuaciones de recuento de tráfico para el mes de test están finalizadas, pero no incluye más números en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 47 M de parámetros en safetensors y 189 MB de pesos, la inferencia en FP32 requiere menos de 1 GB de memoria.
- GPU recomendada: no especificada; el modelo es tan pequeño que cualquier GPU sirve, y el propio autor indica que la GPU es opcional.
- Cabe en GPU de consumo (RTX 4090, RTX serie 30/20, etc.) y también en CPU: el quickstart toma unos segundos en CPU tras descargar pesos y datos.
- Opciones de despliegue: librería PyTorch propia del autor (`skywatch`, instalable con `pip install -e .`), carga mediante `sw.load(device="cpu" | "cuda")`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; solo se indica ejecución en segundos para un día de datos de Seattle en CPU.
- Python 3.10 o superior.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. No obstante, el baseline empírico publicado es la extrapolación en línea recta desde el último informe ADS-B, cuyos errores figuran en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Error a 5 min (Seattle) |
|---|---|---|---|---|---|
| Skywatch-1 | 47 M | 2 h (8 ventanas de 15 min) | JEPA auto-supervisado sobre ADS-B y meteorología | research-preview | 3,46 km |
| Línea recta (baseline) | No aplica | Último informe | Extrapolación lineal | No aplica | 7,77 km |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso restringido: no debe emplearse para vuelo, control de tráfico aéreo, separación de aeronaves ni decisiones de seguridad.
- Checkpoint temprano: pesos, resultados e interfaces pueden cambiar sin aviso; el autor recomienda fijar una revisión (commit) para reproducibilidad.
- Fiabilidad condicionada: las cabezas de posición solo se entrenaron con aeronaves escuchadas en los 60 s previos al corte; hay que comprobar el campo `fresh` y tratar como no fiables las predicciones del resto.
- Desfase temporal: cada predicción corresponde al corte más minutos × 60 − 10 s; esto coincidió con el objetivo de entrenamiento para el 77 % de las aeronaves en las muestras de test.
- Evaluación limitada: los resultados provienen de tres aeropuertos (Seattle, Boston y Honolulu) durante un único mes; en aeropuertos no probados hay que validar antes.
- Detección de anomalías no evaluada en este checkpoint.
- Contexto de entrada fijo: 8 ventanas de 15 minutos (dos horas); no se dispone de datos sobre sesgos específicos, alucinación (no es un modelo generativo de texto) ni soporte multilingüe.
- Licencia `research-preview` bajo «other»: restricciones de uso comercial no detalladas; revisar los términos antes de cualquier uso en producción.
- Sin datos sobre cuantización ni despliegue en motores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/vselvarajijay/skywatch-1
- Código: https://github.com/vselvarajijay/skywatch
- Datos de test: https://huggingface.co/datasets/vselvarajijay/skywatch-1-data
- Informar de problemas: https://github.com/vselvarajijay/skywatch/issues/new/choose
- Módulo de inferencia: https://github.com/vselvarajijay/skywatch/blob/main/skywatch/inference.py
- Banner: https://huggingface.co/vselvarajijay/skywatch-1/resolve/main/assets/banner.png
