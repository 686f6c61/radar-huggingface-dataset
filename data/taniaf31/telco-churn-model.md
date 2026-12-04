# taniaf31/telco-churn-model

## Resumen

El modelo `taniaf31/telco-churn-model` es un clasificador tabular de scikit-learn orientado a la prediccion de abandono (churn) de clientes en operadores de telecomunicaciones. Lo desarrolla el autor identificado como taniaf31 en el contexto del programa EDSB 2026 (Group 16) y se publica como un pipeline serializado en `model.joblib` que combina preprocesamiento y un modelo de gradient boosting. Su salida es una probabilidad de churn por cliente que alimenta una lista de retencion ordenada por probabilidad multiplicada por el CLTV (customer lifetime value).

No es un modelo de lenguaje: es un artefacto de machine learning tabular clasico, empaquetado con `scikit-learn` 1.9.1 y `joblib`, y pensado para integrarse en un flujo de retencion con revision humana. El modelo se entrena sobre la muestra sintetica de churn de IBM (7.043 clientes en cinco tablas, unidas en una fila por cliente) y se evalua sobre un conjunto de test de 1.318 clientes.

Es relevante como ejemplo de ficha reproducible y honesta: incluye registro de decisiones, exclusion de variables con fuga de informacion (columnas registradas con o despues del resultado) y advertencias explicitas sobre el caracter sintetico de los datos y la ausencia de datos de campana. Su utilidad practica es limitada fuera del dataset de IBM, pero sirve como plantilla de referencia para modelos de propension en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: preprocesamiento + gradient boosting |
| Parametros totales | no disponible (modelo de arboles; no se publica numero de estimadores ni profundidad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entradas por fila de cliente) |
| Tipos de cuantizacion | no disponible (no aplica a gradient boosting sobre tablas) |
| Idiomas soportados | no disponible (los datos de entrada son categoricos y numericos, no texto libre) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | `model.joblib` (pickle de scikit-learn), mas `config.json`, `predict.py`, `gradio_app.py`, `requirements.txt` |

## Arquitectura y entrenamiento

El modelo es un pipeline de `scikit-learn` que encadena el preprocesamiento de las variables tabulares con un clasificador de gradient boosting. Se compararon seis modelos ajustados mediante validacion cruzada de 5 pliegues sobre el conjunto de entrenamiento; el gradient boosting obtuvo el mejor ROC-AUC (0,937), seguido de random forest (0,930). La seleccion final se justifica por el mejor ROC-AUC cruzado y por las probabilidades mejor calibradas (menor Brier score), aspecto critico porque la lista de retencion ordena por probabilidad × CLTV.

Los datos de entrenamiento proceden de la muestra publica de churn de IBM (7.043 clientes en cinco tablas), unida en una fila por cliente. La poblacion se restringe a clientes con estado Churned o Stayed (6.589), excluyendo a los recien incorporados porque aun no han tenido ocasion de abandonar. Se excluyen como entradas las columnas registradas con o despues del resultado (Customer Status, Churn Category, Churn Reason, Churn Score, Satisfaction Score, CLTV) y los totales acumulados, para evitar fuga de informacion. La particion es 80/20 estratificada y el conjunto de test se uso una sola vez, para el modelo elegido.

El umbral de decision se fija en 0,35, el valor con mayor F1 en validacion cruzada de 5 pliegues sobre entrenamiento. El entorno de entrenamiento esta fijado: Python 3.13.18, scikit-learn 1.9.1, pandas 3.1.2, numpy 2.5.5, con commit de entrenamiento `2a2c84e` y empaquetado el 2026-12-01.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de que un cliente actual abandone el siguiente trimestre.
- Puntuacion por cliente a partir de entradas como tipo de contrato, tipo de internet, antiguedad en meses y cargo mensual.
- Relleno de entradas ausentes con el valor mas frecuente (categoricas) o la mediana (numericas) del conjunto de entrenamiento.
- Ordenacion de una lista de retencion por probabilidad × CLTV mediante el metodo `decide`, que acepta el CLTV como argumento.
- Reglas de segmentacion y umbral configurables en `config.json`.
- Interfaz Gradio incluida (`gradio_app.py`) para puntuar clientes manualmente.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un modelo tabular puro.
- No tiene capacidades multilingues en el sentido de NLP; opera sobre valores categoricos y numericos definidos en `config.json`.

## Casos de uso

- Priorizacion de cartera de retencion: el equipo de retencion introduce los clientes actuales y el modelo devuelve una lista ordenada por probabilidad × CLTV, de modo que con capacidad limitada se contacta primero a los de mayor valor en riesgo. El modelo esta disenado explicitamente para este flujo.
- Segmentacion de campanas de fidelizacion: usando las probabilidades como puntuacion, se agrupan clientes en tramos de riesgo y se asignan acciones distintas (llamada, descuento, revision de contrato) segun el tramo y el CLTV.
- Analisis de cohortes por tipo de contrato: el modelo permite comparar el riesgo asociado a contratos mes a mes frente a contratos de dos anos, siempre como asociacion y no como causalidad, para orientar hipotesis de negocio.
- Simulacion de escenarios de pricing: variando el cargo mensual en la entrada se observa el desplazamiento de la probabilidad estimada, util para evaluar el efecto aparente de cambios de tarifa antes de disenar un test con grupo de control.
- Prototipado rapido de un sistema de propension: al incluir `predict.py`, `config.json` y una app Gradio, sirve como base para montar una demo interna de scoring de churn en pocas horas.
- Docencia y referencia metodologica: el registro de decisiones, la exclusion de variables con fuga y la comparacion de seis modelos con validacion cruzada lo convierten en un ejemplo didactico de pipeline tabular bien documentado.
- Integracion en un CRM como senal auxiliar: la salida puede incorporarse como columna de riesgo en el CRM, siempre con revision humana de cada contacto, tal como exige el uso previsto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (1.318 clientes):

| Metrica | Valor |
|---|---|
| ROC-AUC (test) | 0,935 |
| PR-AUC (average precision) | 0,878 |
| Brier score | 0,089 |
| Recall a umbral 0,35 | 0,789 |
| Precision a umbral 0,35 | 0,730 |
| ROC-AUC sin clientes con menos de 4 meses | 0,898 |
| ROC-AUC en validacion cruzada (5 pliegues, entrenamiento) | 0,937 |
| ROC-AUC de random forest en validacion cruzada | 0,930 |

## Requisitos de hardware

- VRAM: no aplica; es un modelo de gradient boosting sobre tablas que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el `model.joblib` es de tamano reducido (no se publica el peso exacto).
- Despliegue: carga directa con `joblib` desde `predict.py`, o mediante la app Gradio incluida; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (arboles de decision sobre unas pocas decenas de variables) se espera inferencia en milisegundos por cliente en CPU, aunque no se publican mediciones.
- Dependencias fijadas: Python 3.13.18, scikit-learn 1.9.1, pandas 3.1.2, numpy 2.5.5; conviene respetar las versiones para evitar incompatibilidades de pickle.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| telco-churn-model (este) | Gradient boosting (scikit-learn) | IBM Telco sample (sintetico) | 0,935 (test) | other | Hugging Face, 0 descargas |
| Random forest (interno, mismo estudio) | Random forest | IBM Telco sample | 0,930 (CV) | no aplica | No publicado como artefacto |
| Otros seis modelos ajustados en el estudio | Diversos | IBM Telco sample | Inferiores al gradient boosting en CV | no aplica | No publicados |
| Modelos tabulares preentrenados (p. ej. familia TabPFN) | Transformer tabular preentrenado | Variable | no disponible | no disponible | no disponible |

No se dispone de comparaciones con modelos externos publicados en la informacion proporcionada; la unica comparativa documentada es interna al estudio (seis modelos ajustados con 5-fold CV).

## Limitaciones y advertencias

- Los datos son una muestra sintetica de IBM: los resultados describen ese dataset, no un operador real. No deben extrapolarse a produccion sin reentrenamiento con datos propios.
- Los clientes con menos de 4 meses son todos churners por construccion de la poblacion, de modo que parte del ROC-AUC de test (0,935) procede de ese grupo; sin ellos, el ROC-AUC baja a 0,898.
- No se han comparado los errores entre grupos de clientes (por ejemplo, por edad), por lo que se desconoce si hay disparidades de rendimiento.
- No hay datos de campana: el modelo indica quien esta en riesgo, no quien responderia a una oferta. Cualquier afirmacion causal (por ejemplo, que ofrecer un contrato de dos anos evita el churn) requiere un test con grupo de control.
- Uso excluido: decisiones automaticas sobre un cliente sin revision humana (cortar un servicio, cambiar un precio). El modelo solo ordena la lista; cada contacto lo decide y ejecuta una persona.
- Uso excluido: clientes incorporados en el ultimo trimestre, que no estaban en la poblacion de entrenamiento.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial no esta garantizado y debe consultarse con el autor.
- `model.joblib` es un pickle: cargarlo ejecuta codigo almacenado en el. Cargarlo solo desde este repositorio; el autor senala `skops` como siguiente paso para un formato que no ejecute codigo al cargar.
- El umbral de 0,35 esta optimizado para F1 en validacion cruzada; si el coste de un falso positivo y un falso negativo difiere, conviene recalibrarlo.
- El modelo no maneja texto libre ni idiomas; las entradas deben respetar los valores permitidos en `config.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taniaf31/telco-churn-model
- Dataset de referencia (IBM Telco customer churn sample): no se proporciona enlace directo en la informacion disponible
- Repositorio del proyecto o paper: no disponible
- Demo Gradio: no disponible como URL publica (la app se ejecuta localmente con `python gradio_app.py`)
