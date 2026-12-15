# tvf007/EDSBG1TP2-model

## Resumen

EDSBG1TP2-model es un clasificador tabular de scikit-learn publicado por el usuario tvf007 en Hugging Face, orientado a predecir la probabilidad de baja (churn) de clientes de telecomunicaciones. El artefacto principal es `final_model.joblib`, un pipeline que combina preprocesamiento y un clasificador Gradient Boosting, entrenado sobre el dataset sintético Telco Customer Churn de IBM (extracto del Q3 en California, 7.043 clientes). El objetivo operativo es ordenar listas de contacto de retención por pérdida esperada, calculada como P(churn) × CLTV.

El modelo se seleccionó frente a regresión logística, árbol de decisión y Random Forest mediante validación cruzada estratificada de 5 folds, priorizando F1 en el umbral óptimo. Frente al Churn Score de IBM, sacrifica algo de AUC a cambio de probabilidades calibradas (Brier 0,087 frente a 0,214), requisito necesario para multiplicar probabilidad por valor de cliente. Es relevante como ejemplo de pipeline tabular reproducible con contratos de datos (pandera) y despliegue automatizado vía GitHub Actions.

Se trata de un modelo pequeño y específico de dominio, no de un modelo de lenguaje: no procesa texto libre ni tiene ventana de contexto en el sentido habitual. Su utilidad se limita a la clasificación binaria sobre 36 variables tabulares (32 originales y 4 derivadas) de clientes establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn (preprocesador + Gradient Boosting) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, 36 features de entrada) |
| Tipos de cuantizacion | no disponible (artefacto joblib, no requiere cuantizacion) |
| Idiomas soportados | pt (portugues; los datos y la documentacion estan en portugues) |
| Licencia | no disponible |
| Formato de pesos | joblib (`final_model.joblib`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn que integra el preprocesamiento de las variables y un clasificador Gradient Boosting. Se compararon cuatro familias (regresion logistica, arbol de decision, Random Forest y Gradient Boosting) afinadas con `GridSearchCV` sobre rejillas pequenas y evaluadas en el mismo esquema de 5-fold estratificado. Los hiperparametros se ajustaron por ROC AUC, pero la seleccion entre modelos se hizo por F1 en validacion cruzada en el umbral de F1 maximo, con la excepcion de que la regresion logistica se preferiria si quedara a menos de 0,01 del mejor F1. El holdout se uso una sola vez.

Los datos provienen del dataset sintetico Telco Customer Churn de IBM: 5 ficheros, un extracto del Q3 en California con 7.043 clientes, validado en la ingesta con contratos de datos (pandera) que comprueban esquema, claves, dominios, reglas de negocio y estadisticas. La poblacion de entrenamiento son 6.589 clientes (Churned + Stayed, 28,4% de churn); los 454 clientes Joined sin etiqueta quedan fuera. La division es 80/20 estratificada por cliente con `random_state=42`. Se excluyeron columnas que codifican el resultado (Customer Status, Churn Label/Value/Category/Reason), salidas de otros modelos (Churn Score, CLTV), Satisfaction Score (que eleva el AUC a 0,996, indicio de leakage) y variables redundantes o de alta cardinalidad como City o Zip Code. Se anadieron 4 features derivadas: numero de servicios adicionales, media historica de la factura, diferencia entre factura actual y esa media, y si hubo reembolso.

## Capacidades

- Clasificacion binaria tabular: estima P(churn) para cada cliente a partir de 36 variables (perfil, contrato y facturacion, servicios, ubicacion y derivadas).
- Generacion de probabilidades calibradas, aptas para calcular perdida esperada como P(churn) × CLTV.
- Umbral de decision oficial precalculado (`f1_cut = 0,41`) y umbral de capacidad (`capacity_cut = 0,441`, top 20% de clientes establecidos).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un clasificador tabular, no un modelo de lenguaje.
- Multilingue: no aplica; los datos y la documentacion estan en portugues y las variables son categoricas/numericas, no texto libre.

## Casos de uso

- Priorizacion de contactos de retencion: ordenar la cartera de clientes por P(churn) × CLTV para que el equipo comercial contacte primero a los de mayor perdida esperada, usando la probabilidad calibrada como insumo del calculo.
- Segmentacion de riesgo en el area de clientes establecidos (tenure > 3): aplicar `capacity_cut = 0,441` para identificar el 20% de mayor riesgo y asignar campanas o descuentos diferenciados.
- Integracion en la app Gradio del proyecto: el bundle joblib se carga directamente y se usa en produccion para mostrar la probabilidad y el aviso correspondiente en clientes nuevos.
- Monitorizacion de cartera en cuadros de mando: alimentar informes periodicos de churn con probabilidades calibradas (Brier 0,087) que permiten comparar cohortes y tendencias sin recalibrar.
- Evaluacion de campanas de retencion con grupo de control: usar el modelo como linea base para medir el efecto real de un descuento, recordando que predice riesgo y no el impacto de la accion.
- Automatizacion de pipelines de scoring: al ser un pipeline scikit-learn con contrato de datos, se puede reentrenar y desplegar en CI/CD (el propio proyecto lo hace con GitHub Actions) y versionar el artefacto en Hugging Face.
- Analisis de importancia de variables: inspeccionar asociaciones con el churn (tenure, tipo de contrato, fibra optica, facturacion) para orientar hipotesis de negocio, sin interpretarlas como causalidad.

## Benchmarks y rendimiento

| Modelo | Subconjunto | F1 | AUC | PR AUC | Brier |
|---|---|---|---|---|---|
| Gradient Boosting | todos (holdout) | 0,767 | 0,935 | 0,881 | 0,087 |
| Churn Score IBM | todos (holdout) | 0,739 | 0,941 | 0,876 | 0,214 |
| Gradient Boosting | tenure > 3 | 0,632 | 0,898 | 0,724 | 0,097 |
| Churn Score IBM | tenure > 3 | 0,668 | 0,939 | 0,831 | 0,234 |

F1 en validacion cruzada: 0,787 ± 0,015 en el umbral 0,41 (F1 maximo). La regresion logistica queda 0,044 por debajo del Gradient Boosting, por encima del margen de 0,01 que la habria hecho preferible. Umbral oficial de decision: P(churn) ≥ 0,41; referencia de capacidad (top 20% de clientes establecidos): P(churn) ≥ 0,441.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Gradient Boosting sobre 36 features; no requiere GPU y se ejecuta en cualquier maquina con Python y `scikit-learn==1.9.1`.
- VRAM: no aplica (0 GB); el artefacto joblib ocupa una fraccion minima del repositorio, cuyo tamano declarado es 0,0 GB.
- GPU recomendadas: ninguna; no hay dependencia de CUDA.
- Cabe en cualquier equipo consumer, incluidos portatiles y contenedores ligeros.
- Despliegue: carga directa con `joblib.load` y `huggingface_hub.hf_hub_download`; compatible con cualquier entorno Python que sirva scikit-learn (API REST propia, Gradio, batch offline). No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera inferencia en milisegundos por fila, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 (holdout) | AUC (holdout) | Brier | Licencia |
|---|---|---|---|---|---|---|---|
| EDSBG1TP2-model (Gradient Boosting) | Tabular sklearn | no disponible | no aplica | 0,767 | 0,935 | 0,087 | no disponible |
| Churn Score IBM | Score propietario IBM | no disponible | no aplica | 0,739 | 0,941 | 0,214 | propietaria IBM |
| Regresion logistica (mismo estudio) | Tabular sklearn | no disponible | no aplica | 0,044 por debajo en F1 CV | no disponible | no disponible | no disponible |
| Dummy / regla de negocio | Baseline | no aplica | no aplica | inferior (superada en publicacion) | no disponible | no disponible | no aplica |

El Churn Score de IBM ordena mejor (AUC 0,941 frente a 0,935 en el total y 0,939 frente a 0,898 en clientes establecidos), pero el modelo de tvf007 ofrece probabilidades calibradas (Brier 0,087 frente a 0,214), imprescindibles para P × CLTV, y solo usa variables conocidas antes de la baja. No se dispone de otros modelos tabulares comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Clientes nuevos (tenure ≤ 3): en el entrenamiento todos salieron, porque los que se quedan se registran como Joined y quedan fuera del conjunto etiquetado. La prediccion para estos clientes es extrapolacion; la app muestra un aviso y aplica una regla de onboarding.
- El Churn Score de IBM ordena mejor, especialmente en clientes establecidos; este modelo no lo sustituye como criterio de ordenacion, solo como fuente de probabilidad calibrada.
- Predice riesgo, no el efecto de una accion: la eficacia de un descuento es un supuesto que debe medirse con grupo de control.
- Datos sinteticos y sin fechas: los patrones pueden no transferirse a datos reales y no hay validacion temporal.
- La importancia de variables refleja asociacion, no causalidad.
- Licencia no disponible: antes de uso comercial hay que confirmar los terminos con el autor.
- Dependencia estricta de version: requiere `scikit-learn==1.9.1`; otras versiones pueden romper la carga del artefacto.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de sobreconfianza si se interpretan las probabilidades fuera del dominio de entrenamiento.
- Documentacion y etiquetas en portugues; las variables de entrada deben respetar el esquema y las features derivadas deben calcularse con `telco_churn.features.add_features`.

## Enlaces

- Hugging Face: https://huggingface.co/tvf007/EDSBG1TP2-model
- Dataset de referencia (Telco Customer Churn, IBM): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
