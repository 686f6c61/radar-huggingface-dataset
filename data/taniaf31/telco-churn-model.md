# taniaf31/telco-churn-model

## Resumen

`taniaf31/telco-churn-model` es un modelo de clasificación tabular publicado en Hugging Face por el usuario `taniaf31` (trabajo academico del grupo 16 de EDSB 2026) que estima la probabilidad de baja (churn) de un cliente de operador de telecomunicaciones en el siguiente trimestre. No es un modelo de lenguaje: es un pipeline de scikit-learn que combina preprocesamiento y un clasificador de gradient boosting, serializado en un fichero `model.joblib`.

El modelo se entrena sobre la muestra publica de churn de IBM Telco (7.043 clientes en cinco tablas, unidos en una fila por cliente), restringida a 6.589 clientes con estado "Churned" o "Stayed". Su salida se disena para alimentar una lista de retencion ordenada por probabilidad de churn multiplicada por CLTV, de modo que un equipo humano con capacidad limitada contacte primero a los clientes mas relevantes.

Su relevancia es practica y acotada: sirve como ejemplo reproducible de un flujo completo de modelado tabular (seleccion de variables, validacion cruzada, calibracion, umbral de decision y empaquetado con script de inferencia y app Gradio), no como un modelo listo para produccion en un operador real, ya que los datos son sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre features tabulares (pipeline de scikit-learn: preprocesamiento + clasificador) |
| Parametros totales | no disponible (no se reporta el numero de arboles, profundidad ni numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; se distribuye como `model.joblib` en precision nativa de scikit-learn) |
| Idiomas soportados | no disponible (las features son categoricas y numericas, no texto libre) |
| Licencia | other |
| Formato de pesos | `model.joblib` (pickle de scikit-learn) + `config.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de gradient boosting encapsulado en un pipeline de scikit-learn que incluye el preprocesamiento de las variables de entrada. El autor comparo seis modelos tuneados mediante validacion cruzada de 5 folds sobre el conjunto de entrenamiento; el gradient boosting obtuvo el mejor ROC-AUC (0,937), seguido de random forest (0,930). Se eligio tambien por tener las probabilidades mejor calibradas (menor Brier score), un criterio relevante porque la lista final se ordena por probabilidad × CLTV.

Los datos provienen de la muestra de IBM Telco customer churn: 7.043 clientes en cinco tablas unidas en una fila por cliente. La poblacion de entrenamiento se limita a 6.589 clientes con estado "Churned" o "Stayed", excluyendo a los clientes nuevos ("Joined") porque aun no han tenido oportunidad de causar baja. Se excluyeron las columnas registradas en el momento del resultado o despues (Customer Status, Churn Category, Churn Reason, Churn Score, Satisfaction Score, CLTV) y los totales acumulados. La particion fue 80 % entrenamiento y 20 % test, estratificada, y el conjunto de test se uso una sola vez para el modelo final. El umbral de decision (0,35) corresponde al mayor F1 en validacion cruzada de 5 folds sobre entrenamiento. No se reporta el numero de arboles, la profundidad maxima ni la tasa de aprendizaje.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de churn de un cliente a partir de variables contractuales, de servicio y de consumo.
- Ranking de clientes: la probabilidad se combina con CLTV para ordenar la lista de retencion.
- Decision con umbral configurable: el pipeline expone `model.decide(..., cltv=...)` y aplica el umbral de 0,35 definido en `config.json`.
- Relleno de valores ausentes: las entradas no proporcionadas toman el valor mas frecuente (categoricas) o la mediana (numericas) del conjunto de entrenamiento.
- Reglas de segmentacion: `config.json` incluye entradas permitidas, umbral y reglas de segmento.
- Interfaz de demostracion: incluye `gradio_app.py` para probar el modelo desde una UI Gradio.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Priorizacion de listas de retencion: el modelo ordena a los clientes actuales por probabilidad de churn × CLTV para que un equipo con capacidad limitada contacte primero a los casos de mayor valor esperado; el autor indica explicitamente que cada contacto lo decide y realiza una persona.
- Segmentacion de cartera por riesgo: usar las probabilidades para dividir la base en tramos (alto, medio, bajo riesgo) y asignar campanas diferenciadas por tramo.
- Analisis de sensibilidad de variables contractuales: evaluar como cambia la probabilidad estimada al variar variables como tipo de contrato, tipo de internet o antiguedad, para orientar hipotesis de campana (sin interpretacion causal).
- Integracion en un flujo de scoring batch: cargar `model.joblib` con `predict.py` y puntuar un fichero de clientes para generar la lista diaria o semanal de retencion.
- Prototipo de aplicacion interna: desplegar `gradio_app.py` para que el equipo de negocio pruebe escenarios con clientes individuales antes de construir un sistema completo.
- Docencia y reproduccion de un flujo tabular: el repositorio incluye pipeline, config, script de inferencia, requisitos con version fijada de scikit-learn y registro de decision, lo que lo hace util como referencia metodologica.
- Evaluacion de calibracion en problemas de retencion: el Brier score reportado (0,089) permite comparar con otros enfoques cuando el uso final requiere probabilidades bien calibradas y no solo ranking.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test (1.318 clientes):

| Metrica | Valor |
|---|---|
| ROC-AUC | 0,935 |
| PR-AUC (average precision) | 0,878 |
| Brier score | 0,089 |
| Recall / precision con umbral 0,35 | 0,789 / 0,730 |
| ROC-AUC sin clientes con menos de 4 meses | 0,898 |

Comparacion interna durante la seleccion (validacion cruzada de 5 folds sobre entrenamiento):

| Modelo | ROC-AUC (CV) |
|---|---|
| Gradient boosting (elegido) | 0,937 |
| Random forest | 0,930 |
| Otros cuatro modelos tuneados | no disponible |

## Requisitos de hardware

- Inferencia en CPU: el modelo es un pipeline de gradient boosting de scikit-learn sobre datos tabulares; no requiere GPU.
- VRAM: no aplica (0 GB de VRAM necesarios).
- GPU recomendadas: no aplica; no hay soporte ni beneficio documentado de aceleracion por GPU.
- Cabe en cualquier equipo: portatil convencional o contenedor pequeno; el repositorio ocupa 0,0 GB segun Hugging Face.
- Despliegue: carga directa con `predict.py` (`ChurnModel`) o mediante `gradio_app.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias fijadas: Python 3.13.18, scikit-learn 1.9.1, pandas 3.1.2, numpy 2.5.5.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. La unica comparacion interna es la seleccion entre seis modelos tuneados sobre el mismo conjunto (gradient boosting 0,937 de ROC-AUC en CV frente a random forest 0,930). Como referencia de categoria, el modelo compite con clasificadores tabulares genericos (gradient boosting, random forest, regresion logistica) entrenados sobre el mismo dataset de IBM Telco, pero no hay datos publicados de esos alternativas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `taniaf31/telco-churn-model` | no disponible | no aplica | ROC-AUC test 0,935 | other | Hugging Face |
| Random forest (mismo estudio) | no disponible | no aplica | ROC-AUC CV 0,930 | no disponible | no disponible |
| Otros modelos tuneados (mismo estudio) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Datos sinteticos: el dataset de IBM Telco es una muestra sintetica; los resultados describen ese dataset y no el comportamiento de un operador real.
- Sesgo de poblacion en clientes nuevos: los clientes con menos de 4 meses son todos churners por construccion de la poblacion, de modo que parte del ROC-AUC de test (0,935) proviene de ese grupo; sin el, el ROC-AUC baja a 0,898. El modelo no debe aplicarse a clientes que se unieron en el ultimo trimestre.
- Sin evaluacion de equidad: no se han comparado errores entre grupos de clientes (por ejemplo, por edad).
- Sin datos de campana: el modelo indica quien esta en riesgo, no quien responderia a una oferta.
- Sin inferencia causal: las asociaciones estimadas no prueban que una accion (por ejemplo, ofrecer un contrato de dos anos) evite la baja; eso requiere un test con grupo de control.
- Uso excluido por el autor: decisiones automatizadas sobre un cliente sin revision humana (cortar un servicio, cambiar un precio).
- Licencia "other": no se detallan los terminos; hay que revisar el repositorio antes de cualquier uso comercial.
- Riesgo de seguridad en la carga: `model.joblib` es un fichero pickle y cargarlo ejecuta codigo almacenado en el; debe cargarse solo desde este repositorio. El autor senala skops como siguiente paso.
- Umbral dependiente del dataset: el umbral 0,35 se optimizo para F1 en validacion cruzada sobre estos datos; en otro contexto habria que recalibrarlo.
- Versionado estricto: scikit-learn esta fijado a la version de entrenamiento (1.9.1); cargar el pickle con otra version puede fallar o degradar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taniaf31/telco-churn-model
- Ficheros del repositorio (`model.joblib`, `config.json`, `predict.py`, `gradio_app.py`, `requirements.txt`): https://huggingface.co/taniaf31/telco-churn-model/tree/main
- Dataset de referencia (IBM Telco customer churn): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
