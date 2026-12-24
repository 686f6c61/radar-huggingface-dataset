# saitejabandaru/global-food-delivery-eta

## Resumen

Global Food Delivery ETA Intelligence es un modelo de regresión tabular basado en CatBoost, desarrollado por Sai Teja Bandaru y publicado originalmente en Kaggle (con DOI asignado) y replicado en Hugging Face. Su tarea es predecir el tiempo estimado de llegada (ETA, en minutos) de entregas de comida a partir de características tabulares de pedidos, restaurantes, repartidores y condiciones del entorno.

No es un modelo de lenguaje: se trata de un ensamblado de árboles de decisión (gradiente boosting) entrenado sobre más de 45.000 registros de entregas con 37 características de ingeniería (distancia haversine, codificación cíclica de hora y día de la semana, binarias de interacción como clima adverso, atasco y hora punta, y variables categóricas como ciudad, tipo de vehículo y tipo de pedido). El modelo se optimizó con validación cruzada de 5 pliegues y 15 pruebas de búsqueda de hiperparámetros con Optuna.

Es relevante como línea base reproducible para problemas logísticos de predicción de ETA, con métricas publicadas (MAE de 3,076 minutos, R² de 0,831) y artefactos de interpretabilidad (SHAP, importancia de características, análisis de errores). Su uso principal es como componente de sistemas de enrutamiento, estimación de tiempos de entrega y planificación de flotas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CatBoost Regressor (ensamblado de árboles de decisión con gradient boosting) |
| Parámetros totales | no disponible (modelo de árboles; el número de parámetros no aplica del mismo modo que en redes neuronales) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantización | no disponible (formato binario nativo .cbm de CatBoost; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto libre; las variables categóricas se codifican internamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | .cbm (formato binario de CatBoost); artefactos adicionales en .joblib y .png |

## Arquitectura y entrenamiento

El modelo es un CatBoostRegressor, un ensamblado de árboles de decisión entrenado mediante gradient boosting. CatBoost maneja de forma nativa las variables categóricas (ciudad, tipo de vehículo y tipo de pedido) sin necesidad de codificación one-hot explícita, y la model card indica que la optimización se orientó a MAE y RMSE. El entrenamiento empleó validación cruzada de 5 pliegues y 15 iteraciones de optimización de hiperparámetros con Optuna.

Las características de entrada (37 en total) incluyen `distance_km` calculada con la fórmula de Haversine a partir de coordenadas, términos binarios de interacción (`is_bad_weather`, `is_jam`, `is_lunch_rush`), codificaciones cíclicas del tiempo (`hour_sin`, `dow_cos`) y variables categóricas. El conjunto de datos comprende más de 45.000 registros de entregas con ubicaciones geoespaciales, densidad de tráfico, condiciones meteorológicas y marcas temporales. No se documenta el uso de RLHF/DPO (no aplica a un modelo tabular). La model card menciona soporte de explicaciones SHAP mediante los artefactos incluidos.

## Capacidades

- Regresión tabular: predice un valor continuo de ETA en minutos a partir de un DataFrame de pandas con 37 características de ingeniería.
- Ingeniería de características incorporada en el pipeline de entrada: distancia haversine, codificación cíclica de hora y día de la semana, interacciones binarias de clima, tráfico y hora punta.
- Manejo nativo de variables categóricas (ciudad, tipo de vehículo, tipo de pedido) sin preprocesado one-hot.
- Explicabilidad: la model card incluye gráficos de importancia de características y resumen SHAP.
- Ajuste incremental: posibilidad de continuar el entrenamiento con `.fit(..., init_model=model)` sobre nuevos datos.
- No soporta generación de texto, visión, audio, tool calling ni razonamiento multi-paso; es exclusivamente un modelo de regresión tabular.

## Casos de uso

- Estimación de ETA en tiempo real en una plataforma de reparto: el modelo recibe las características del pedido (distancia, ciudad, tipo de vehículo, clima, atasco, hora) y devuelve los minutos estimados de llegada, integrándose en el flujo de asignación de repartidores.
- Planificación de rutas y asignación de flotas: el ETA predicho permite ordenar pedidos por urgencia y optimizar la carga de trabajo de los repartidores por zona.
- Comunicación al cliente del tiempo de entrega: el modelo ofrece una estimación cuantitativa (MAE de ~3,08 minutos en validación cruzada) que puede mostrarse en la aplicación de seguimiento del pedido.
- Detección de anomalías operativas: comparar el ETA predicho con el tiempo real observado para identificar pedidos con retrasos atípicos y disparar alertas de atención al cliente.
- Análisis de impacto de condiciones: usar el modelo y sus gráficos SHAP para cuantificar cómo afectan clima adverso, atascos o hora punta a los tiempos de entrega en distintas ciudades.
- Benchmark de modelos logísticos: servir como línea base reproducible (con DOI y código de carga) para comparar nuevos enfoques de predicción de ETA en investigación aplicada.
- Simulación de escenarios "what-if": evaluar cambios en variables de entrada (por ejemplo, distinta hora o tipo de vehículo) para estimar el efecto en el tiempo de entrega sin necesidad de datos nuevos.

## Benchmarks y rendimiento

Resultados publicados en la model card (validación cruzada de 5 pliegues):

| Métrica | Valor |
|---|---|
| MAE (validación cruzada) | 3,076 minutos |
| RMSE (validación cruzada) | 3,856 minutos |
| R² | 0,831 |
| Reducción de error frente a la línea base (media 7,59 min) | 59 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; un modelo CatBoostRegressor tabular de este tamaño no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: no disponible; el entrenamiento e inferencia son viables en CPU estándar, sin necesidad de GPU.
- Cabe en hardware consumer: sí, en cualquier equipo con CPU y memoria RAM suficiente para cargar el modelo y el DataFrame de entrada.
- Opciones de despliegue: carga directa con la librería `catboost` (Python) mediante `CatBoostRegressor().load_model(...)`; descarga del archivo `.cbm` desde Hugging Face con `huggingface_hub.hf_hub_download`; integrable en servicios de inferencia propios basados en Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencias genéricas de la misma categoría (regresión tabular con gradient boosting) pueden considerarse XGBoost, LightGBM y HistGradientBoosting de scikit-learn, pero no se han publicado métricas comparativas en esta ficha.

| Modelo | Arquitectura | Licencia | Datos comparativos |
|---|---|---|---|
| Global Food Delivery ETA (CatBoost) | Gradient boosting sobre árboles | Apache 2.0 | MAE 3,076 min, RMSE 3,856 min, R² 0,831 |
| XGBoost / LightGBM / HistGradientBoosting | Gradient boosting sobre árboles | Licencias respectivas (no verificadas aquí) | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la model card; al tratarse de un modelo entrenado con datos de 45.000+ entregas, puede heredar sesgos geográficos o de condiciones operativas del conjunto de datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento (ciudades, vehículos o condiciones no representadas).
- Limitaciones de contexto e idioma: no es un modelo de lenguaje; las variables categóricas requieren el mismo esquema de codificación usado en el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con atribución y conservación del aviso de licencia; no se indican restricciones adicionales.
- Caveats para producción: el modelo es una línea base; el MAE de ~3 minutos puede variar en datos reales en producción. Se recomienda validar sobre datos propios y revisar los gráficos de importancia y SHAP incluidos antes de desplegarlo. El repositorio de Hugging Face figura con tamaño de 0.0 GB y 0 descargas, lo que sugiere un uso muy limitado y escasa verificación externa.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/global-food-delivery-eta
- Kaggle (modelo original): https://www.kaggle.com/models/saitejabandaruin/global-food-delivery-eta
- DOI Kaggle: https://doi.org/10.34740/kaggle/m/739532
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
