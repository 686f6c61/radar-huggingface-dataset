# santakhattri/tourism-package-prediction-model

## Resumen

El modelo "tourism-package-prediction-model" es un clasificador tabular binario publicado en Hugging Face por el usuario santakhattri. Su funcion es predecir si un cliente contratara el paquete de turismo de bienestar ("Wellness Tourism Package"), un problema tipico de propension de compra en el sector turistico. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un pipeline de scikit-learn basado en gradient boosting, serializado con joblib.

El modelo se entrena sobre datos tabulares de clientes (3208 registros de entrenamiento) y se evalua sobre 803 clientes no vistos, con un umbral de decision ajustado a 0,48. Alcanza un ROC-AUC de 0,939 y un F1 de 0,788 en el conjunto de test, lo que indica una capacidad discriminativa razonable para un problema de clasificacion desbalanceado.

Su relevancia es acotada: no compite con modelos fundacionales ni ofrece generacion de texto, razonamiento o capacidades multimodales. Es una pieza de analitica predictiva orientada a un caso de negocio concreto (marketing turistico) y su utilidad depende de que las variables de entrada coincidan con las del dataset original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (scikit-learn, pipeline serializado) |
| Parametros totales | no disponible (modelo de arboles, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica a scikit-learn/joblib) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | no disponible |
| Formato de pesos | joblib (`best_tourism_model_v1.joblib`) y JSON de metadatos (`model_metadata.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de gradient boosting implementado con scikit-learn, con hiperparametros `learning_rate=0.1`, `max_depth=5` y `max_iter=400`. Se serializa como pipeline completo en formato joblib, lo que incluye el preprocesamiento y el estimador final. El umbral de decision se fija en 0,48 en lugar de 0,5, probablemente para equilibrar precision y recall en un problema con clases desbalanceadas.

El entrenamiento utiliza 3208 clientes y la evaluacion se realiza sobre 803 clientes no vistos. La model card no detalla la composicion del dataset, el numero de variables de entrada, el tratamiento de valores faltantes ni si hubo tecnicas de remuestreo o validacion cruzada. Tampoco se documenta ninguna innovacion tecnica mas alla del ajuste de hiperparametros y del umbral.

## Capacidades

- Clasificacion binaria tabular: predice la probabilidad de compra del Wellness Tourism Package a partir de las variables de entrada definidas en `model_metadata.json`.
- Salida de probabilidad calibrada implicitamente: al fijar un umbral de 0,48, permite ajustar la decision segun el coste relativo de falsos positivos y falsos negativos.
- Integracion sencilla en Python: al ser un pipeline de scikit-learn cargable con joblib, se puede invocar desde scripts, APIs o notebooks sin infraestructura especial.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural, solo variables tabulares.
- No dispone de modo thinking ni capacidades especiales de inferencia.

## Casos de uso

- Priorizacion de campanas de marketing turistico: el modelo puntua a cada cliente con una probabilidad de compra, lo que permite ordenar la lista de contactos y concentrar el esfuerzo comercial en los clientes con mayor propension.
- Segmentacion de cartera de clientes: usando la probabilidad predicha se pueden definir segmentos (alta, media y baja propension) para disenar acciones diferenciadas de fidelizacion o reactivacion.
- Optimizacion de coste por adquisicion: al ajustar el umbral de decision, el equipo de marketing puede calibrar cuantos clientes contactar segun el presupuesto disponible y el coste de cada contacto.
- Scoring en tiempo real dentro de un CRM: el pipeline joblib es ligero y puede desplegarse detras de un endpoint HTTP para puntuar clientes en el momento en que se actualiza su ficha.
- Analisis de sensibilidad de variables: al ser un modelo de arboles, permite extraer importancia de caracteristicas (si el pipeline la expone) para entender que factores pesan mas en la decision de compra.
- Validacion de hipotesis de negocio: antes de lanzar un paquete turistico nuevo, el modelo sirve como referencia para estimar la demanda potencial sobre una base de clientes historicos.
- Filtrado previo en experimentos A/B: el modelo puede usarse para seleccionar la poblacion de un test de marketing, reduciendo el tamano de muestra necesario al enriquecer el grupo con clientes de alta propension.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (803 clientes no vistos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,919 |
| Precision | 0,796 |
| Recall | 0,781 |
| F1 | 0,788 |
| ROC-AUC | 0,939 |
| PR-AUC | 0,855 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; scikit-learn no aprovecha GPU para este estimador.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el pipeline joblib es de tamano reducido.
- Opciones de despliegue: script Python con joblib, API REST (FastAPI, Flask), integracion en notebooks o dentro de un pipeline de datos (Airflow, Prefect).
- Latencia y throughput: no disponibles en la informacion proporcionada; para un gradient boosting de 400 iteraciones y profundidad 5, la inferencia por registro suele ser de milisegundos en CPU, pero no se aporta medicion oficial.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificacion tabular de propension de compra) ni resultados frente a alternativas como XGBoost, LightGBM o regresion logistica.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor; la ausencia de licencia explicita es un riesgo legal para produccion.
- Sesgos desconocidos: no se documenta la composicion del dataset ni si hay variables sensibles (edad, genero, region) que puedan introducir sesgo en las predicciones.
- Riesgo de alucinacion no aplica (no genera texto), pero si de sobreajuste a la distribucion del dataset original: el rendimiento puede degradarse con clientes de otras campanas o mercados.
- Dependencia de las columnas de entrada: el modelo espera exactamente las variables descritas en `model_metadata.json`; cualquier cambio en el esquema de datos invalida el pipeline.
- Sin soporte multilingue ni de texto libre: no puede procesar notas, correos ni resenas de clientes.
- Umbral de decision fijado en 0,48: si el coste de falsos positivos y falsos negativos cambia, hay que recalibrar el umbral.
- Sin informacion sobre validacion temporal: no se sabe si el test set es aleatorio o temporal, lo que afecta a la estimacion de rendimiento en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/santakhattri/tourism-package-prediction-model
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
