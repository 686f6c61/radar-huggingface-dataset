# yaseralabbasi1/diabetes-risk-classifier-model

## Resumen

`yaseralabbasi1/diabetes-risk-classifier-model` es un modelo de clasificación tabular publicado en Hugging Face por el usuario yaseralabbasi1, orientado a la predicción del riesgo de diabetes a partir de indicadores biométricos y resultados de analíticas clínicas. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un pipeline de Scikit-Learn serializado con joblib, cuyo estimador final es una regresión logística.

El pipeline integra el preprocesado completo (imputación y escalado de variables numéricas, imputación y codificación one-hot de variables categóricas), de modo que puede aplicarse directamente sobre datos tabulares nuevos sin preparación manual adicional. El autor evaluó cuatro algoritmos (LogisticRegression, GradientBoosting, RandomForest e HistGradientBoosting) y seleccionó la regresión logística por su AUC de 0,9512 y su capacidad de generalización.

Su relevancia es acotada: es un artefacto pequeño (el repositorio ocupa 0,0 GB), con 0 descargas y 1 like en el momento de la consulta, y no incluye documentación sobre el conjunto de datos de entrenamiento ni sobre validación externa. Resulta útil como ejemplo reproducible de pipeline clínico tabular o como punto de partida para prototipos, no como componente listo para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de Scikit-Learn con estimador final LogisticRegression (regresion logistica) |
| Parametros totales | No disponible (modelo tabular; no se publica el numero de coeficientes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato joblib sin cuantizar |
| Idiomas soportados | ar, en (etiquetas de la model card; el modelo no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | joblib (`diabetes_pipeline.joblib`), acompanado de `metrics.json` y graficas en `plots/` |

## Arquitectura y entrenamiento

El modelo es un pipeline de Scikit-Learn compuesto por dos ramas de preprocesado y un clasificador final. Las variables numéricas se imputan con la mediana (Median Imputation) y se escalan con estandarización (Standard Scaling); las variables categóricas se imputan con el valor más frecuente (Most Frequent) y se codifican mediante One-Hot Encoding. Sobre esas características transformadas se entrena una regresión logística.

El autor comparó cuatro estimadores y reportó los siguientes resultados de selección: LogisticRegression con AUC 0,9512 y F1 0,6800; GradientBoosting con AUC 0,9473 y F1 0,6909; RandomForest con AUC 0,9388 y F1 0,7347; e HistGradientBoosting con AUC 0,9382 y F1 0,7200. La elección final fue LogisticRegression, justificada por el autor en su capacidad de generalización y estabilidad de rendimiento. No se especifica el número de muestras de entrenamiento, la procedencia del dataset, la partición train/test ni si hubo validación cruzada. Tampoco se documenta ningún proceso de ajuste de hiperparámetros.

## Capacidades

- Clasificación binaria tabular: predice la pertenencia a la clase de riesgo de diabetes a partir de variables biométricas y de laboratorio.
- Estimación de probabilidad mediante `predict_proba`, lo que permite umbralizar la decisión según el coste relativo de falsos positivos y falsos negativos.
- Preprocesado integrado en el propio pipeline: imputación de valores faltantes en columnas numéricas y categóricas, escalado y codificación one-hot, sin pasos manuales previos.
- Serialización en joblib para carga directa en Python con `joblib.load`.
- Artefactos de evaluación incluidos: `metrics.json` con las métricas y la estructura de columnas, y una carpeta `plots/` con curva ROC, matriz de correlación y matriz de confusión.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular y no un modelo generativo.
- No dispone de capacidades multilingües en sentido estricto; las etiquetas ar y en se refieren a la documentación y a los nombres de columnas, no a procesamiento de lenguaje.

## Casos de uso

- Triaje preliminar de pacientes en consulta: el pipeline toma variables demográficas y analíticas de un formulario y devuelve una probabilidad de riesgo que el clínico puede usar para priorizar derivaciones a pruebas confirmatorias.
- Integración en un sistema de historia clínica electrónica: al estar serializado en joblib y encapsular su propio preprocesado, puede cargarse en un servicio Python que reciba registros tabulares y devuelva `predict` y `predict_proba` por petición.
- Filtrado previo en estudios de cohortes: aplicar el clasificador sobre miles de registros para seleccionar subpoblaciones de mayor riesgo antes de realizar analíticas más costosas.
- Cuadro de mando de salud poblacional: generación periódica de puntuaciones de riesgo agregadas por centro o por franja de edad para detectar bolsas de prevalencia elevada.
- Docencia y prototipado de pipelines clínicos: sirve como ejemplo completo y reproducible de buenas prácticas de preprocesado (imputación por mediana y moda, escalado, one-hot) dentro de un único objeto joblib.
- Línea base de comparación: al incluir métricas de cuatro algoritmos distintos, permite contrastar el rendimiento de futuros modelos (por ejemplo, gradient boosting o redes tabulares) sobre el mismo conjunto de datos.
- Auditoría de reproducibilidad: los artefactos `metrics.json` y `plots/` facilitan la revisión de la curva ROC y la matriz de confusión por parte de un evaluador externo antes de adoptar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos son la comparativa interna del autor entre los cuatro estimadores evaluados:

| Modelo | AUC | F1 |
|---|---|---|
| LogisticRegression (seleccionado) | 0,9512 | 0,6800 |
| GradientBoosting | 0,9473 | 0,6909 |
| RandomForest | 0,9388 | 0,7347 |
| HistGradientBoosting | 0,9382 | 0,7200 |

No se reportan accuracy, precision ni recall desglosados en la información disponible, aunque la model card declara esas métricas como parte de su esquema de evaluación.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresión logística sobre características tabulares, por lo que la inferencia se ejecuta íntegramente en CPU con latencia del orden de microsegundos a milisegundos por registro, dependiendo del número de columnas tras el one-hot encoding.
- VRAM: no requiere GPU; 0 GB de VRAM necesarios para la inferencia.
- GPU recomendadas: no aplica; ninguna GPU es necesaria ni aporta ventaja significativa para este tipo de estimador.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada y entornos de contenedor con memoria muy limitada (el repositorio ocupa 0,0 GB).
- Opciones de despliegue: carga directa con `joblib.load` en Python; exposición mediante FastAPI, Flask o cualquier framework WSGI/ASGI; no aplica a vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no se han publicado mediciones; en la práctica, para una regresión logística el coste dominante es el preprocesado (imputación y one-hot encoding) y no el cálculo del estimador.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la misma búsqueda. Como referencia categórica, el propio autor reporta el rendimiento de cuatro estimadores tabulares sobre el mismo problema, que se recogen en la tabla de benchmarks anterior: LogisticRegression (AUC 0,9512), GradientBoosting (AUC 0,9473), RandomForest (AUC 0,9388, F1 0,7347) e HistGradientBoosting (AUC 0,9382). No hay datos de parámetros, contexto ni disponibilidad de esos estimadores como artefactos publicados independientes.

| Criterio | Este modelo | Alternativas de la misma categoria |
|---|---|---|
| Parametros | No disponible | No disponible |
| Contexto | No aplica (tabular) | No aplica (tabular) |
| Rendimiento | AUC 0,9512; F1 0,6800 | AUC 0,9382-0,9473; F1 0,6909-0,7347 segun estimador |
| Licencia | MIT | No disponible |
| Disponibilidad | Repositorio Hugging Face, formato joblib | No disponible |

## Limitaciones y advertencias

- No se documenta el conjunto de datos de entrenamiento: ni tamaño muestral, ni origen, ni variables concretas, ni partición de evaluación. Sin esa información no es posible evaluar el riesgo de sobreajuste ni la representatividad de la población de entrenamiento.
- El AUC elevado (0,9512) junto con un F1 de 0,6800 sugiere una base de casos positivos relativamente pequeña o un umbral por defecto poco ajustado; conviene recalibrar el umbral antes de cualquier uso clínico.
- Riesgo de alucinación no aplica como tal, pero sí existe riesgo de predicción espuria ante valores fuera de rango o categorías no vistas durante el entrenamiento, que el one-hot encoding dejará en cero y la imputación por mediana o moda no corregirá.
- No hay validación externa ni en poblaciones distintas de la de entrenamiento; las métricas comunicadas proceden exclusivamente de la evaluación interna del autor.
- Uso clínico no autorizado implícitamente: pese a la licencia MIT, el modelo no está acreditado como dispositivo médico y no debe emplearse para decisiones diagnósticas o terapéuticas sin validación regulatoria adicional.
- La licencia MIT permite uso comercial sin restricciones de atribución más allá de la conservación del aviso de copyright, pero traslada íntegramente al usuario la responsabilidad sobre el uso y las consecuencias derivadas.
- La model card no describe el esquema de columnas esperado ni los rangos de las variables; `metrics.json` sí contendría la estructura de columnas, pero el dato no está disponible en la información proporcionada.
- El modelo no procesa texto ni imágenes: cualquier flujo que requiera extracción previa de variables desde documentos clínicos necesita un componente externo.
- Repositorio sin tracción (0 descargas, 1 like) y con actualización reciente (26 de diciembre de 2026): no hay evidencia de mantenimiento continuado ni de soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/yaseralabbasi1/diabetes-risk-classifier-model
