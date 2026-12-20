# nums-ai/causilo-1.5

## Resumen

Causilo 1.5 es un modelo fundacional preentrenado para datos tabulares desarrollado por Nums AI Inc., sucesor de Causilo 1.0. A diferencia de los modelos de lenguaje, su tarea es la clasificación y la regresión sobre conjuntos de datos estructurados, y se expone al usuario a través de una interfaz compatible con scikit-learn (`CausiloClassifier` y `CausiloRegressor`) mediante la librería `causilo`, instalable desde PyPI.

El modelo se distribuye en dos variantes de pesos dentro del mismo repositorio: `classifier/model.safetensors` para clasificación y `regressor/model.safetensors` para regresión, con un tamaño total de repositorio de 2,2 GB. Además, la librería ofrece un modo `light` ("Causilo 1.5 (Light)") que reduce el coste computacional a cambio de precisión, y permite limitar el contexto de entrenamiento con `max_context` (por defecto usa todas las filas elegibles).

Su relevancia actual radica en que el autor lo presenta como líder en diez benchmarks de datos tabulares (TabArena, BeyondArena, ScoringBench, MulTaBench, RamanBench, STRABLE, TabBench-Bio, TabBioMed y TALENT), lo que lo sitúa como una alternativa a los modelos tabulares fundacionales clásicos y a los pipelines de gradient boosting. La licencia de los pesos es restrictiva para uso comercial, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como numero de tokens; la libreria expone `max_context` en filas (por defecto `None`, usa todas las filas elegibles; ejemplo documentado: `max_context=200_000`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Nums AI Model License (pesos); Apache-2.0 para el codigo Python y la wheel |
| Formato de pesos | safetensors (`classifier/model.safetensors` y `regressor/model.safetensors`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion sobre columnas, tokenizacion de filas, etc.); la model card solo indica que se trata de un "pretrained tabular foundation model" con soporte de clasificacion y regresion a traves de una interfaz de scikit-learn. El repositorio contiene dos checkpoints separados por tarea, uno para clasificacion y otro para regresion.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, algo esperable en un modelo tabular. El informe tecnico enlazado (arXiv:2612.08668) es la referencia indicada por el autor para obtener estos detalles. Un dato operativo relevante es que el modelo se evaluo en una RTX PRO 6000 Blackwell con la cache KV desactivada, y que existe un modo `light` con menor coste y precision ligeramente inferior.

## Capacidades

- Clasificacion tabular: `CausiloClassifier` con `fit`, `predict` y `predict_proba` para obtener probabilidades por clase.
- Regresion tabular: `CausiloRegressor` con `fit` y `predict`.
- Interfaz compatible con scikit-learn, lo que facilita su integracion en pipelines existentes de ciencia de datos.
- Procesamiento de contextos de entrenamiento grandes: por defecto usa todas las filas elegibles y permite fijar `max_context` (por ejemplo, 200 000 filas).
- Modo `light` para escenarios con restricciones de computo.
- Uso offline mediante descarga y carga de checkpoints locales.
- Soporte de datos tabulares multimodales en los benchmarks reportados (MulTaBench Image y MulTaBench Text), aunque la model card no detalla el mecanismo.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Puntuacion de riesgo crediticio: entrenar `CausiloClassifier` sobre historicos de solicitudes y usar `predict_proba` para obtener probabilidades de impago calibradas, aprovechando que el modelo usa por defecto todas las filas elegibles sin submuestreo.
- Prediccion de demanda y series tabulares agregadas: `CausiloRegressor` sobre variables de calendario, precios y stock para estimar ventas futuras por tienda y producto.
- Deteccion de fraude en transacciones: clasificacion binaria con datos altamente desbalanceados, integrada en un pipeline de scikit-learn junto con preprocesado y validacion cruzada.
- Priorizacion de leads comerciales: regresion sobre puntuaciones de conversion o clasificacion por tramos, con `max_context` ajustado si el volumen de filas supera la memoria disponible.
- Analisis de datos cientificos y biomedicos: los benchmarks TabBench-Bio, TabBioMed y RamanBench sugieren uso en clasificacion de espectros y datos biologicos tabulares.
- Evaluacion comparativa en competiciones de ciencia de datos: la licencia permite explicitamente participar en competiciones publicas, incluso con premio, lo que lo hace adecuado para entornos de Kaggle o similares.
- Prototipado rapido de modelos tabulares: la interfaz de scikit-learn permite sustituir un `RandomForestClassifier` o un `LGBMClassifier` por `CausiloClassifier` con cambios minimos en el codigo.

## Benchmarks y rendimiento

El autor publica rankings y puntuaciones Elo en diez benchmarks. La tabla siguiente reproduce los datos de la model card; la columna de posicion se refiere al ranking dentro de cada leaderboard.

| Benchmark | Causilo 1.5 | Causilo 1.5 (Light) |
|---|---|---|
| TabArena Full | #1 · 2.037,1 (E8) | #3 · 1.976,8 (E1) |
| BeyondArena Core2K | #1 · 1.454,5 | #3 · 1.390,7 |
| ScoringBench | #1 · 2.284,0 | #3 · 2.205,9 |
| MulTaBench Image | #1 · 1.881,3 | #2 · 1.840,4 |
| MulTaBench Text | #1 · 1.818,7 | #3 · 1.786,1 |
| RamanBench | #1 · 1.525,8 | #3 · 1.523,4 |
| STRABLE | #1 · 1.876,1 | #2 · 1.825,5 |
| TabBench-Bio | #1 · 1.251,0 | #3 · 1.229,0 |
| TabBioMed | #1 · 1.515,7 | #2 · 1.499,3 |
| TALENT | #1 · 1.979,0 | #3 · 1.931,3 |

Notas de la model card: RamanBench usa el leaderboard oficial v1 en el primer listado de Causilo 1.5; las filas distintas de TabArena y RamanBench usan los valores por defecto de Causilo 1.5.1. La figura Pareto de TabArena (Figura 7) ajusta conjuntamente las cuatro configuraciones de Causilo con el pool de referencia, por lo que sus valores de Elo difieren de la fila del leaderboard. Las mediciones de Causilo se realizaron en una RTX PRO 6000 Blackwell con la cache KV desactivada; los tiempos de los competidores usan estimaciones publicadas de TabArena. No se proporcionan metricas absolutas (accuracy, F1, RMSE) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 2,2 GB y contiene dos checkpoints en safetensors, por lo que cada checkpoint individual seria de aproximadamente 1,1 GB en precision de almacenamiento; la VRAM real dependera del modo (`light` o completo) y del tamano del contexto de filas.
- GPU recomendadas: el autor reporta mediciones en una RTX PRO 6000 Blackwell con la cache KV desactivada. No se publican requisitos minimos ni recomendaciones para otras GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el peso de los checkpoints (del orden de 1 GB cada uno) sugiere que podria caber en GPU de consumo con 8-16 GB, pero no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: la libreria oficial `causilo` (PyPI, Python 3.10-3.14) con interfaz de scikit-learn; carga de checkpoints locales para uso offline. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles. La model card menciona que el modo `light` reduce el coste computacional, sin cifras concretas.

## Comparativa con modelos similares

La informacion proporcionada no incluye una comparativa directa con modelos tabulares concretos (por ejemplo, TabPFN, TabICL o XGBoost); solo se ofrecen rankings Elo frente a los pools de referencia de cada benchmark, sin identificar a los competidores. Por tanto, la comparativa detallada no esta disponible.

| Aspecto | Causilo 1.5 | Alternativas tabulares |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | `max_context` en filas (sin limite por defecto) | no disponible |
| Rendimiento | #1 en 10 benchmarks segun el autor | no disponible |
| Licencia | Nums AI Model License (no comercial sin acuerdo) | no disponible |
| Disponibilidad | Hugging Face + PyPI | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial o en produccion del modelo, de sus derivados o de sus salidas requiere una licencia separada de Nums AI. La licencia permite investigacion no comercial, pruebas, evaluacion, experimentacion y modificaciones, pero la afiliacion institucional no determina por si sola la naturaleza no comercial del uso.
- Los benchmarks son autoinformados por el autor y se basan en puntuaciones Elo relativas a pools de referencia; no se publican metricas absolutas como accuracy o RMSE en la informacion disponible.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos tabulares, puede heredar sesgos de los conjuntos de entrenamiento (no especificados).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones mal calibradas fuera de la distribucion de entrenamiento; no hay informacion sobre calibracion.
- Limitaciones de contexto: el modelo procesa filas tabulares y el parametro `max_context` controla cuantas usa; valores muy altos pueden aumentar el coste de memoria y computo.
- La arquitectura interna, el numero de parametros y los datos de entrenamiento no estan documentados en la informacion disponible, lo que dificulta auditar el modelo.
- La evaluacion se realizo con la cache KV desactivada, lo que puede afectar a las comparativas de rendimiento frente a competidores medidos con configuraciones distintas.
- El codigo (Apache-2.0) y los pesos (Nums AI Model License) tienen licencias distintas; hay que revisar ambas antes de integrar el modelo en un producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nums-ai/causilo-1.5
- Modelo predecesor (Causilo 1.0): https://huggingface.co/nums-ai/causilo
- Articulo de lanzamiento: https://nums.world/blog/causilo-1-5/
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.08668
- Libreria en PyPI: https://pypi.org/project/causilo/
- Repositorio de codigo: https://github.com/nums-ai/causilo
- Documentacion de checkpoints offline: https://github.com/nums-ai/causilo/blob/main/docs/checkpoints.md#download-and-load
- Resultados detallados de benchmarks: https://huggingface.co/nums-ai/causilo-1.5/blob/main/benchmarks/README.md
- Leaderboard en vivo de TabArena: https://huggingface.co/spaces/TabArena/leaderboard
- Leaderboard de RamanBench: https://huggingface.co/spaces/HTW-KI-Werkstatt/RamanBench
- Licencia de los pesos: https://huggingface.co/nums-ai/causilo-1.5/blob/main/LICENSE
