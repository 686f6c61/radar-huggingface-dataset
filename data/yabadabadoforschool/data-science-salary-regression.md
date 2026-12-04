# yabadabadoforschool/data-science-salary-regression

## Resumen

`yabadabadoforschool/data-science-salary-regression` es un repositorio de modelos de regresion tabular publicados en Hugging Face por el usuario `yabadabadoforschool`. No es un modelo de lenguaje ni una red neuronal profunda: contiene dos regresores de gradient boosting implementados con `scikit-learn` (`GradientBoostingRegressor`) entrenados para estimar el salario anual en dolares estadounidenses de profesionales de ciencia de datos. El repositorio incluye un modelo base y un modelo con hiperparametros ajustados, junto con los artefactos de preprocesado (encoder, lista de caracteristicas y metadatos).

El modelo resuelve una tarea acotada de regresion supervisada sobre datos tabulares: recibe ocho predictores originales (ano de trabajo, nivel de experiencia, tipo de empleo, puesto, pais de residencia, porcentaje de teletrabajo, pais de la empresa y tamano de la empresa) y devuelve una estimacion salarial. El conjunto de datos de origen es "Data Science Salaries 2023" de Kaggle, con 2.584 observaciones tras eliminar duplicados, divididas en 2.067 para entrenamiento y 517 para prueba, y expandidas a 236 caracteristicas mediante One-Hot Encoding.

Su relevancia es limitada y de caracter academico: se trata de un proyecto de examen individual de Business Data Science, sin descargas ni interacciones en el momento de la consulta, sin resultados de benchmarks comparativos publicados y con una licencia `other` sin terminos explicitos. Resulta util como referencia pedagogica de un flujo completo de regresion tabular (preprocesado, entrenamiento, ajuste de hiperparametros y evaluacion), no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient Boosting Regressor (`sklearn.ensemble.GradientBoostingRegressor`); dos variantes: baseline y tuned |
| Parametros totales | no disponible (no se documenta el numero de arboles ni la profundidad; no es un modelo neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular; entrada fija de 236 caracteristicas codificadas) |
| Tipos de cuantizacion | no disponible (no aplica; artefactos serializados con `joblib`) |
| Idiomas soportados | no disponible (no procesa texto libre; las categorias de entrada son cadenas codificadas) |
| Licencia | `other` (sin terminos explicitos en la model card) |
| Formato de pesos | `joblib` (`.joblib`); incluye `baseline_gradient_boosting.joblib`, `tuned_gradient_boosting.joblib`, `encoder.joblib`, `feature_names.joblib` y `preprocessing_metadata.joblib` |

## Arquitectura y entrenamiento

El modelo es un ensamblado de gradient boosting sobre arboles de decision, implementado con `scikit-learn` version 1.6.1 y `random_state=42`. El pipeline de preprocesado aplica `OneHotEncoder` a las seis variables categoricas (`experience_level`, `employment_type`, `job_title`, `employee_residence`, `company_location`, `company_size`) y conserva las dos numericas (`work_year`, `remote_ratio`) sin escalar. Las ocho variables originales se expanden a 236 caracteristicas codificadas. Un detalle relevante documentado por el autor: los modelos se entrenaron con las caracteristicas codificadas sin escalar, por lo que el escalador ajustado se conserva como artefacto auxiliar pero no debe aplicarse a la entrada del modelo.

El conjunto de entrenamiento procede del dataset "Data Science Salaries 2023" de Kaggle, con la variable objetivo `salary_in_usd`. Tras eliminar duplicados quedan 2.584 observaciones, repartidas en 2.067 de entrenamiento y 517 de prueba. El ajuste de hiperparametros se realizo con `RandomizedSearchCV`, 25 combinaciones muestreadas y validacion cruzada de cinco pliegues, alcanzando un RMSE de validacion cruzada de 50.671,75 USD. No se documenta el uso de tecnicas de regularizacion adicionales, calibracion ni validacion temporal especifica, mas alla de la advertencia de que los datos cubren 2020-2023.

## Capacidades

- Regresion tabular supervisada: estima un salario anual en USD a partir de ocho predictores categoricos y numericos.
- Prediccion puntual con dos variantes: modelo base (referencia) y modelo ajustado por hiperparametros.
- Manejo de categorias no vistas: el `OneHotEncoder` transforma valores categoricos nuevos, aunque el modelo no ha aprendido patrones salariales especificos para esas categorias.
- Integracion con el ecosistema Python de ciencia de datos: `numpy`, `pandas`, `joblib` y `scikit-learn`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling, agentes ni razonamiento multi-paso. No es un modelo de lenguaje.
- Capacidades multilingues: no aplica; las entradas son categorias codificadas, no texto libre.

## Casos de uso

- Referencia pedagogica en cursos de ciencia de datos: sirve para ilustrar un flujo completo de regresion tabular con One-Hot Encoding, division train/test, entrenamiento de gradient boosting y ajuste con `RandomizedSearchCV`, comparando modelo base frente a modelo ajustado.
- Estimacion exploratoria de rangos salariales en analisis de mercado: dado un perfil concreto (pais, puesto, nivel de experiencia, tamano de empresa), el modelo devuelve una estimacion puntual util como punto de partida en informes internos, siempre contrastada con fuentes salariales actuales.
- Prototipado de un endpoint de prediccion salarial: los artefactos `joblib` pueden cargarse en un servicio Flask o FastAPI para exponer una API de estimacion, util como ejercicio de despliegue de modelos tabulares.
- Analisis de sensibilidad de variables: al ser un modelo de arboles, permite explorar como varian las predicciones al modificar `experience_level`, `company_size` o `remote_ratio`, para entender que factores pesan mas en la estimacion.
- Base para comparativas de algoritmos: el repositorio puede usarse como linea base de gradient boosting frente a otros regresores (Random Forest, XGBoost, LightGBM) en el mismo dataset, evaluando MAE, RMSE y R-cuadrado.
- Ejercicio de auditoria de modelos: permite practicar la revision de limitaciones documentadas (datos historicos 2020-2023, cobertura desigual por pais y puesto, errores mayores en salarios atipicos) y la comunicacion de incertidumbre en predicciones.

## Benchmarks y rendimiento

Los unicos resultados publicados son las metricas de test sobre el hold-out original de 517 observaciones, comparando el modelo base con el ajustado:

| Metrica | Modelo base | Modelo ajustado |
|---|---:|---:|
| MAE | 38.692,80 USD | 39.018,59 USD |
| MSE | 2.592.869.382,26 USD² | 2.655.476.048,68 USD² |
| RMSE | 50.920,23 USD | 51.531,31 USD |
| R-cuadrado | 0,4072 | 0,3929 |

El mejor RMSE de validacion cruzada del modelo ajustado fue de 50.671,75 USD. El modelo ajustado no supero al base en el conjunto de test, por lo que el autor retiene el modelo base como referencia. No se han publicado comparaciones con otros modelos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es tabular y cabe en memoria RAM convencional (los artefactos `joblib` ocupan una fraccion minima del repositorio, que figura como 0,0 GB).
- GPU recomendadas: no aplica; la inferencia con `scikit-learn` se ejecuta en CPU.
- Cabe en GPU consumer: no aplica; no requiere GPU.
- Opciones de despliegue: carga directa con `joblib` en Python, servicio HTTP con Flask o FastAPI, o integracion en notebooks y pipelines de `scikit-learn`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; para un modelo de arboles de este tamano la inferencia por muestra es del orden de microsegundos a milisegundos en CPU, aunque no se publican mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, podria compararse con otros regresores tabulares entrenados sobre el mismo dataset de Kaggle (por ejemplo, Random Forest o XGBoost), pero no se han publicado resultados de dichas alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| data-science-salary-regression (base) | no disponible | no aplica | R² = 0,4072; RMSE = 50.920,23 USD | `other` | Hugging Face |
| Alternativas tabulares sobre el mismo dataset | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset no representa por igual a todos los paises, empresas, puestos y modalidades de empleo, lo que puede introducir sesgos geograficos y sectoriales en las estimaciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir predicciones poco realistas para combinaciones de categorias poco frecuentes o no vistas durante el entrenamiento.
- Limitaciones temporales: los datos cubren observaciones de 2020-2023 y pueden no reflejar las condiciones actuales del mercado laboral.
- Limitaciones de contexto e idioma: no procesa texto libre ni soporta multiples idiomas; solo acepta las ocho variables codificadas documentadas.
- Errores en salarios atipicos: el autor advierte que los errores pueden ser mayores para salarios inusuales o muy altos.
- Restricciones de licencia: la licencia es `other` sin terminos explicitos; no se garantiza el uso comercial y conviene contactar con el autor antes de cualquier despliegue productivo.
- Caveat para produccion: las predicciones son estimaciones y no deben tratarse como valores de compensacion garantizados; deben revisarse junto con datos salariales actuales y criterio profesional de recursos humanos.
- Madurez: proyecto academico individual, sin descargas ni interacciones, sin mantenimiento documentado y sin tests ni pipeline de reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yabadabadoforschool/data-science-salary-regression
- Dataset de origen (Kaggle, Data Science Salaries 2023): https://www.kaggle.com/datasets/arnabchaki/data-science-salaries-2023
