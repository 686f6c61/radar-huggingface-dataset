# saitejabandaru/healthriskfm

## Resumen

HealthRiskFM (Global Health Risk Prediction Foundation Model) es un pipeline de aprendizaje automatico publicado por Sai Teja Bandaru, disponible en Hugging Face como espejo de su publicacion original en Kaggle. A pesar del termino "foundation model" en su nombre, se trata de un clasificador tabular basado en Random Forest entrenado con scikit-learn, no de una red neuronal ni de un modelo de lenguaje. Su objetivo es predecir el riesgo de enfermedad cardiaca a partir de registros clinicos estructurados (edad, sexo, colesterol, frecuencia cardiaca maxima, etc.) y devolver tanto la probabilidad de riesgo como explicaciones SHAP de la importancia de cada variable.

El modelo se distribuye como artefactos joblib (pipeline de preprocesamiento, clasificador y explainer), lo que facilita su integracion en entornos Python de ciencia de datos sin necesidad de GPU. La version actual esta entrenada exclusivamente sobre el Heart Failure Prediction Dataset, un conjunto tabular pequeno de ambito cardiaco, y reporta metricas de evaluacion en test (accuracy 0.8750, ROC AUC 0.9436). Su relevancia es limitada: no es un modelo de proposito general, sino una pieza de demostracion reproducible en un contexto sanitario concreto.

La ficha se redacta a partir de la informacion disponible en Hugging Face y la model card; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn) |
| Parametros totales | no disponible (no es un modelo neuronal; no se publica numero de arboles ni profundidad) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantizacion | no aplica (artefactos joblib) |
| Idiomas soportados | no disponible (entrada numerica/categorica, sin texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (scikit-learn), artefactos `pipeline.joblib`, `model.joblib`, `explainer.joblib` |

Notas adicionales: pipeline de Hugging Face `tabular-classification`; libreria `scikit-learn`; tamano del repositorio 0.0 GB; descargas 0; likes 1; creado el 2026-12-19; actualizado el 2026-12-19.

## Arquitectura y entrenamiento

La arquitectura es un clasificador Random Forest de scikit-learn combinado con un pipeline de preprocesamiento (transformacion de datos tabulares clinicos) y un explainer SHAP para interpretabilidad. La model card incluye un diagrama de flujo que describe el recorrido: caracteristicas del paciente, preprocesamiento, modelo predictivo, probabilidad de riesgo y explicacion SHAP. Cabe senalar una inconsistencia en la documentacion: el diagrama etiqueta el modelo como "Gradient-boosted model" mientras que el resto de la model card especifica Random Forest Classifier.

No se detalla el proceso de entrenamiento: no se indica numero de arboles, profundidad maxima, criterio de particion, hiperparametros, proceso de validacion, ni el numero de muestras del dataset. El conjunto de entrenamiento citado es el Heart Failure Prediction Dataset, que contiene variables clinicas tipicas (Age, Sex, Cholesterol, MaxHR, entre otras). No se menciona uso de validacion cruzada, calibracion de probabilidades ni tecnicas de regularizacion.

## Capacidades

- Clasificacion binaria tabular: predice presencia o ausencia de enfermedad cardiaca (0 = sin enfermedad, 1 = enfermedad) y devuelve probabilidades de riesgo.
- Explicabilidad: genera valores SHAP globales y locales para la importancia de caracteristicas.
- Preprocesamiento integrado: el pipeline transforma los datos de entrada antes de la inferencia.
- Sin capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Triaje preliminar de riesgo cardiaco en entornos de investigacion: el modelo clasifica fichas tabulares de pacientes y devuelve una probabilidad de riesgo, util como primera capa de cribado en estudios retrospectivos con datos tabulares limpios.
- Analisis de estudios sobre el Heart Failure Prediction Dataset: sirve como baseline reproducible para comparar pipelines de clasificacion tabular o tecnicas de seleccion de caracteristicas.
- Educacion y experimentacion con explainability: las explicaciones SHAP incluidas permiten demostrar como interpretar un clasificador de riesgo clinico en cursos de machine learning aplicado a salud.
- Prototipado de sistemas de decision asistida: al serializarse en joblib, se integra en scripts Python de ciencia de datos para generar informes de riesgo con justificacion por variable.
- Auditoria de modelos tabulares: la combinacion de pipeline, modelo y explainer en un paquete permite reproducir auditorias de reproducibilidad y sesgo en datasets clinicos de pequeno tamano.
- Integracion en notebooks de Kaggle: al estar publicado originalmente en Kaggle con DOI, se usa dentro de notebooks para reproducir resultados y comparar metricas frente a otros clasificadores tabulares.

## Benchmarks y rendimiento

Metricas reportadas por el autor en test sobre el Heart Failure Prediction Dataset:

| Metrica | Valor |
|---|---|
| Accuracy | 0.8750 |
| ROC AUC | 0.9436 |
| F1 Score | 0.8900 |
| MCC | 0.7466 |

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos de referencia (XGBoost, LightGBM, regresion logistica) ni frente a otros modelos de riesgo clinico.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo es un Random Forest de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en consumer GPU y en CPU de gama baja: si, sin requisitos de aceleracion.
- Opciones de despliegue: Python con scikit-learn y joblib; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la model card; en la practica seran del orden de microsegundos a milisegundos por muestra en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como alternativas tecnicas de la misma categoria (clasificacion tabular binaria de riesgo cardiaco), cabria considerar LightGBM y XGBoost, pero la model card no aporta datos comparativos.

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealthRiskFM | Random Forest | no aplica | Accuracy 0.8750, ROC AUC 0.9436 | Apache 2.0 | Hugging Face / Kaggle |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado sobre un unico dataset (Heart Failure Prediction Dataset) y probablemente sobre un numero reducido de muestras; su generalizacion a poblaciones, hospitales o paises distintos no esta validada.
- No es un dispositivo medico ni una herramienta clinica; cualquier uso en decisiones sanitarias requiere validacion externa y supervision profesional.
- Riesgo de sobreajuste y de sesgo por subrepresentacion de grupos demograficos en los datos de entrenamiento; no se documentan analisis de sesgo.
- La model card presenta una inconsistencia tecnica (menciona "Gradient-boosted model" en el diagrama y "Random Forest Classifier" en el texto), lo que reduce la confianza en la documentacion.
- No hay datos sobre calibracion de probabilidades, deriva de datos ni rendimiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de datos clinicos deben considerarse las obligaciones regulatorias aplicables (por ejemplo, RGPD y normativa de productos sanitarios).
- Descargas 0 y likes 1 en Hugging Face: el modelo no tiene adopcion significativa ni comunidad que lo respalde.
- El termino "foundation model" es enganoso: no es un modelo fundacional entrenado a gran escala, sino un clasificador tabular convencional.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/healthriskfm
- Kaggle: https://www.kaggle.com/models/saitejabandaruin/healthriskfm
- DOI Kaggle: https://doi.org/10.34740/kaggle/m/740117
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
