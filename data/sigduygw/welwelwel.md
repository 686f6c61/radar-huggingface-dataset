# sigduygw/welwelwel

## Resumen

`sigduygw/welwelwel` es un modelo de clasificación tabular binaria publicado en Hugging Face que estima la probabilidad de que un empleado abandone su empresa (fenómeno conocido como *attrition* o rotación voluntaria). No es un modelo de lenguaje: se trata de un pipeline de scikit-learn basado en regresión logística, serializado con `joblib`, que se distribuye junto con el escalador y la lista de nombres de columnas necesarios para reproducir la inferencia. Lo desarrolla el usuario `sigduygw` en el marco de la asignatura MN1135 Business Data Science del programa de Management de la Universitas Universal, durante el semestre 2026/2027.

El modelo se entrena sobre el conocido dataset público IBM HR Analytics Employee Attrition & Performance, que contiene 1.470 registros de empleados y 35 columnas con información demográfica, salarial, de satisfacción y de carga laboral. Tras aplicar One-Hot Encoding, el espacio de entrada queda en 46 columnas, de las cuales tres variables numéricas (`Age`, `MonthlyIncome`, `YearsAtCompany`) se estandarizan con un `StandardScaler` ajustado previamente.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un flujo completo de clasificación con clases desbalanceadas (83,9 % negativos frente a 16,1 % positivos), con métricas publicadas sobre un conjunto de prueba estratificado y con licencia MIT. No debe confundirse con un modelo generativo ni con un transformer: es un artefacto de ML clásico orientado a un caso de uso de recursos humanos, con todas las limitaciones que ello implica (linealidad, dataset pequeño, sesgos históricos del propio dataset).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn), pipeline tabular con One-Hot Encoding y StandardScaler |
| Parametros totales | no disponible (el numero de coeficientes depende de las 46 columnas de entrada; no se publica el recuento exacto) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (pesos en formato joblib, no cuantizable como un LLM) |
| Idiomas soportados | no disponible (los nombres de columna del dataset estan en ingles; el modelo no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn 1.6.1) |

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica binaria implementada en scikit-learn 1.6.1. El pipeline incluye un `StandardScaler` ajustado sobre las columnas numericas `Age`, `MonthlyIncome` y `YearsAtCompany`, y un One-Hot Encoding que expande las variables categoricas (`BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime`) hasta un total de 46 columnas de entrada. El modelo se serializa en cuatro artefactos separados: el modelo entrenado (`model_attrition_rf.joblib`), el escalador (`scaler_attrition.joblib`), el orden de las features (`feature_names_attrition.joblib`) y un fichero de metadatos (`metadata_attrition.joblib`) con los hiperparametros seleccionados y las metricas de test.

El entrenamiento se realiza sobre el dataset IBM HR Analytics Employee Attrition & Performance, con 1.470 filas y 35 columnas, dividido en un 80 % para entrenamiento y un 20 % para test (294 filas) con estratificacion por clase. No se documenta el uso de tecnicas de reequilibrado como SMOTE, class weighting o subsampling; el autor solo indica que la evaluacion se centra en Recall y F1 de la clase positiva. No hay informacion sobre la busqueda de hiperparametros (grid, random o bayesiana), el numero de folds de validacion cruzada empleados durante el tuning ni la semilla aleatoria utilizada, por lo que la reproducibilidad exacta no esta garantizada mas alla de la version de scikit-learn. No hay RLHF, DPO ni ninguna fase de alineacion, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion binaria tabular: predice si un empleado presenta riesgo de attrition (clase positiva = 1) a partir de 46 features derivadas de datos de RR. HH.
- Salida de probabilidad calibrada de forma nativa: `predict_proba` devuelve la probabilidad estimada de attrition, lo que permite umbralizar segun el coste relativo de falsos positivos y falsos negativos.
- Integracion directa con scikit-learn: compatible con `Pipeline`, `cross_val_score`, `GridSearchCV` y utilidades de interpretabilidad como `coef_` para analizar la contribucion de cada feature.
- Reproducibilidad parcial: el repositorio incluye el escalador y el orden exacto de columnas, lo que reduce el riesgo de *training-serving skew* si se respeta la version de scikit-learn.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No procesa texto libre, imagenes ni audio: la entrada debe ser una matriz tabular con el esquema exacto de 46 columnas.

## Casos de uso

- Priorizacion de entrevistas de retencion en RR. HH.: el equipo de People puede aplicar el modelo a la plantilla activa y ordenar a los empleados por probabilidad de attrition, usando el umbral que mejor equilibre el coste de una entrevista no necesaria frente al coste de perder a un empleado clave.
- Analisis de cohortes y segmentacion de riesgo: agrupando las probabilidades por `Department`, `JobRole` o `OverTime`, se identifican colectivos con riesgo estructuralmente alto y se disenan politicas especificas (por ejemplo, revision de compensacion en roles con `MonthlyIncome` bajo).
- Simulacion de escenarios contrafactuales aproximados: modificando variables como `OverTime` o `YearsAtCompany` en la matriz de entrada y volviendo a predecir, se puede estimar como cambiaria el riesgo percibido, siempre con la cautela de que el modelo captura asociaciones y no causalidad.
- Prototipo docente y referencia metodologica: sirve como ejemplo completo de pipeline tabular con clases desbalanceadas, util en cursos de ciencia de datos para ilustrar la diferencia entre precision, recall y ROC-AUC en problemas con proporcion 84/16.
- Baseline para modelos mas complejos: cualquier equipo que aborde el mismo dataset puede usar este modelo como referencia minima antes de probar gradient boosting (XGBoost, LightGBM) o redes tabulares, comparando contra los valores publicados de F1 = 0,4776 y ROC-AUC = 0,7709.
- Auditoria de sesgo en datos historicos de RR. HH.: al ser un modelo lineal con coeficientes inspeccionables, permite analizar si variables como `Gender` o `MaritalStatus` reciben pesos relevantes, lo que ayuda a detectar proxies de discriminacion antes de desplegar cualquier sistema de scoring de empleados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 20 % de test (294 filas, estratificado):

| Metrica | Valor |
|---|---|
| F1-score (clase positiva) | 0,4776 |
| Recall (clase positiva) | 0,6809 |
| Precision (clase positiva) | 0,3678 |
| ROC-AUC | 0,7709 |

No se han publicado comparaciones con otros modelos (XGBoost, Random Forest, LightGBM) sobre el mismo split en la informacion disponible. No se han publicado resultados de benchmarks estandarizados tipo MMLU, HumanEval o GSM8K, ya que no aplican a un modelo tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. El modelo es un conjunto de coeficientes lineales y un escalador; cabe en menos de 1 MB de memoria RAM.
- GPU recomendadas: no requiere GPU. La inferencia en CPU es instantanea para lotes de miles de filas.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos entornos sin aceleracion.
- Opciones de despliegue: script Python con `joblib` y `scikit-learn` 1.6.1; servicio REST con FastAPI o Flask; integracion en notebooks o pipelines de Airflow; exportacion a ONNX no documentada pero tecnicamente posible con `sklearn-onnx`.
- Latencia y throughput: no publicados. Para un modelo lineal con 46 features, el orden de magnitud esperado es de microsegundos por fila en CPU, aunque el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sigduygw/welwelwel | Regresion logistica tabular | no disponible (46 features) | no aplica | F1 0,4776 / ROC-AUC 0,7709 | MIT | Hugging Face |
| XGBoost / LightGBM sobre el mismo dataset | Gradient boosting tabular | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 / MIT | Ampliamente disponible |
| Random Forest (scikit-learn) sobre el mismo dataset | Ensemble de arboles | no disponible | no aplica | no disponible en esta ficha | BSD-3 | scikit-learn |

No se dispone de resultados publicados de los modelos alternativos sobre el mismo split, por lo que no es posible una comparacion numerica rigurosa. En la literatura sobre el dataset IBM HR Attrition, los gradient boosting suelen superar a la regresion logistica en ROC-AUC, pero dicha afirmacion no se puede verificar con la informacion proporcionada.

## Limitaciones y advertencias

- Modelo lineal: asume relaciones lineales en el log-odds, por lo que no captura interacciones complejas entre variables (por ejemplo, combinaciones de `OverTime` con `JobRole` y `MonthlyIncome`) sin ingenieria de features manual.
- Recall imperfecto: con 0,6809, aproximadamente un tercio de los empleados que realmente se marchan no son detectados (falsos negativos), lo que limita su uso como unico criterio de decision.
- Precision baja: 0,3678 implica que casi dos de cada tres alertas son falsos positivos, con el coste organizativo que ello conlleva si se actua indiscriminadamente.
- Dataset pequeno y antiguo: 1.470 filas procedentes de un unico contexto (IBM, publicado en Kaggle) limitan la generalizacion a otras empresas, sectores o paises.
- Riesgo de sesgo historico: el dataset incluye variables como `Gender`, `MaritalStatus` y `Age`; el modelo puede reproducir patrones discriminatorios presentes en los datos originales. No se documenta ninguna auditoria de equidad.
- Ausencia de causalidad: los coeficientes reflejan asociaciones historicas, no relaciones causales; no deben usarse para inferir el efecto de una politica de retencion.
- Dependencia de version: requiere scikit-learn 1.6.1 para evitar `InconsistentVersionWarning`; otras versiones pueden alterar el comportamiento del escalador o del One-Hot Encoding.
- Sin soporte para texto, vision ni audio: cualquier caso de uso fuera de la clasificacion tabular esta fuera de alcance.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes, y no se documenta soporte posterior a la entrega academica.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia alguna por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sigduygw/welwelwel
- Dataset original en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
