# tina2k1/stroke-prediction-model

## Resumen

Stroke prediction model es un pipeline de clasificación tabular desarrollado por el usuario tina2k1 como proyecto de estudiante para el curso DVAE26 AI Engineering de la Universidad de Karlstad. El modelo estima el riesgo de ictus de un paciente a partir de diez atributos clínicos rutinarios (edad, hipertensión, cardiopatía, estado civil, tipo de trabajo, nivel de glucosa, IMC, tabaquismo, género y hábitat) y devuelve una puntuación de riesgo binaria ajustada a un umbral de decisión de 0,57.

Técnicamente no es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn que encadena limpieza de datos, ingeniería de características, preprocesamiento (imputación por mediana, recorte de outliers en percentiles 1 y 99, one-hot encoding) y un clasificador XGBoost entrenado con pesos de clase para compensar el fuerte desbalanceo del dataset. Se distribuye como un artefacto `joblib` junto con un módulo auxiliar de Python y un JSON de metadatos.

Su relevancia es limitada y acotada al ámbito educativo: sirve como ejemplo reproducible de un flujo completo de machine learning tabular con datos clínicos desbalanceados, selección de modelo por validación cruzada y ajuste de umbral orientado a recall. El propio autor lo declara explícitamente como material educativo, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con clasificador XGBoost (gradient boosting sobre árboles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 10 atributos clínicos) |
| Tipos de cuantizacion | no aplica (artefacto joblib; no se distribuyen pesos en otros formatos) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | joblib (`stroke_model.joblib`) más `stroke_model_utils.py`, `model_metadata.json` y `requirements.txt` |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost integrado en un `Pipeline` de scikit-learn. El flujo incluye imputación de valores ausentes e imposibles por mediana, recorte de outliers en los percentiles 1 y 99 (calculados solo sobre el conjunto de entrenamiento para evitar fuga de información), codificación one-hot de variables categóricas y varias características derivadas: grupo de edad, categorías de glucosa e IMC, bandera de IMC ausente, recuento de factores de riesgo e interacción edad × hipertensión. El desbalanceo de clases se trata con pesos de clase.

Los datos provienen del Kaggle Stroke Prediction Dataset (referenciado en Hugging Face como `fedesoriano/stroke-prediction-dataset`): 5.110 pacientes con 249 ictus (4,9 %). Tras la limpieza quedan 5.109 pacientes, divididos de forma estratificada 80/20 en 4.087 de entrenamiento y 1.022 de test. La selección de modelo se hizo mediante validación cruzada de 5 pliegues comparando regresión logística, random forest y XGBoost según PR-AUC. El umbral de decisión se fijó en 0,57 optimizando F2 (recall ponderado el doble que la precisión) sobre predicciones out-of-fold del conjunto de entrenamiento. No se documenta uso de RLHF, DPO ni técnicas de ajuste posteriores, algo esperable en un modelo tabular.

## Capacidades

- Clasificación binaria tabular: estima riesgo de ictus a partir de diez atributos clínicos rutinarios.
- Ingeniería de características integrada: deriva grupos de edad, categorías de glucosa e IMC, bandera de IMC ausente, recuento de factores de riesgo e interacción edad × hipertensión.
- Manejo de valores ausentes e imposibles mediante imputación por mediana aprendida en entrenamiento.
- Control del desbalanceo de clases mediante pesos de clase.
- Umbral de decisión configurable (0,57 por defecto) para priorizar recall sobre precisión.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador tabular, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia y reproducción de pipelines de ML tabular: sirve como ejemplo completo de limpieza, ingeniería de características, selección de modelo por validación cruzada y ajuste de umbral orientado a recall en un problema con clases muy desbalanceadas.
- Prototipado de sistemas de triaje de riesgo: en un entorno de investigación, podría usarse para generar puntuaciones de riesgo que alimenten un estudio sobre priorización de pacientes, siempre con supervisión clínica y sin uso diagnóstico.
- Comparación de algoritmos en datos clínicos desbalanceados: el artefacto y los metadatos permiten contrastar XGBoost frente a regresión logística y random forest bajo la misma partición y métricas (PR-AUC, F2).
- Análisis de sensibilidad de umbrales: el umbral de 0,57 y las métricas asociadas permiten estudiar el compromiso recall/precisión en un escenario de cribado con prevalencia del 4,9 %.
- Ejercicios de evaluación de sesgos: dado que el modelo está fuertemente impulsado por la edad, puede utilizarse para ilustrar cómo una característica dominante afecta a la equidad y a la detección de subgrupos.
- Referencia para integración de artefactos joblib en servicios Python: el paquete incluye `requirements.txt` y un módulo auxiliar que facilitan el despliegue en un entorno de pruebas con versiones fijadas.

## Benchmarks y rendimiento

Resultados en el conjunto de test (1.022 pacientes, umbral 0,57) según la model card:

| Metrica | Valor |
|---|---|
| Recall | 0,780 (39 de 50 ictus detectados) |
| Precision | 0,173 |
| Specificity | 0,809 |
| ROC-AUC | 0,838 |
| PR-AUC | 0,233 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un XGBoost tabular de pequeño tamaño; no requiere GPU.
- VRAM estimada: no aplica (no hay pesos en GPU ni cuantizaciones).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el artefacto `joblib` es de tamaño reducido.
- Opciones de despliegue: Python con `joblib` y las versiones fijadas en `requirements.txt`; puede servirse detrás de FastAPI, Flask o cualquier framework web. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo, se espera latencia de milisegundos por petición en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stroke prediction model (tina2k1) | XGBoost tabular | no disponible | no aplica | MIT | Hugging Face |
| Regresión logística (incluida en la selección del autor) | Modelo lineal tabular | no disponible | no aplica | no disponible | No distribuida como artefacto |
| Random forest (incluida en la selección del autor) | Ensemble de árboles tabular | no disponible | no aplica | no disponible | No distribuida como artefacto |

La model card indica que se compararon regresión logística, random forest y XGBoost mediante validación cruzada de 5 pliegues con PR-AUC como criterio de selección, pero no se publican los resultados individuales de los dos primeros. No se dispone de comparaciones con otros modelos públicos de predicción de ictus en la información proporcionada.

## Limitaciones y advertencias

- Las salidas son puntuaciones de riesgo, no probabilidades calibradas; no deben interpretarse como probabilidades clínicas.
- Precisión muy baja (0,173): se producen muchas falsas alarmas, consecuencia de la rareza del evento en los datos (4,9 %).
- El modelo está fuertemente impulsado por la edad; los pacientes jóvenes con ictus y sin factores de riesgo registrados suelen pasar desapercibidos.
- El dataset carece de factores clínicos relevantes (colesterol, fibrilación auricular, antecedentes familiares) y su origen no está completamente documentado, por lo que los resultados pueden no generalizar.
- No es un dispositivo médico ni constituye consejo médico; su uso está restringido a fines educativos según el propio autor.
- Licencia MIT: permite uso comercial y modificación, pero ello no elimina las advertencias clínicas ni la falta de validación externa.
- No se documentan sesgos demográficos más allá de la dependencia de la edad; el dataset original no está auditado en la información disponible.
- No apto para producción clínica sin validación prospectiva, calibración y revisión regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tina2k1/stroke-prediction-model
- Dataset de referencia: https://huggingface.co/datasets/fedesoriano/stroke-prediction-dataset
- Curso DVAE26 AI Engineering, Karlstad University: no disponible (no se proporciona URL en la información)
