# Vicky11Nov/balaji-fastfood-sales-rf

## Resumen

`Vicky11Nov/balaji-fastfood-sales-rf` es un modelo de regresión tabular basado en un `RandomForestRegressor` de scikit-learn, publicado por el usuario Vicky11Nov en Hugging Face. Su objetivo es predecir el importe total de una transacción (`transaction_amount`) en el restaurante Balaji Fast Food a partir de variables como el precio unitario del artículo, la cantidad comprada, el nombre del menú, el tipo de artículo, el método de pago, el cajero y la franja horaria de la venta.

El modelo se entrenó sobre el dataset "Balaji Fast Food Sales", compuesto por 1.000 filas de transacciones diarias, y fue ajustado mediante `GridSearchCV` con los hiperparámetros `n_estimators=300`, `max_depth=10` y `min_samples_leaf=1`. No es un modelo de lenguaje ni una red neuronal: es un artefacto de machine learning clásico serializado con `joblib`, pensado para integrarse en un pipeline de predicción de demanda o de ingresos en un contexto de negocio muy concreto (una única cadena de comida rápida con un catálogo de menú fijo).

Su relevancia es limitada fuera de ese dominio: se trata de un ejemplo académico o de portafolio de regresión tabular, con 0 descargas y 0 likes en el momento de la consulta, y con un tamaño de repositorio de 0,0 GB (artefactos muy pequeños). Resulta útil como referencia de cómo empaquetar un modelo de scikit-learn con metadatos y nombres de características para su consumo desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn), ensemble de árboles de decisión |
| Parametros totales | no disponible (no aplica; 300 estimadores, profundidad máxima 10, `min_samples_leaf=1`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo tabular) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; los nombres de categorías del dataset están en indonesio/inglés) |
| Licencia | MIT |
| Formato de pesos | `joblib` (ficheros `model_saya.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestRegressor` de scikit-learn, es decir, un ensemble de 300 árboles de decisión entrenados con bagging y selección aleatoria de características. La profundidad máxima de cada árbol está limitada a 10 y `min_samples_leaf` es 1. La búsqueda de hiperparámetros se realizó con `GridSearchCV`. El pipeline incluye codificación one-hot de las variables categóricas (`item_name`, `item_type`, `transaction_type`, `received_by`, `time_of_sale`) y mantiene las variables numéricas (`item_price`, `quantity`) tal cual, según se deduce del código de inferencia de la model card, que construye un vector de características con columnas dummy del tipo `campo_valor`.

El entrenamiento se realizó sobre el dataset "Balaji Fast Food Sales" (1.000 filas de transacciones), con la columna `transaction_amount` como variable objetivo. No se documenta el número de tokens (no aplica), la composición del dataset más allá de esa descripción, ni si hubo validación cruzada, división train/test concreta o técnicas de regularización adicionales. Tampoco se menciona ninguna innovación técnica destacable: es un flujo estándar de scikit-learn con serialización `joblib` y publicación en Hugging Face.

## Capacidades

- Predicción de regresión tabular: estima un valor continuo (`transaction_amount`) a partir de un registro con dos variables numéricas y cinco categóricas.
- Codificación one-hot automática de las variables categóricas mediante el vector de nombres de características (`feature_names.joblib`) y los metadatos (`metadata.joblib`).
- Inferencia en local con `joblib.load` y `hf_hub_download`, sin necesidad de GPU ni de infraestructura de serving especializada.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo "thinking" ni de etiquetas think.
- El ejemplo de la model card muestra cómo preparar una fila de entrada a partir de un diccionario con los campos del dominio (por ejemplo, `item_name='Panipuri'`, `transaction_type='Cash'`, `time_of_sale='Midnight'`).

## Casos de uso

- Predicción de ingresos diarios en el restaurante Balaji Fast Food: dado un conjunto de transacciones del día (precio, cantidad, menú, método de pago, cajero y franja horaria), el modelo estima el importe total de cada transacción y, agregando, el ingreso diario esperado. Es adecuado porque se entrenó exactamente sobre ese esquema de datos y ese objetivo.
- Planificación de stock de ingredientes: al prever la demanda por menú y franja horaria, el modelo permite anticipar cuántas unidades de cada plato se venderán y ajustar la compra de materia prima.
- Cuadre de caja y detección de anomalías: comparar el importe real de cada transacción con la predicción del modelo puede señalar tickets atípicos o errores de registro en el punto de venta.
- Integración en un pipeline de análisis de ventas: el modelo se carga con `joblib` y se aplica por lotes sobre un DataFrame de transacciones históricas para generar una columna de importe esperado que alimente informes de rentabilidad.
- Simulación de escenarios de precios: modificando `item_price` y `quantity` en los registros de entrada se pueden explorar ingresos esperados bajo distintas hipótesis de precio o de volumen de compra, siempre dentro del rango de precios visto en entrenamiento.
- Material didáctico o de portafolio: sirve como ejemplo reproducible de cómo empaquetar un modelo de scikit-learn con metadatos, nombres de características y código de inferencia en Hugging Face, útil para quienes quieran replicar el patrón en otros dominios tabulares.
- Prototipado rápido de un servicio de predicción tabular: al ser un artefacto `joblib` pequeño, se puede envolver en una función serverless o en un endpoint HTTP ligero sin dependencias de GPU.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son los reportados en la model card sobre el conjunto de prueba, con `scikit-learn==1.6.1`:

| Metrica | Valor |
|---|---|
| MAE (Mean Absolute Error) | 0,3206 |
| MSE (Mean Squared Error) | 0,5774 |
| RMSE (Root Mean Squared Error, metrica principal) | 0,7599 |
| R² (R-Squared) | 1,0000 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de esta tabla. No se indica el tamaño de la partición de test, ni la escala de la variable objetivo, ni si las métricas corresponden a datos escalados o sin escalar; conviene tratar el R² de 1,0000 con cautela, ya que es un valor sospechosamente perfecto que puede indicar fuga de información (por ejemplo, que `transaction_amount` sea una combinación determinista de `item_price` y `quantity`).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un `RandomForestRegressor` de scikit-learn que se ejecuta en CPU. El tamaño del repositorio es de 0,0 GB, por lo que los artefactos `joblib` ocupan muy poco espacio en disco y en memoria.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluido un portátil de gama baja o un entorno de CI sin aceleración.
- Opciones de despliegue: carga directa con `joblib.load` en Python; integración en scripts, notebooks, funciones serverless o endpoints HTTP propios. No aplican vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un bosque de 300 árboles de profundidad 10 sobre entradas de pocas decenas de características, la inferencia por fila es del orden de milisegundos en CPU, pero este dato no está documentado por el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados por el mismo autor ni sobre alternativas de referencia en la información proporcionada. Como orientación general de categoría (sin datos de rendimiento comparables verificados):

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Vicky11Nov/balaji-fastfood-sales-rf` | Random Forest Regressor (scikit-learn) | 300 arboles, profundidad 10 | no aplica | MIT | Hugging Face, 0 descargas |
| Alternativas de regresión tabular (XGBoost, LightGBM, CatBoost) | Gradient boosting | no disponible | no aplica | MIT / Apache 2.0 (segun libreria) | Ampliamente disponibles |
| Regresion lineal / Ridge | Modelo lineal | no disponible | no aplica | MIT (scikit-learn) | Disponible en scikit-learn |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo es válido para el catálogo de menú, la estructura de precios y los patrones de transacción del dataset "Balaji Fast Food Sales". No generaliza a otros restaurantes ni a otros esquemas de datos.
- Necesita reentrenamiento si el restaurante añade menús nuevos, aplica descuentos dinámicos o cambia los precios de venta de forma significativa, tal como advierte el propio autor.
- El R² de 1,0000 en test es sospechoso y sugiere posible fuga de información: si `transaction_amount` se calcula como `item_price × quantity` (o similar), el modelo estaría aprendiendo una identidad determinista más que un patrón predictivo real. Debe validarse antes de usarlo en producción.
- Las predicciones reflejan correlaciones históricas del dataset y no relaciones causales; no deben interpretarse como explicaciones del comportamiento de ventas.
- No se documenta el sesgo del dataset ni la distribución de las variables; con 1.000 filas, la cobertura de combinaciones de categorías (menú × método de pago × cajero × franja horaria) puede ser incompleta.
- No es un modelo de lenguaje: no tiene capacidades de generación, razonamiento, código, visión ni multilingües, y no debe evaluarse con benchmarks de LLM.
- La licencia MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; no obstante, el autor no ofrece garantías sobre la exactitud de las predicciones.
- El código de inferencia de la model card asume que las columnas dummy siguen el formato `campo_valor`; si los datos de entrada contienen valores de categoría no vistos en entrenamiento, la fila resultante quedará a cero en esas columnas y la predicción puede degradarse silenciosamente.
- El modelo se publicó con 0 descargas y 0 likes, sin revisión comunitaria ni validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Vicky11Nov/balaji-fastfood-sales-rf
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la información proporcionada.
