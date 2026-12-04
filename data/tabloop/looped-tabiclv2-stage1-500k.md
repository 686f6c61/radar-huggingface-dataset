# Tabloop/looped-tabiclv2-stage1-500k

## Resumen

Looped TabICLv2 (stage 1, 500K steps) es un modelo fundacional para datos tabulares desarrollado por Tabloop que introduce una variante de arquitectura con pesos compartidos en la etapa de aprendizaje en contexto (ICL). En lugar de emplear 12 bloques transformer distintos como el TabICLv2 original, este modelo reutiliza 4 bloques con pesos atados que se aplican k veces, generando una profundidad efectiva de 4k. Con k = 3 (12 aplicaciones) iguala al baseline de 12 bloques con solo 10,4 millones de parametros frente a 27,6 millones, una reduccion de 2,65 veces.

La innovacion principal es que la profundidad del modelo se convierte en un parametro ajustable en tiempo de inferencia: los mismos pesos pueden ejecutarse con distintos valores de k, permitiendo intercambiar precision por coste computacional sin reentrenar. En la evaluacion TabArena-Lite sobre 38 tareas de clasificacion, el checkpoint de 445K pasos alcanza un Elo de 1384 con k = 3, practicamente identico al baseline de 1387, y mejora hasta 1407-1408 con k = 5-6.

El modelo se distribuye como un checkpoint de 41 MB acompanado de un parche de runtime (`looped_patch.py`) que debe instalarse antes de construir el clasificador. Esta pensado para investigadores que trabajan con modelos fundacionales tabulares y quieran explorar arquitecturas con pesos compartidos o profundidad dinamica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques ICL de pesos atados (looped transformer), basado en TabICLv2 |
| Parametros totales | 10,4 M (configuracion por defecto, 4 bloques unicos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoint PyTorch (`state_dict`, `config`, `curr_step`), 41 MB |

## Arquitectura y entrenamiento

El modelo mantiene las etapas de columnas y filas, el preprocesamiento y la API `TabICLClassifier` del TabICLv2 original. La unica modificacion afecta a la etapa ICL: se conservan los primeros `n_unique = 4` bloques del encoder stock y se aplican en bucle, reinyectando la entrada de la etapa en el flujo residual antes de cada aplicacion (input injection). Durante el entrenamiento se muestrea el numero de bucles de forma uniforme en {2, 3, 4} por micro-lote; en evaluacion se usa `eval_loops` (por defecto 3).

El entrenamiento sigue la receta de stage 1 de la replicacion de TabICLv2: 500K pasos, lotes de tablas sinteticas generadas con el prior de TabICLv2, y un coste por paso identico al baseline de 12 bloques sin atar (36,4 TFLOP/paso). Se uso una sola semilla y una sola anchura de modelo. El repositorio incluye los 100 checkpoints intermedios (cada 5K pasos) con el estado del optimizador eliminado.

## Capacidades

- Clasificacion tabular mediante aprendizaje en contexto: el modelo recibe el conjunto de entrenamiento en el contexto y predice sobre nuevas filas sin ajuste de parametros.
- Profundidad ajustable en inferencia: el mismo checkpoint puede ejecutarse con k = 1 a k = 6 (profundidad efectiva 4 a 24) para intercambiar precision por FLOPs.
- API compatible con `TabICLClassifier` de la libreria `tabicl`, incluyendo parametros como `n_estimators` y `device`.
- Seleccion de checkpoint: acceso a los 100 checkpoints del entrenamiento para analisis de curvas de aprendizaje.
- No soporta generacion de texto, codigo, vision ni tool calling; es un modelo especializado exclusivamente en datos tabulares.

## Casos de uso

- Clasificacion tabular de baja latencia en produccion: con k = 1 el modelo usa solo el 33% de los FLOPs del baseline, adecuado para escenarios donde el coste computacional es critico y se tolera una caida moderada de Elo (1229 frente a 1384).
- Clasificacion tabular de alta precision: con k = 5-6 se alcanza un Elo de 1407-1408, superando ligeramente al baseline de 12 bloques, util en tareas donde la exactitud prima sobre el coste.
- Investigacion sobre arquitecturas con pesos compartidos: el modelo y sus 100 checkpoints permiten estudiar la dinamica latente del bucle y la convergencia a puntos fijos.
- Prototipado rapido en ciencia de datos: la API `TabICLClassifier` con `fit`/`predict_proba` permite integrar el modelo en pipelines de scikit-learn sin entrenamiento adicional.
- Evaluacion comparativa de modelos fundacionales tabulares: sirve como referencia para medir el impacto de reducir parametros manteniendo el rendimiento en benchmarks como TabArena-Lite.
- Experimentacion con profundidad dinamica: permite desplegar un unico conjunto de pesos y ajustar k segun los requisitos de latencia del entorno, sin reentrenar ni almacenar multiples modelos.

## Benchmarks y rendimiento

Resultados en TabArena-Lite (38 tareas de clasificacion, checkpoint 445K):

| Lectura | Profundidad efectiva | FLOPs vs baseline | Elo |
|---|---|---|---|
| k = 1 | 4 | 33% | 1229 |
| k = 2 | 8 | 67% | 1340 |
| k = 3 (por defecto) | 12 | 100% | 1384 |
| k = 4 | 16 | 133% | 1397 |
| k = 5 | 20 | 167% | 1407 |
| k = 6 | 24 | 200% | 1408 |
| Baseline 12 bloques | 12 | 100% | 1387 |

Los intervalos de confianza al 95% del Elo son de aproximadamente ±70. Por tarea, k = 4-6 supera la lectura k = 3 en 25-27 de las 38 tareas. En la porcion sintetica reservada del prior, el checkpoint final obtiene 0,4583 bits/etiqueta con k = 3 frente a 0,4588 del baseline. En la demo de cancer de mama con `tabicl` 2.1.1: exactitud 0,965 y ROC AUC 0,9945 con k = 3.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 41 MB; la inferencia con tablas de tamano moderado requiere pocos GB, aunque no se publican cifras exactas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente dado el reducido tamano del modelo; no se especifican modelos concretos.
- Cabe en GPU consumer: si, con amplio margen, dado que el modelo tiene 10,4 M de parametros.
- Opciones de despliegue: libreria `tabicl` 2.1.1 (version usada para los numeros reportados), con `pip install "tabicl==2.1.1"`. La version 2.2.0 tambien carga el checkpoint pero difiere en el tercer decimal.
- Latencia y throughput: no disponibles; dependen del tamano de la tabla y del valor de k.

## Comparativa con modelos similares

| Modelo | Parametros | Profundidad | Elo TabArena-Lite | Licencia |
|---|---|---|---|---|
| Looped TabICLv2 (k = 3) | 10,4 M | 12 (4 bloques x 3) | 1384 | BSD-3-Clause |
| TabICLv2 baseline | 27,6 M | 12 bloques distintos | 1387 | BSD-3-Clause |
| Looped TabICLv2 (k = 6) | 10,4 M | 24 (4 bloques x 6) | 1408 | BSD-3-Clause |

No se dispone de datos de otros modelos fundacionales tabulares en la informacion proporcionada.

## Limitaciones y advertencias

- Solo etapa 1: no incluye etapas posteriores de fine-tuning, lo que puede limitar el rendimiento frente a modelos con entrenamiento completo.
- Solo clasificacion: no soporta regresion ni otras tareas tabulares.
- Una sola semilla y una sola anchura de modelo: los resultados pueden no generalizar a otras configuraciones.
- Lectura fuera del rango entrenado: con k > 6 el rendimiento se degrada lentamente en datos reales y mas rapidamente en el prior sintetico; el estado no converge a un punto fijo.
- Dependencia de version: los numeros reportados requieren `tabicl` 2.1.1; la version 2.2.0 produce diferencias en el tercer decimal.
- Requiere instalar un parche de runtime a nivel de clase antes de construir el clasificador, lo que anade complejidad al despliegue.
- Sin datos publicados sobre sesgos, ya que el modelo opera sobre datos tabulares y no genera texto.
- Licencia BSD-3-Clause permite uso comercial, pero el codigo deriva de TabICL (Soda team @ Inria) y los pesos se liberan bajo la misma licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-stage1-500k
- Repositorio de referencia TabICL (Soda team @ Inria): no disponible en la informacion proporcionada
- Paper acompanante con el analisis de dinamica latente: no disponible en la informacion proporcionada
