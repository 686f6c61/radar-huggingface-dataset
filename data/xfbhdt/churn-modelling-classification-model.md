# xfbhdt/churn-modelling-classification-model

## Resumen

`xfbhdt/churn-modelling-classification-model` no es un modelo de lenguaje ni una red neuronal profunda: es un clasificador binario de tipo Random Forest, serializado en formato `joblib`, entrenado para predecir la probabilidad de que un cliente bancario abandone la entidad (customer churn). Lo publica el usuario `xfbhdt` en Hugging Face y se apoya en el conocido dataset público "Churn Modelling" de Kaggle, con 10.000 filas y 14 columnas originales que, tras el preprocesado, se reducen a 11 variables de entrada. El artefacto incluye el estimador, un escalador y la lista de nombres de features, todo empaquetado para su carga directa con `scikit-learn` 1.6.1.

El modelo resuelve un problema clásico de retención en banca minorista: identificar de forma proactiva a los clientes con mayor riesgo de fuga para que los equipos de CRM actúen antes de que se produzca la baja. La tarea es de clasificación binaria (1 = churn, 0 = retenido) y el pipeline incorpora un `GridSearchCV` para ajustar hiperparámetros, además de ingeniería de features como el indicador `HasZeroBalance` y la codificación one-hot de `Geography` y `Gender`.

Es relevante como ejemplo reproducible de extremo a extremo de un flujo tabular clásico (no generativo) publicado en el Hub, y como referencia de las métricas realistas que cabe esperar en este tipo de problemas desbalanceados: un accuracy del 85 % pero un F1 de solo 0,63 en la clase positiva. No hay información sobre arquitectura de transformer, tamaño de parámetros, contexto ni idiomas, porque no aplica: es un modelo de machine learning tabular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn), con GridSearchCV para ajuste de hiperparámetros |
| Parametros totales | no disponible (el número de árboles y su profundidad no se detalla en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica; el artefacto se distribuye en `joblib` |
| Idiomas soportados | no aplica (no procesa texto libre; las features categóricas son `Geography` y `Gender`) |
| Licencia | no disponible |
| Formato de pesos | `joblib` (estimador + scaler + lista de `feature_names`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn, un ensemble de árboles de decisión entrenados sobre submuestras bootstrap con selección aleatoria de features en cada split. La model card indica que los hiperparámetros se optimizaron mediante `GridSearchCV`, aunque no se especifican los valores del grid, el número final de estimadores ni la profundidad máxima. El preprocesado incluye estandarización de las variables numéricas (`scaler.joblib`) y codificación one-hot de las dos variables categóricas nominales, con eliminación de columnas identificativas (`RowNumber`, `CustomerId`, `Surname`).

El dataset de entrenamiento es el "Churn Modelling" de Kaggle (10.000 filas, 14 columnas originales), con un split del 80/20 para entrenamiento y test. No hay información sobre validación cruzada, balanceo de clases, ni sobre el uso de técnicas como SMOTE o class weighting, algo relevante dado que la clase positiva suele estar minorizada en este dataset. Tampoco se documenta ninguna innovación técnica más allá del pipeline estándar de scikit-learn.

## Capacidades

- Clasificación binaria tabular: predice churn (1) o retención (0) a partir de 11 features numéricas y categóricas.
- Salida de probabilidad calibrada vía `predict_proba`, útil para priorizar clientes por riesgo.
- Ingeniería de features incorporada: `HasZeroBalance` y codificación one-hot de `Geography` y `Gender`.
- Pipeline reproducible: incluye scaler y lista de `feature_names` para garantizar consistencia en inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión, audio ni modo "thinking": no es un modelo generativo.

## Casos de uso

- Priorización de campañas de retención: el equipo de CRM usa `predict_proba` para ordenar clientes por riesgo de fuga y dirigir las acciones (ofertas, llamadas) a los de mayor probabilidad, maximizando el retorno del esfuerzo comercial.
- Segmentación de cartera para reporting: agrupar clientes en bandas de riesgo (alto, medio, bajo) a partir de la probabilidad estimada y alimentar dashboards de retención.
- Disparo de alertas en tiempo real: integrar el modelo en un pipeline batch o de streaming que evalúe a los clientes tras eventos relevantes (cambios de saldo, inactividad) y genere alertas al equipo de relación.
- Análisis de sensibilidad de features: usar la importancia de variables del Random Forest para entender qué factores (edad, número de productos, saldo) correlacionan con la fuga y orientar políticas de producto.
- Prototipado y docencia: sirve como ejemplo reproducible de pipeline tabular completo (preprocesado, escalado, GridSearchCV, evaluación) para formación interna o comparación de baselines.
- Validación de hipótesis de negocio: contrastar si un nuevo programa de fidelización reduce la probabilidad media de churn en un segmento, comparando predicciones antes y después.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el 20 % de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8500 (85,00 %) |
| Precision (clase 1) | 0,6277 (62,77 %) |
| Recall (clase 1) | 0,6339 (63,39 %) |
| F1-score (clase 1) | 0,6308 (63,08 %) |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Random Forest tabular de tamaño reducido (repo de 0,0 GB reportado, artefacto `joblib` ligero), por lo que se ejecuta en CPU sin GPU.
- VRAM estimada: 0 GB; no requiere acelerador gráfico.
- GPU recomendadas: no aplica.
- ¿Cabe en consumer GPU? No aplica; corre en cualquier portátil o contenedor con CPU.
- Opciones de despliegue: script Python con `joblib` + `scikit-learn` 1.6.1, API REST con FastAPI o Flask, o integración en pipelines de datos (Airflow, Prefect) como paso batch.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, un Random Forest de este tamaño suele responder en milisegundos por muestra en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de churn publicados en el Hub ni referencias a alternativas (XGBoost, LightGBM, regresión logística) con métricas sobre el mismo dataset.

## Limitaciones y advertencias

- Limitación poblacional: entrenado con datos de Francia, Alemania y España; la generalización a otras regiones puede degradarse por diferencias culturales y económicas.
- Trade-off recall/precision: con un recall del 63,39 %, aproximadamente el 36,61 % de los churners reales no se detectan (falsos negativos); no debe usarse como única señal de decisión.
- Correlación no implica causalidad: relaciones como la edad-churn son estadísticas, no causales.
- Deriva temporal: se recomienda reevaluar y reentrenar al menos cada 6 meses por cambios en tipos de interés, inflación o competencia.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- Sin información sobre balanceo de clases ni calibración de probabilidades; la fiabilidad de `predict_proba` como probabilidad real no está validada.
- Dependencia de versión: requiere `scikit-learn` 1.6.1; otras versiones pueden romper la carga del `joblib`.
- Sin documentación sobre el grid de hiperparámetros ni la semilla, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xfbhdt/churn-modelling-classification-model
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/aakash50897/churn-modellingcsv
- Documentación de scikit-learn: https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
