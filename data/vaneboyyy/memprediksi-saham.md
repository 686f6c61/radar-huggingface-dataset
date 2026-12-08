# Vaneboyyy/memprediksi-saham

## Resumen

`memprediksi-saham` es un modelo de clasificación tabular binaria publicado por el usuario Vaneboyyy en Hugging Face. Su objetivo declarado es predecir si el precio de cierre de la acción de Hyundai Motor Company (ticker 005380.KS) subirá o no al día siguiente respecto al cierre actual. Está entrenado con la librería scikit-learn y serializado en formato joblib, por lo que no se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un pipeline de machine learning clásico sobre datos tabulares.

El modelo se distribuye bajo licencia MIT y su repositorio ocupa 0.0 GB, lo que sugiere un artefacto de pequeño tamaño (coherente con un estimador de scikit-learn). No se especifica en la model card qué algoritmo concreto se ha utilizado (regresión logística, random forest, gradient boosting, etc.), ni el conjunto de features de entrada, ni el proceso de ingeniería de variables.

La relevancia de esta ficha es limitada desde el punto de vista de la evaluación de modelos de IA generativa: se trata de un artefacto de predicción financiera con rendimiento cercano al azar (ROC-AUC de 0.5126) y sin documentación técnica suficiente para reproducir el entrenamiento. Se incluye aquí por rigor, dejando constancia explícita de los datos disponibles y de los que faltan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (estimador de scikit-learn serializado en joblib; algoritmo concreto no especificado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje natural; la model card está en indonesio) |
| Licencia | MIT |
| Formato de pesos | joblib |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Los tags del repositorio (`tabular-classification`, `scikit-learn`) y el formato de pesos (joblib) indican que se trata de un estimador clásico de scikit-learn entrenado sobre un dataset tabular. No se especifica si es un modelo lineal, un ensemble de árboles o un método de boosting.

El dataset de entrenamiento se describe como "Hyundai Motor Company Stock Data (005380.KS.csv)", con 1934 filas y una variable objetivo binaria `Target` (1 = sube, 0 = baja o se mantiene). No se documentan las features de entrada, el particionado train/test, el número de épocas, ni si hubo validación cruzada, búsqueda de hiperparámetros o técnicas de regularización. Tampoco se indica el rango temporal de los datos, dato crítico en series financieras por el riesgo de fuga de información (look-ahead bias).

No hay evidencia de innovaciones técnicas destacables: no se menciona decodificación especulativa, atención lineal ni mecanismos propios de modelos generativos, lo cual es esperable dado el tipo de artefacto.

## Capacidades

- Clasificación binaria tabular: predice la dirección del movimiento del precio de cierre del día siguiente para un único activo (Hyundai Motor, 005380.KS).
- Inferencia sobre registros tabulares individuales mediante carga del artefacto joblib con scikit-learn.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Experimentación académica sobre predicción de series financieras: útil como línea base mínima para comparar con modelos más sofisticados (LSTM, transformers temporales) sobre el mismo activo.
- Docencia de pipelines de scikit-learn: sirve como ejemplo de extremo a extremo de clasificación tabular con serialización joblib.
- Pruebas de integración de artefactos joblib en servicios de inferencia: permite validar el flujo de carga y predicción en un backend Python antes de sustituir el modelo por uno más capaz.
- Reproducción de resultados declarados: dado que la model card publica F1, recall, precision y ROC-AUC, se puede verificar si el artefacto reproduce esas métricas sobre el mismo dataset.
- Análisis de viabilidad de estrategias de trading simples: como referencia de que un modelo con ROC-AUC ≈ 0.51 no aporta señal predictiva explotable, útil para descartar enfoques triviales.
- Benchmark negativo o control: en un estudio comparativo, sirve como suelo de rendimiento frente al cual medir la mejora de modelos alternativos.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas sobre el conjunto de prueba declaradas en la model card:

| Metrica | Valor |
|---|---|
| F1-score | 0.4417 |
| Recall | 0.426 |
| Precision | 0.4586 |
| ROC-AUC | 0.5126 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos sobre el mismo dataset. Un ROC-AUC de 0.5126 es prácticamente indistinguible de una clasificación aleatoria (0.5), lo que sugiere una capacidad predictiva muy limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier consumer GPU y en equipos sin GPU: el tamaño del repositorio (0.0 GB) indica un artefacto de pocos kilobytes o megabytes.
- Opciones de despliegue: carga directa con `joblib.load` y `scikit-learn` en Python; integrable en FastAPI, Flask o scripts batch.
- Latencia y throughput: no disponibles; por la naturaleza del estimador, la inferencia por registro es del orden de microsegundos a milisegundos en CPU, aunque no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción tabular sobre el mismo activo ni referencias a alternativas. Como referencia conceptual, cabría comparar con modelos de series temporales (ARIMA, LSTM, Temporal Fusion Transformer) o con clasificadores de scikit-learn sobre las mismas features, pero no se dispone de datos de rendimiento de esos modelos en este contexto.

## Limitaciones y advertencias

- Rendimiento cercano al azar: ROC-AUC de 0.5126 indica ausencia de señal predictiva útil; no debe usarse para decisiones de inversión.
- Sesgo de supervivencia y de selección: entrenado sobre un único activo y un único periodo, sin documentar el rango temporal; no generaliza a otros activos ni mercados.
- Riesgo de fuga de información (look-ahead bias): no se documenta cómo se construyeron las features ni si se evitó el uso de datos futuros.
- Documentación insuficiente: no se especifican features, algoritmo, hiperparámetros ni particionado, lo que impide reproducir el entrenamiento.
- Sin soporte lingüístico ni generativo: no es adecuado para tareas de NLP, código o razonamiento.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento.
- Fecha de creación futura (2026-12-08) en los metadatos: inconsistencia que conviene verificar antes de confiar en el repositorio.
- Cero descargas y cero likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vaneboyyy/memprediksi-saham
