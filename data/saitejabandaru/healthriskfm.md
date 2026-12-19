# saitejabandaru/healthriskfm

## Resumen

HealthRiskFM es un clasificador tabular de riesgo cardiaco publicado por Sai Teja Bandaru, distribuido originalmente en Kaggle y replicado en Hugging Face. A pesar de la denominacion "foundation model" y "Global Health Risk Prediction Foundation Model", el artefacto real es un pipeline de scikit-learn cuyo componente predictivo es un Random Forest Classifier entrenado sobre el Heart Failure Prediction Dataset. El modelo recibe registros medicos estructurados (demografia, signos vitales, resultados de laboratorio) y devuelve una clasificacion binaria de enfermedad cardiaca junto con probabilidades de riesgo.

Su relevancia practica no reside en la arquitectura —no hay red neuronal ni transformers implicados— sino en el empaquetado: se distribuyen conjuntamente el pipeline de preprocesado, el modelo y un explicador SHAP, lo que permite integrar predicciones y explicaciones locales en un flujo de datos clinicos tabulares con muy pocas dependencias. La licencia Apache 2.0 y el DOI de Kaggle facilitan la trazabilidad y el uso comercial, aunque el alcance del modelo esta limitado a un unico dominio (riesgo cardiaco) y a un dataset de tamano reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn) |
| Parametros totales | no disponible (no es un modelo de parametros en el sentido de redes neuronales; numero de arboles y profundidad no publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (artefactos joblib de scikit-learn) |
| Idiomas soportados | no disponible (no procesa texto libre; entradas tabulares con nombres de columnas) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (model.joblib, pipeline.joblib, explainer.joblib) |

## Arquitectura y entrenamiento

El modelo es un Random Forest Classifier de scikit-learn encapsulado en un pipeline que incluye las transformaciones de preprocesado necesarias para datos tabulares clinicos. Las entradas documentadas son edad, sexo, colesterol, frecuencia cardiaca maxima (MaxHR) y otras variables clinicas del Heart Failure Prediction Dataset. La salida es una clasificacion binaria (0 = sin enfermedad cardiaca, 1 = enfermedad cardiaca) y probabilidades de riesgo mediante `predict_proba`.

No se documenta el numero de arboles, la profundidad maxima, el criterio de division, el tamano del conjunto de entrenamiento ni si hubo validacion cruzada o ajuste de hiperparametros. Tampoco se menciona ningun proceso de RLHF, DPO ni tecnicas de calibracion probabilistica. El unico componente adicional destacable es un explicador SHAP (`explainer.joblib`) que permite obtener importancias de caracteristicas globales y explicaciones locales por paciente, lo que aporta interpretabilidad en un contexto clinico donde la caja negra no es aceptable.

## Capacidades

- Clasificacion binaria de riesgo de enfermedad cardiaca a partir de registros tabulares estructurados.
- Prediccion de probabilidad de riesgo (`predict_proba`), no solo etiqueta dura.
- Explicabilidad mediante SHAP: importancias globales de caracteristicas y explicaciones locales por instancia.
- Preprocesado integrado en el pipeline (transformacion de columnas de entrada antes de la inferencia).
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multimodales (no vision, no audio, no texto generativo).
- Sin capacidades multilingues en el sentido habitual: no procesa lenguaje natural, solo columnas tabulares.
- Sin modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Triaje preliminar de riesgo cardiaco en entornos de atencion primaria: el pipeline consume un DataFrame con variables clinicas del paciente y devuelve una probabilidad de riesgo que puede priorizar derivaciones a cardiologia, aprovechando que el preprocesado va incluido en el mismo artefacto.
- Sistemas de alerta en historia clinica electronica: integrado como servicio de inferencia por lotes sobre registros estructurados, el modelo marca pacientes con probabilidad alta para revision humana, y el explicador SHAP genera la justificacion de cada alerta.
- Investigacion epidemiologica reproducible: al estar publicado con DOI de Kaggle y licencia Apache 2.0, sirve como linea base reproducible para comparar nuevos modelos de riesgo cardiaco sobre el mismo dataset.
- Auditoria de modelos clinicos y docencia: los artefactos SHAP y las figuras de matriz de confusion y curva ROC permiten ilustrar conceptos de interpretabilidad y evaluacion en entornos formativos.
- Prototipado rapido de productos de salud digital: un equipo puede cargar `pipeline.joblib` y `model.joblib` con `joblib.load` y tener inferencia funcional en minutos, sin infraestructura de GPU ni servidores de modelos.
- Validacion de pipelines de datos clinicos: el modelo actua como prueba de humo para verificar que los esquemas de columnas (Age, Sex, Cholesterol, MaxHR, etc.) llegan correctamente transformados antes de conectar modelos mas complejos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de Heart Disease:

| Metrica | Valor |
|---|---|
| Accuracy | 0.8750 |
| ROC AUC | 0.9436 |
| F1 Score | 0.8900 |
| MCC | 0.7466 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion grafica.
- Cabe en cualquier maquina, incluidos portatiles consumer y entornos sin GPU.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integracion en servicios FastAPI o Flask, o ejecucion por lotes con pandas. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la documentacion; en la practica, la inferencia de un Random Forest sobre filas tabulares es del orden de microsegundos a milisegundos por instancia en CPU, aunque no se ha medido ni publicado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealthRiskFM | Random Forest (scikit-learn) | no aplica | Accuracy 0.875, ROC AUC 0.944 | Apache 2.0 | Hugging Face y Kaggle |
| XGBoost sobre Heart Failure Prediction | Gradient boosting | no aplica | no disponible | Apache 2.0 | libreria open source |
| Regresion logistica sobre el mismo dataset | Modelo lineal | no aplica | no disponible | open source | scikit-learn |
| Redes neuronales tabulares (TabNet, FT-Transformer) | Deep learning tabular | no aplica | no disponible | variable | repositorios open source |

La comparativa se limita a alternativas genericas de clasificacion tabular, ya que no se han encontrado modelos publicados directamente comparables en la informacion disponible.

## Limitaciones y advertencias

- El termino "foundation model" no se corresponde con la naturaleza del artefacto: es un Random Forest entrenado sobre un unico dataset de tamano reducido, no un modelo preentrenado de proposito general.
- Entrenado exclusivamente sobre el Heart Failure Prediction Dataset; la generalizacion a otras poblaciones, sistemas de salud o esquemas de variables no esta validada.
- Riesgo de sobreajuste y de sesgos derivados de la composicion demografica del dataset original, que no se documenta.
- Las metricas publicadas (Accuracy 0.875, ROC AUC 0.944) provienen de una unica particion de test sin intervalos de confianza ni validacion cruzada reportada.
- No es un dispositivo medico ni sustituye el juicio clinico; su uso en produccion sanitaria exigiria validacion regulatoria y clinica adicional.
- El pipeline asume un esquema de columnas concreto (Age, Sex, Cholesterol, MaxHR, etc.); cambios en nombres o tipos de columnas rompen la inferencia.
- La licencia Apache 2.0 permite uso comercial, pero no exime de las obligaciones regulatorias aplicables a software sanitario.
- No procesa texto libre ni imagenes; cualquier caso de uso con notas clinicas no estructuradas queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/healthriskfm
- Kaggle (publicacion original): https://www.kaggle.com/models/saitejabandaruin/healthriskfm
- DOI: https://doi.org/10.34740/kaggle/m/740117
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
