# saitejabandaru/global-food-delivery-eta

## Resumen

`saitejabandaru/global-food-delivery-eta` es un modelo de regresion tabular basado en CatBoost (ensemble de arboles con gradient boosting) desarrollado por Sai Teja Bandaru. Su objetivo es predecir el tiempo estimado de llegada (ETA, en minutos) de entregas de comida a partir de variables tabulares como distancia geografica, condiciones meteorologicas, densidad de trafico, tipo de vehiculo, ciudad y marcas temporales.

No es un modelo de lenguaje ni una red neuronal: es un regresor tabular entrenado sobre mas de 45.000 registros de entregas, con ingenieria de caracteristicas (distancia Haversine, codificacion ciclica de horas y dias de la semana, terminos de interaccion binarios) y optimizacion de hiperparametros con Optuna (15 trials, validacion cruzada de 5 folds). Se publico originalmente en Kaggle con DOI y se ha replicado en Hugging Face con los mismos archivos.

Su relevancia es practica: sirve como linea base de alta precision para problemas de logistica y ETA en plataformas de reparto, con un MAE en validacion cruzada de 3,076 minutos y un R2 de 0,831, lo que supone una reduccion del 59 % del error frente a la prediccion por media (7,59 minutos). El repositorio ocupa 0,0 GB y contiene el modelo en formato binario `.cbm` de CatBoost junto con artefactos de analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CatBoost Regressor (ensemble de arboles, gradient boosting) |
| Parametros totales | no disponible (modelo basado en arboles, no en pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (formato binario `.cbm`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cbm` (CatBoost binary model) y `model_metadata.joblib` |
| Entrada | DataFrame de pandas con 37 caracteristicas tabulares |
| Salida | float continuo: ETA en minutos |
| Funcion objetivo | MAE / RMSE |
| Entrenamiento | Validacion cruzada 5-fold, 15 trials de Optuna HPO |
| Tamano del repositorio | 0,0 GB |
| Libreria | catboost |
| Pipeline | tabular-regression |

## Arquitectura y entrenamiento

El modelo es un `CatBoostRegressor`, es decir, un ensemble de arboles de decision entrenado con gradient boosting sobre caracteristicas tabulares. CatBoost gestiona de forma nativa las variables categoricas (City, Vehicle Type, Order Type) mediante codificacion por objetivo y target statistics, sin necesidad de one-hot encoding manual. El objetivo de optimizacion combina MAE y RMSE.

El conjunto de entrenamiento consta de mas de 45.000 registros de entregas con ubicaciones geoespaciales, densidad de trafico, condiciones meteorologicas y marcas temporales. La ingenieria de caracteristicas incluye: `distance_km` calculada mediante la formula de Haversine a partir de coordenadas; terminos de interaccion binarios como `is_bad_weather`, `is_jam` e `is_lunch_rush`; codificacion ciclica del tiempo (`hour_sin`, `dow_cos`); y una variable numerica de trafico (`traffic_numeric`). En total, el modelo consume 37 caracteristicas. El ajuste se realizo con validacion cruzada de 5 folds y 15 trials de optimizacion bayesiana con Optuna. El modelo puede refinarse posteriormente con `.fit(..., init_model=model)` sobre datos nuevos.

## Capacidades

- Regresion tabular para prediccion de ETA en minutos a partir de 37 caracteristicas.
- Manejo nativo de variables categoricas (ciudad, tipo de vehiculo, tipo de pedido) sin preprocesado adicional.
- Ingenieria de caracteristicas geoespaciales incorporada en el pipeline de entrada (distancia Haversine).
- Codificacion ciclica de variables temporales (hora del dia, dia de la semana).
- Modelado de interacciones entre condiciones (clima adverso, atasco, hora punta de almuerzo).
- Interpretabilidad mediante artefactos SHAP y de importancia de caracteristicas incluidos en el repositorio.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Estimacion de ETA en plataformas de reparto: el modelo predice el tiempo de entrega en minutos a partir de la distancia Haversine, el trafico y el clima, con un MAE de 3,076 minutos en validacion cruzada, adecuado para mostrar al cliente una ventana de entrega fiable.
- Enrutamiento y asignacion de repartidores: usar la ETA predicha como coste en un optimizador de asignacion de pedidos a repartidores, priorizando pedidos con mayor tiempo estimado o zonas con atasco (`is_jam`).
- Ajuste dinamico de promesas de entrega: integrar el modelo en el checkout para calcular la ventana de entrega en funcion de la ciudad, el tipo de vehiculo y la hora punta (`is_lunch_rush`), reduciendo incumplimientos.
- Analisis de impacto del clima y el trafico: emplear los artefactos SHAP y de importancia de caracteristicas para cuantificar cuanto contribuyen `is_bad_weather`, `is_jam` y `traffic_numeric` al retraso, y disenar politicas operativas.
- Deteccion de anomalias operativas: comparar la ETA real con la predicha; desviaciones grandes pueden senalar incidencias en la ruta, repartidores o restaurantes.
- Planificacion de capacidad por franjas horarias: agregar predicciones por hora y dia de la semana (gracias a `hour_sin` y `dow_cos`) para dimensionar turnos de repartidores en horas punta.
- Linea base para modelos mas complejos: el modelo sirve como referencia cuantitativa (MAE 3,076, R2 0,831) frente a la que evaluar modelos de deep learning o de series temporales en el mismo problema de logistica.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| MAE (validacion cruzada) | 3,076 minutos | 5-fold CV |
| RMSE (validacion cruzada) | 3,856 minutos | 5-fold CV |
| R2 | 0,831 | 5-fold CV |
| Reduccion de error vs. media | 59 % | Baseline de media: 7,59 minutos |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; CatBoost en inferencia sobre datos tabulares se ejecuta en CPU y el modelo `.cbm` es de tamano reducido (repositorio de 0,0 GB).
- GPU recomendadas: no requerida; la inferencia es viable en CPU. CatBoost admite entrenamiento con GPU (NVIDIA) de forma opcional, pero no es necesaria para servir el modelo.
- Cabe en cualquier equipo consumer: si, en CPU; no requiere GPU dedicada.
- Opciones de despliegue: carga directa con la libreria `catboost` en Python (`CatBoostRegressor().load_model(...)`), descarga via `huggingface_hub.hf_hub_download`, o exportacion a otros formatos soportados por CatBoost. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, la inferencia de un modelo de arboles de este tamano sobre lotes tabulares es del orden de milisegundos por lote en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Metrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saitejabandaru/global-food-delivery-eta` | CatBoost Regressor | 37 caracteristicas tabulares | MAE 3,076 min, R2 0,831 | Apache 2.0 | Hugging Face y Kaggle |
| XGBoost Regressor (referencia generica) | Gradient boosting | Tabular | no disponible | Apache 2.0 | Libreria open source |
| LightGBM Regressor (referencia generica) | Gradient boosting | Tabular | no disponible | MIT | Libreria open source |
| Random Forest Regressor (referencia generica) | Bagging de arboles | Tabular | no disponible | BSD-3 | scikit-learn |

No se dispone de resultados de benchmarks publicados para los modelos alternativos en el mismo dataset, por lo que la comparacion cuantitativa no esta disponible. La ventaja del modelo presentado es que incluye una linea base medida (MAE 3,076 min) y artefactos de interpretabilidad, mientras que las alternativas genericas requieren entrenamiento propio.

## Limitaciones y advertencias

- El modelo esta entrenado sobre un dataset concreto de mas de 45.000 registros; su rendimiento fuera de esa distribucion (otras ciudades, paises o condiciones operativas) no esta garantizado.
- Riesgo de deriva (drift): cambios en trafico, clima o flota pueden degradar las predicciones; se recomienda reentrenar periodicamente con datos recientes.
- La metrica de validacion es cruzada sobre el mismo dataset; no hay evaluacion en un conjunto de test externo ni en produccion.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor pide citar el DOI de Kaggle en publicaciones derivadas.
- El modelo espera exactamente las 37 caracteristicas con los nombres y codificaciones del pipeline de entrenamiento; un desajuste en el esquema de entrada produce predicciones incorrectas.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria del artefacto.
- No se dispone de informacion sobre sesgos, cobertura geografica exacta ni composicion detallada del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/global-food-delivery-eta
- Kaggle (origen): https://www.kaggle.com/models/saitejabandaruin/global-food-delivery-eta
- DOI: https://doi.org/10.34740/kaggle/m/739532
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
- Libreria CatBoost: https://catboost.ai/
