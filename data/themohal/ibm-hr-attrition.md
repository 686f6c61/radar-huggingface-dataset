# themohal/ibm-hr-attrition

## Resumen

`themohal/ibm-hr-attrition` es un modelo de clasificación tabular publicado por el usuario themohal en Hugging Face. Consiste en una regresión logística entrenada con scikit-learn para predecir la variable `Attrition` (rotación de empleados) a partir de 27 características del dataset ficticio IBM HR Analytics Employee Attrition, distribuido en el repositorio https://github.com/IBM/employee-attrition-aif360.

No es un modelo de lenguaje ni un transformer: es un pipeline serializado en formato `joblib` que expone `predict_proba` sobre un `DataFrame`. Su relevancia es puramente docente o experimental: sirve como plantilla mínima para entrenar, empaquetar y servir un clasificador tabular desde Hugging Face Hub, con un `config.json` que declara las columnas de entrada y el umbral de decisión (0,700).

El autor advierte de forma explícita que los datos son ficticios y que el modelo no debe usarse para tomar decisiones sobre empleados reales. El repositorio figura como privado (requiere `huggingface-cli login` o variable `HF_TOKEN`) y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn, serializada con joblib) |
| Parametros totales | No disponible (no se documenta el numero de coeficientes; el dataset IBM HR tiene 27 caracteristicas de entrada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 27 columnas por registro) |
| Tipos de cuantizacion | No disponible (formato nativo floating point de scikit-learn, sin cuantizacion publicada) |
| Idiomas soportados | No disponibles (solo valores categoricos en ingles del dataset IBM HR) |
| Licencia | No disponible |
| Formato de pesos | joblib (`model.joblib`) mas `config.json` con lista de features y umbral |

## Arquitectura y entrenamiento

El modelo es un estimador `LogisticRegression` de scikit-learn que predice la clase binaria `Attrition` (Yes/No) sobre 27 variables del dataset IBM HR Analytics: edad, genero y estado civil quedan excluidos del conjunto de entrada segun indica el autor. Las variables incluyen `BusinessTravel`, `DailyRate`, `Department`, `DistanceFromHome`, `Education`, `EducationField`, `EnvironmentSatisfaction`, `HourlyRate`, `JobInvolvement`, `JobLevel`, `JobRole`, `JobSatisfaction`, `MonthlyIncome`, `MonthlyRate`, `NumCompaniesWorked`, `OverTime`, `PercentSalaryHike`, `PerformanceRating`, `RelationshipSatisfaction`, `StockOptionLevel`, `TotalWorkingYears`, `TrainingTimesLastYear`, `WorkLifeBalance`, `YearsAtCompany`, `YearsInCurrentRole`, `YearsSinceLastPromotion` y `YearsWithCurrManager`.

No se documentan en la model card el numero de filas de entrenamiento, la particion exacta, la estrategia de preprocesado (codificacion de categoricas, escalado) ni el esquema de ponderacion de clases, aunque la propia card menciona que se aplica class weighting. La evaluacion se realizo sobre un 20 % de hold-out con umbral de decision 0,700. No consta uso de tecnicas de calibracion de probabilidad ni de regularizacion especifica declarada.

## Capacidades

- Clasificacion binaria tabular: devuelve una puntuacion (`predict_proba`) para la clase `Attrition = Yes` y una prediccion final segun el umbral configurado (0,700).
- Entrada estricta por columnas: el pipeline espera las 27 columnas presumiblemente usadas en entrenamiento, en el orden declarado en `config.json` bajo la clave `features`.
- Puntuacion para ranking: el autor indica que la salida sirve para ordenar casos por riesgo relativo.
- Interpretabilidad: al ser una regresion logistica, los coeficientes son inspeccionables, aunque no se publican explicitamente.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni procesamiento de lenguaje natural.

## Casos de uso

- Docencia y tutoriales de despliegue en Hugging Face Hub: sirve para ilustrar el empaquetado de un pipeline scikit-learn con `joblib` mas un `config.json` de metadatos y un script de inferencia reproducible.
- Pruebas de integracion de `huggingface_hub`: permite validar flujos de `hf_hub_download` con repositorio privado, gestion de `HF_TOKEN` y carga de artefactos `joblib` en un entorno de CI.
- Ejercicios de evaluacion de clasificadores desbalanceados: con umbral 0,700 y `class_weight`, es un caso realista para practicar el trade-off precision/recall (0,605 / 0,489 en hold-out).
- Prototipado de pipelines de scoring tabular: se puede envolver en una API (FastAPI, Flask) para experimentar con validacion de esquema de entrada y monitorizacion de predicciones.
- Referencia de comparacion para modelos tabulares: linea base sencilla frente a gradient boosting (XGBoost, LightGBM) sobre el mismo dataset IBM HR, util para justificar mejoras.
- Analisis de importancias y coeficientes: al ser lineal, permite Estudiar que variables (por ejemplo `OverTime`, `MonthlyIncome`) se asocian con mayor riesgo de salida en el dataset ficticio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un 20 % de hold-out con umbral 0,700:

| Metrica | Valor |
|---|---|
| Precision | 0,605 |
| Recall | 0,489 |
| F1 | 0,541 |
| ROC-AUC | 0,796 |
| Average precision | 0,592 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el modelo es una regresion logistica que cabe en memoria CPU (kilobytes a pocos megabytes).
- GPU recomendadas: no aplica; no hay kernels acelerados documentados para este pipeline.
- Ejecucion en hardware de consumidor: si, en cualquier CPU, incluidas Raspberry Pi y portatiles sin GPU.
- Opciones de despliegue: Python con `scikit-learn==1.10.0`, `pandas`, `joblib` y `huggingface_hub`; tambien se puede exponer via FastAPI, Flask, BentoML o cualquier servicio que cargue el `joblib`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por arquitectura, la inferencia por registro es del orden de microsegundos a milisegundos en CPU.
- Seguridad al cargar: el autor advierte de que los ficheros `joblib` pueden ejecutar codigo al deserializarse; cargar solo modelos de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en IBM HR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| themohal/ibm-hr-attrition | Regresion logistica scikit-learn | No disponible | No aplica (tabular) | F1 0,541; ROC-AUC 0,796 | No disponible | Repositorio privado en Hugging Face |
| Linea base de gradient boosting (XGBoost/LightGBM) sobre IBM HR | Arboles potenciados | No disponible | No aplica | No disponible | Multiple (Apache-2.0, MIT) | Publica en repositorios propios |
| Clasificador tabular de AutoGluon sobre IBM HR | Ensamblado automatico | No disponible | No aplica | No disponible | Apache-2.0 | Publica en GitHub |

No se han encontrado en la informacion proporcionada otros modelos comparables publicados especificamente para este dataset; las filas de XGBoost y AutoGluon se incluyen como categorias de referencia y sus cifras concretas estan marcadas como no disponibles por falta de datos.

## Limitaciones y advertencias

- El dataset IBM HR Analytics es ficticio; el autor advierte explicitamente de que el modelo no debe usarse para decisiones sobre empleados reales.
- La licencia no esta declarada, por lo que no hay garantia de uso comercial ni de redistribucion.
- La puntuacion no esta calibrada como probabilidad: el autor indica que la ponderacion de clases la convierte en una puntuacion para ranking.
- El umbral de decision (0,700) es arbitrario del entrenamiento y debe reevaluarse segun el coste de falsos positivos y falsos negativos.
- El rendimiento en recall (0,489) es limitado; con umbral 0,700 se pierden aproximadamente la mitad de los casos positivos en hold-out.
- La exclusion de edad, genero y estado civil reduce el riesgo de atributos protegidos, pero tambien limita el poder predictivo.
- El repositorio es privado y no se documentan tamaños de muestra, filtrado de columnas, transformaciones de categoricas ni semillas; la reproducibilidad es limitada.
- Riesgo de alucinacion: no aplica a un clasificador tabular, pero si existe riesgo de deserializacion insegura al cargar `joblib` con codigo no auditado.
- No dispone de soporte multiidioma ni de entradas textuales en castellano; las categorias del dataset estan en ingles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/themohal/ibm-hr-attrition
- Dataset fuente: https://github.com/IBM/employee-attrition-aif360
- Libreria scikit-learn: https://scikit-learn.org/
- Herramienta joblib: https://joblib.readthedocs.io/
- Hugging Face Hub (Python): https://huggingface.co/docs/huggingface_hub/index
