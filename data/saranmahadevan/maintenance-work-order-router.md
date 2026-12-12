# saranmahadevan/maintenance-work-order-router

## Resumen

Maintenance Work Order Router es un clasificador de texto supervisado publicado en Hugging Face por el usuario saranmahadevan. No es un modelo de lenguaje neuronal de gran tamano, sino un pipeline clasico de scikit-learn que combina vectorizacion TF-IDF con regresion logistica para asignar notas breves de mantenimiento (en ingles) a uno de cinco equipos de trabajo o a una etiqueta de escalado. Su funcion es servir de enrutador de sugerencias para planificadores de mantenimiento, de modo que cada orden de trabajo llegue al equipo adecuado o se derive a revision manual.

El modelo se entrena sobre el dataset publico Maintenance Work Order Triage (karthe05/maintenance-work-order-triage-data), cuyas notas de tecnicos proceden a su vez de los corpus MaintNorm y MaintIE del grupo NLP-TLP de la University of Western Australia. La model card reporta un macro-F1 de 0,803 en el conjunto de validacion retenido y de 0,918 en un conjunto de desafio reconstruido de 48 notas, con una cobertura del 85,1% y una precision entre las notas enrutadas del 89,7%.

Es relevante ahora porque ejemplifica una alternativa ligera y auditable a los LLM para tareas de clasificacion acotada: se ejecuta en CPU, pesa practicamente nada (repositorio de 0,0 GB), se distribuye con licencia MIT y expone una politica de enrutado explicita con umbral de validacion (0,470764) que maximiza la cobertura manteniendo al menos un 90% de acuerdo entre las notas enrutadas. La contrapartida es que su alcance es muy limitado: solo ingles, solo cinco clases mas escalado y sin generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (pipeline scikit-learn) |
| Parametros totales | no disponible (modelo lineal; numero de coeficientes no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de notas breves; sin ventana definida) |
| Tipos de cuantizacion | no aplica (pesos de precision estandar de scikit-learn; sin versiones GGUF ni similares) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | artefacto joblib serializado (pipeline guardado con scikit-learn 1.9.1 y joblib 1.6.0) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de procesamiento de lenguaje natural: vectorizacion TF-IDF sobre las notas de mantenimiento seguida de una regresion logistica multinomial. No hay transformer ni mecanismo de atencion. El modelo produce una probabilidad por clase mediante `predict_proba`, cuyas columnas deben mapearse a traves de la lista `classes_` del clasificador y del campo `label_order` de `metrics.json`. El conjunto de etiquetas comprende cinco equipos de mantenimiento mas una etiqueta ESCALATE.

El entrenamiento se realizo sobre el dataset Maintenance Work Order Triage con revision `b36e43ed18ce8f346cd5179bd42cfa22b3dd7934` y semilla 42. La model card indica que la seleccion de TF-IDF frente a DistilBERT se baso en macro-F1 retenido, cobertura enrutada y acuerdo entre notas enrutadas; la comparacion con DistilBERT se hizo con una sola epoca de entrenamiento en CPU y tamano de lote 32, lo que conviene tener en cuenta al interpretar esa comparacion. No se documentan numero de tokens de entrenamiento, composicion exacta del dataset ni tecnicas de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion practica es la politica de enrutado: un umbral de validacion de 0,470764 que maximiza la cobertura sujeto a un objetivo de al menos 90% de acuerdo entre las notas enrutadas, y la regla de que toda prediccion ESCALATE se envia siempre a un planificador humano.

## Capacidades

- Clasificacion de texto corto en ingles: asigna notas de mantenimiento a uno de cinco equipos o a la etiqueta de escalado.
- Salida probabilistica por clase mediante `predict_proba`, apta para aplicar umbrales y politicas de revision.
- Enrutado con abstención: cuando no se alcanza el umbral de confianza, la nota se deriva a revision manual (ESCALATE a planificador).
- Integracion con una CLI propia (Work Order Router CLI, comando `predict` con argumento `--model`) que apunta al directorio del modelo exportado.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Triage de ordenes de trabajo en planta: cada nota escrita por un tecnico se clasifica y se sugiere el equipo responsable, reduciendo el tiempo de asignacion manual por parte del planificador.
- Derivacion a revision humana de casos dudosos: gracias al umbral de 0,470764 y a la regla de escalado, las notas con baja confianza se envian automaticamente a un planificador en lugar de asignarse a ciegas.
- Pretratamiento en pipelines de mantenimiento existentes: el modelo puede insertarse como paso previo a un CMMS o sistema de gestion de ordenes, etiquetando el ticket antes de que llegue al flujo de trabajo.
- Clasificacion por lotes en CPU: al ser un modelo lineal sin requisitos de GPU, permite procesar volumenes de notas en servidores modestos o incluso en el portatil de un planificador.
- Prototipado y linea base para equipos que evaluan modelos mayores: sirve como referencia de rendimiento (macro-F1 0,803 retenido) frente a la que comparar alternativas neuronales como DistilBERT.
- Auditoria y trazabilidad: al ser un pipeline scikit-learn con umbral y politica documentados en `routing_policy.json` y `metrics.json`, facilita explicar y reproducir por que una nota se enruto a un equipo concreto.
- Filtrado previo en sistemas de analitica de mantenimiento: clasificar las notas por equipo permite agregar metricas de carga de trabajo y detectar desequilibrios entre equipos.

## Benchmarks y rendimiento

| Clasificador | Macro-F1 retenido | Macro-F1 desafio | Cobertura retenida | Precision enrutada retenida |
|---|---:|---:|---:|---:|
| TF-IDF + regresion logistica | 0,803 | 0,918 | 85,1% | 89,7% |
| DistilBERT | 0,743 | 0,870 | 77,3% | 88,5% |

Notas: el macro-F1 se calcula sobre las predicciones crudas de clase; las columnas de cobertura y precision enrutada aplican la politica de revision. El conjunto de prueba publico contiene notas escritas por tecnicos con etiquetas de ruta asistidas por IA basadas en un reglamento; el conjunto de desafio reconstruido contiene 48 notas redactadas con etiquetas de referencia asignadas antes del scoring. Los resultados miden acuerdo con esas etiquetas de referencia, no calidad absoluta de enrutado en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y su repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna; no requiere aceleracion por GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU convencional; el cuello de botella es el proceso, no la memoria.
- Opciones de despliegue: scikit-learn 1.9.1 con joblib 1.6.0, cargando el pipeline serializado; la Work Order Router CLI con el comando `predict --model <directorio>`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo lineal sobre TF-IDF, la inferencia es de orden de milisegundos por nota en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 retenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maintenance Work Order Router (TF-IDF + LR) | no disponible (lineal) | no disponible | 0,803 | MIT | Hugging Face (joblib) |
| DistilBERT (comparacion en la model card) | no disponible en la ficha | no disponible | 0,743 | no disponible en la ficha | Hugging Face |
| Modelos de clasificacion de texto genericos (p. ej. BERT base fine-tuneado) | no disponible en la ficha | no disponible | no disponible | no disponible | Hugging Face |

La unica comparacion con datos publicados es la de DistilBERT incluida por el autor, entrenada con una sola epoca en CPU y lote de 32, por lo que la diferencia de rendimiento debe interpretarse con cautela. No se dispone de datos de otros enrutadores de ordenes de trabajo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance idiomatico restringido: solo funciona con notas en ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- Dominio muy especifico: entrenado sobre notas de mantenimiento; su uso fuera de ese dominio no esta validado.
- Sin generacion de texto ni razonamiento: no puede responder preguntas, resumir ni mantener conversaciones; solo clasifica.
- Riesgo de error en clases minoritarias o notas atipicas: el macro-F1 de 0,803 en retenido implica errores no despreciables; la politica de escalado mitiga pero no elimina el riesgo.
- Dependencia de la version de serializacion: el pipeline se guardo con scikit-learn 1.9.1 y joblib 1.6.0; cargarlo con versiones distintas puede fallar o alterar resultados.
- Las etiquetas de referencia del conjunto de prueba publico son asistidas por IA segun un reglamento, no juicio humano independiente, lo que limita la interpretacion de las metricas.
- La comparacion con DistilBERT es debil (una epoca, CPU, lote 32) y no debe tomarse como evidencia de superioridad general frente a transformers.
- Sin datos publicados sobre sesgos demograficos o linguisticos; al operar sobre texto tecnico en ingles, el riesgo de sesgo social es bajo pero no evaluado.
- Uso comercial permitido por la licencia MIT, con la obligacion habitual de conservar el aviso de copyright; conviene revisar tambien las condiciones del dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saranmahadevan/maintenance-work-order-router
- Dataset de entrenamiento: https://huggingface.co/datasets/karthe05/maintenance-work-order-triage-data
- Corpus MaintNorm y MaintIE (University of Western Australia, NLP-TLP Group): no disponible como enlace directo en la informacion proporcionada
- Resultado de busqueda web sobre Microsoft Teams: https://www.youtube.com/watch?v=5AUOnizqALQ (sin relacion con el modelo; incluido por completitud de la busqueda)
