# ravellamadelikalye/employee-attrition-model

## Resumen

El modelo `ravellamadelikalye/employee-attrition-model` es un clasificador binario tabular desarrollado por el usuario ravellamadelikalye como proyecto de la asignatura Business Data Science (MN1135) del programa de Management. Su objetivo es estimar la probabilidad de que un empleado abandone la empresa (attrition) a partir de 30 variables de perfil y trayectoria laboral, para que los equipos de recursos humanos puedan priorizar conversaciones de retención.

Tecnicamente no es un modelo de lenguaje ni una red neuronal: se trata de una regresión logística de scikit-learn serializada con joblib, entrenada sobre el dataset publico IBM HR Analytics Employee Attrition & Performance (1.470 filas, 30 features de entrada, 44 columnas tras one-hot encoding). El pipeline incluye un `StandardScaler` para 14 variables numericas continuas y un ajuste de pesos de clase (`{0: 1, 1: 2}`) para compensar el fuerte desbalanceo (83,9% de clase negativa frente a 16,1% de positiva).

Su relevancia es limitada y muy acotada: sirve como ejemplo docente reproducible de pipeline tabular completo (preprocesado, tuning con Grid Search 5-fold, serializacion y demo en Gradio), no como solucion lista para produccion. El rendimiento en el conjunto de prueba es modesto (F1 de 0,4667 y recall de 0,4468 sobre la clase minoritaria), y el propio autor advierte de que debe usarse como herramienta de priorizacion, nunca como filtro unico ni para decisiones automaticas sobre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn), pipeline tabular con StandardScaler y one-hot encoding |
| Parametros totales | no disponible (el autor no publica el numero de coeficientes; con 44 features de entrada el orden de magnitud es de decenas de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto de texto) |
| Tipos de cuantizacion | no aplica (pesos en joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (el modelo no procesa texto; la model card esta en indonesio) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_attrition.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria implementada en scikit-learn (version fijada a 1.6.1 en `requirements.txt`). El pipeline transforma las 30 variables originales en 44 columnas: 7 variables categoricas (BusinessTravel, Department, EducationField, Gender, JobRole, MaritalStatus, OverTime) se codifican con one-hot encoding con `drop_first=True`, y 14 variables numericas continuas se estandarizan con `StandardScaler`. Las variables ordinales restantes se mantienen tal cual.

El entrenamiento se realizo sobre el dataset IBM HR Analytics (1.470 filas, 16,1% de positivos) con un Grid Search de 5 folds que selecciono `C=5` y `class_weight={0: 1, 1: 2}`. La metrica de seleccion fue el F1 sobre la clase minoritaria, coherente con el desbalanceo. No hay RLHF, DPO ni tecnicas de alineacion: es un ajuste supervisado clasico con busqueda de hiperparametros. El autor reconoce una fuga metodologica: el `StandardScaler` se ajusto sobre el conjunto completo antes del split train/test, de modo que las estadisticas de test influyen en el escalado.

## Capacidades

- Clasificacion binaria tabular: devuelve la probabilidad de abandono (`predict_proba`) y la etiqueta (`predict`) para un registro de empleado.
- Procesamiento de 30 features de entrada (7 categoricas y 23 numericas/ordinales) con un contrato de columnas fijo definido en `feature_names.joblib`.
- Interpretabilidad directa: al ser regresion logistica, los coeficientes son legibles y permiten analizar la contribucion de cada variable.
- Demo interactiva en Gradio mediante `app.py` incluido en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues ni modo thinking: no es un modelo generativo.

## Casos de uso

- Priorizacion de conversaciones de retencion en RRHH: el equipo puede ordenar a los empleados por probabilidad estimada de abandono y concentrar las entrevistas de retencion en el decil superior, usando el modelo como senal de priorizacion y no como decision.
- Analisis exploratorio de factores de riesgo: gracias a los coeficientes de la regresion logistica, se puede estudiar que variables (horas extra, distancia al trabajo, satisfaccion laboral) correlacionan con el abandono en el dataset IBM.
- Docencia y aprendizaje de pipelines tabulares: el repositorio incluye scaler, feature names y metadata, lo que lo convierte en un ejemplo completo y reproducible de preprocesado, tuning y serializacion con scikit-learn.
- Prototipado rapido de una demo interna: `app.py` permite levantar una interfaz Gradio para que stakeholders de RRHH prueben el modelo con datos de ejemplo antes de invertir en un sistema propio.
- Baseline de comparacion: sirve como referencia minima (F1 0,4667, ROC-AUC 0,8047) frente a la que medir modelos mas complejos (gradient boosting, random forest) sobre el mismo dataset.
- Validacion de infraestructura de despliegue: al ser un artefacto joblib pequeno (repo de 0,0 GB), permite probar pipelines de serving de modelos tabulares sin coste de GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 20% de test reservado (294 filas, 47 empleados que abandonan), con estratificacion de clase:

| Metrica | Valor |
|---|---|
| F1-score (clase abandono) | 0,4667 |
| Recall | 0,4468 |
| Precision | 0,4884 |
| Accuracy | 0,8367 |
| ROC-AUC | 0,8047 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo tabular en CPU, sin uso de GPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU y tambien en CPU convencional: el repositorio ocupa 0,0 GB y los artefactos joblib son de tamano despreciable.
- Opciones de despliegue: script Python con scikit-learn 1.6.1 y joblib, o la app Gradio incluida (`app.py`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada; por la naturaleza del modelo (regresion logistica con 44 features) la inferencia es del orden de microsegundos a milisegundos por registro en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de attrition ni con alternativas tabulares (XGBoost, LightGBM, random forest) sobre el mismo dataset.

## Limitaciones y advertencias

- Recall bajo (0,4468): el modelo deja pasar a mas de la mitad de los empleados que realmente abandonan; no debe usarse como unico mecanismo de deteccion.
- Conjunto de prueba muy pequeno (294 filas, 47 positivos): cada empleado mal clasificado mueve el recall alrededor de 2 puntos porcentuales, por lo que las metricas son estimaciones imprecisas.
- Dataset sintetico de una empresa ficticia creada por data scientists de IBM: los patrones pueden no generalizar a otras empresas, sectores o periodos.
- Fuga metodologica: el `StandardScaler` se ajusto antes del split train/test, por lo que las metricas de evaluacion estan ligeramente optimistas.
- Correlacion no implica causalidad: variables como OverTime correlacionan con el abandono, pero eliminarlas no garantiza reducirlo.
- Uso etico restringido: el autor prohibe explicitamente usarlo para decisiones automaticas sobre personas (promociones, despidos, evaluaciones de desempeno).
- Riesgo de uso indebido en produccion: la API exige construir manualmente el vector de 44 columnas; un `pd.get_dummies(drop_first=True)` sobre una sola fila produce predicciones erroneas sin lanzar error.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; el autor no ofrece soporte ni mantenimiento.
- Sin soporte multilingue ni de texto: la model card esta en indonesio y el modelo no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ravellamadelikalye/employee-attrition-model
- Dataset IBM HR Analytics Employee Attrition & Performance (Kaggle): https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
