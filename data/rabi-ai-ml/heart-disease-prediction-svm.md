# rabi-ai-ml/heart-disease-prediction-svm

## Resumen

`heart-disease-prediction-svm` es un proyecto de clasificación tabular publicado por el usuario rabi-ai-ml en Hugging Face, no un modelo de lenguaje. Consiste en un pipeline de aprendizaje automático clásico basado en `sklearn.svm.SVC` con kernel RBF, destinado a predecir la presencia de enfermedad cardiovascular a partir de 13 variables clínicas de pacientes (edad, presión arterial, colesterol, frecuencia cardiaca máxima, tipo de dolor torácico, etc.).

El sistema incluye selección de características mediante cinco técnicas (RFE, información mutua, importancia por Gini en Random Forest, regularización L1 y umbral de varianza), ingeniería de características de inspiración clínica (binning de edad según guías ACC/AHA e interacción edad-colesterol) y una aplicación Streamlit de demostración. El artefacto principal es un único archivo `joblib` serializado con el pipeline y sus metadatos.

Su relevancia es limitada y de carácter didáctico: el conjunto de datos empleado (1.025 registros, derivado de la cohorte clásica de 302 pacientes únicos de UCI Cleveland de 1988) contiene 723 filas duplicadas exactas, lo que invalida cualquier evaluación que no deduplique previamente. El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 likes, y no publica métricas numéricas finales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVM (sklearn.svm.SVC) con kernel RBF, probability=True, class_weight='balanced', StandardScaler previo |
| Parametros totales | no disponible (no se publica numero de vectores de soporte ni coeficientes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular sobre vectores de 13 caracteristicas) |
| Tipos de cuantizacion | no aplica (serializacion joblib de scikit-learn; no hay cuantizacion) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | joblib (`best_heart_disease_model.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador SVM binario de scikit-learn con kernel RBF aplicado sobre datos tabulares. El preprocesado normaliza las variables continuas con `StandardScaler`, necesario porque el kernel RBF depende de distancias euclídeas. El clasificador se configura con `probability=True` para obtener puntuaciones de riesgo calibradas y calcular ROC-AUC, `class_weight='balanced'` para compensar el desequilibrio entre clases (499 casos sanos y 526 con enfermedad) y `random_state=42` para reproducibilidad.

El entrenamiento se realizó sobre el dataset `simadri123/heart.cvs`, con 1.025 filas y 14 columnas sin valores ausentes. La model card documenta seis configuraciones SVM comparadas mediante `run_experiments.py`, y describe un proceso de selección de características en el que intervienen RFE, información mutua, importancia MDI de Random Forest, Lasso y umbral de varianza, además de SelectKBest con estadístico F de ANOVA como referencia. La intersección de los cinco métodos da el conjunto `{cp, oldpeak, thalach}` y el conjunto consensuado con al menos cuatro votos da `{cp, oldpeak, thalach, ca, thal}`. No se indica el número de tokens ni datos de RLHF/DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Clasificación binaria tabular: predice presencia (1) o ausencia (0) de enfermedad cardiaca a partir de 13 variables clínicas.
- Salida probabilística calibrada gracias a `probability=True`, apta para umbrales ajustables por sensibilidad.
- Selección de características reproducible entre cinco métodos clásicos más SelectKBest.
- Ingeniería de características: binning de edad según guías ACC/AHA (joven <45, mediana edad 45-59, mayor >=60) e interacción edad-colesterol.
- Interfaz interactiva en Streamlit (`app.py`) con toggle para auditar fuga de datos comparando la cohorte completa con la deduplicada de 302 pacientes.
- Suite de pruebas con pytest (`tests/test_pipeline.py`, 8 tests superados según la model card).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Prototipo educativo de clasificación binaria: sirve para ilustrar un flujo completo de scikit-learn (carga, split estratificado, escalado, SVM, métricas) en cursos o tutoriales, dado que el proyecto incluye runner de experimentos, tests y dashboard.
- Comparación de técnicas de selección de características: el código compara RFE, información mutua, MDI, Lasso y umbral de varianza sobre el mismo dataset, útil como material de referencia metodológica.
- Auditoría de duplicados y fuga de datos: el toggle entre cohorte completa (1.025 filas) y deduplicada (302 pacientes) sirve para demostrar cómo los duplicados inflan las métricas de validación.
- Demostración de interfaz clínica en Streamlit: el dashboard `app.py` permite introducir valores de biomarkers y obtener una puntuación de riesgo, integrable en talleres de despliegue de modelos tabulares.
- Evaluación de ingeniería de características de dominio: la interacción edad-colesterol y el binning ACC/AHA permiten estudiar el impacto de variables derivadas en un SVM con kernel RBF.
- Base para reentrenamiento con datos propios: al ser un pipeline joblib con licencia MIT, puede sustituirse el dataset por registros clínicos autorizados y reentrenar el flujo.
- Referencia negativa en revisiones de modelos publicados en Hugging Face: ilustra los riesgos de subir artefactos tabulares sin métricas finales ni deduplicación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las métricas evaluadas (accuracy, precision, recall, f1, roc_auc) y menciona la exportación de `outputs/svm_model_comparison.csv` y `outputs/svm_roc_curves.png`, pero no incluye los valores numéricos obtenidos en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una SVM tabular serializada en joblib de un repositorio de 0,0 GB, ejecutable íntegramente en CPU.
- GPU: no requiere GPU. Cualquier CPU moderna es suficiente para inferencia sobre vectores de 13 características.
- GPU de consumo: no aplica; el modelo cabe en cualquier equipo, incluidos portátiles sin acelerador.
- Despliegue: inferencia mediante scikit-learn en Python (carga con `joblib.load`), servicio web de demostración con Streamlit (`app.py`) y ejecución de experimentos con `run_experiments.py`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; para un SVM RBF sobre 13 variables se espera latencia del orden de microsegundos a milisegundos por muestra en CPU, aunque el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rabi-ai-ml/heart-disease-prediction-svm | SVM RBF tabular | no disponible | no aplica | no disponible | MIT | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables publicados con el mismo dataset y la misma tarea.

## Limitaciones y advertencias

- Duplicados masivos: 723 de las 1.025 filas son duplicados exactos de 302 pacientes únicos de la cohorte UCI Cleveland de 1988; cualquier métrica calculada sin deduplicar está sesgada al alza.
- Ausencia de métricas publicadas: la model card no muestra accuracy, precision, recall, F1 ni ROC-AUC finales, por lo que no es posible evaluar el rendimiento real.
- Sesgo de dominio y de época: los datos proceden de una cohorte clínica de 1988, con variables y criterios diagnósticos que no reflejan la práctica clínica actual.
- Sin validación externa: no se documenta evaluación en cohortes independientes ni calibración de probabilidades fuera del conjunto de entrenamiento.
- Riesgo de uso clínico indebido: el modelo no está destinado a diagnóstico médico ni a decisiones sanitarias; no hay evidencia de validación regulatoria.
- Idioma y alcance: solo inglés (`en`) y únicamente clasificación tabular; no admite texto libre ni otras modalidades.
- Licencia MIT: permite uso comercial y modificación con atribución, pero la licencia no exime de las limitaciones estadísticas ni de las obligaciones regulatorias aplicables a datos de salud.
- Mantenimiento: repositorio con 0 descargas, 0 likes y tamaño de 0,0 GB; no consta soporte ni actualizaciones más allá del 30 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/rabi-ai-ml/heart-disease-prediction-svm
- Dataset citado: simadri123/heart.cvs (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Cohorte original: UCI Cleveland Heart Disease (referencia histórica de 1988; no se proporciona URL en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
