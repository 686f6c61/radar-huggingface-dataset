# yagmurtuncer/istanbul-transit-demand-gbm

## Resumen

`yagmurtuncer/istanbul-transit-demand-gbm` es un modelo de regresión tabular publicado por el usuario yagmurtuncer en Hugging Face, orientado a la predicción de demanda de transporte público en Estambul. Se distribuye como artefacto de scikit-learn serializado con `skops` (formato seguro de la librería sklearn) y está etiquetado como `tabular-regression` y `time-series-forecasting`. No es un modelo de lenguaje ni una red neuronal profunda: es un modelo de gradient boosting entrenado sobre datos tabulares de ridership del sistema de transporte de Estambul entre 2020 y 2024, según el dataset referenciado en sus etiquetas.

El modelo resuelve un problema acotado de previsión de demanda (forecasting) sobre series temporales agregadas por línea, estación o franja horaria, un caso típico de planificación operativa en transporte público. Su relevancia es limitada fuera de ese dominio: no ofrece generación de texto, razonamiento, visión ni capacidades de agente, y no se han publicado métricas ni documentación técnica extensa en la información disponible. El repositorio figura con 0 descargas y 1 like en el momento de la consulta, y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre features tabulares (implementación sklearn, probablemente `HistGradientBoostingRegressor` o `GradientBoostingRegressor`; no confirmado) |
| Parametros totales | No disponible (los modelos de gradient boosting no se describen en número de parámetros; el tamaño del repo es 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; la ventana de features depende del pipeline de entrenamiento, no publicada) |
| Tipos de cuantizacion | No aplica (no es un modelo de pesos neuronales; se serializa con `skops`) |
| Idiomas soportados | No disponible (modelo numérico/tabular, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Artefacto `skops` (serialización segura de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de gradient boosting para regresión tabular, empaquetado con la librería `skops` de scikit-learn. Este formato permite serializar pipelines completos (preprocesadores, codificadores y estimador final) de forma segura, evitando el uso de `pickle` clásico. No se ha publicado información sobre el número de árboles, profundidad máxima, tasa de aprendizaje, función de pérdida ni hiperparámetros concretos.

El entrenamiento se asocia al dataset `yagmurtuncer/istanbul-public-transport-ridership-2020-2024`, que cubre datos de ridership del transporte público de Estambul entre 2020 y 2024. No se dispone de detalles sobre el número de filas, la composición de features (por ejemplo, lags, variables calendario, festivos, meteorología), la división train/validation/test ni si se aplicó validación temporal o aleatoria. Tampoco consta que se haya realizado ajuste de hiperparámetros, calibración de incertidumbre ni validación cruzada documentada. No hay innovaciones técnicas destacables descritas en la información disponible.

## Capacidades

- Regresión tabular: predicción de una variable objetivo numérica continua a partir de features tabulares, en el dominio de demanda de transporte público.
- Forecasting de series temporales: adecuado para previsión de ridership por línea, estación o intervalo temporal, siempre que las features de entrada se construyan externamente (lags, ventanas móviles, calendario).
- Integración con pipelines de scikit-learn: al estar serializado con `skops`, puede cargarse dentro de un pipeline sklearn y combinarse con transformadores estándar.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No dispone de modo "thinking" ni funcionalidades especiales de inferencia.

## Casos de uso

- Planificación de frecuencia de autobuses: el modelo puede predecir la demanda esperada por línea y franja horaria a partir de features calendario y lags históricos, permitiendo ajustar la frecuencia de servicio en horas punta y valle. Es adecuado porque el gradient boosting captura relaciones no lineales entre variables temporales y demanda con bajo coste computacional.
- Dimensionamiento de personal en estaciones: a partir de la predicción de ridership por estación y turno, los operadores pueden asignar personal de atención, seguridad o taquilla de forma proporcional a la demanda prevista.
- Detección de anomalías operativas: comparando la demanda predicha con la observada en tiempo real, se pueden identificar caídas anómalas de servicio (averías, cortes, eventos) que se desvían del patrón esperado.
- Evaluación de impacto de eventos: si se incorporan features de eventos (partidos, conciertos, festivos), el modelo puede estimar el incremento de demanda asociado y apoyar la planificación de refuerzos.
- Análisis de recuperación post-pandemia: con datos de 2020-2024, el modelo puede modelar la evolución de la demanda tras la COVID-19 y proyectar escenarios de normalización por línea.
- Integración en dashboards de movilidad: el artefacto `skops` puede cargarse en un servicio Python (Flask, FastAPI) que sirva predicciones a un panel de control operativo, dado su bajo coste de inferencia en CPU.
- Investigación académica sobre transporte urbano: como baseline reproducible para comparar con modelos más complejos (LSTM, Temporal Fusion Transformer) en el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No constan métricas como MAE, RMSE, MAPE ni comparaciones con baselines en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. Es un modelo de gradient boosting sobre CPU; no requiere GPU.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- Cabe en consumer GPU: sí, aunque no es necesario; el modelo se ejecuta en CPU.
- Opciones de despliegue: carga directa con `skops.load()` en Python; servicio HTTP con FastAPI o Flask; integración en pipelines de scikit-learn; contenedores Docker con Python y scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. En modelos de gradient boosting tabulares con pocas features, la latencia típica por inferencia es del orden de microsegundos a milisegundos en CPU, pero no se ha medido para este artefacto concreto.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables publicados en Hugging Face para predicción de demanda de transporte público en Estambul. Como referencia conceptual de la categoría, cabría comparar con otros modelos tabulares de gradient boosting (XGBoost, LightGBM, CatBoost) o con baselines de forecasting (Prophet, ARIMA), pero no se dispone de datos de rendimiento de este modelo para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istanbul-transit-demand-gbm | No disponible | No aplica | No disponible | MIT | Gated en HF |
| XGBoost (genérico) | No aplica | No aplica | No comparable sin datos | Apache 2.0 | Público |
| LightGBM (genérico) | No aplica | No aplica | No comparable sin datos | MIT | Público |
| Prophet (genérico) | No aplica | No aplica | No comparable sin datos | MIT | Público |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre datos de Estambul 2020-2024, el modelo puede reflejar sesgos específicos de ese sistema (estacionalidad local, festivos turcos, efectos COVID-19) y no generalizar a otras ciudades o periodos.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de predicciones fuera de rango si las features de entrada se salen de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje natural; no tiene capacidades multilingües. La ventana temporal de features no está documentada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligación de incluir el aviso de copyright y la licencia. No obstante, el acceso al repositorio está restringido (gated) en Hugging Face, por lo que es necesario aceptar condiciones adicionales de la plataforma antes de la descarga.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like, sin documentación técnica publicada (ni hiperparámetros, ni métricas, ni esquema de features). Antes de usarlo en producción sería necesario auditar el artefacto `skops`, reproducir el entrenamiento, validar el rendimiento en datos recientes y confirmar que el pipeline de features es consistente entre entrenamiento e inferencia. La serialización `skops` es más segura que `pickle`, pero conviene verificar la versión de scikit-learn con la que se generó para evitar incompatibilidades al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/yagmurtuncer/istanbul-transit-demand-gbm
- Dataset asociado (referenciado en tags): https://huggingface.co/datasets/yagmurtuncer/istanbul-public-transport-ridership-2020-2024
- Documentación de skops: https://skops.readthedocs.io/
- Documentación de scikit-learn: https://scikit-learn.org/stable/
