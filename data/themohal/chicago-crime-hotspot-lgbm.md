# themohal/chicago-crime-hotspot-lgbm

## Resumen

`themohal/chicago-crime-hotspot-lgbm` es un modelo de regresion tabular basado en LightGBM con objetivo de Poisson que predice el numero de delitos registrados al dia siguiente en cada celda H3 de resolucion 8 de la ciudad de Chicago. Lo desarrolla el usuario de Hugging Face `themohal` y se publica bajo la libreria `lightgbm` con la etiqueta `spatio-temporal`.

El modelo no es una red neuronal ni un modelo de lenguaje: es un gradient boosting de arboles entrenado sobre datos abiertos del City of Chicago Data Portal (registros desde 2021), con particiones temporales de entrenamiento (2022-2024), validacion (2025) y test (2026). Su relevancia es metodologica: sirve como referencia reproducible de forecasting espacio-temporal a granularidad de celda H3 res-8 (areas de unos 0,7 km²), un caso de uso habitual en analitica urbana y planificacion de recursos.

El rendimiento reportado en el conjunto de test es muy ajustado frente a la linea base: en el 5 % superior de celdas, `hit_rate` de 0,2099 frente a 0,2081 y `PAI` de 4,21 frente a 4,18. Es decir, la mejora sobre el baseline es marginal y debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (LightGBM) con objetivo de Poisson |
| Parametros totales | no disponible (numero de arboles y hojas no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; ventana de features de hasta 365 dias) |
| Tipos de cuantizacion | no aplica (modelo de arboles; se serializa en `model.txt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | texto plano de LightGBM (`model.txt`) mas `metadata.json` |

## Arquitectura y entrenamiento

El modelo es un `lgb.Booster` de LightGBM con funcion de perdida de Poisson, adecuada para conteos no negativos y dispersos como los delitos por celda y dia. La unidad espacial es la celda H3 de resolucion 8, y la unidad temporal es el dia. El repositorio incluye un `metadata.json` con la lista de celdas (`cells`), la resolucion H3 (`h3_resolution`) y el orden exacto de features (`features`) que espera el booster.

Las features documentadas en el ejemplo de uso son: identificador de celda como categorica, agregados de delitos en ventanas de 1, 7, 30 y 365 dias, agregados de celdas vecinas (vecindad H3 de radio 1) en ventanas de 7 y 30 dias, dia de la semana, mes e indicador de festivo en Illinois. Los datos provienen del City of Chicago Data Portal con registros desde 2021; el entrenamiento cubre 2022-2024, la validacion 2025 y el test 2026. No se documenta el numero de arboles, la profundidad, la tasa de aprendizaje ni el proceso de seleccion de hiperparametros.

## Capacidades

- Prediccion de conteos diarios de delitos registrados por celda H3 res-8 en Chicago.
- Generacion de rankings de riesgo por celda para el dia siguiente (top-N por valor predicho).
- Uso de features espacio-temporales: lags de 1, 7, 30 y 365 dias, agregados de vecindad H3 y calendario (dia de la semana, mes, festivos de EE. UU. en Illinois).
- Integracion directa con la API Socrata del City of Chicago Data Portal para refrescar datos de entrenamiento/inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Planificacion de patrullas por turnos: el modelo produce un ranking diario de celdas H3 con mayor riesgo esperado, que un analista puede cruzar con la disponibilidad de unidades para asignar refuerzos en zonas concretas. Es adecuado porque opera a granularidad de celda res-8 y horizonte de un dia, justo la escala de una planificacion de turno.
- Cuadro de mando urbano para prensa y analisis civico: alimentar un mapa diario de riesgo esperado por barrio para contextualizar la evolucion de la criminalidad registrada, con la cautela de que refleja delitos denunciados y no delitos reales.
- Investigacion academica en forecasting espacio-temporal: usar el modelo como baseline reproducible de boosting tabular frente a alternativas (ST-GNN, modelos de series temporales por celda) sobre la misma particion temporal 2022-2026.
- Evaluacion de sesgos de registro policial: comparar las predicciones con datos de llamadas al 911 o denuncias ciudadanas para detectar celdas donde el modelo sobreestima por sesgo de patrullaje.
- Prototipado de pipelines de features H3: el codigo de ejemplo sirve como plantilla para construir agregados por celda y vecindad aplicables a otros fenomenos urbanos (incidencias de trafico, ruido, quejas 311).
- Analisis de estacionalidad y efecto festivo: las features de calendario permiten estudiar como varian los conteos esperados en festivos de Illinois y por mes, util para planificar recursos estacionales.

## Benchmarks y rendimiento

Metricas de test publicadas por el autor, restringidas al 5 % superior de celdas:

| Metrica | Modelo | Baseline |
|---|---|---|
| hit_rate (top 5 % de celdas) | 0,2099 | 0,2081 |
| PAI (top 5 % de celdas) | 4,21 | 4,18 |

No se han publicado resultados de benchmarks adicionales (MAE, RMSE, Poisson deviance, calibracion) ni comparaciones con otros modelos en la informacion disponible. La diferencia frente al baseline es de aproximadamente 0,0018 en `hit_rate` y 0,03 en `PAI`, lo que sugiere una mejora muy limitada y sin intervalos de confianza reportados.

## Requisitos de hardware

- Inferencia en CPU: el modelo es LightGBM sobre features tabulares; no requiere GPU. La memoria depende del numero de celdas y arboles, no publicado, pero para un booster de este tipo es habitual que quede por debajo de 1 GB de RAM.
- GPU recomendadas: no aplica; el entrenamiento y la inferencia de LightGBM se ejecutan en CPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier portatil consumer; no necesita GPU dedicada.
- Despliegue: carga directa con `lightgbm` (`lgb.Booster(model_file=...)`) y `huggingface_hub.snapshot_download`. No aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput: no disponibles. El coste dominante en el flujo de ejemplo es la descarga de unos 400 dias de registros desde la API de Chicago (limite de 1 000 000 de filas y timeout de 600 s), no la inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada. Como referencia cualitativa, la categoria es la de modelos de gradient boosting tabular (LightGBM, XGBoost, CatBoost) aplicados a forecasting espacio-temporal; el autor no publica comparaciones con alternativas de deep learning espacio-temporal ni con otros modelos tabulares sobre el mismo dataset.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themohal/chicago-crime-hotspot-lgbm | no disponible | no aplica (features de hasta 365 dias) | hit_rate 0,2099 / PAI 4,21 (top 5 %) | no disponible | repositorio privado en HF, requiere `HF_TOKEN` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Refleja delitos registrados, no delitos reales: incorpora sesgos de denuncia y de patrullaje policial, de modo que las celdas mas patrulladas tienden a aparecer con mas registros.
- Cobertura geografica limitada a Chicago; el modelo no es transferible a otras ciudades sin reentrenamiento.
- Uso declarado por el autor: solo investigacion. No debe emplearse para senalar a individuos ni para decisiones policiales automatizadas.
- Mejora marginal sobre el baseline (0,2099 frente a 0,2081 en `hit_rate`): no hay evidencia de que aporte valor operativo significativo frente a una linea base sencilla.
- Licencia no disponible: no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Repositorio privado: el acceso requiere un token de Hugging Face (`HF_TOKEN`), lo que anade una dependencia operativa y de gestion de credenciales.
- El ejemplo de uso descarga datos en vivo de la API de Chicago con un limite de 1 000 000 de filas y un timeout de 600 s; en produccion habria que gestionar paginacion, reintentos y datos parciales del ultimo dia.
- El ultimo dia del dataset puede estar incompleto; el propio ejemplo descarta el dia mas reciente para evitar conteos truncados.
- No hay informacion sobre calibracion de las predicciones, intervalos de confianza ni deriva temporal mas alla de la particion de test de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/themohal/chicago-crime-hotspot-lgbm
- City of Chicago Data Portal (dataset de delitos): https://data.cityofchicago.org/resource/ijzp-q8t2.csv
- Documentacion de H3 (Uber): https://h3geo.org/
- LightGBM: https://github.com/microsoft/LightGBM
