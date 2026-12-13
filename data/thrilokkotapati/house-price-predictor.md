# thrilokkotapati/house-price-predictor

## Resumen

House Price Predictor es un proyecto de regresion tabular publicado en Hugging Face por el usuario thrilokkotapati bajo licencia MIT. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un pipeline de scikit-learn orientado a predecir el precio de viviendas a partir de las variables tabulares del conocido dataset "House Prices: Advanced Regression Techniques" de Kaggle. El repositorio incluye el codigo de entrenamiento (`train.py`), una interfaz interactiva en Streamlit (`app.py`) y un fichero de dependencias.

El artefacto entrenado no se distribuye con el repositorio: el autor indica explicitamente que el dataset no se incluye por las condiciones de uso de Kaggle y que el modelo debe reentrenarse localmente a partir de `data/train.csv`. El pipeline produce un fichero `artifacts/house_price_pipeline.joblib` que la aplicacion Streamlit consume para realizar predicciones. La model card declara que no se emite ninguna afirmacion de rendimiento hasta que el modelo se entrene y evalue con el dataset suministrado.

Por su naturaleza, es un recurso educativo y reproducible mas que un modelo listo para produccion: no hay pesos publicados, no hay benchmarks reportados y el repositorio registra cero descargas y cero likes en el momento de la consulta. Su interes es el de una plantilla de referencia para pipelines de regresion tabular con preprocesamiento aprendido y una demo ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de regresion de scikit-learn (preprocesamiento + estimador; el estimador concreto no se especifica en la model card) |
| Parametros totales | no disponible (no es un modelo neuronal; los parametros dependen del estimador y del dataset de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica; el artefacto se serializa en joblib) |
| Idiomas soportados | no disponible (no procesa texto libre; trabaja con variables tabulares) |
| Licencia | MIT |
| Formato de pesos | joblib (`artifacts/house_price_pipeline.joblib`) |

## Arquitectura y entrenamiento

La model card describe un pipeline de scikit-learn con separacion train/validation, preprocesamiento ajustado dentro del propio pipeline (incluido el tratamiento de variables categoricas, que se aprende en el pipeline) y ajuste de un estimador de regresion. Las features de entrada se toman de las columnas reales del dataset de Kaggle. El entrenamiento reporta metricas de validacion RMSE y MAE, aunque los valores concretos no se incluyen en la informacion disponible.

No se especifica el estimador concreto utilizado (por ejemplo, regresion lineal, random forest o gradient boosting), ni el numero de muestras de entrenamiento, ni si se aplico validacion cruzada, busqueda de hiperparametros o seleccion de features. Tampoco se documenta ninguna innovacion tecnica adicional. El dataset de entrenamiento es el de "House Prices: Advanced Regression Techniques" de Kaggle, que no se distribuye con el repositorio por sus terminos de uso.

## Capacidades

- Prediccion de precios de vivienda a partir de variables tabulares del dataset de Kaggle.
- Preprocesamiento aprendido de variables categoricas dentro del pipeline.
- Separacion reproducible de train/validation con reporte de RMSE y MAE.
- Interfaz interactiva de formulario de prediccion mediante Streamlit.
- Serializacion del pipeline completo en un unico artefacto joblib.
- Control de estado: la aplicacion rechaza predicciones hasta que existe un artefacto entrenado.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Prototipado de modelos de valoracion de inmuebles: sirve como punto de partida reproducible para experimentar con el dataset de Kaggle antes de pasar a un modelo propio.
- Docencia y aprendizaje de pipelines de scikit-learn: el codigo muestra el patron correcto de ajustar el preprocesamiento dentro del pipeline para evitar fugas de datos.
- Demo interna de prediccion de precios: la interfaz Streamlit permite que perfiles no tecnicos introduzcan variables y obtengan una estimacion una vez entrenado el modelo.
- Base para comparativas de estimadores: al ser un pipeline modular, permite sustituir el estimador por random forest, gradient boosting o regresion regularizada y comparar RMSE/MAE bajo el mismo preprocesamiento.
- Validacion de infraestructura de despliegue ligera: sus dependencias minimas y el artefacto joblib lo hacen adecuado para probar flujos de empaquetado y servido de modelos tabulares.
- Ejercicio de integracion continua: el script de entrenamiento y las metricas reportadas pueden incorporarse a un pipeline de CI para detectar regresiones de rendimiento entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento reporta RMSE y MAE de validacion, pero no incluye sus valores, y declara explicitamente que no se emite ninguna afirmacion de rendimiento hasta que el modelo se entrene y evalue con el dataset suministrado.

## Requisitos de hardware

- VRAM: no aplica; es un modelo tabular de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- GPU de consumo: no aplica; funciona en cualquier maquina con CPU y memoria suficiente para el dataset.
- Memoria RAM: dependiente del tamano del dataset y del estimador elegido; no disponible.
- Opciones de despliegue: ejecucion local con Python y scikit-learn, interfaz con Streamlit; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI porque no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del estimador y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| thrilokkotapati/house-price-predictor | Pipeline scikit-learn para regresion tabular | no disponible | no aplica | MIT | No (requiere reentrenamiento) |
| Pipelines de referencia de scikit-learn (por ejemplo, `ColumnTransformer` + `GradientBoostingRegressor`) | Pipeline scikit-learn | no disponible | no aplica | BSD-3-Clause | No aplica |
| Soluciones publicas al reto House Prices de Kaggle | Ensamblados de gradient boosting (XGBoost, LightGBM, CatBoost) | no disponible | no aplica | Variable segun autor | Variable |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No se distribuyen pesos entrenados: el modelo solo es utilizable tras ejecutar `train.py` con el dataset de Kaggle colocado en `data/train.csv`.
- No hay benchmarks ni metricas publicadas; el rendimiento real es desconocido hasta que el usuario entrene y evalue.
- El estimador concreto no se especifica, lo que limita la reproducibilidad exacta de los resultados.
- El dataset de Kaggle no se incluye por sus terminos de uso; su obtencion y cumplimiento de licencia corren a cargo del usuario.
- Es un modelo especifico del dominio inmobiliario y del dataset de Kaggle; no generaliza a otros dominios ni a datos de otras regiones sin reentrenamiento.
- Riesgo de sobreajuste y de mala calibracion en precios fuera del rango del dataset de entrenamiento.
- No procesa texto libre ni datos no tabulares; no dispone de capacidades multilingues ni de agentes.
- La licencia MIT permite uso comercial del codigo, pero no exime de las condiciones del dataset de Kaggle ni de las de las dependencias de terceros.
- El repositorio registra cero descargas y cero likes, y no cuenta con mantenimiento documentado; conviene tratarlo como material educativo y no como componente de produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/thrilokkotapati/house-price-predictor
- Dataset de referencia (Kaggle House Prices: Advanced Regression Techniques): no se incluye enlace directo en la informacion proporcionada
- Documentacion de scikit-learn: no incluida en la informacion proporcionada
- Documentacion de Streamlit: no incluida en la informacion proporcionada
