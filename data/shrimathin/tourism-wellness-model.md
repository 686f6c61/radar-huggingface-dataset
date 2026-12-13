# shrimathin/tourism-wellness-model

## Resumen

`shrimathin/tourism-wellness-model` es un modelo de clasificación tabular publicado por el usuario shrimathin en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un pipeline de scikit-learn que encapsula un clasificador `RandomForest` y que predice la propensión de compra de un paquete turístico de bienestar (la variable objetivo `ProdTaken`). El modelo está entrenado sobre el dataset `shrimathin/tourism-wellness-dataset` y se distribuye serializado en formato `joblib`, con un peso de repositorio de 0,1 GB.

El problema que resuelve es acotado y clásico en analítica de negocio: dado un conjunto de atributos tabulares de un cliente potencial, estimar la probabilidad de que adquiera el producto y aplicar un umbral de decisión (0,316) optimizado para maximizar el F1 fuera de muestra. Es relevante únicamente como componente de un sistema de scoring de marketing o CRM, no como modelo generativo. La model card reporta métricas de test notables (ROC-AUC 0,970, F1 0,832), aunque sin detallar el tamaño ni la composición del conjunto de evaluación.

La ficha se elabora a partir de la información pública disponible en Hugging Face y en la model card; cualquier dato no publicado se marca explícitamente como no disponible. No debe confundirse con un modelo fundacional: carece de contexto, tokenizador, capacidades multilingües o generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: imputación + escalado + one-hot encoding + clasificador RandomForest |
| Parámetros totales | no disponible (modelo de árboles; el número de árboles y su profundidad no se publican) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantización | no disponible (serialización `joblib`; no se ofrecen variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto libre; depende de las columnas categóricas del dataset) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`wellness_model.joblib`) + metadatos en `model_metadata.json` |

## Arquitectura y entrenamiento

El artefacto es un `Pipeline` de scikit-learn que encadena transformaciones de preprocesado (imputación de valores ausentes, escalado de variables numéricas y codificación one-hot de categóricas) con un estimador `RandomForestClassifier`. La model card indica que el umbral de decisión se fijó en 0,316 para maximizar el F1 out-of-fold, lo que sugiere un proceso de validación cruzada para la selección del umbral, aunque no se detalla el esquema exacto (número de folds, estratificación ni semilla).

No se publica información sobre el número de árboles, profundidad máxima, criterio de impureza, hiperparámetros de regularización ni proceso de búsqueda. Tampoco se especifica el tamaño del dataset de entrenamiento, la proporción de la partición train/test, la distribución de clases ni el tratamiento del desbalanceo. El entrenamiento está fechado el 2026-11-30 (commit `219a9c2`). No hay evidencia de uso de RLHF, DPO ni técnicas de aprendizaje profundo; es un ajuste supervisado clásico sobre datos tabulares.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de compra (`predict_proba`) del paquete Wellness Tourism.
- Aplicación de umbral de decisión configurable (0,316 por defecto, cargado desde `model_metadata.json`).
- Preprocesado integrado: el pipeline gestiona imputación, escalado y codificación one-hot, de modo que la entrada debe respetar el esquema de columnas del dataset de entrenamiento.
- Serialización portable vía `joblib` y descarga desde el Hub con `hf_hub_download`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni modo thinking.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Scoring de propensión en CRM: integrar `predict_proba` en un flujo batch nocturno para puntuar la base de clientes y priorizar llamadas comerciales según la probabilidad de compra.
- Segmentación de campañas de marketing: usar la probabilidad como variable de ranking para asignar presupuesto a los segmentos con mayor propensión, aplicando el umbral 0,316 como corte operativo.
- Priorización de leads en atención comercial: enrutar a los agentes humanos solo los contactos que superan el umbral, reduciendo el volumen de llamadas improductivas.
- A/B testing de ofertas: comparar la tasa de conversión observada frente a la predicha por el modelo para detectar desviaciones del comportamiento del cliente.
- Monitorización de deriva (drift): recalcular la distribución de scores periódicamente y alertar si la proporción de positivos predichos se aleja de la línea base del entrenamiento.
- Prototipado rápido de modelos tabulares: servir como referencia de pipeline completo (preprocesado + modelo + umbral + metadatos) en entornos MLOps con scikit-learn y joblib.
- Enriquecimiento de informes de negocio: exportar los scores a un dashboard para que los equipos de producto evalúen la salud del embudo de ventas.

## Benchmarks y rendimiento

Métricas de test reportadas en la model card (conjunto de evaluación no descrito):

| Métrica | Valor |
|---|---|
| Accuracy | 0,936 |
| Precision | 0,851 |
| Recall | 0,813 |
| F1 | 0,832 |
| ROC-AUC | 0,970 |
| PR-AUC | 0,904 |

No se han publicado comparaciones con otros modelos ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), que no aplican a un clasificador tabular. No se dispone de información sobre el tamaño del conjunto de test ni sobre intervalos de confianza de las métricas.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU. El repositorio ocupa 0,1 GB y el modelo cargado en memoria es del orden de decenas o pocos cientos de MB, dependiendo del número de árboles (no publicado).
- GPU: no necesaria. Cualquier GPU sería irrelevante para un `RandomForest` de scikit-learn en inferencia.
- Cabe en cualquier equipo consumer: portátil básico, contenedor de 1 GB de RAM o función serverless de baja memoria.
- Despliegue: script Python con `joblib` y `scikit-learn`, o servicio HTTP (FastAPI, Flask) que cargue el pipeline una vez al arrancar. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no publicados. Para un RandomForest tabular se espera latencia de milisegundos por lote en CPU, pero no hay medición oficial en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shrimathin/tourism-wellness-model | RandomForest (scikit-learn) sobre dataset propio | no disponible | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores tabulares de propensión de compra sobre el mismo dataset). La comparación con clasificadores genéricos (XGBoost, LightGBM, regresión logística) requeriría reentrenar sobre los mismos datos, algo que no se documenta en la model card.

## Limitaciones y advertencias

- Sesgos: no se documenta ningún análisis de equidad ni de sesgo por subgrupos demográficos; un modelo de propensión comercial puede amplificar sesgos de targeting si se usa sin auditoría.
- Alucinación: no aplica en el sentido generativo, pero el modelo puede producir scores mal calibrados si la distribución de entrada difiere de la del entrenamiento.
- Contexto e idioma: no procesa texto; cualquier columna categórica nueva o con vocabulario distinto al del entrenamiento romperá el one-hot encoding o se ignorará silenciosamente.
- Licencia: MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene revisar las condiciones del dataset de origen, que no se detallan.
- Producción: no se publican el esquema exacto de columnas, el orden de features, la versión de scikit-learn usada en el entrenamiento ni pruebas de reproducibilidad; la carga con una versión distinta de scikit-learn puede fallar o alterar resultados.
- Métricas sin contexto: accuracy, precision y recall se reportan sin tamaño de test ni matriz de confusión, por lo que no es posible evaluar su robustez estadística.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.
- Fechas: el modelo figura creado el 2026-09-27 y actualizado el 2026-11-30, fechas que conviene verificar antes de citarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shrimathin/tourism-wellness-model
- Dataset asociado: https://huggingface.co/datasets/shrimathin/tourism-wellness-dataset
- Documentación de scikit-learn (Pipeline y RandomForestClassifier): https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
- Documentación de huggingface_hub: https://huggingface.co/docs/huggingface_hub
