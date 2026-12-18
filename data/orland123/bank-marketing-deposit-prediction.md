# orland123/bank-marketing-deposit-prediction

## Resumen

`orland123/bank-marketing-deposit-prediction` es un clasificador binario tabular basado en Random Forest, publicado por el usuario orland123, que predice si un cliente bancario contratara un deposito a plazo tras ser contactado por telefono en una campana de marketing directo. El modelo se distribuye como artefacto `joblib` y no es un modelo de lenguaje: no procesa texto libre ni genera respuestas, sino que toma 16 variables estructuradas (perfil demografico, situacion financiera e historial de contacto) y devuelve una etiqueta 0/1 sobre la variable objetivo `deposit`.

El interes practico del artefacto es acotado pero concreto: sirve como pieza de filtrado previo en un flujo de telemarketing para priorizar que clientes merece la pena llamar. El autor reporta un Accuracy del 85,09 %, Precision del 82,05 %, Recall del 87,71 % y F1 de 84,79 % sobre un conjunto de test estratificado del 20 % de los datos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere un paquete ligero de pesos.

No hay informacion sobre el dataset de origen, el numero de filas de entrenamiento, la version de scikit-learn utilizada ni el esquema exacto de las 16 columnas de entrada, por lo que la reproducibilidad del pipeline queda limitada a lo que el autor documenta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (ensemble por bagging) |
| Parametros totales | no disponible (200 arboles; profundidad maxima 20) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (artefacto `joblib`, no cuantizable como LLM) |
| Idiomas soportados | `id` (indonesio, segun metadatos); las etiquetas y la documentacion estan en indonesio |
| Licencia | MIT |
| Formato de pesos | `joblib` (serializacion de scikit-learn) |
| Numero de entradas | 16 caracteristicas tabulares |
| Salida | clasificacion binaria (`deposit`: 1 = acepta, 0 = rechaza) |
| Hiperparametros | `n_estimators`=200, `max_depth`=20, `min_samples_split`=5, `min_samples_leaf`=1 |

## Arquitectura y entrenamiento

El modelo es un Random Forest, es decir, un ensemble de 200 arboles de decision entrenados mediante bagging con muestreo bootstrap y seleccion aleatoria de caracteristicas en cada division. No hay redes neuronales, embeddings ni capas de atencion: cada arbol particiona el espacio tabular de 16 variables y la prediccion final se obtiene por voto mayoritario de los 200 arboles. La profundidad maxima de 20 y `min_samples_split` de 5 indican un arbol moderadamente profundo que puede capturar interacciones no lineales entre variables sin llegar a memorizar el ruido del conjunto de entrenamiento.

El autor no documenta el numero de filas de entrenamiento, la composicion del dataset, el tratamiento de valores faltantes, el metodo de codificacion de variables categoricas ni si hubo busqueda sistematica de hiperparametros (grid search, random search o similar). Solo se indica que la evaluacion se hizo sobre un conjunto de test estratificado del 20 % del total y que se comparan dos configuraciones: una baseline y una optimizada. No se menciona validacion cruzada, ni calibracion de probabilidades, ni tecnicas de mitigacion de desbalanceo de clases, pese a que el propio autor reconoce que el recall se priorizo sobre la precision por razones de negocio.

## Capacidades

- Clasificacion binaria tabular: predice la probabilidad o etiqueta de contratacion de un deposito a plazo a partir de 16 variables estructuradas.
- Manejo de variables mixtas: el modelo esta pensado para combinar atributos demograficos, financieros e historial de contacto, aunque el esquema exacto no se detalla.
- Integracion en pipelines de scikit-learn: al estar serializado en `joblib`, se carga con `joblib.load` y se invoca con el metodo `predict` o `predict_proba`.
- Demo interactiva: el autor menciona una interfaz Gradio pensada para ejecutarse en Google Colab.
- No soporta generacion de texto, razonamiento en lenguaje natural, codigo, matematicas, vision, audio, tool calling ni agentes. No dispone de modo de razonamiento ni de capacidades multilingues mas alla del etiquetado en indonesio.

## Casos de uso

- Priorizacion de listas de telemarketing: el modelo puntua cada cliente antes de la campana y permite ordenar la cola de llamadas por probabilidad de aceptacion, de modo que los agentes contacten primero a los perfiles con mayor propension y reduzcan el numero de llamadas en frio.
- Segmentacion de cartera para campanas de deposito a plazo: el equipo de marketing puede agrupar a los clientes en tramos de propension (alto, medio, bajo) y asignar presupuesto de llamadas solo a los tramos superiores.
- Estimacion de retorno de campana: combinando la probabilidad predicha con el valor medio del deposito se puede calcular un ingreso esperado por lote de contactos y comparar escenarios de presupuesto.
- Analisis de sensibilidad de variables: al ser un Random Forest, se pueden extraer importancias de caracteristicas para identificar que atributos del cliente pesan mas en la decision, algo util para disenar campanas segmentadas.
- Filtro previo en un CRM: el modelo puede exponerse como endpoint interno que recibe los datos del cliente desde el CRM y devuelve una puntuacion, integrándose en el flujo de trabajo diario de los agentes.
- Docencia y prototipado de clasificacion tabular: por su licencia MIT y su formato ligero, sirve como ejemplo reproducible de pipeline de clasificacion binaria con Random Forest y evaluacion con matriz de confusion.
- Analisis de coste-beneficio de falsos negativos: dado que el autor prioriza el recall, el modelo es adecuado para escenarios donde perder un cliente interesado cuesta mas que una llamada desperdiciada, y puede usarse para cuantificar ese compromiso.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, medidos sobre un conjunto de test estratificado del 20 % del dataset. No se indica el tamano absoluto de ese conjunto ni el dataset de origen.

| Metrica | Baseline (sin tuning) | Optimizado (final) | Diferencia |
|---|---|---|---|
| Accuracy | 85,22 % | 85,09 % | -0,13 pp |
| Precision | 82,68 % | 82,05 % | -0,63 pp |
| Recall | 87,05 % | 87,71 % | +0,66 pp |
| F1-Score | 84,81 % | 84,79 % | -0,02 pp |

Matriz de confusion del modelo final:

| | Predicho NO | Predicho SI |
|---|---|---|
| Real NO | 972 (TN) | 203 (FP) |
| Real SI | 130 (FN) | 928 (TP) |

Sumando las celdas, el conjunto de test tiene 2.233 ejemplos (1.175 negativos y 1.058 positivos), lo que implica un dataset relativamente balanceado. No hay comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica. Es un modelo tabular de scikit-learn serializado en `joblib`; se ejecuta en CPU y no requiere GPU.
- Memoria RAM: no disponible de forma explicita; el repositorio ocupa 0,0 GB, por lo que el artefacto es pequeno y cabe holgadamente en cualquier equipo convencional.
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente para inferencia en lotes.
- Cabe en hardware de consumo: si, en cualquier portatil o incluso en entornos serverless de baja memoria.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio REST con FastAPI o Flask, integracion en pipelines de scikit-learn, o demo con Gradio como sugiere el autor. No aplican vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles. En un Random Forest de 200 arboles sobre 16 caracteristicas, la inferencia por muestra suele ser de orden de milisegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion disponible. Como referencia cualitativa de la categoria (clasificacion tabular binaria sobre datos de marketing bancario), alternativas habituales serian regresion logistica, Gradient Boosting (XGBoost, LightGBM) o redes neuronales tabulares, pero no hay datos de rendimiento de esas alternativas en el material proporcionado que permitan una comparacion numerica honesta.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orland123/bank-marketing-deposit-prediction | 200 arboles, profundidad 20 | no aplica | Accuracy 85,09 %, F1 84,79 % | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia critica de la variable `duration`: el propio autor advierte que la duracion de la ultima llamada es una de las caracteristicas mas influyentes, pero solo se conoce en tiempo real durante la llamada, no antes de iniciarla. Esto invalida el modelo como filtro estatico previo a la campana si `duration` forma parte de las 16 entradas.
- Ausencia de variables macroeconomicas: no incorpora tipos de interes, inflacion ni renta neta mensual real del cliente, lo que puede degradar la prediccion en contextos economicos distintos a los del entrenamiento.
- Riesgo de deriva temporal: al no documentarse la fecha de los datos de entrenamiento, no se puede evaluar si el modelo sigue siendo valido con campanas actuales.
- Reproducibilidad limitada: no se especifica el dataset de origen, el numero de filas, la version de scikit-learn ni el esquema exacto de las 16 columnas, lo que dificulta reentrenar o auditar el modelo.
- Sesgos potenciales: al tratarse de datos historicos de campanas bancarias, el modelo puede heredar sesgos demograficos presentes en la cartera de clientes del banco emisor; no se documenta ningun analisis de equidad.
- Alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de sobreconfianza en las probabilidades si no se ha calibrado el clasificador, algo que el autor no menciona.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, siempre que se conserve el aviso de copyright.
- Caveat para produccion: el modelo se publica sin tests, sin versionado de datos y con 0 descargas; antes de usarlo en un entorno real conviene reentrenarlo sobre datos propios y validar la calibracion y el umbral de decision segun el coste relativo de falsos positivos y falsos negativos.

## Enlaces

- Hugging Face: https://huggingface.co/orland123/bank-marketing-deposit-prediction
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
