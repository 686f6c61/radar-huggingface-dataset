# Tabloop/tabiclv2-replication-stage1-500k

## Resumen

TabICLv2 replication, stage 1, 500K steps es un modelo fundacional para clasificacion de datos tabulares desarrollado por Tabloop. Se trata de una replicacion desde cero del modelo TabICLv2 (del equipo Soda en Inria), entrenada unicamente a traves de la primera etapa de la receta original: 500.000 pasos sobre tablas sinteticas generadas con el prior de TabICLv2. El modelo emplea la arquitectura original de TabICLv2, compuesta por modulos de codificacion por columnas, por filas y una etapa de in-context learning (ICL) de 12 bloques, con un total de 27,6 millones de parametros.

El modelo resuelve el problema de clasificacion tabular mediante in-context learning: dado un conjunto de entrenamiento (X_train, y_train) y un conjunto de test, predice las probabilidades de clase sin necesidad de reentrenamiento especifico por tarea. Esto lo hace relevante para pipelines donde se necesita un clasificador tabular generalista que funcione con pocas filas de contexto y sin ajuste fino.

Este checkpoint es el baseline "untied" de un estudio comparativo sobre arquitecturas con bloques repetidos (looped). Su contraparte looped, con 4 bloques atados repetidos 3 veces y 10,4M de parametros, alcanza resultados practicamente identicos, lo que sugiere que la compresion via atado de pesos no degrada el rendimiento en esta etapa. El modelo oficial completo de TabICLv2 obtiene puntuaciones superiores porque incluye todas las etapas de entrenamiento, mientras que este checkpoint solo cubre la primera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificacion por columnas, por filas y etapa ICL de 12 bloques (TabICLv2) |
| Parametros totales | 27,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.ckpt` (state_dict de PyTorch con config y curr_step) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno original de TabICLv2: un modulo de codificacion por columnas que procesa cada caracteristica de forma independiente, un modulo de codificacion por filas que captura interacciones entre instancias, y una etapa de in-context learning compuesta por 12 bloques transformer que reciben el conjunto de entrenamiento como contexto y generan predicciones para las filas de test. El checkpoint contiene 27,6M de parametros en su version "untied" (sin atado de pesos entre bloques).

El entrenamiento cubre exclusivamente la etapa 1 de la receta: 500.000 pasos con schedule coseno, sobre tablas sinteticas generadas a partir del prior de TabICLv2. El coste computacional reportado es de 36,4 TFLOP por paso, lo que suma 18,2 EFLOP totales. Se uso una unica semilla. No se mencionan etapas de RLHF, DPO ni ajuste supervisado adicional; el modelo se entrena puramente como clasificador in-context sobre datos sinteticos. El repositorio incluye 100 checkpoints intermedios cada 5.000 pasos (106 MB cada uno) y el checkpoint final (110 MB), todos con el estado del optimizador eliminado.

## Capacidades

- Clasificacion tabular mediante in-context learning: recibe X_train, y_train y X_test, y devuelve probabilidades por clase sin reentrenamiento.
- Prediccion de probabilidades (`predict_proba`) y etiquetas de clase sobre conjuntos tabulares arbitrarios.
- Funcionamiento con conjuntos de contexto de tamano variable, sin ajuste de hiperparametros por tarea.
- Compatibilidad directa con la API `TabICLClassifier` de la libreria `tabicl` (version 2.1.1 o superior).
- Carga de cualquier checkpoint intermedio del entrenamiento mediante el parametro `ckpt`.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de agente.

## Casos de uso

- Clasificacion rapida en ciencia de datos exploratoria: cargar el modelo con `load_classifier()`, ajustar sobre un split pequeno y obtener probabilidades en segundos, util para prototipado sin entrenar modelos supervisados por tarea.
- Benchmarking de modelos tabulares: servir como baseline de referencia para comparar tecnicas de atado de pesos, destilacion o arquitecturas alternativas sobre el mismo prior sintetico.
- Clasificacion en entornos con datos limitados: al operar por in-context learning, puede clasificar con pocas filas de contexto, adecuado para dominios donde no hay suficientes datos para entrenar un modelo supervisado.
- Investigacion sobre in-context learning tabular: los 100 checkpoints intermedios permiten estudiar la evolucion del rendimiento a lo largo del entrenamiento y analizar curvas de aprendizaje.
- Integracion en pipelines de scikit-learn: al exponer `fit` y `predict_proba`, se puede insertar en `Pipeline` y `GridSearchCV` existentes sin cambios de codigo.
- Reproduccion de experimentos: la version fijada de `tabicl==2.1.1` permite reproducir exactamente los numeros reportados, util para validacion de resultados en publicaciones.
- Evaluacion comparativa de arquitecturas looped frente a untied: el checkpoint sirve como control en estudios que miden el impacto del atado de pesos en modelos tabulares fundacionales.

## Benchmarks y rendimiento

| Evaluacion (checkpoint 500K) | Este modelo | Modelo looped (4 bloques atados x3, 10,4M) |
|---|---|---|
| TabArena, protocolo completo (38 datasets de clasificacion, 594 splits), Elo | 1395 (IC 95% +57 / −64) | 1411 |
| TabArena-Lite Elo, 38 tareas de clasificacion | 1388 (IC 95% +78 / −74) | 1384 |
| TALENT, 200 datasets de clasificacion, accuracy media en test | 0,8392 (AUC 0,8996, log loss 0,3777) | 0,8410 |
| Slice held-out del prior sintetico, log loss (nats por etiqueta) | 0,4588 | 0,4583 |

El modelo oficial TabICLv2 completo alcanza TabArena-Lite Elo de 1551, superior a este checkpoint porque incluye todas las etapas de entrenamiento. En el demo de breast-cancer con `tabicl==2.1.1` se reporta accuracy 0,965 y ROC AUC 0,995 (0,9942 con la version 2.2.0).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (110 MB en fp32); el consumo real depende del tamano del conjunto de contexto y del batch de test.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU para conjuntos pequenos.
- Opciones de despliegue: libreria `tabicl` (2.1.1 o 2.2.0), con integracion directa en scikit-learn; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TabArena-Lite Elo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2 replication stage 1 (este) | 27,6 M | no disponible | 1388 | BSD-3-Clause | Hugging Face (Tabloop) |
| TabICLv2 looped stage 1 | 10,4 M | no disponible | 1384 | no disponible | Hugging Face (tejasvaidhya) |
| TabICLv2 oficial (completo) | no disponible | no disponible | 1551 | BSD-3-Clause (codigo TabICL) | Hugging Face / Inria |

La comparativa se limita a las variantes del propio linaje TabICLv2 presentes en la informacion. No se dispone de datos de otros modelos tabulares fundacionales (como TabPFN) para una comparacion directa.

## Limitaciones y advertencias

- Solo cubre la etapa 1 de la receta de entrenamiento; las etapas posteriores del TabICLv2 oficial no estan incluidas, lo que explica la diferencia de Elo (1388 frente a 1551).
- Exclusivamente para clasificacion; no soporta regresion ni otras tareas tabulares.
- Entrenado con una unica semilla, por lo que la variabilidad entre ejecuciones no esta caracterizada.
- Entrenado solo sobre tablas sinteticas del prior de TabICLv2; el rendimiento en dominios reales muy alejados del prior puede degradarse.
- Riesgo de calibracion imperfecta de probabilidades en datasets con distribuciones atipicas; el log loss reportado (0,3777 en TALENT) debe validarse en el caso de uso concreto.
- No se documentan sesgos especificos, pero al ser un modelo tabular pueden aparecer sesgos heredados de los datos sinteticos del prior.
- La licencia BSD-3-Clause permite uso comercial, pero requiere conservar el aviso de copyright y la clausula de exencion de responsabilidad; el codigo original es de TabICL (equipo Soda, Inria).
- La version de la libreria afecta a los resultados en el tercer decimal (ROC AUC 0,9942 en 2.2.0 frente a 0,9946 en 2.1.1); fijar la version para reproducibilidad.
- No apto para tareas de generacion de texto, vision, audio ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/tabiclv2-replication-stage1-500k
- Modelo looped comparable: https://huggingface.co/tejasvaidhya/looped-tabiclv2-stage1-500k
- Libreria tabicl (PyPI): https://pypi.org/project/tabicl/
- Repositorio TabICL (Soda team, Inria): https://github.com/soda-inria/tabicl
