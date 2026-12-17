# yabadabadoforschool/data-science-salary-regression

## Resumen

`data-science-salary-regression` es un repositorio de Hugging Face publicado por el usuario `yabadabadoforschool` que contiene dos modelos de regresion supervisada basados en Gradient Boosting (scikit-learn) para estimar salarios anuales en ciencia de datos a partir de caracteristicas laborales. No es un modelo de lenguaje ni una red neuronal profunda: es un artefacto de machine learning tabular serializado con Joblib, orientado a un pipeline de `tabular-regression`.

El proyecto se desarrollo como parte del examen final de la asignatura MN1135 Business Data Science y utiliza el dataset publico "Data Science Salaries 2023" de Kaggle (3.755 observaciones originales, 2.584 tras preprocesado). La variable objetivo es `salary_in_usd` y el modelo recibe ocho caracteristicas de entrada (ano, nivel de experiencia, tipo de empleo, puesto, pais de residencia, ratio de teletrabajo, ubicacion de la empresa y tamano de la empresa), que se transforman en 236 features codificadas mediante OneHotEncoder.

Su relevancia es limitada pero ilustrativa: sirve como ejemplo reproducible de un flujo completo de regresion tabular con scikit-learn 1.6.1, incluyendo comparacion entre un modelo base y uno ajustado con RandomizedSearchCV, y muestra que el ajuste de hiperparametros no siempre mejora el rendimiento en hold-out (R² de 0,4072 frente a 0,3929). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient Boosting Regressor (scikit-learn, arboles de decision potenciados por gradiente) |
| Parametros totales | No disponible (no es una red neuronal; el modelo se compone de 200 estimadores en la version ajustada, con `max_depth` 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica; serializacion en Joblib sin cuantizacion |
| Idiomas soportados | No aplica (entrada tabular categorica y numerica) |
| Licencia | MIT |
| Formato de pesos | Joblib (`.joblib`), junto con `encoder.joblib`, `feature_names.joblib` y `preprocessing_metadata.joblib` |

## Arquitectura y entrenamiento

Se trata de dos estimadores `GradientBoostingRegressor` de scikit-learn 1.6.1: un modelo base y un modelo ajustado mediante `RandomizedSearchCV` con validacion cruzada de cinco pliegues. El modelo ajustado usa los hiperparametros `subsample=0.7`, `n_estimators=200`, `min_samples_split=2`, `min_samples_leaf=4`, `max_depth=4` y `learning_rate=0.03`, con un RMSE de validacion cruzada de 50.671,75 USD. El modelo base no documenta sus hiperparametros en la informacion disponible.

El entrenamiento se realizo sobre el dataset "Data Science Salaries 2023" de Kaggle, con 3.755 observaciones originales reducidas a 2.584 tras eliminar duplicados y aplicar seleccion de caracteristicas. La particion es 80:20 (2.067 observaciones de entrenamiento y 517 de test). El preprocesado incluye OneHotEncoder con `handle_unknown='ignore'` para las variables categoricas, sin escalado numerico, y preservacion del orden de columnas mediante `feature_names.joblib`. No se documenta uso de tecnicas de regularizacion adicionales, validacion temporal ni calibracion de incertidumbre.

## Capacidades

- Regresion tabular supervisada para predecir `salary_in_usd` a partir de ocho caracteristicas laborales.
- Manejo de variables categoricas de alta cardinalidad (puesto, pais de residencia, ubicacion de la empresa) mediante OneHotEncoder con categorias desconocidas ignoradas.
- Interpretabilidad mediante importancia de caracteristicas basada en arboles: `employee_residence_US` (0,4622), `experience_level_SE` (0,0937), `job_title_Data Analyst` (0,0891) y `experience_level_EX` (0,0582) son las mas relevantes.
- Inferencia por lotes en Python con pandas y joblib; no ofrece API de servidor, tool calling, agentes ni razonamiento multi-paso.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni capacidades multilingues.

## Casos de uso

- Estimacion de bandas salariales en procesos de seleccion: el modelo puede usarse como referencia interna para fijar rangos de compensacion en funcion del puesto, nivel de experiencia, pais y tamano de empresa, siempre que la oferta se encuentre dentro del dominio del dataset (2020-2023 aproximadamente).
- Analisis de equidad retributiva: al comparar predicciones entre paises o niveles de experiencia se pueden detectar diferencias sistematicas, aunque la importancia de `employee_residence_US` (0,4622) sugiere que el modelo esta fuertemente sesgado hacia el mercado estadounidense.
- Herramientas de benchmarking salarial para candidatos: integrado en un cuaderno o script, permite al usuario introducir sus caracteristicas y obtener una estimacion con un error medio absoluto de aproximadamente 38.693 USD, lo que exige presentar la salida como rango amplio y no como cifra exacta.
- Prototipado academico y docencia: el repositorio incluye el pipeline completo (encoder, feature names, metadata y dos modelos) y sirve como ejemplo reproducible de un flujo de regresion tabular con scikit-learn, util en cursos de business data science.
- Comparacion de estrategias de ajuste de hiperparametros: la coexistencia del modelo base y el ajustado permite ilustrar empiricamente que RandomizedSearchCV con validacion cruzada puede no mejorar el rendimiento en hold-out (RMSE 50.920,23 frente a 51.531,31).
- Analisis exploratorio de factores asociados al salario: las importancias de caracteristicas permiten generar hipotesis sobre que variables explican mas varianza, siempre con la advertencia de que no son efectos causales.
- Integracion en un pipeline de RRHH como paso previo a modelos mas complejos: dado su bajo coste computacional, puede servir como baseline antes de entrenar modelos mas sofisticados.

## Benchmarks y rendimiento

| Metrica | Baseline Gradient Boosting | Tuned Gradient Boosting |
|---|---|---|
| MAE | 38.692,80 USD | 39.018,59 USD |
| MSE | 2.592.869.382,26 USD² | 2.655.476.048,68 USD² |
| RMSE | 50.920,23 USD | 51.531,31 USD |
| R² | 0,4072 | 0,3929 |

El modelo ajustado obtuvo un RMSE en test 611,09 USD superior (1,20 %) al del modelo base, por lo que el autor retiene el baseline como estimador principal. El mejor RMSE de validacion cruzada del modelo ajustado fue de 50.671,75 USD. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y su huella en memoria es del orden de megabytes, dado que el repositorio ocupa 0,0 GB y los artefactos son ficheros Joblib de arboles de decision.
- GPU recomendadas: ninguna; no se requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada y entornos de CPU compartida.
- Opciones de despliegue: carga directa con `joblib.load` en Python (scikit-learn 1.6.1), integracion en scripts, cuadernos Jupyter o servicios web propios con FastAPI o Flask. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo (200 arboles de profundidad 4) se espera una inferencia por lotes muy rapida en CPU, pero no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `yabadabadoforschool/data-science-salary-regression` | Gradient Boosting tabular | No disponible (200 arboles en la version ajustada) | No aplica | RMSE 50.920,23 USD, R² 0,4072 en test | MIT | Hugging Face, 0 descargas |
| Regresion lineal multiple sobre el mismo dataset | Modelo lineal tabular | No disponible | No aplica | No disponible | No aplica | No disponible |
| Random Forest Regressor sobre el mismo dataset | Ensemble de arboles tabular | No disponible | No aplica | No disponible | No aplica | No disponible |

No se dispone de comparativas publicadas con alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento predictivo moderado: un R² de 0,4072 indica que el modelo explica solo alrededor del 40 % de la varianza del salario en test, con un RMSE de aproximadamente 50.920 USD, cifra muy elevada en relacion con el rango salarial tipico del dataset.
- Sesgo geografico marcado: la importancia de `employee_residence_US` (0,4622) y `company_location_US` (0,0314) sugiere una fuerte dependencia del mercado estadounidense; las predicciones para otros paises pueden ser poco fiables.
- Dataset pequeno y desactualizado: 2.584 observaciones tras preprocesado, procedentes de 2020-2023 aproximadamente; no debe extrapolarse a anos posteriores ni a mercados no representados.
- Riesgo de alucinacion no aplica en sentido estricto, pero si existe riesgo de predicciones poco realistas fuera del dominio de entrenamiento, especialmente con categorias desconocidas, que el encoder ignora silenciosamente.
- Las importancias de caracteristicas describen contribucion predictiva dentro del modelo y no deben interpretarse como efectos causales sobre el salario.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el dataset de origen en Kaggle puede tener sus propias condiciones que conviene revisar antes de un uso comercial.
- Dependencia de version: el modelo se serializo con scikit-learn 1.6.1; cargarlo con versiones distintas puede provocar incompatibilidades o avisos.
- No apto para decisiones individuales de contratacion o fijacion salarial sin supervision humana, dado el error absoluto medio cercano a 38.693 USD.
- No ofrece intervalos de confianza ni estimacion de incertidumbre por prediccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yabadabadoforschool/data-science-salary-regression
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/arnabchaki/data-science-salaries-2023
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
