# tiranbanak/tehran-avm

## Resumen

Tehran AVM (Automated Valuation Model) es un modelo de regresion tabular publicado por el usuario tiranbanak en Hugging Face, disenado para predecir el precio total de venta de apartamentos en la ciudad de Teheran (Iran). No es un modelo de lenguaje ni una red neuronal profunda: es un ensamblado (ensemble) de tres modelos de gradient boosting (LightGBM, XGBoost y CatBoost) combinados por media aritmetica, serializado como un objeto de scikit-learn en formato pickle. El modelo toma como entrada caracteristicas estructuradas de un inmueble (superficie, numero de habitaciones, antiguedad, barrio, coordenadas geograficas, entre otras) y devuelve el precio total en miles de millones de tomanes.

El modelo se entrena sobre un subconjunto limpio del dataset `divarofficial/real_estate_ads`, que recopila anuncios inmobiliarios del portal irani Divar. Tras aplicar filtros geograficos y de rango (solo Teheran, solo apartamentos en venta, precios entre 500 millones y 100.000 millones de tomanes, superficies entre 25 y 500 m²), el conjunto final contiene 82.481 filas. La relevancia de este modelo es acotada: se trata de un proyecto de investigacion con cero descargas y cero likes en el momento de la consulta, sin publicacion asociada ni validacion externa, y su interes practico se limita a la prediccion de precios inmobiliarios en el mercado de Teheran.

La ficha se elabora exclusivamente a partir de la model card y de los metadatos disponibles en Hugging Face. No se ha localizado informacion adicional en la busqueda web sobre el autor, el modelo ni publicaciones tecnicas asociadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de gradient boosting (LightGBM + XGBoost + CatBoost) con media aritmetica de predicciones |
| Parametros totales | no disponible (el modelo se distribuye como pickle de scikit-learn; no se reporta numero de arboles totales ni de hojas) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (modelo tabular; no se ofrecen variantes cuantizadas) |
| Idiomas soportados | fa (persa); las etiquetas de barrio deben introducirse en transliteracion latina con guiones |
| Licencia | MIT |
| Formato de pesos | `.pkl` (pickle de scikit-learn), archivo `best_model_strong.pkl` |

## Arquitectura y entrenamiento

El modelo es un ensemble homogeneo de tres gradient boosting trees: LightGBM, XGBoost y CatBoost, cada uno reentrenado con 3.000 arboles y una tasa de aprendizaje de 0,03. La prediccion final se obtiene promediando las salidas de los tres modelos. Antes del ensemble se evaluaron cinco algoritmos (Ridge, RandomForest, LightGBM, XGBoost y CatBoost) sobre el mismo conjunto de datos. El entrenamiento se ejecuto en Google Colab con una GPU T4, segun la model card, y la particion train/test se realizo de forma temporal (85 % entrenamiento, 15 % test), lo que sugiere un split cronologico en lugar de aleatorio.

El preprocesamiento documentado incluye conversion de digitos persas a aritmetica occidental, conversion de campos textuales (numero de habitaciones, ano de construccion, planta) a valores numericos, binarizacion de amenidades (ascensor, trastero, parking, balcon), imputacion de valores nulos por mediana y agrupacion de barrios: se conservan los 60 barrios mas frecuentes y el resto se agrupa en la categoria `other`. Ademas de las variables originales, el modelo final incorpora tres caracteristicas derivadas: mediana de precio por barrio, distancia al centro de Teheran y superficie por habitacion. No se documenta el uso de validacion cruzada, ajuste de hiperparametros mas alla de los valores indicados, ni tecnicas de calibracion.

## Capacidades

- Regresion tabular para prediccion de precio total de apartamentos en venta en Teheran, con salida en miles de millones de tomanes.
- Manejo de variables numericas (superficie, habitaciones, antiguedad, planta, coordenadas) y categoricas (barrio, tipo de escritura, orientacion del edificio).
- Ingenieria de caracteristicas incorporada: mediana de precio por barrio, distancia al centro y ratio superficie/habitacion.
- Funcion de prediccion expuesta como `predict_price_strong(metraje, habitaciones, antiguedad, barrio, lat, lon)`.
- Valores por defecto para coordenadas cuando no se proporcionan, con degradacion de la precision.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento extendido.
- Capacidad multilingue limitada al persa como idioma de origen de los datos; los nombres de barrio se aceptan en transliteracion latina.

## Casos de uso

- Tasacion automatica preliminar de inmuebles: dada la superficie, habitaciones, antiguedad y barrio de un apartamento en Teheran, el modelo devuelve una estimacion de precio total que puede servir como primera referencia en portales inmobiliarios o herramientas de comparacion.
- Analisis de mercado para inversores: el modelo permite estimar el precio de referencia de un inmueble concreto y compararlo con el precio de anuncio, identificando desviaciones que podrian indicar sobreprecio o infravaloracion.
- Herramientas de valoracion para agencias inmobiliarias: integrado como endpoint de scikit-learn detras de una API, el modelo puede generar estimaciones rapidas para clientes que consultan por un piso en un barrio determinado.
- Investigacion academica sobre mercados inmobiliarios: el repositorio incluye el dataset limpio (`tehran_clean.csv`) y los notebooks de entrenamiento y test, lo que facilita la reproducibilidad y la extension a otros barrios o ciudades.
- Enriquecimiento de datasets de anuncios: el modelo puede anadir una columna de precio estimado a conjuntos de anuncios de Divar para tareas de deteccion de anomalias o segmentacion de precios por barrio.
- Educacion y prototipado en ciencia de datos: al ser un ensemble clasico serializado en pickle, sirve como ejemplo didactico de pipeline completo (limpieza, feature engineering, comparacion de modelos y ensemble) para cursos de machine learning tabular.
- Simulacion de escenarios de precios: modificando variables como antiguedad o superficie, se puede observar la sensibilidad del precio estimado, util para estudios de demanda o planificacion urbana a pequena escala.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test (15 % de los datos, split temporal):

| Modelo | MAPE |
|---|---|
| LightGBM final | 19,95 % |
| XGBoost final | 19,75 % |
| CatBoost final | 19,69 % |
| Ensemble final | 19,29 % |

Metricas adicionales del ensemble final segun la model card: R² de 0,88 (explica el 88 % de la varianza del precio) y MAE de aproximadamente 1,82 mil millones de tomanes. No se reportan RMSE ni otros benchmarks, y no se ofrece comparacion con modelos externos de referencia.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un ensemble de arboles serializado en pickle; no requiere GPU para predecir.
- VRAM estimada: no aplica; el modelo se ejecuta en memoria RAM.
- GPU recomendadas: no aplica para inferencia. La model card indica que el entrenamiento se realizo en una GPU T4 de Google Colab.
- Cabe en cualquier equipo consumer: el tamano del repositorio es de 0,0 GB (por debajo del umbral de redondeo de Hugging Face), por lo que el archivo de pesos es muy pequeno y puede cargarse en portatiles convencionales.
- Opciones de despliegue: carga directa con `pickle` o `joblib` en Python, servicio via FastAPI o Flask, o integracion en pipelines de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, la inferencia de un ensemble de gradient boosting sobre una sola fila es del orden de milisegundos, pero no se aporta medicion oficial.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de prediccion de precios de vivienda en Teheran publicados en Hugging Face. La model card no cita alternativas ni lineas base externas. Se indica, por tanto, "no disponible" para una comparativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo de proposito exclusivamente investigador, segun declara el propio autor; no esta validado para uso comercial ni para decisiones de tasacion reales.
- Entrenado unicamente con datos de Teheran y del portal Divar; no generaliza a otras ciudades ni a otros mercados inmobiliarios.
- El autor advierte que, debido a la inflacion del mercado inmobiliario irani, las predicciones pueden quedar por debajo de los precios reales de mercado.
- El split temporal (85/15) sin validacion cruzada documentada puede introducir sesgo en las metricas reportadas; no se aporta intervalo de confianza ni analisis de errores por segmento.
- MAPE cercano al 19 % implica un error relativo considerable para tasaciones individuales; el MAE de 1,82 mil millones de tomanes es elevado en terminos absolutos.
- La agrupacion de barrios poco frecuentes en `other` puede degradar la precision para inmuebles en zonas con pocos anuncios.
- Dependencia de coordenadas geograficas: si no se proporcionan, el modelo usa valores por defecto y reduce su precision.
- Los nombres de barrio deben introducirse en transliteracion latina con guiones; errores de formato pueden provocar predicciones incorrectas o fallos en la carga de categorias.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias implicitas; el autor no asume responsabilidad sobre el uso.
- Riesgo de sobreajuste a la distribucion de anuncios de Divar, que puede no reflejar transacciones reales de compraventa.
- No se documentan sesgos demograficos ni geograficos mas alla de la cobertura de barrios; no hay auditoria de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiranbanak/tehran-avm
- Dataset de origen: https://huggingface.co/datasets/divarofficial/real_estate_ads
- Archivos del repositorio (pesos, dataset limpio y notebooks): https://huggingface.co/tiranbanak/tehran-avm/tree/main
- Notebook de entrenamiento (`thps.ipynb`): https://huggingface.co/tiranbanak/tehran-avm/blob/main/thps.ipynb
- Notebook de test (`Test.ipynb`): https://huggingface.co/tiranbanak/tehran-avm/blob/main/Test.ipynb
- Dataset limpio (`tehran_clean.csv`): https://huggingface.co/tiranbanak/tehran-avm/blob/main/tehran_clean.csv
