# TylerShiv77/superkart-sales-model

## Resumen

SuperKart Sales Forecast Model es un modelo de regresión tabular publicado por TylerShiv77 en Hugging Face, orientado a la predicción de ingresos por producto y tienda (`Product_Store_Sales_Total`) en el contexto del dataset SuperKart. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un pipeline completo de scikit-learn serializado con joblib que combina escalado, codificación one-hot y un estimador RandomForest.

El modelo seleccionado es un RandomForest con `n_estimators=200`, `max_depth=None` y `min_samples_leaf=4`, elegido frente a GradientBoosting y XGBoost tras una comparativa de validación cruzada. El pipeline incluye el preprocesado, de modo que la inferencia puede hacerse directamente sobre las características limpias del dataset sin pasos manuales adicionales.

Su relevancia es acotada: es un artefacto de forecasting tabular de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin idiomas especificados. Resulta útil como ejemplo reproducible de MLOps con scikit-learn, pero no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForest (scikit-learn) dentro de un pipeline con escalado y one-hot encoding |
| Parametros totales | 200 árboles de decisión; número de parámetros internos no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no procede para sklearn/joblib) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | joblib (objeto serializado de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblado de tipo bagging: un RandomForest de 200 árboles con profundidad ilimitada y `min_samples_leaf=4`. El objeto guardado no es solo el estimador, sino un pipeline completo de scikit-learn que integra el escalado de variables numéricas, la codificación one-hot de variables categóricas y el modelo final. Esto simplifica el despliegue, ya que el mismo artefacto realiza transformación e inferencia.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición exacta del dataset ni si hubo técnicas de regularización adicionales. La model card indica que las entradas son las características limpias del dataset `TylerShiv77/superkart-sales-dataset` y que se compararon tres algoritmos (RandomForest, GradientBoosting y XGBoost), seleccionando RandomForest por su mejor R² en validación cruzada y test.

## Capacidades

- Predicción de ingresos (`Product_Store_Sales_Total`) a partir de variables tabulares de producto y tienda.
- Regresión supervisada sobre datos tabulares con variables numéricas y categóricas.
- Preprocesado integrado: escalado y one-hot encoding incluidos en el pipeline.
- Inferencia directa con `joblib.load` y `predict` sobre el objeto serializado.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Previsión de ventas por producto y tienda: el pipeline predice `Product_Store_Sales_Total` a partir de las características limpias del dataset, adecuado porque el modelo fue entrenado específicamente sobre esa variable objetivo.
- Planificación de inventario: usar las predicciones de ingresos como señal para ajustar stock por tienda y producto, aprovechando el R² de test de 0,9317.
- Priorización comercial: ordenar productos y tiendas por ingreso esperado para focalizar esfuerzos de promoción, con un MAPE de test del 3,83 %.
- Integración en pipelines de MLOps: al ser un objeto joblib autocontenido, puede cargarse en un servicio de inferencia batch sin dependencias de framework profundo.
- Análisis de escenarios: modificar variables de entrada del dataset limpio y observar el impacto estimado en ingresos, útil para simulaciones what-if de bajo coste computacional.
- Baseline de comparación: servir como referencia tabular frente a modelos más complejos (XGBoost, redes neuronales) en proyectos de forecasting de retail.

## Benchmarks y rendimiento

| Modelo | CV R2 | Test R2 | Test RMSE | Test MAE | Test MAPE |
|---|---|---|---|---|---|
| RandomForest (seleccionado) | 0,9278 | 0,9317 | 279,2 | 105,3 | 3,83 % |
| GradientBoosting | 0,9248 | 0,9291 | 284,5 | 122,8 | 4,55 % |
| XGBoost | 0,9244 | 0,9270 | 288,7 | 120,3 | 4,40 % |

Los datos provienen de la model card del autor. No se especifica el esquema de partición train/test/validación ni el número de folds de la validación cruzada.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un pipeline de scikit-learn y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles básicos, dado que el tamaño del repo es de 0,0 GB (artefacto joblib pequeño).
- Opciones de despliegue: carga directa con `joblib.load` en Python, integración en servicios FastAPI/Flask, o ejecución batch en scripts de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamaño del dataset de inferencia y del número de árboles (200).

## Comparativa con modelos similares

| Modelo | Tipo | Test R2 | Test RMSE | Test MAE | Test MAPE | Licencia |
|---|---|---|---|---|---|---|
| RandomForest (este modelo) | RandomForest, 200 árboles | 0,9317 | 279,2 | 105,3 | 3,83 % | no disponible |
| GradientBoosting | Boosting | 0,9291 | 284,5 | 122,8 | 4,55 % | no disponible |
| XGBoost | Boosting | 0,9270 | 288,7 | 120,3 | 4,40 % | no disponible |

No se dispone de comparativas frente a otros modelos publicados fuera de la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo ni de subgrupos.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero las predicciones pueden ser inexactas fuera de la distribución del dataset de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni secuencias.
- Restricciones de licencia: la licencia no está declarada, por lo que el uso comercial queda en un limbo legal y requiere contactar con el autor.
- Caveats para producción: el modelo depende del esquema exacto de características del dataset `TylerShiv77/superkart-sales-dataset`; cualquier cambio en columnas o codificación romperá el pipeline. No hay versionado semántico, documentación de drift ni métricas de calibración. Con 0 descargas y 0 likes, no existe validación comunitaria del artefacto.
- El artefacto es un joblib: cargar ficheros joblib de origen no verificado implica riesgo de ejecución de código arbitrario; conviene inspeccionarlo en un entorno aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TylerShiv77/superkart-sales-model
- Dataset asociado: https://huggingface.co/datasets/TylerShiv77/superkart-sales-dataset
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
