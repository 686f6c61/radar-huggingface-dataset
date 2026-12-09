# Yesslyn/employee-attrition-prediction

## Resumen

`Yesslyn/employee-attrition-prediction` es un modelo de clasificación binaria tabular basado en regresión logística con ajuste de hiperparámetros mediante GridSearchCV, publicado por el usuario Yesslyn en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: se distribuye como artefacto serializado con joblib y su único propósito es estimar la probabilidad de que un empleado abandone la empresa (attrition) a partir de 30 variables de recursos humanos.

El modelo se entrenó sobre el dataset público "HR Employee Attrition & Retention Analytics" de Kaggle, compuesto por 1.470 registros y 34 columnas originales. Tras eliminar identificadores no predictivos y aplicar one-hot encoding y estandarización, la entrada efectiva queda en 85 columnas numéricas. La salida es una etiqueta binaria (0 = permanece, 1 = abandona) con probabilidad asociada.

Su relevancia es práctica y acotada: sirve como línea base interpretable para equipos de People Analytics que quieran prototipar un sistema de alerta temprana de rotación. Con 87,89 % de accuracy pero solo 40,43 % de recall en la clase positiva, es un modelo útil para exploración y para comparar contra alternativas más complejas, no para automatizar decisiones de retención sin supervisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn 1.6.1) con GridSearchCV |
| Parametros totales | no disponible (coeficientes no publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | id (indonesio, en la documentacion) |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos .joblib: modelo, scaler, feature_names, metadata) |

## Arquitectura y entrenamiento

El pipeline es un clasificador lineal de regresión logística precedido de un `StandardScaler` para las variables numéricas y un `OneHotEncoder` para las siete categóricas (`BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime`). Los hiperparámetros se seleccionaron con GridSearchCV, aunque la model card no documenta la rejilla explorada ni la métrica de selección. El conjunto de datos original tiene 1.470 filas y 34 columnas; tras eliminar `EmployeeNumber` quedan 30 variables que, tras la expansión one-hot, generan 85 columnas de entrada.

La partición es un split train/test del 80/20 (294 registros en test). No se menciona validación cruzada en la evaluación final, ni balanceo de clases, ni técnicas de calibración. No hay RLHF, DPO ni ajuste por preferencias: es un ajuste supervisado clásico sobre datos tabulares. La innovación técnica es nula por diseño; el valor está en la trazabilidad del pipeline y en la reproducibilidad con una versión fija de scikit-learn (1.6.1), que la model card exige explícitamente.

## Capacidades

- Clasificación binaria tabular: predice pertenencia a la clase 0 (permanece) o 1 (abandona) a partir de 30 variables de RR. HH.
- Salida de probabilidad asociada a la clase positiva, útil para priorizar casos en una lista de riesgo.
- Interpretabilidad directa: al ser un modelo lineal, los coeficientes permiten analizar la contribución de cada variable transformada.
- Preprocesamiento empaquetado: el scaler, la lista de features y los metadatos se distribuyen junto al modelo, lo que facilita la reproducibilidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- Capacidad multilingüe: no aplica; el modelo no procesa lenguaje natural, solo columnas estructuradas.

## Casos de uso

- **Alerta temprana en RR. HH.:** cargar los registros mensuales del ERP de personal, aplicar el pipeline y generar una lista ordenada por probabilidad de abandono para que el equipo de People revise los casos con mayor score. El modelo es adecuado porque su salida es calibrable como ranking, aunque el umbral deba ajustarse manualmente.
- **Análisis exploratorio de factores de rotación:** inspeccionar los coeficientes del modelo lineal para identificar qué variables (por ejemplo, `OverTime`, `YearsSinceLastPromotion` o `JobSatisfaction`) pesan más en la predicción. Sirve como primer paso antes de encargar un estudio causal.
- **Línea base para comparativas internas:** usar sus métricas (accuracy 87,89 %, F1 51,35 %, ROC AUC 80,64 %) como referencia mínima que cualquier modelo más complejo (gradient boosting, redes tabulares) debe superar antes de desplegarse.
- **Prototipado rápido de un servicio de scoring:** empaquetar el joblib en un endpoint REST con FastAPI o Flask para validar la integración con el HRIS antes de invertir en infraestructura de ML más pesada.
- **Simulación de escenarios de retención:** variar variables como `PercentSalaryHike` o `StockOptionLevel` en registros sintéticos y observar cómo cambia la probabilidad estimada, para ilustrar el efecto marginal de una política de compensación.
- **Formación y divulgación interna:** usar el pipeline como ejemplo didáctico de clasificación tabular con preprocesamiento reproducible en cursos o talleres de analítica de RR. HH., dado su tamaño reducido y su licencia MIT.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (294 registros):

| Metrica | Valor |
|---|---|
| Accuracy | 87,89 % |
| Precision (clase 1) | 70,37 % |
| Recall (clase 1) | 40,43 % |
| F1-score (clase 1) | 51,35 % |
| ROC AUC | 80,64 % |

Matriz de confusión en test: 239 verdaderos negativos, 19 verdaderos positivos, 8 falsos positivos y 28 falsos negativos. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- No requiere GPU: la inferencia es una multiplicación matriz-vector sobre 85 dimensiones y se ejecuta en CPU en milisegundos.
- VRAM estimada: 0 GB; el modelo completo ocupa menos de 1 MB en disco (tamaño del repo: 0,0 GB).
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier máquina, incluidos portátiles de gama baja y contenedores de 256 MB de RAM.
- Opciones de despliegue: script Python con joblib y scikit-learn 1.6.1, endpoint FastAPI o Flask, función serverless (AWS Lambda, Cloud Functions) o tarea programada por lotes.
- Latencia y throughput: no publicados; por la naturaleza del modelo se espera latencia sub-milisegundo por registro en CPU y throughput de miles de predicciones por segundo en un solo núcleo, aunque no hay medición oficial.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados por el mismo autor ni sobre alternativas evaluadas en el mismo dataset. Como referencia cualitativa, dentro de la categoría de clasificación tabular para attrition existen aproximaciones habituales (gradient boosting tipo XGBoost o LightGBM, random forest), pero no se han encontrado métricas públicas directamente comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yesslyn/employee-attrition-prediction | no disponible (lineal) | no aplica | ROC AUC 80,64 % en test propio | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Recall bajo en la clase positiva:** solo detecta el 40,43 % de los empleados que realmente abandonan; 28 de 47 casos positivos del test pasan desapercibidos. No debe usarse como único criterio para intervenir.
- **Sesgo de población:** entrenado sobre un dataset histórico concreto (1.470 registros, probablemente de una sola organización o sector). Puede no generalizar a startups, administración pública u otros mercados laborales.
- **Correlación, no causalidad:** los coeficientes reflejan asociaciones estadísticas; no permiten afirmar que modificar una variable provoque un cambio en la rotación.
- **Riesgo de alucinación:** no aplica en el sentido generativo, pero sí existe riesgo de sobreinterpretación de probabilidades no calibradas como si fueran certezas.
- **Dependencia de versión:** la model card exige scikit-learn 1.6.1; otras versiones pueden romper la carga del joblib o alterar el comportamiento del scaler y del encoder.
- **Documentación limitada:** no se publican coeficientes, rejilla de hiperparámetros, semilla, estrategia de validación ni tratamiento del desbalanceo de clases.
- **Restricciones de licencia:** MIT permite uso comercial y modificación, pero no exime del cumplimiento de normativa de protección de datos (RGPD) al procesar información de empleados.
- **Idioma:** la documentación está en indonesio; no hay versión en castellano ni en inglés de la model card.
- **Caveat de producción:** requiere un proceso externo que garantice que las columnas de entrada coinciden exactamente con `feature_names`; un desajuste silencioso produce predicciones inválidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yesslyn/employee-attrition-prediction
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/ajinkyachintawar/employee-attrition-and-retention-analytics-dataset
- Documentación de scikit-learn (versión 1.6.1 requerida): https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
