# SafaaYaseer/diabetes-risk-model

## Resumen

`SafaaYaseer/diabetes-risk-model` es un modelo de clasificación tabular publicado en Hugging Face por el usuario SafaaYaseer. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una regresión logística entrenada con `scikit-learn` sobre el dataset Pima Indians Diabetes, orientada a predecir riesgo de diabetes a partir de seis variables clínicas numéricas. El artefacto se distribuye en formato `joblib` dentro de un repositorio de la librería `sklearn`, con pipeline `tabular-classification`.

Su relevancia es limitada pero clara como ejemplo didáctico de extremo a extremo: carga de datos tabulares, imputación de valores ausentes con la mediana del conjunto de entrenamiento, ponderación balanceada de clases y evaluación con métricas estándar (ROC-AUC, accuracy, recall y F1). El modelo reporta un ROC-AUC de 0,811 sobre un conjunto de test de 154 muestras, lo que lo sitúa como una línea base razonable para problemas de cribado tabular, siempre que se respeten sus restricciones de dominio.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, coherente con un artefacto de regresión logística de muy pocos parámetros. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn), no es una red neuronal |
| Parametros totales | No disponible (coeficientes de regresion logistica sobre 6 caracteristicas; el numero exacto no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (artefacto `joblib`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no procesa texto; entradas numericas tabulares) |
| Licencia | MIT |
| Formato de pesos | `joblib` (serializacion de scikit-learn) |
| Libreria | sklearn |
| Pipeline | tabular-classification |
| Entradas | 6 variables en orden: Pregnancies, Glucose, BloodPressure, BMI, DiabetesPedigreeFunction, Age |
| Tratamiento de valores ausentes | Imputacion con la mediana del conjunto de entrenamiento |
| Dataset de entrenamiento | `khoaguin/pima-indians-diabetes-database` |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es una regresión logística implementada con `scikit-learn`. No hay información publicada sobre hiperparámetros concretos (solver, regularización, número de iteraciones) ni sobre el proceso de selección de características. La model card indica que se usan pesos de clase balanceados, lo que implica que el entrenamiento ajusta la función de pérdida para compensar el desequilibrio entre casos positivos y negativos del dataset Pima.

Los datos de entrenamiento provienen del dataset Pima Indians Diabetes, que recoge mediciones de mujeres de ascendencia Pima de 21 años o más. Las seis variables de entrada son Pregnancies, Glucose, BloodPressure, BMI, DiabetesPedigreeFunction y Age. Los valores ausentes se rellenan con la mediana calculada sobre el conjunto de entrenamiento, un detalle relevante porque evita fuga de información si se replica el pipeline. No se documenta el tamaño exacto del conjunto de entrenamiento, ni si hubo validación cruzada, ni el particionado train/test más allá de que el test tiene 154 muestras.

## Capacidades

- Clasificación binaria tabular de riesgo de diabetes a partir de seis variables clínicas numéricas.
- Inferencia sobre una única fila o sobre lotes de filas, siempre que se respete el orden de columnas indicado.
- Imputación implícita de valores ausentes mediante la mediana del entrenamiento.
- Ponderación de clases balanceada, orientada a no infrarepresentar la clase positiva.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de procesamiento de texto.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Cribado exploratorio en cuadernos de análisis: el modelo sirve como línea base rápida para comparar contra árboles de decisión, random forest o gradient boosting sobre el mismo dataset antes de invertir en modelos más complejos.
- Docencia y formación en machine learning tabular: por su simplicidad, permite ilustrar el ciclo completo de imputación, entrenamiento con pesos balanceados y evaluación con ROC-AUC y recall en un caso real.
- Prototipado de APIs de scoring: al serializarse en `joblib`, se puede envolver en un endpoint ligero (Flask, FastAPI) que reciba seis campos numéricos y devuelva una puntuación de riesgo para demos internas.
- Validación de pipelines de datos: sirve para comprobar que el orden de columnas, los tipos y la imputación de nulos llegan correctamente desde un sistema upstream antes de conectar un modelo más costoso.
- Análisis de sensibilidad de variables: los coeficientes de la regresión logística permiten inspeccionar de forma directa cómo varía el score al modificar Glucose, BMI o Age, algo útil en sesiones de explicabilidad con stakeholders.
- Benchmark de referencia en competiciones internas: su ROC-AUC de 0,811 sobre 154 muestras de test ofrece un umbral objetivo que cualquier modelo candidato debe superar para justificar su complejidad adicional.

## Benchmarks y rendimiento

| Metrica (test, n=154) | Valor |
|---|---|
| ROC-AUC | 0,811 |
| Accuracy | 0,734 |
| Recall | 0,704 |
| F1 | 0,650 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el artefacto `joblib` de una regresión logística con seis características ocupa kilobytes y se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo, incluido un portátil de gama baja o un contenedor con 256 MB de RAM.
- Opciones de despliegue: carga directa con `joblib.load` en Python, o exposición mediante Flask, FastAPI o cualquier framework web ligero. No aplica vLLM, llama.cpp, Ollama ni TGI, que son runners para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del modelo, la inferencia es del orden de microsegundos por fila en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SafaaYaseer/diabetes-risk-model | Regresion logistica tabular | No disponible | No aplica | ROC-AUC 0,811; accuracy 0,734; recall 0,704; F1 0,650 (n=154) | MIT | Hugging Face |
| Regresion logistica de referencia sobre Pima (implementacion propia) | Regresion logistica tabular | No disponible | No aplica | Depende del particionado; no disponible en esta ficha | No aplica | Implementable con scikit-learn |
| Random forest sobre Pima (implementacion propia) | Ensemble de arboles tabular | No disponible | No aplica | Depende del particionado; no disponible en esta ficha | No aplica | Implementable con scikit-learn |
| XGBoost o LightGBM sobre Pima (implementacion propia) | Gradient boosting tabular | No disponible | No aplica | Depende del particionado; no disponible en esta ficha | Apache 2.0 (LightGBM) / Apache 2.0 (XGBoost) | Implementable con sus librerias |

No se dispone de comparativas publicadas con modelos equivalentes en la información proporcionada. Las alternativas listadas son implementaciones de referencia que cualquier equipo puede reproducir sobre el mismo dataset; no son modelos publicados con métricas verificadas en esta ficha.

## Limitaciones y advertencias

- Dominio muy restringido: el dataset Pima cubre exclusivamente mujeres de ascendencia Pima de 21 años o más. Aplicar el modelo a hombres, a otras etnias o a menores no está respaldado por los datos de entrenamiento.
- No es una probabilidad calibrada: la model card advierte explícitamente que, al usar pesos de clase balanceados, la salida no debe interpretarse como una probabilidad calibrada. Para umbrales clínicos habría que recalibrar (Platt, isotónica) o transformar el score.
- No apto para diagnóstico: la propia model card indica "Not for diagnosis". Cualquier uso clínico real exigiría validación externa, revisión regulatoria y supervisión médica.
- Sesgo de selección del dataset: la muestra original es pequeña y no representativa de poblaciones generales; los coeficientes pueden reflejar particularidades de la cohorte Pima.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de extrapolación silenciosa si se introducen valores fuera del rango visto en entrenamiento (por ejemplo, glucosa negativa o edades atípicas).
- Sin información sobre versiones de scikit-learn: la carga del artefacto `joblib` puede fallar o comportarse de forma distinta entre versiones de la librería, lo que conviene fijar en producción.
- Cobertura de pruebas limitada: las métricas provienen de un único conjunto de test de 154 muestras, sin intervalos de confianza ni validación cruzada documentada.
- Licencia MIT: permisiva para uso comercial, pero sin garantía alguna sobre idoneidad clínica ni sobre exactitud en poblaciones distintas a la de entrenamiento.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de mantenimiento ni de revisión por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SafaaYaseer/diabetes-risk-model
- Dataset de entrenamiento: https://huggingface.co/datasets/khoaguin/pima-indians-diabetes-database
- Librería scikit-learn: https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
