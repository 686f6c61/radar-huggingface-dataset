# SupriyaShri27/syntheticlake-fraud-detection

## Resumen

SyntheticLake Fraud Detection Baseline es un modelo de clasificación tabular publicado por el usuario SupriyaShri27 en Hugging Face. Consiste en un Random Forest entrenado con scikit-learn sobre datos sintéticos de transacciones con tarjeta de crédito generados por SyntheticLake, orientado a la detección de fraude. El artefacto se distribuye en formato joblib e incluye el modelo, la lista de columnas de características esperadas y un umbral de decisión.

El propio autor lo describe como una demostración de investigación de un flujo de trabajo de machine learning sobre registros transaccionales generados, y advierte explícitamente de que no constituye un detector de fraude validado en el mundo real. No es un modelo de lenguaje ni una red neuronal: es un clasificador clásico de árboles de decisión ensamblados sobre características tabulares previamente construidas.

Su relevancia es limitada y de carácter educativo: sirve como ejemplo reproducible de pipeline de entrenamiento, evaluación con semillas independientes y publicación de artefactos, pero no debe emplearse en decisiones financieras ni en operaciones de fraude en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | joblib (artefacto `fraud_random_forest.joblib`) |

## Arquitectura y entrenamiento

El modelo es un Random Forest, un ensamblado de árboles de decisión entrenado con la librería scikit-learn. No emplea arquitectura transformer, MoE ni SSM, y no procesa texto ni secuencias: opera sobre un conjunto de columnas de características tabulares construidas por el propio proyecto (feature builder), que deben pasarse en el orden y con la nomenclatura indicados en el informe de evaluación.

Los datos de entrenamiento proceden de transacciones sintéticas generadas por SyntheticLake con escenarios de fraude diseñados. El artefacto se entrenó con semilla 42 y se evaluó con semilla independiente 2026. Las características excluyen explícitamente la etiqueta objetivo (`label_fraud`), el escenario de fraude (`fraud_pattern`), el identificador de transacción, el identificador de usuario y el nombre del comercio. No se documenta en la información disponible el número de árboles, la profundidad máxima, el número de muestras ni el volumen de tokens o registros empleados.

## Capacidades

- Clasificación binaria tabular orientada a la detección de fraude sobre características precalculadas.
- Inferencia mediante `joblib.load`, devolviendo el modelo, la lista de columnas de características y el umbral de decisión.
- Integración directa con el ecosistema Python de ciencia de datos (scikit-learn, pandas, numpy).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingües, al no operar sobre texto.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia y formación en machine learning: el artefacto permite mostrar de extremo a extremo un flujo de carga de modelo, construcción de características y aplicación de un umbral de decisión sobre datos tabulares sintéticos.
- Reproducción de experimentos: al documentarse las semillas de entrenamiento (42) y de test (2026), sirve para reproducir y comparar pipelines de clasificación tabular en entornos académicos.
- Validación de pipelines de ingeniería de características: el modelo exige columnas concretas definidas en el informe de evaluación, por lo que puede usarse como test de regresión para verificar que un feature builder produce el esquema esperado.
- Pruebas de integración de artefactos joblib: útil para comprobar que un sistema de despliegue es capaz de cargar un diccionario con modelo, columnas y umbral y ejecutar inferencia por lotes.
- Generación de datos sintéticos y evaluación de escenarios: el conjunto SyntheticLake permite estudiar cómo se comporta un clasificador ante patrones de fraude simulados con distinta prevalencia.
- Benchmark interno de referencia: como baseline sencillo de Random Forest frente a modelos más complejos entrenados sobre el mismo conjunto sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `evaluation_report.json` para consultar las métricas de test con semilla independiente, la lista de características y las limitaciones, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un Random Forest en CPU y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo convencional, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib` en Python, o exposición mediante un servicio (FastAPI, Flask) que envuelva la inferencia de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del número de árboles y del volumen de filas a puntuar.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SyntheticLake Fraud Detection Baseline | Random Forest (scikit-learn) | no disponible | no aplica | MIT | Hugging Face, formato joblib |
| XGBoost / LightGBM sobre datos sintéticos de fraude | Gradient boosting | no disponible | no aplica | MIT / Apache 2.0 | Bibliotecas estándar, sin artefacto publicado comparable |
| Regresión logística baseline sobre datos tabulares | Modelo lineal | no disponible | no aplica | MIT | scikit-learn |

No se dispone de comparativas publicadas con modelos de la misma categoría en la información proporcionada. Cualquier comparación de rendimiento requeriría ejecutar los modelos sobre el mismo conjunto de test con semilla 2026.

## Limitaciones y advertencias

- El autor indica explícitamente que no debe usarse para decisiones financieras, bloqueo de clientes ni operaciones de fraude en producción.
- El modelo no está validado sobre fraude financiero real; su rendimiento solo está caracterizado sobre datos sintéticos generados por SyntheticLake.
- No se reclama ninguna garantía formal de privacidad sobre los datos de entrenamiento.
- Riesgo de sobreajuste a los patrones de fraude sintéticos diseñados, que pueden no reflejar la distribución real de transacciones fraudulentas.
- Sesgos conocidos: no documentados en la información disponible.
- Requiere exactamente las columnas de características definidas en el informe de evaluación; pasar columnas crudas de un CSV produce errores o resultados inválidos.
- El umbral de decisión está incluido en el artefacto y debe aplicarse de forma explícita; no se documenta su calibración.
- Licencia MIT: permite uso comercial con atribución, pero la advertencia del autor sobre el uso indebido en producción prevalece como recomendación técnica.
- El repositorio tiene un tamaño de 0.0 GB y cero descargas y likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SupriyaShri27/syntheticlake-fraud-detection
