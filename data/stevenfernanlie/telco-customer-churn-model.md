# Stevenfernanlie/telco-customer-churn-model

## Resumen

El modelo `telco-customer-churn-model` es un clasificador binario tabular publicado en Hugging Face por Steven Fernanlie (NIM 2025121077) como trabajo academico para la asignatura Business Data Science (MN1135). Su proposito es estimar la probabilidad de que un cliente de una empresa de telecomunicaciones cancele su suscripcion (churn), a partir de 30 variables derivadas de los datos demograficos, de cuenta y de servicios contratados. No es un modelo de lenguaje ni una red neuronal: es una regresion logistica serializada con joblib.

El artefacto se entrena sobre el dataset publico Telco Customer Churn de IBM (7.043 clientes, 21 columnas originales, tasa de churn del 26,5 %) y se distribuye con un `app.py` de Gradio que expone una interfaz de formulario. La relevancia practica es la de un ejemplo reproducible de pipeline de clasificacion tabular con preprocesado explicito (one-hot encoding, escalado ajustado solo en train, split estratificado 80:20) y ajuste de hiperparametros mediante GridSearchCV.

El modelo no esta pensado como componente de produccion a gran escala: su tamaño es de 0,0 GB, no tiene descargas ni likes, y el propio autor reconoce que la precision final (0,51) limita su uso a la priorizacion de campañas de retencion, no a decisiones automaticas. La licencia MIT permite reutilizacion comercial del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (clasificador lineal binario) con `penalty="l2"`, `C=0.1`, `class_weight="balanced"` |
| Parametros totales | 30 coeficientes mas intercepto (no disponible el numero exacto de features con coeficiente distinto de cero) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, entrada de una fila con 30 features) |
| Tipos de cuantizacion | No disponible (artefacto joblib; los coeficientes son `float64` por defecto en scikit-learn) |
| Idiomas soportados | No disponible (interfaz y model card en indonesio; las features son categoricas en ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_final.joblib`, `scaler.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

El pipeline consta de tres artefactos serializados: un `StandardScaler` ajustado unicamente sobre el conjunto de entrenamiento para las variables `tenure`, `MonthlyCharges` y `TotalCharges`; una matriz de 30 features construida a partir de 15 variables categoricas codificadas con one-hot encoding (`drop_first=True`) mas las tres numericas escaladas y `SeniorCitizen`; y un `LogisticRegression` de scikit-learn 1.6.1 con regularizacion L2 y ponderacion de clases balanceada para compensar el desbalance 73,5 % / 26,5 %.

El dataset de partida es el Telco Customer Churn de IBM (7.043 filas, 21 columnas). El preprocesado convierte `TotalCharges` a numerico, imputa a 0 las 11 filas con `tenure=0` y valores vacios, descarta `customerID` y realiza un split estratificado 80:20 con `random_state=42`, resultando en 5.634 filas de entrenamiento y 1.409 de test. La seleccion del algoritmo se hizo comparando cuatro candidatos sobre la metrica F1 de la clase churn; la regresion logistica fue la elegida y posteriormente ajustada con `GridSearchCV` (cv=5, scoring=f1). No se emplearon tecnicas de validacion temporal ni de calibracion de probabilidades.

## Capacidades

- Clasificacion binaria tabular: devuelve `predict_proba` con la probabilidad de churn para una fila de 30 features.
- Interfaz Gradio con 15 desplegables categoricos, `SeniorCitizen`, `tenure`, `MonthlyCharges` y `TotalCharges` para uso manual.
- Uso programatico mediante carga de los tres artefactos joblib y construccion manual del vector de features con el mismo encoding.
- Interpretabilidad directa: al ser un modelo lineal, los coeficientes permiten analizar la contribucion de cada feature al log-odds de churn.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No tiene capacidades multilingues ni generacion de texto: la salida es una etiqueta y una probabilidad.

## Casos de uso

- Priorizacion de campañas de retencion: ordenar la base de clientes por `predict_proba` y dirigir las acciones de retencion al decil superior, aceptando que aproximadamente la mitad de los marcados no cancelaran (precision 0,51).
- Segmentacion exploratoria de riesgo: usar los coeficientes del modelo para identificar que variables (tipo de contrato, metodo de pago, servicios contratados) elevan mas el log-odds de churn y orientar analisis posteriores.
- Prototipo docente de pipeline tabular: servir como plantilla reproducible de preprocesado, split estratificado y GridSearchCV para asignaturas de ciencia de datos.
- Demo interactiva en Gradio: desplegar `app.py` en un Space para que equipos no tecnicos introduzcan perfiles de cliente y vean la probabilidad estimada.
- Baseline de comparacion: establecer una referencia lineal con ROC-AUC 0,8413 frente a la que medir modelos mas complejos (gradient boosting, redes tabulares) sobre el mismo dataset.
- Analisis de sensibilidad de negocio: variar `MonthlyCharges` o el tipo de contrato en la interfaz para observar como cambia la probabilidad estimada y comunicar el efecto de palancas comerciales.
- Filtro de segunda etapa en un CRM: combinar la probabilidad del modelo con reglas de negocio (por ejemplo, valor del cliente) para decidir si se lanza una oferta de retencion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test (1.409 filas):

| Tahap | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Antes del tuning | 0,8062 | 0,6593 | 0,5588 | 0,6049 | 0,8422 |
| Despues del tuning (final) | 0,7431 | 0,5105 | 0,7834 | 0,6181 | 0,8413 |

Matriz de confusion final en test: TN 754, FP 281, FN 81, TP 293.

No se han publicado resultados comparativos con otros modelos sobre el mismo split en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el artefacto ocupa 0,0 GB y los coeficientes caben en unos pocos kilobytes.
- GPU recomendadas: no requiere GPU; la inferencia es CPU-only.
- Cabe en cualquier GPU de consumo y en CPU de un solo nucleo para predicciones individuales; para lotes grandes conviene vectorizar con NumPy o pandas.
- Opciones de despliegue: script Python con scikit-learn 1.6.1, Gradio (`app.py` incluido), FastAPI o Flask envolviendo `predict_proba`, o serializacion a ONNX si se necesita portabilidad. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo, la latencia por fila es del orden de microsegundos en CPU y el throughput depende del preprocesado, no del clasificador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | ROC-AUC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| telco-customer-churn-model | Regresion logistica tabular | 30 features | No aplica | 0,8413 | MIT | Hugging Face (0 descargas) |
| Alternativas de gradient boosting sobre el mismo dataset | No disponible | No disponible | No aplica | No disponible | No disponible | No disponible |
| Redes neuronales tabulares | No disponible | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la comparativa con alternativas sobre el mismo dataset queda como no disponible.

## Limitaciones y advertencias

- Precision final de 0,5105: aproximadamente la mitad de los clientes marcados como churn no cancelan, lo que genera falsos positivos costosos en campañas de retencion.
- El tuning mejoro el F1 (0,6049 a 0,6181) a costa de reducir la accuracy de 0,8062 a 0,7431 y la precision de 0,6593 a 0,5105; el umbral de decision no se optimizo explicitamente.
- Modelo entrenado sobre un unico snapshot de datos de IBM; las relaciones son correlacionales y pueden no transferirse a otras poblaciones, periodos o empresas.
- No hay validacion temporal ni out-of-time; se recomienda reentrenar periodicamente antes de usar en produccion.
- No se reportan analisis de sesgo por subgrupos demograficos ni calibracion de probabilidades.
- Dependencia estricta de `scikit-learn==1.6.1`; versiones distintas pueden romper la carga del joblib.
- La interfaz y la documentacion estan en indonesio; las features categoricas estan en ingles y no hay soporte multilingue.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento ni issues resueltos; es un artefacto academico, no un modelo con soporte.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por decisiones tomadas a partir de las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stevenfernanlie/telco-customer-churn-model
- Notebook de Colab: https://colab.research.google.com/drive/12BwVV1Uxs4-zNcEAR_X6pZHsuvVUURTb
- Dataset Telco Customer Churn de IBM (referencia): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible
