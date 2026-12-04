# nums-ai/causilo-1.5

## Resumen

Causilo 1.5 es un modelo fundacional preentrenado para datos tabulares desarrollado por Nums AI Inc., sucesor de Causilo 1.0. A diferencia de los modelos de lenguaje, su proposito es resolver tareas de clasificacion y regresion sobre conjuntos de datos estructurados, exponiendo una interfaz compatible con scikit-learn (`CausiloClassifier` y `CausiloRegressor`) a traves de la libreria `causilo`. El modelo se distribuye como dos checkpoints independientes en formato safetensors, uno para clasificacion y otro para regresion, con un tamano total de repositorio de 2,2 GB.

La propuesta de valor es sustituir el ajuste manual de hiperparametros y la seleccion de algoritmos clasicos (gradient boosting, random forest, etc.) por un unico modelo preentrenado que aprende en contexto sobre las filas de entrenamiento, sin necesidad de reentrenamiento de pesos. Segun la model card, Causilo 1.5 alcanza el primer puesto en nueve benchmarks tabulares publicados (BeyondArena Core2K, ScoringBench, MulTaBench Image y Text, RamanBench, STRABLE, TabBench-Bio, TabBioMed y TALENT), lo que lo posiciona como referencia en el estado del arte de aprendizaje tabular.

Existe una variante "Light" (`mode="light"`) con menor coste computacional, y la version de pesos evaluada en la mayoria de tablas es la 1.5.1. La evaluacion en TabArena para 1.5.1 esta pendiente en el momento de publicacion de la model card. La licencia de los pesos es propia (Nums AI Model License), restrictiva para uso comercial y de servicio gestionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular (detalles arquitectonicos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | configurable via `max_context`; por defecto usa todas las filas de entrenamiento elegibles (`max_context=None`); ejemplo documentado de `max_context=200_000` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Nums AI Model License (pesos); Apache-2.0 (codigo Python y wheel) |
| Formato de pesos | safetensors (`classifier/model.safetensors` y `regressor/model.safetensors`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion sobre filas y columnas, tokenizacion de valores tabulares, etc.). Lo que si se puede afirmar es que se trata de un modelo fundacional tabular preentrenado, con dos cabeceras o checkpoints separados para clasificacion y regresion, y que opera mediante inferencia en contexto sobre las filas de entrenamiento: el metodo `fit` descarga y cachea el checkpoint correspondiente a la tarea y aprende a partir de los datos proporcionados sin reentrenar los pesos.

El modelo se distribuye con la libreria `causilo` (compatible con Python 3.10–3.14), que envuelve la inferencia en una API estilo scikit-learn. La model card menciona un informe tecnico (arXiv:2609.22866, "Causilo Technical Report", autores Minyong Cho, Minho Jeong, Dooho Lee, Jinmo Lee y Jaemin Yoo) donde presumiblemente se detallan datos de entrenamiento, composicion del corpus tabular y metodologia, pero esos detalles no estan incluidos en la informacion disponible. No se indica si hubo RLHF, DPO ni tecnicas de decodificacion especulativa, algo por otro lado poco aplicable a un modelo tabular.

## Capacidades

- Clasificacion tabular supervisada con salida de probabilidades (`predict_proba`).
- Regresion tabular supervisada con predicciones puntuales (`predict`).
- Aprendizaje en contexto sobre las filas de entrenamiento, sin reentrenamiento de pesos.
- Control del tamano de contexto mediante `max_context`, permitiendo muestrear subconjuntos de filas cuando el conjunto es muy grande.
- Modo "Light" para escenarios con restricciones de computo.
- Integracion directa con el ecosistema scikit-learn (metodos `fit`, `predict`, `predict_proba`).
- Uso offline mediante descarga y carga de checkpoints locales.
- Soporte para datos tabulares heterogeneos en dominios diversos: los benchmarks cubren datos genericos (BeyondArena, ScoringBench, STRABLE, TALENT), imagenes tabularizadas (MulTaBench Image), texto tabularizado (MulTaBench Text), espectroscopia Raman (RamanBench) y biomedicina (TabBench-Bio, TabBioMed).
- No disponible: soporte de tool calling, agentes, vision nativa, audio o capacidades multilingues, por no ser un modelo linguistico.

## Casos de uso

- Scoring crediticio y evaluacion de riesgo: el modelo puede ajustarse sobre historicos de solicitudes con variables socioeconomicas y producir probabilidades calibradas de impago, sustituyendo pipelines de gradient boosting con menos ingenieria de features.
- Prediccion de churn en SaaS o telecomunicaciones: `CausiloClassifier` se ajusta sobre la tabla de clientes con features de uso y facturacion, y `predict_proba` permite priorizar campanas de retencion por probabilidad de baja.
- Prediccion de demanda y series tabularizadas: `CausiloRegressor` puede estimar ventas o consumo a partir de tablas con lags, calendario y variables exogenas, util en planificacion de inventario.
- Triaje clinico y modelos de riesgo sanitario: los buenos resultados en TabBioMed y TabBench-Bio lo hacen adecuado para ajustar modelos sobre cohortes tabulares (edad, analiticas, comorbilidades) y estimar probabilidades de eventos adversos, siempre con validacion clinica independiente.
- Analisis espectroscopico y control de calidad industrial: su rendimiento en RamanBench sugiere uso en clasificacion o regresion sobre espectros preprocesados como tablas de intensidades, por ejemplo para identificar materiales o detectar defectos.
- Deteccion de fraude en transacciones: ajuste sobre tablas de transacciones con features agregadas por usuario y comercio, usando clasificacion con probabilidades para umbralizar alertas.
- Investigacion academica en aprendizaje tabular: la licencia permite uso no comercial de investigacion, redistribucion de copias originales y derivados con las condiciones de la Seccion 3, lo que facilita reproducir benchmarks y comparar contra metodos clasicos.
- Prototipado rapido de modelos predictivos: al exponer una API scikit-learn y descargar el checkpoint en el primer `fit`, permite obtener una linea base solida en minutos sin seleccion de algoritmo ni ajuste de hiperparametros.

## Benchmarks y rendimiento

Resultados publicados en la model card (rango y Elo con los valores por defecto de Causilo 1.5.1):

| Benchmark | Causilo 1.5 | Causilo 1.5 (Light) |
|---|---:|---:|
| BeyondArena Core2K | #1 · 1.454,5 | #3 · 1.390,7 |
| ScoringBench | #1 · 2.284,0 | #3 · 2.205,9 |
| MulTaBench Image | #1 · 1.881,5 | #2 · 1.840,7 |
| MulTaBench Text | #1 · 1.818,9 | #3 · 1.786,1 |
| RamanBench | #1 · 1.569,7 | #2 · 1.540,5 |
| STRABLE | #1 · 1.876,1 | #2 · 1.825,5 |
| TabBench-Bio | #1 · 1.251,0 | #3 · 1.229,0 |
| TabBioMed | #1 · 1.515,7 | #2 · 1.499,3 |
| TALENT | #1 · 1.979,0 | #3 · 1.931,3 |

La evaluacion en TabArena para la version 1.5.1 esta pendiente segun la model card; existen resultados, tiempos y curva de Pareto para 1.5.0 enlazados desde el repositorio. No se han publicado en la informacion disponible resultados de benchmarks clasicos de ML (AUC, F1, RMSE) por conjunto de datos, solo rankings y puntuaciones Elo agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 2,2 GB e incluye dos checkpoints (clasificacion y regresion); como referencia, cargar en precision nativa uno de ellos requiere del orden de 1 GB de memoria, pero la cifra exacta no esta publicada.
- GPU recomendadas: no disponible. No se especifican modelos de GPU soportados ni requisitos minimos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano del repositorio sugiere que podria caber en GPUs de consumo con 8 GB o mas, pero es una inferencia no verificada.
- Opciones de despliegue: la via oficial es la libreria `causilo` desde PyPI (Python 3.10–3.14), con soporte de checkpoints locales para uso offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo tabular.
- Latencia y throughput: no disponibles. La model card enlaza tiempos de ejecucion para la version 1.5.0 en el directorio de TabArena, pero no se incluyen cifras en el texto proporcionado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de una comparativa con modelos tabulares fundacionales alternativos (por ejemplo, TabPFN, TabICL u otros). La model card solo ofrece rankings dentro de cada benchmark, sin identificar los modelos competidores ni sus puntuaciones. Por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Causilo 1.5 | no disponible | configurable (`max_context`) | #1 en 9 benchmarks tabulares (Elo indicado arriba) | Nums AI Model License (no comercial sin licencia) | Hugging Face + PyPI |
| Alternativas (TabPFN, TabICL, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial o en produccion del modelo, derivados o salidas requiere una licencia separada de Nums AI Inc.; los servicios gestionados, API o SaaS tambien requieren licencia aunque sean gratuitos.
- La redistribucion gratuita solo esta permitida para investigacion y bajo las condiciones de la Seccion 3 de la licencia (conservar licencia, avisos e informacion de modificaciones).
- La afiliacion institucional no determina por si sola el caracter no comercial de un uso; hay que evaluar cada caso.
- Al ser un modelo tabular, no procesa texto libre ni imagenes de forma nativa; los benchmarks "Image" y "Text" se refieren a datos tabularizados, no a vision o NLP.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si existe riesgo de predicciones mal calibradas fuera de la distribucion de los datos de entrenamiento; se recomienda validacion cruzada y analisis de calibracion antes de produccion.
- No se detallan sesgos conocidos ni la composicion del corpus de entrenamiento, lo que dificulta auditar equidad por subgrupos (genero, etnia, nivel socioeconomico) en dominios sensibles como credito o salud.
- El comportamiento con valores faltantes, variables categoricas de alta cardinalidad o columnas de tipos mixtos no esta documentado en la informacion disponible.
- La evaluacion en TabArena para 1.5.1 esta pendiente, por lo que la comparabilidad con el estado del arte en ese benchmark concreto no esta cerrada.
- La libreria requiere Python 3.10–3.14; versiones anteriores no estan soportadas segun la model card.
- El primer `fit` descarga el checkpoint, lo que puede suponer latencia inicial y dependencia de red salvo que se use la carga offline documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nums-ai/causilo-1.5
- Modelo predecesor (Causilo 1.0): https://huggingface.co/nums-ai/causilo
- Articulo de lanzamiento: https://nums.world/blog/causilo-1-5/
- Libreria en PyPI: https://pypi.org/project/causilo/
- Repositorio de codigo: https://github.com/nums-ai/causilo
- Documentacion de checkpoints offline: https://github.com/nums-ai/causilo/blob/main/docs/checkpoints.md#download-and-load
- Informe tecnico (arXiv): https://arxiv.org/abs/2609.22866
- Resultados detallados de benchmarks: https://huggingface.co/nums-ai/causilo-1.5/blob/main/benchmarks/README.md
- Resultados TabArena 1.5.0: https://huggingface.co/nums-ai/causilo-1.5/tree/4ca2275bae85014a19422e8c18fcf8f24c5c14e1/benchmarks/tabarena
- Figura de benchmarks 1.5.0: https://github.com/nums-ai/causilo/blob/v1.5.0/docs/assets/benchmark-overview.png
- Licencia de pesos: https://huggingface.co/nums-ai/causilo-1.5/blob/main/LICENSE
- Contacto del licenciante: contact@nums.world
