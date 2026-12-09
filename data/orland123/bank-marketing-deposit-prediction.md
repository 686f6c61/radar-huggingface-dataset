# orland123/bank-marketing-deposit-prediction

## Resumen

`orland123/bank-marketing-deposit-prediction` es un clasificador binario tabular publicado en Hugging Face por el usuario orland123. No es un modelo de lenguaje: se trata de un `RandomForestClassifier` de scikit-learn serializado con joblib, entrenado para predecir si un cliente bancario contratara un deposito a plazo tras una llamada de telemarketing. El repositorio tiene un tamano de 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de practica o de un ejercicio academico mas que un modelo de produccion.

El modelo resuelve un problema clasico de marketing directo: priorizar la lista de contactos para que los agentes dediquen llamadas a los clientes con mayor probabilidad de conversion. Trabaja sobre 16 variables de entrada (perfil demografico, situacion financiera e historial de contacto) y devuelve una etiqueta binaria (`deposit`: 1 acepta, 0 rechaza). La model card reporta un 85.09 % de accuracy y un 87.71 % de recall sobre un conjunto de test estratificado del 20 %.

Su relevancia es limitada en el panorama de IA open source: no emplea arquitecturas neuronales, no soporta generacion de texto ni tool calling, y su utilidad esta acotada al dataset bancario concreto con el que fue entrenado. Se documenta aqui como ficha de referencia para evaluacion rapida, siguiendo el mismo formato que el resto del catalogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (ensemble de bagging, scikit-learn) |
| Parametros totales | no disponible (200 arboles; el numero de nodos y hojas no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no se documenta poda ni cuantizacion; el artefacto se distribuye como joblib) |
| Idiomas soportados | id (indonesio, segun metadato `language: id`) |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn) |

Hiperparametros declarados en la model card: `max_depth=20`, `min_samples_split=5`, `min_samples_leaf=1`, `n_estimators=200`. Entrada de 16 caracteristicas; salida binaria `deposit`.

## Arquitectura y entrenamiento

El modelo es un Random Forest, es decir, un ensemble de 200 arboles de decision entrenados con bagging (muestreo bootstrap de filas y seleccion aleatoria de subconjuntos de caracteristicas en cada split). No hay fases de preentrenamiento, ajuste fino supervisado con RLHF ni DPO: el entrenamiento consiste en un ajuste supervisado clasico sobre un dataset tabular de marketing bancario, presumiblemente el UCI Bank Marketing Dataset, aunque la model card no cita la fuente exacta ni el numero de filas de entrenamiento.

La model card describe un proceso de busqueda de hiperparametros (los valores listados como "hyperparameter terbaik") y una evaluacion sobre un test estratificado del 20 %. No se documenta ninguna innovacion tecnica: no hay calibracion de probabilidades, no se menciona tratamiento de desbalanceo de clases (SMOTE, class weights) ni validacion cruzada. La unica decision de diseno destacable es la eleccion del umbral de decision orientada a maximizar recall, justificada en la model card por el coste asimetrico del negocio (perder un cliente potencial cuesta mas que una llamada telefonica).

## Capacidades

- Clasificacion binaria tabular: predice aceptacion o rechazo de un deposito a plazo a partir de 16 caracteristicas.
- Inferencia por lotes: al ser un modelo scikit-learn serializado, puede aplicarse sobre DataFrames completos con `predict` o `predict_proba`.
- Puntuacion de propension: `predict_proba` permite ordenar clientes por probabilidad estimada, util para priorizar listas de contacto.
- Integracion con pipelines de scikit-learn: compatible con `Pipeline`, `ColumnTransformer` y validacion cruzada si se reentrena.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; los datos de entrada son tabulares, no texto libre.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Priorizacion de listas de telemarketing: el modelo puntua cada cliente con `predict_proba` y el equipo comercial llama primero a los de mayor probabilidad, reduciendo el numero de llamadas necesarias para alcanzar el mismo volumen de contrataciones.
- Segmentacion de campanas de depositos: agrupar la base de clientes en deciles de propension para disenar acciones diferenciadas (oferta estandar, oferta con incentivo, exclusion).
- Estimacion de retorno de campana: combinando la probabilidad predicha con el valor medio del deposito y el coste por llamada, se puede calcular el valor esperado de una campana antes de lanzarla.
- Analisis de sensibilidad de variables: al ser un Random Forest, permite extraer `feature_importances_` para identificar que variables (por ejemplo, `duration`, `contact`, `poutcome`) explican mejor la conversion.
- Filtro previo en un CRM bancario: integrar el modelo como microservicio que recibe un registro de cliente y devuelve la probabilidad, consumido desde la herramienta de gestion de leads.
- Docencia y prototipado: sirve como ejemplo reproducible de pipeline tabular completo (entrenamiento, tuning, evaluacion con matriz de confusion) para cursos de machine learning aplicado.
- Baseline para comparar modelos mas complejos: al tener metricas publicadas y un artefacto joblib ligero, sirve como referencia contra la que medir Gradient Boosting, XGBoost o redes tabulares.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test estratificado (20 % del dataset base):

| Metrica | Baseline (sin tuning) | Optimizado (final) | Diferencia |
|---|---|---|---|
| Accuracy | 85.22 % | 85.09 % | -0.13 pp |
| Precision | 82.68 % | 82.05 % | -0.63 pp |
| Recall | 87.05 % | 87.71 % | +0.66 pp |
| F1-Score | 84.81 % | 84.79 % | -0.02 pp |

Matriz de confusion del modelo final: TN = 972, FP = 203, FN = 130, TP = 928 (total 2.233 registros de test).

No se han publicado comparaciones con otros modelos (XGBoost, LightGBM, regresion logistica) ni resultados en un conjunto de validacion externo en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU. Un Random Forest de 200 arboles con `max_depth=20` se ejecuta en CPU; el artefacto joblib ocupa del orden de megabytes (el repo figura como 0.0 GB redondeado).
- GPU recomendadas: ninguna. Cualquier CPU moderna (x86-64 o ARM) es suficiente para inferencia por lotes.
- Cabe en cualquier portatil consumer; no hay requisito de GPU dedicada.
- Opciones de despliegue: script Python con `joblib.load` y scikit-learn; servicio REST con FastAPI o Flask; integracion en notebooks (la model card menciona una demo con Gradio en Google Colab); no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Para un Random Forest de este tamano se espera inferencia en el orden de microsegundos a milisegundos por fila en CPU, pero no se ha medido ni publicado.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con alternativas. Como referencia cualitativa, la categoria de clasificacion tabular binaria sobre marketing bancario suele resolverse con:

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Random Forest) | 200 arboles | no aplica | Accuracy 85.09 %, F1 84.79 % | MIT | Hugging Face (joblib) |
| XGBoost / LightGBM sobre el mismo dataset | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 / MIT | librerias estandar |
| Regresion logistica baseline | no disponible | no aplica | no disponible en esta ficha | BSD | scikit-learn |

No se han encontrado en la informacion proporcionada modelos comparables publicados en Hugging Face con metricas verificables sobre el mismo dataset.

## Limitaciones y advertencias

- Dependencia critica de `duration`: la duracion de la ultima llamada solo se conoce durante o despues de la llamada, no antes. Usar esta variable como predictor invalida el modelo para priorizacion previa al contacto, que es precisamente el caso de uso declarado.
- Ausencia de variables macroeconomicas: no incorpora tipos de interes, inflacion ni renta neta real, lo que reduce su validez fuera del periodo de entrenamiento.
- Riesgo de deriva (drift): un modelo tabular entrenado sobre datos historicos de campanas pierde rendimiento si cambian las condiciones de mercado o las politicas comerciales.
- Sin validacion externa ni validacion temporal: las metricas proceden de un unico split estratificado; no se documenta validacion cruzada ni test out-of-time.
- Desbalanceo de clases no documentado: no se indica si se aplicaron pesos o remuestreo, lo que dificulta reproducir el resultado.
- Sesgos: no se evalua equidad por genero, edad u origen; un modelo de propension puede amplificar sesgos historicos de las campanas previas.
- Alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones sobreconfiadas fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el autor no ofrece garantias ni soporte.
- Caveat de produccion: es un artefacto de practica con 0 descargas y sin mantenimiento; antes de usarlo en un entorno real habria que reentrenar con datos propios, eliminar `duration` del conjunto de features y anadir monitorizacion de deriva.
- Idioma: el metadato declara indonesio, pero al ser datos tabulares el idioma no afecta a la inferencia; afecta solo a la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orland123/bank-marketing-deposit-prediction
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
