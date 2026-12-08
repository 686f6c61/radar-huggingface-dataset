# tirandanak/tehran-avm

## Resumen

Tehran AVM (Automated Valuation Model) es un modelo de regresion tabular supervisada para predecir el precio total de venta de apartamentos en la ciudad de Teheran. Lo desarrolla el usuario de Hugging Face `tirandanak` como proyecto de investigacion y se distribuye con licencia MIT. No es un modelo de lenguaje ni una red neuronal: es un ensemble de tres modelos de gradient boosting (LightGBM, XGBoost y CatBoost) serializado en formato pickle y consumido a traves de scikit-learn.

El modelo resuelve un problema concreto de valoracion inmobiliaria: dado un conjunto de caracteristicas de un inmueble (superficie, numero de habitaciones, antiguedad, barrio, coordenadas geograficas, presencia de ascensor, trastero, parking y balcon), devuelve el precio total en miles de millones de tomans iranies. Se entreno sobre 82.481 anuncios reales de venta de apartamentos en Teheran extraidos del dataset `divarofficial/real_estate_ads` de la plataforma Divar.

Su relevancia es acotada y de nicho: es un ejemplo practico de pipeline de regresion tabular con ingenieria de caracteristicas geograficas y de barrio, entrenado sobre datos reales de un mercado inmobiliario poco cubierto por herramientas abiertas. No compite con modelos fundacionales ni con sistemas de valoracion comerciales, y su alcance se limita estrictamente a Teheran y al idioma persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble por media aritmetica de LightGBM + XGBoost + CatBoost (gradient boosted decision trees) |
| Parametros totales | no disponible (no aplica; modelo de arboles, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 13 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica; serializado en pickle de scikit-learn) |
| Idiomas soportados | persa (fa) para nombres de barrio y datos de entrada |
| Licencia | MIT |
| Formato de pesos | `.pkl` (pickle de scikit-learn), repo de 0,2 GB |
| Pipeline | tabular-regression |
| Libreria | scikit-learn |
| Hiperparametros del ensemble | 3000 arboles, learning rate 0,03 por modelo base |
| Division train/test | 85 % / 15 %, split temporal |

## Arquitectura y entrenamiento

El modelo es un ensemble homogeneo de tres gradient boosted decision trees. Cada modelo base (LightGBM, XGBoost y CatBoost) se reentreno con 3000 arboles y una tasa de aprendizaje de 0,03, y la prediccion final es la media aritmetica de las tres salidas. Antes de llegar al ensemble se exploraron cinco familias: Ridge, RandomForest, LightGBM, XGBoost y CatBoost; las tres ultimas fueron las seleccionadas para el modelo final. El entrenamiento se ejecuto en Google Colab sobre una GPU T4 (aunque el boosting de arboles es principalmente CPU-bound) y el notebook completo (`thps.ipynb`, 27 celdas) esta incluido en el repositorio.

El dataset de partida son anuncios de Divar filtrados a: solo Teheran, solo apartamentos en venta, solo precio fijo, precio entre 500 millones y 100.000 millones de tomans, superficie entre 25 y 500 m², entre 0 y 6 habitaciones y antiguedad entre 0 y 60 anos. Tras la limpieza quedaron 82.481 filas. La ingenieria de caracteristicas incluye conversion de digitos persas a latinos, conversion de anos de construccion a antiguedad, binarizacion de ascensor/trastero/parking/balcon, imputacion de nulos por mediana, agrupacion de los 60 barrios mas frecuentes (el resto a `other`) y tres caracteristicas derivadas: mediana de precio por barrio, distancia al centro de Teheran y superficie por habitacion. El split es temporal (85 % entrenamiento, 15 % test), lo que evita fuga de informacion futura.

## Capacidades

- Regresion tabular supervisada: predice el precio total de un apartamento en miles de millones de tomans a partir de 13 caracteristicas.
- Entrada con caracteristicas numericas (superficie, habitaciones, antiguedad, planta, ascensor, trastero, parking, balcon, latitud, longitud) y categoricas (barrio, tipo de escritura, orientacion).
- Manejo de barrios mediante codificacion categorica con agrupacion de colas largas en `other`.
- Uso de coordenadas geograficas para refinar la prediccion (si no se aportan, aplica valores por defecto con menor precision).
- Capacidad multilingue limitada al persa para los nombres de barrio; no procesa texto libre ni lenguaje natural.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No genera texto: es exclusivamente un regresor numerico.

## Casos de uso

- Valoracion rapida de inmuebles en Teheran: dado un piso con superficie, habitaciones, antiguedad, barrio y coordenadas, el modelo devuelve una estimacion de precio total en tomans, util para portales inmobiliarios que quieran mostrar un precio orientativo junto al anuncio.
- Fijacion de precio de salida para particulares: un vendedor puede introducir las caracteristicas de su apartamento y obtener una referencia antes de publicar en Divar u otras plataformas, reduciendo el riesgo de sobrevalorar o infravalorar.
- Analisis comparativo entre barrios: al mantener la mediana de precio por barrio y la distancia al centro como caracteristicas, permite estudiar como varia la valoracion entre zonas (por ejemplo, Elahiyeh frente a Tehranpars) con las mismas condiciones del inmueble.
- Deteccion de anomalias en anuncios: un portal puede comparar el precio publicado con la prediccion del modelo y marcar anuncios con desviaciones grandes para revision manual o para detectar posibles fraudes.
- Investigacion academica sobre mercados inmobiliarios poco cubiertos: el notebook, el dataset limpio (`tehran_clean.csv`) y los pesos estan publicados, lo que permite reproducir el experimento o usarlo como linea base en estudios de valoracion automatizada en Iran.
- Integracion en pipelines de scikit-learn: al serializarse como pickle, puede cargarse en un servicio Python y exponerse via API (FastAPI, Flask) para dar soporte a tasaciones automatizadas en procesos de credito hipotecario o seguros.
- Prototipado de modelos AVM en mercados emergentes: sirve como plantilla metodologica (filtrado, limpieza, feature engineering geografico, ensemble) para replicar el enfoque en otras ciudades con datos de anuncios clasificados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test (15 % de los datos, split temporal):

| Modelo | MAPE |
|---|---|
| LightGBM (final) | 19,95 % |
| XGBoost (final) | 19,75 % |
| CatBoost (final) | 19,69 % |
| Ensemble (media de los tres) | 19,29 % |

Metricas adicionales del ensemble final segun la model card: R² de 0,88 (explica el 88 % de la varianza del precio) y MAE de aproximadamente 1,82 mil millones de tomans. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que no es un modelo de lenguaje. No se aportan comparaciones con otros AVM publicos.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un ensemble de arboles serializado en pickle y se ejecuta en CPU. El repositorio ocupa 0,2 GB, principalmente por los pesos y el CSV de datos limpios.
- GPU: no necesaria para inferencia. El autor uso una T4 en Colab para el entrenamiento, pero la inferencia es viable en cualquier CPU moderna.
- Cabe en cualquier portatil consumer: el cuello de botella es la RAM para cargar el pickle (del orden de cientos de MB), no la GPU.
- Opciones de despliegue: carga directa con `pickle.load` o `joblib` en Python, servicio REST con FastAPI o Flask, o exportacion a ONNX si se necesita portabilidad. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (tres GBDT con 3000 arboles cada uno) se espera latencia de milisegundos por prediccion en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de una comparativa publica con otros modelos de valoracion automatizada para Teheran en la informacion proporcionada. Como referencia cualitativa de la categoria (AVM tabulares), se puede contrastar con:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tehran AVM (este modelo) | Ensemble LightGBM + XGBoost + CatBoost | Teheran, apartamentos en venta | MIT | Hugging Face, 0 descargas, 0 likes |
| Modelos AVM comerciales (p. ej. Zillow Zestimate, Idealista) | Propietarios, no publicos | Mercados nacionales | Propietaria | Solo API/servicio |
| AVM academicos con GBDT sobre portales inmobiliarios | LightGBM/XGBoost | Ciudad o region concreta | Variable | Publicaciones, rara vez pesos |

No se conocen alternativas abiertas equivalentes para el mercado de Teheran con pesos publicados. Cualquier comparacion numerica con otros modelos requeriria reentrenarlos sobre el mismo dataset, lo que no se ha hecho en la informacion disponible.

## Limitaciones y advertencias

- Modelo estrictamente de nicho: solo predice precios de apartamentos en venta en Teheran; no generaliza a otras ciudades, a alquileres ni a otros tipos de inmueble.
- Sesgo de inflacion: el propio autor advierte que, debido a la inflacion del mercado inmobiliario irani, las predicciones pueden quedar por debajo del precio real de mercado. Los pesos reflejan el momento temporal del dataset, no el presente.
- Dependencia del barrio: la codificacion de barrios se limita a los 60 mas frecuentes; el resto se agrupa en `other`, lo que degrada la prediccion en zonas poco representadas.
- Dependencia de coordenadas: si no se aportan latitud y longitud, el modelo usa valores por defecto y pierde precision, segun la propia model card.
- MAPE de entorno al 19 %: es un error alto para uso financiero serio; no es adecuado como unica fuente para tasaciones hipotecarias o decisiones de credito sin validacion humana.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones poco fiables fuera del rango de entrenamiento (superficies fuera de 25-500 m², precios fuera de 500-100.000 millones de tomans, antiguedad fuera de 0-60 anos).
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; el modelo se declara explicitamente como proyecto de investigacion.
- Reproducibilidad limitada: la carga del modelo depende de rutas concretas en Google Drive (`/content/drive/MyDrive/Test1/best_model_strong.pkl`) segun las instrucciones del autor; habria que adaptar el codigo para un despliegue en produccion.
- Sin mantenimiento ni comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay issues, versionado ni actualizaciones posteriores a la creacion (8 de diciembre de 2026).
- Idioma: los nombres de barrio deben introducirse en persa transliterado a latin con guiones (por ejemplo, `saadat-abad`), lo que limita su uso por parte de desarrolladores no familiarizados con la nomenclatura local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirandanak/tehran-avm
- Dataset de origen: https://huggingface.co/datasets/divarofficial/real_estate_ads
- Repositorio del modelo (archivos incluidos): https://huggingface.co/tirandanak/tehran-avm/tree/main
- Notebook de entrenamiento: `thps.ipynb` (incluido en el repositorio del modelo)
- Notebook de test: `Test.ipynb` (incluido en el repositorio del modelo)
- Datos limpios: `tehran_clean.csv` (incluido en el repositorio del modelo)
- Pesos del modelo: `best_model_strong.pkl` (incluido en el repositorio del modelo)
