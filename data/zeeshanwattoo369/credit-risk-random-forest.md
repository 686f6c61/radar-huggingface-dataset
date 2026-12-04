# ZeeshanWattoo369/credit-risk-random-forest

## Resumen

`credit-risk-random-forest` es un artefacto de scikit-learn publicado en Hugging Face por Zeeshan Ahmad Wattoo, desarrollado originalmente como proyecto de un curso universitario de inteligencia artificial. No es un modelo de lenguaje ni una red neuronal: es un pipeline completo de clasificación tabular (preprocesamiento + Random Forest) entrenado para predecir riesgo de crédito sobre un CSV de coursework con 32.581 filas. El repositorio contiene el artefacto serializado en Joblib, un script de inferencia (`predict.py`) y el código de entrenamiento y evaluación (`train.py`).

El modelo resuelve un problema de clasificación binaria sobre datos tabulares de solicitudes de préstamo (ingresos, importe, antigüedad laboral, historial crediticio, tipo de vivienda, finalidad del préstamo y flag de impago previo). Su relevancia es exclusivamente educativa: sirve como referencia para comparar clasificadores tabulares (regresión logística, k-NN y Random Forest) sobre el mismo split estratificado 80/20, y como demo en un Space de Hugging Face.

No hay información sobre arquitectura de red, tamaño en parámetros, contexto ni idiomas, porque no aplica: se trata de un modelo clásico de ensamblado de árboles, no de un transformer. El repositorio tiene un tamaño de 0,0 GB reportado y cero descargas y likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (ensamblado de árboles de decisión) sobre pipeline de scikit-learn con imputación y escalado |
| Parametros totales | no disponible (no aplica; modelo de árboles, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 9 campos) |
| Tipos de cuantizacion | no disponible (artefacto Joblib/pickle; sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles (no procesa texto libre; categorías en inglés: `MORTGAGE`, `RENT`, `DEBTCONSOLIDATION`, etc.) |
| Licencia | no disponible |
| Formato de pesos | Joblib (serialización pickle); requiere versiones de librería fijadas en `requirements.txt` |

## Arquitectura y entrenamiento

El pipeline combina dos etapas. La primera es un `ColumnTransformer` de scikit-learn: imputación por mediana y estandarización para variables numéricas (`Income`, `Amount`, `Emp_length`, `Cred_length`, `Rate`, `Percent_income`), e imputación por moda y one-hot encoding para variables categóricas (`Home`, `Intent`, `Default`). Las categorías desconocidas se codifican como vectores de ceros. La edad y los identificadores de fila se excluyen explícitamente. La segunda etapa es un clasificador Random Forest entrenado sobre la salida de ese preprocesamiento.

Los datos de entrenamiento proceden de un CSV de coursework recuperado con 32.581 filas. Tras eliminar duplicados de entrada y etiqueta, se aplicó un split estratificado 80/20: 25.930 ejemplos de entrenamiento y 6.483 de test. El preprocesamiento de cada estimador se ajustó únicamente sobre el conjunto de entrenamiento, y los tres modelos comparados (regresión logística, k-NN y Random Forest) se evaluaron sobre el mismo test. No se documenta búsqueda de hiperparámetros, validación cruzada, calibración de probabilidades ni técnicas de regularización más allá de los valores por defecto o los usados en el coursework. No hay RLHF, DPO ni datos sintéticos: es entrenamiento supervisado clásico sobre etiqueta binaria `Status=1` interpretada como mayor riesgo.

## Capacidades

- Clasificación binaria tabular de riesgo de crédito a partir de 9 campos de entrada.
- Cálculo derivado del ratio préstamo/ingresos (`Percent_income`) si no se proporciona, redondeado a dos decimales.
- Inferencia por línea de comandos sobre un JSON con los campos del esquema, o sobre el escenario ficticio de ejemplo.
- Salida de una puntuación de probabilidad (no calibrada) para la clase de mayor riesgo; el ejemplo devuelve aproximadamente `0.029806`.
- Preprocesamiento integrado en el mismo artefacto Joblib (no requiere pipeline externo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- No tiene capacidades multilingües: las categorías de entrada están fijadas en inglés.

## Casos de uso

- Docencia y comparación de clasificadores tabulares: usar `train.py` con el CSV original para reproducir la tabla de métricas y contrastar regresión logística, k-NN y Random Forest sobre el mismo split, como material de prácticas.
- Demo interactiva en Hugging Face Spaces: el Space `Credit-Risk-Analysis` carga este artefacto para que un usuario introduzca un escenario ficticio y vea la puntuación de riesgo; útil para ilustrar el flujo completo de un modelo tabular desplegado.
- Prueba de integración de artefactos Joblib: validar en un pipeline de CI que el artefacto carga con las versiones fijadas de scikit-learn y Joblib y que `predict.py` devuelve la puntuación esperada (`0.029806`) como test de regresión.
- Referencia de esquema de entrada para ingeniería de features: el mapeo de campos, imputaciones y codificaciones sirve como plantilla para construir un pipeline equivalente con datos propios.
- Ejercicio de auditoría de modelos: analizar por qué las puntuaciones no están calibradas y qué haría falta (calibración isotónica o Platt, validación externa, análisis de fairness) antes de cualquier uso serio.
- Prototipado de API de scoring: envolver `predict.py` en un servicio HTTP mínimo para demostrar el ciclo petición-respuesta de un modelo tabular, siempre con datos ficticios y sin decisiones reales de crédito.

## Benchmarks y rendimiento

Resultados de la evaluación held-out publicados en la model card (mismo split de 6.483 ejemplos de test):

| Modelo | Accuracy | Macro F1 | Recall clase 1 | ROC AUC |
|---|---:|---:|---:|---:|
| Regresión logística | 0,849 | 0,743 | 0,475 | 0,849 |
| K-nearest neighbors | 0,882 | 0,794 | 0,525 | 0,875 |
| Random forest | 0,920 | 0,868 | 0,669 | 0,917 |

El Random Forest supera a las alternativas en las cuatro métricas, con una mejora de 7,1 puntos de accuracy y 12,5 puntos de macro F1 sobre la regresión logística. El recall de la clase de riesgo (0,669) sigue siendo moderado: aproximadamente un tercio de los casos de mayor riesgo del test no se detectan. No hay resultados de MMLU, HumanEval ni GSM8K porque el modelo no realiza esas tareas. Los valores exactos están en `evaluation.json` del repositorio.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Random Forest de scikit-learn; no requiere GPU.
- VRAM estimada: 0 GB; el artefacto Joblib se carga en memoria RAM del proceso Python.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer: el repositorio reporta 0,0 GB y el CSV de entrenamiento (32.581 filas) es manejable en un portátil convencional.
- Despliegue: Python 3.12 con las versiones fijadas en `requirements.txt`, ejecución directa de `predict.py`, o exposición como servicio mediante un wrapper HTTP propio. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; para un Random Forest sobre 9 campos, la latencia esperada es de milisegundos por petición en CPU, pero no se ha publicado una medición.

## Comparativa con modelos similares

| Modelo | Tipo | Accuracy (test) | Macro F1 | ROC AUC | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Random forest (este) | Ensamblado de árboles | 0,920 | 0,868 | 0,917 | no disponible | Joblib en HF |
| Regresión logística (mismo estudio) | Modelo lineal | 0,849 | 0,743 | 0,849 | no disponible | Código en `train.py` |
| K-nearest neighbors (mismo estudio) | Basado en instancias | 0,882 | 0,794 | 0,875 | no disponible | Código en `train.py` |

Las tres alternativas se entrenaron y evaluaron en el mismo estudio y sobre el mismo split, por lo que la comparación es directa. No se dispone de comparación con modelos de riesgo de crédito externos (por ejemplo, Gradient Boosting o XGBoost sobre el mismo dataset) en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente educativo: la model card declara explícitamente que el pipeline no es apto para aprobación de préstamos, elegibilidad crediticia ni ninguna decisión real de concesión.
- Puntuaciones sin calibrar: las probabilidades de salida no reflejan frecuencias reales y no deben interpretarse como probabilidades de impago.
- Validación insuficiente: una sola partición held-out del mismo dataset, sin validación externa ni análisis de fairness por subgrupos.
- Procedencia de datos no confirmada: el CSV de coursework está fuera del repositorio y ni su origen ni la definición de la etiqueta `Status=1` han sido verificados de forma independiente.
- Riesgo de seguridad en la carga: el artefacto usa Joblib con serialización pickle; solo debe cargarse desde una fuente de confianza y con las versiones de librería fijadas, ya que un pickle malicioso puede ejecutar código arbitrario.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial ni de redistribución.
- Categorías de entrada cerradas: valores fuera de las listas (`MORTGAGE`, `OTHER`, `OWN`, `RENT`; `DEBTCONSOLIDATION`, `EDUCATION`, `HOMEIMPROVEMENT`, `MEDICAL`, `PERSONAL`, `VENTURE`; `N`, `Y`) se codifican como ceros y pueden degradar la predicción de forma silenciosa.
- Sin mantenimiento documentado: cero descargas y likes, creado y actualizado el mismo día, sin historial de versiones ni issues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeeshanWattoo369/credit-risk-random-forest
- Demo (Space): https://huggingface.co/spaces/ZeeshanWattoo369/Credit-Risk-Analysis
- Perfil del autor: https://huggingface.co/ZeeshanWattoo369
