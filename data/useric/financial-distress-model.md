# USERIC/financial-distress-model

## Resumen

El modelo `USERIC/financial-distress-model` es un clasificador binario tabular entrenado con scikit-learn que estima si una empresa se encuentra en situación de dificultad financiera (*financial distress*). Lo desarrolla USERIC en el marco de la asignatura MN1135 Business Data Science del Programa de Estudios de Gestión de la Universitas Universal, y se publica bajo licencia MIT. A diferencia de los modelos de lenguaje, no procesa texto ni genera contenido: recibe seis ratios financieros numéricos y devuelve una etiqueta binaria (1 = distress, 0 = saludable).

El modelo se apoya en el dataset "Financial Distress Dataset (UTS Business Data Science)", con 1.442 filas y 6 variables de entrada tras el proceso de limpieza. La etiqueta objetivo `ST_Distress` se construye de forma académica a partir del umbral crítico del Z-Score de Altman: 1 si el Z-Score es inferior a 1,81, 0 en caso contrario. El artefacto se distribuye como tres ficheros joblib (modelo, escalador y lista de nombres de características) que deben cargarse conjuntamente.

Su relevancia actual es limitada y de carácter didáctico: las métricas publicadas en la model card sobre el conjunto de prueba (289 filas, 20 % estratificado) son muy bajas, con un ROC-AUC de 0,5075, prácticamente equivalente a una clasificación aleatoria. Esto lo convierte en un ejemplo de ejercicio académico más que en una herramienta lista para producción, y así debe interpretarse cualquier evaluación que se haga de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular de scikit-learn (algoritmo concreto no especificado en la model card) |
| Parametros totales | no disponible (modelo tabular; el numero de parametros depende del algoritmo subyacente) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 6 caracteristicas, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye en formato joblib; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_distress.joblib`, `scaler.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

La model card no detalla el algoritmo específico empleado (regresión logística, árbol de decisión, random forest, gradient boosting u otro). Lo que sí se documenta es el pipeline: un escalador (`scaler.joblib`) aplicado sobre seis características numéricas y un clasificador binario entrenado sobre 1.442 filas. Las seis variables de entrada proceden de ratios de apalancamiento (por ejemplo, `Asset liability ratio` y su variante excluyendo anticipos), rentabilidad y mercado (`ROA`, `ROE`, `P/E ratio`, `P/B ratio`), actividad y liquidez (`Current ratio`, `Cash ratio`, `Total asset turnover rate`) y variables de mercado de capitales (`Stock Volatility`, `Annual turnover rate`).

No se especifica el número de tokens (no aplica), la composición del dataset más allá del recuento de filas, ni si hubo ajuste fino con RLHF o DPO (tampoco aplica a un modelo tabular). La única innovación metodológica destacable es la definición del target mediante el umbral Z-Score < 1,81, que actúa como proxy académico del distress real. La partición de evaluación es un 20 % estratificado (289 filas) para compensar el desbalance de clases (aproximadamente 22 % distress frente a 78 % saludable).

## Capacidades

- Clasificación binaria tabular: recibe seis ratios financieros y devuelve la etiqueta distress/saludable.
- Detección de desbalance de clases: el entrenamiento y la evaluación se plantearon con estratificación para una proporción aproximada 22/78.
- Integración con el ecosistema Python: carga mediante `joblib` y `huggingface_hub.hf_hub_download`.
- Preprocesado empaquetado: incluye escalador y lista de nombres de características para alinear columnas de entrada.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- Sin generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Filtro preliminar de riesgo crediticio en un pipeline de scoring: el modelo puede actuar como primera capa que descarta empresas con ratios claramente saludables antes de una revisión manual, siempre que se acepte su baja capacidad discriminativa actual (ROC-AUC ≈ 0,51).
- Docencia y demostración de pipelines de clasificación tabular: sirve para ilustrar la carga de artefactos joblib, el escalado de características y la evaluación con métricas apropiadas para clases desbalanceadas (F1, recall, ROC-AUC).
- Prototipado de un sistema de alerta temprana en un TFG o proyecto académico: se puede integrar en un notebook o script que consuma ratios financieros de una base de datos y emita una etiqueta binaria por empresa.
- Análisis exploratorio de sensibilidad a ratios: al ser un modelo pequeño y determinista, permite variar una característica (por ejemplo, `Current ratio`) y observar cómo cambia la predicción, útil para entender qué variables pesan.
- Reproducción de experimentos: la licencia MIT y la disponibilidad de los tres ficheros joblib permiten reentrenar o comparar con otros algoritmos sobre el mismo dataset.
- Base para un ejercicio de mejora de modelo: dado el bajo rendimiento documentado, es un punto de partida realista para probar técnicas de balanceo (SMOTE, class weighting), selección de características o modelos de ensemble más potentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba (289 filas, 20 % estratificado):

| Metrica | Valor |
|---|---|
| F1-score | 0,3205 |
| Recall | 0,2841 |
| Precision | 0,3676 |
| ROC-AUC | 0,5075 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; también funciona en CPU y en entornos sin aceleración.
- Opciones de despliegue: scripts Python con `joblib`, notebooks de Jupyter, microservicios con FastAPI o Flask, o tareas batch programadas. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (seis características de entrada) se espera un coste de inferencia despreciable, pero no se documenta ninguna medición.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación tabular de distress financiero) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento prácticamente nulo: ROC-AUC de 0,5075 indica una capacidad discriminativa cercana al azar; no debe usarse para decisiones crediticias reales sin una reevaluación y mejora sustanciales.
- Etiqueta construida con un umbral académico (Z-Score < 1,81), que puede no reflejar el impago real observado en la práctica.
- Dataset específico y de pequeño tamaño (1.442 filas, 6 características): el rendimiento puede degradarse en startups o sectores no representados.
- Relación correlacional, no causal: el modelo no permite inferir causas del distress.
- Sin información sobre sesgos demográficos o sectoriales; al ser un modelo financiero, puede heredar sesgos del dataset original.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías de idoneidad para producción.
- No procesa texto ni lenguaje natural: no es adecuado para tareas de NLP, generación o razonamiento.
- La model card está redactada en indonesio y no documenta el algoritmo exacto, los hiperparámetros ni el proceso completo de limpieza de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/USERIC/financial-distress-model
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
