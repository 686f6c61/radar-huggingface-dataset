# Stevenfernanlie/telco-customer-churn-model

## Resumen

`Stevenfernanlie/telco-customer-churn-model` es un modelo de clasificación binaria tabular desarrollado por Steven Fernanlie (NIM 2025121077, asignatura Business Data Science MN1135, docente Agus Chandra) para estimar la probabilidad de que un cliente de una empresa de telecomunicaciones cancele su suscripción (churn). Se trata de una regresión logística con ajuste de hiperparámetros mediante GridSearchCV, entrenada sobre el dataset público Telco Customer Churn de IBM/Kaggle.

El modelo no es una red neuronal ni un transformer: es un estimador clásico de `scikit-learn==1.6.1` serializado en formato `joblib`, con un pipeline que incluye codificación one-hot (`drop_first=True`) y escalado estándar de las variables numéricas. Su relevancia es práctica y acotada: sirve como pieza de un sistema de priorización de retención de clientes, no como un modelo de propósito general.

El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está redactada en indonesio. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn `LogisticRegression`) con pipeline de preprocesado (one-hot encoding + StandardScaler) |
| Parametros totales | No disponible (modelo lineal; el numero de coeficientes es igual al numero de features tras encoding, 30 columnas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (serializacion `joblib` nativa de scikit-learn) |
| Idiomas soportados | No disponible como modelo de lenguaje (etiqueta `language: id` en la model card, pero el modelo no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`model_final.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresión logística con penalización L2 (`penalty="l2"`), parámetro de regularización `C=0.1` y `class_weight="balanced"` para compensar el desequilibrio de clases. Fue seleccionada entre cuatro algoritmos evaluados en la primera parte del trabajo, y posteriormente ajustada con `GridSearchCV` (validación cruzada de 5 pliegues, métrica `f1`, únicamente sobre el conjunto de entrenamiento).

El dataset de entrenamiento es Telco Customer Churn (IBM Sample Data Sets, disponible en Kaggle), con 7.043 clientes y 21 columnas: 19 características de entrada, el identificador `customerID` y la variable objetivo `Churn`. El preprocesado convierte `TotalCharges` a numérico, rellena con 0 las 11 filas con `tenure=0` que quedaban vacías, elimina `customerID` y aplica one-hot encoding con `drop_first=True` sobre 15 variables categóricas, resultando en 30 columnas finales. La partición es 80:20 estratificada (`random_state=42`), con 5.634 filas de entrenamiento y 1.409 de test. El `StandardScaler` se ajusta solo sobre entrenamiento para `tenure`, `MonthlyCharges` y `TotalCharges`. La clase positiva (churn) representa aproximadamente el 26,5% de los casos, por lo que la métrica principal elegida es el F1 de la clase churn.

## Capacidades

- Clasificación binaria tabular: predice churn (1) o no churn (0) a partir de 19 características del cliente.
- Salida probabilística mediante `predict_proba`, lo que permite ordenar clientes por riesgo de churn.
- Manejo explícito de desequilibrio de clases mediante `class_weight="balanced"`.
- Integración con el ecosistema `scikit-learn` y `joblib` para serialización y carga.
- Aplicación de demostración en Gradio (`app.py`) con entrada de datos crudos del cliente.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular, no un modelo de lenguaje.

## Casos de uso

- Priorización de campañas de retención: el modelo devuelve `predict_proba` por cliente, de modo que el equipo de marketing puede ordenar la base por riesgo de churn y dirigir presupuesto de retención a los segmentos con mayor probabilidad estimada.
- Filtro previo en un flujo de atención al cliente: los clientes con probabilidad alta de churn pueden enrutarse a agentes especializados o a ofertas de renovación antes de que se produzca la baja.
- Análisis exploratorio de factores de riesgo: los coeficientes de la regresión logística sobre las 30 columnas codificadas permiten identificar qué variables (tipo de contrato, método de pago, antigüedad, cargos mensuales) se asocian con mayor probabilidad de churn.
- Segmentación para experimentos A/B: usar la probabilidad de churn como variable de estratificación para construir grupos de control y tratamiento homogéneos en campañas de fidelización.
- Monitorización de cartera: ejecutar el modelo periódicamente sobre la base de clientes activos para detectar incrementos anómalos en la probabilidad media de churn por segmento.
- Prototipado docente o de análisis de negocio: el pipeline completo (encoding, escalado, modelo, métricas) es reproducible con `scikit-learn==1.6.1` y sirve como referencia para estudiantes que necesiten un flujo tabular end-to-end con evaluación por F1.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (1.409 filas):

| Tahap | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Antes del tuning | 0.8062 | 0.6593 | 0.5588 | 0.6049 | 0.8422 |
| Despues del tuning (final) | 0.7431 | 0.5105 | 0.7834 | 0.6181 | 0.8413 |

Matriz de confusión final en test: TN 754, FP 281, FN 81, TP 293.

El tuning mejora el F1 de la clase churn (0.6049 → 0.6181) a costa de reducir la precisión (0.6593 → 0.5105) y el accuracy global (0.8062 → 0.7431), un intercambio coherente con el uso de `class_weight="balanced"` y con el objetivo de maximizar recall de churn.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una regresión logística de 30 coeficientes y se ejecuta en CPU.
- GPU: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y entornos sin acelerador.
- Despliegue: carga directa con `joblib.load` en Python con `scikit-learn==1.6.1`; la model card incluye una app Gradio (`app.py`) para inferencia interactiva. No aplican servidores de inferencia de LLM como vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (una multiplicación de vector de 30 dimensiones) la inferencia por fila es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa de la misma categoría (clasificación tabular de churn sobre el mismo dataset), podrían considerarse alternativas clásicas como regresión logística sin ajuste, Random Forest, Gradient Boosting o XGBoost, pero no hay datos de rendimiento de esas alternativas en la información proporcionada para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stevenfernanlie/telco-customer-churn-model | 30 coeficientes | No aplica | F1 0.6181, ROC-AUC 0.8413 | MIT | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Precisión final de aproximadamente 0.51: casi la mitad de los clientes marcados como churn en realidad permanecen, por lo que el modelo debe usarse como filtro de priorización, no como veredicto.
- Recall imperfecto: parte de los churn reales no se detectan (81 falsos negativos en el conjunto de test).
- Entrenado sobre una única instantánea de datos (7.043 clientes de un dataset público de IBM/Kaggle); solo es válido para poblaciones y periodos similares.
- Las relaciones aprendidas son correlacionales, no causales.
- Los datos nuevos deben pasar exactamente por el mismo encoding y el mismo `scaler.joblib`; la model card advierte explícitamente de no usar `pd.get_dummies()` sobre una sola fila porque `drop_first` eliminaría columnas.
- Requiere reentrenamiento periódico antes de aplicarlo a periodos distintos.
- Dependencia fijada a `scikit-learn==1.6.1`; versiones distintas pueden romper la compatibilidad del `joblib` serializado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica (no es un modelo generativo).
- Restricciones de licencia: MIT, permite uso comercial con atribución según los términos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Stevenfernanlie/telco-customer-churn-model
- Notebook de entrenamiento (Google Colab): https://colab.research.google.com/drive/12BwVV1Uxs4-zNcEAR_X6pZHsuvVUURTb
- Dataset Telco Customer Churn (Kaggle): https://www.kaggle.com/datasets/blastchar/telco-customer-churn
