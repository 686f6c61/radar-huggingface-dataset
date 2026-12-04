# Tabloop/looped-tabiclv2-u234-stage2-stage3

## Resumen

Looped TabICLv2 (TabLoop) es un clasificador tabular basado en aprendizaje en contexto (in-context learning, ICL) que sustituye la etapa ICL del modelo TabICLv2 por cuatro bloques con pesos compartidos aplicados k veces, alcanzando una profundidad efectiva de 4k. Desarrollado por Tabloop (publicado bajo la cuenta de Hugging Face `tejasvaidhya`), el modelo reduce el numero de parametros de 27,6M (TabICLv2 sin atar, 12 bloques) a 10,4M, manteniendo las etapas de columna y fila sin cambios y aplicando inyeccion de entrada antes de cada reaplicacion a partir de la segunda.

Este repositorio contiene los checkpoints de las etapas 2 y 3 del entrenamiento, inicializados desde el checkpoint de etapa 1 `tejasvaidhya/looped-tabiclv2-stage1-500k` (500K pasos, k ~ U{2, 3, 4}). La profundidad k es un hiperparametro libre en inferencia; el valor por defecto recomendado es k = 6, que resulta el mejor en TabArena-Lite y TALENT tras la etapa 3. El modelo esta pensado para clasificacion tabular con conjuntos de datos pequenos o medianos, donde el paradigma ICL evita reentrenamiento por tarea.

La relevancia actual reside en que demuestra que un transformer con pesos atados y profundidad configurable en inferencia puede aproximarse al rendimiento de un modelo no atado mas grande en benchmarks tabulares competitivos (TabArena, TALENT), con una fraccion de los parametros y una licencia permisiva BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 4 bloques de pesos atados aplicados k veces (profundidad efectiva 4k), etapas de columna y fila de TabICLv2 sin cambios |
| Parametros totales | 10,4M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints `.ckpt` (state_dict, config, curr_step); requiere `tabicl==2.1.1` y el parche `looped_patch.py` |

## Arquitectura y entrenamiento

La arquitectura parte de TabICLv2, un clasificador tabular de tipo transformer con atencion en contexto sobre filas y columnas. La modificacion clave es la sustitucion de la etapa ICL por cuatro bloques con pesos compartidos aplicados k veces (profundidad efectiva 4k), con inyeccion de la entrada antes de cada aplicacion a partir de la primera reaplicacion. El modelo se inicializa desde el checkpoint de etapa 1 (`tejasvaidhya/looped-tabiclv2-stage1-500k`, 500K pasos con k ~ U{2, 3, 4}) y se entrena con las recetas y priors de las etapas 2 y 3 de TabICLv2.

La etapa 2 consta de 40.000 pasos con LR 1e-4 (Muon + AdamW), warmup de 800 pasos, schedule coseno, gradient clip 10 y 64 tablas por paso. La etapa 3 consta de 10.000 pasos con LR 2e-5, warmup 200, coseno, gradient clip 1 y 64 tablas por paso. En cada paso se muestrea k por micro-lote segun el schedule U{2, 3, 4}, se calcula entropia cruzada a profundidad k y se aplica retropropagacion truncada por los ultimos 8 bucles (los anteriores sin gradiente). El peso de consistencia latente es lambda = 0 (sin bucle de consistencia). Weight decay 0,1 y autocast bf16. Ambas etapas se ejecutaron en una unica H100. Todos los modelos del estudio vieron las mismas tablas de entrenamiento de etapas 2 y 3 (semilla del generador 42).

## Capacidades

- Clasificacion tabular mediante aprendizaje en contexto: el modelo recibe un conjunto de entrenamiento y uno de test en la misma llamada y predice la clase sin ajuste de parametros.
- Profundidad de inferencia configurable (k): permite intercambiar coste computacional por precision en tiempo de inferencia.
- Prediccion de probabilidades por clase (`predict_proba`).
- Funciona con datos tabulares heterogeneos (variables numericas y categoricas) gracias a las etapas de columna y fila heredadas de TabICLv2.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades linguisticas: es un modelo exclusivamente tabular.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Clasificacion de riesgo crediticio en entidades financieras: el modelo puede recibir un lote historico etiquetado y predecir la probabilidad de impago de nuevas solicitudes sin reentrenamiento, gracias al paradigma ICL y a su licencia permisiva.
- Deteccion de fraude en transacciones: con k configurable, se puede desplegar una variante de baja profundidad (k = 2-3) para inferencia rapida en linea y una de mayor profundidad (k = 6) para analisis por lotes.
- Triaje clinico sobre datos tabulares de pacientes: el demo incluido en la model card reporta accuracy 0,9649 y ROC AUC 0,9949 en breast-cancer con k = 4, lo que ilustra su uso en clasificacion binaria medica.
- Segmentacion de clientes y scoring de campanas de marketing: el modelo clasifica registros tabulares de CRM sin necesidad de pipelines de ingenieria de caracteristicas especificos por campana.
- Clasificacion de calidad industrial o mantenimiento predictivo: a partir de lecturas de sensores tabulados, el modelo predice fallos o categorias de defecto con inferencia en CPU (el demo se ejecuta con `--device cpu`).
- Evaluacion rapida de conjuntos de datos en investigacion: al ser un modelo de 10,4M de parametros y 3,3 GB de repositorio, puede ejecutarse en un portatil para comparar metodos tabulares con una linea base ICL reproducible.
- Prototipado de clasificadores en entornos con recursos limitados: la reduccion de 27,6M a 10,4M parametros respecto al baseline sin atar facilita el despliegue en infraestructura modesta.

## Benchmarks y rendimiento

Resultados publicados en la model card. TabArena completo (38 conjuntos de clasificacion, 594 splits; Elo con IC 95% sobre un tablero de 134 metodos donde TabICLv2 oficial es 1613; el baseline sin atar de 12 bloques es 1521 tras etapa 2 y 1543 tras etapa 3):

| Etapa | k = 2 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|
| 2 | 1503 (+38/-42) | 1549 (+43/-36) | 1482 (+37/-37) | 1421 (+41/-37) | 1294 (+44/-40) |
| 3 | 1518 (+47/-47) | 1568 (+45/-39) | 1495 (+37/-36) | 1424 (+43/-36) | 1299 (+42/-41) |

TabArena-Lite (Elo, tablero de 207 metodos; TabICLv2 oficial 1618, baseline sin atar 1505 tras etapa 2 y 1547 tras etapa 3):

| Etapa | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 | k = 6 | k = 8 | k = 10 | k = 12 | k = 16 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1208 | 1460 | 1533 | 1566 | 1585 | 1594 | 1571 | 1530 | 1486 | 1433 |
| 3 | 1208 | 1456 | 1534 | 1562 | 1578 | 1586 | 1552 | 1518 | 1460 | 1383 |

TALENT (200 conjuntos de clasificacion, precision media en test; baseline sin atar 0,8439 tras etapa 2 y 0,8446 tras etapa 3):

| Etapa | k = 2 | k = 3 | k = 4 | k = 5 | k = 6 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0,8415 | 0,8439 | 0,8452 | 0,8456 | 0,8454 | 0,8451 | 0,8441 | 0,8433 | 0,8390 |
| 3 | 0,8419 | 0,8446 | 0,8456 | 0,8457 | 0,8457 | 0,8454 | 0,8446 | 0,8441 | 0,8399 |

Demo en breast-cancer (tabicl 2.1.1 publico, CPU): accuracy 0,9649 y ROC AUC 0,9949 con k = 4; accuracy 0,9649 y ROC AUC 0,9946 con k = 6.

## Requisitos de hardware

- Inferencia en CPU viable: la model card incluye un demo ejecutado con `python inference.py --device cpu`.
- VRAM estimada: no disponible de forma explicita; con 10,4M de parametros en bf16 el peso del modelo ronda las decenas de MB, aunque el consumo real depende del tamano del conjunto tabular de entrada y del valor de k.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una unica H100. Para inferencia, cualquier GPU consumer con suficiente memoria para el lote tabular deberia ser suficiente, aunque no hay cifras publicadas.
- Despliegue: la libreria oficial es `tabicl==2.1.1`, con el parche `looped_patch.py` instalado antes de construir el modelo y el cargador `inference.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo tabular).
- Latencia y throughput: no disponibles. El coste escala con k (profundidad efectiva 4k) y con el numero de filas y columnas del conjunto de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (TabArena-Lite Elo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped TabICLv2 (este modelo, etapa 3, k = 6) | 10,4M | no disponible | 1586 | BSD-3-Clause | Hugging Face |
| TabICLv2 sin atar, 12 bloques (baseline) | 27,6M | no disponible | 1547 (etapa 3) | no disponible en la informacion | Hugging Face (`tejasvaidhya/tabiclv2-replication-stage2-stage3`) |
| TabICLv2 oficial | no disponible | no disponible | 1618 | no disponible en la informacion | Hugging Face |
| Looped TabICLv2 con otros schedules (uniform, truncated-poisson, spread-out) | 10,4M | no disponible | no disponible | BSD-3-Clause | Hugging Face |

## Limitaciones y advertencias

- Modelo exclusivamente tabular: no procesa texto, imagen ni audio, y no soporta generacion de lenguaje, tool calling ni agentes.
- El rendimiento depende fuertemente de k: con k = 1 el Elo en TabArena-Lite cae a 1208, y con k = 32 desciende a 1294-1299 en TabArena. Elegir k fuera del rango recomendado (k = 4-8) degrada la precision.
- El mejor k reportado (k = 6) se basa en TabArena-Lite y TALENT; la model card indica que la evaluacion completa en TabArena con k = 4 y k = 6 seguia en ejecucion en el momento de la publicacion.
- No se han publicado analisis de sesgos, calibracion ni robustez frente a distribuciones fuera de dominio.
- Riesgo de sobreajuste a los priors sinteticos de entrenamiento (generador con semilla 42): el comportamiento en datos reales muy distintos de los priors puede degradarse.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la clausula de exencion de responsabilidad; no se ofrece garantia.
- Requiere la version exacta `tabicl==2.1.1` y la aplicacion del parche `looped_patch.py` antes de construir el modelo; una instalacion incorrecta impide la carga de los checkpoints.
- Los checkpoints se distribuyen como `.ckpt` (state_dict), no como safetensors ni GGUF; no hay versiones cuantizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-u234-stage2-stage3
- Checkpoint de etapa 1: https://huggingface.co/tejasvaidhya/looped-tabiclv2-stage1-500k
- Baseline sin atar (etapas 2 y 3): https://huggingface.co/tejasvaidhya/tabiclv2-replication-stage2-stage3
- Coleccion Tabloop (Classification): Stage-2/3: https://huggingface.co/collections/tejasvaidhya/tabloop-classification-stage-2-3-6adc3afb82865d0567538ee5
- Variante con schedule uniforme: https://huggingface.co/tejasvaidhya/looped-tabiclv2-uniform-stage2-stage3
- Variante con schedule truncated-poisson: https://huggingface.co/tejasvaidhya/looped-tabiclv2-truncated-poisson-stage2-stage3
- Variante con schedule spread-out: https://huggingface.co/tejasvaidhya/looped-tabiclv2-spread-out-stage2-stage3
