# nums-ai/causilo-1.5

## Resumen

Causilo 1.5 es un modelo fundacional preentrenado para datos tabulares desarrollado por Nums AI Inc., orientado tanto a clasificacion como a regresion. Se distribuye como dos checkpoints independientes (clasificador y regresor) y se consume a traves de una interfaz compatible con scikit-learn mediante la libreria `causilo`, disponible en PyPI. Es el sucesor de Causilo 1.0 y su propuesta central es sustituir el ajuste manual de hiperparametros y el feature engineering clasico por un unico `fit` sobre los datos de entrenamiento.

El modelo se publica en dos variantes: Causilo 1.5 (completa) y Causilo 1.5 (Light), seleccionable con `mode="light"`. Ambas procesan por defecto todas las filas de entrenamiento elegibles (`max_context=None`), con la posibilidad de limitar el contexto a un numero concreto de filas (`max_context=200_000`). El repositorio ocupa 2,2 GB y los pesos se distribuyen en formato `safetensors`.

Su relevancia actual radica en los resultados declarados por el autor: primera posicion en nueve benchmarks tabulares publicos (BeyondArena Core2K, ScoringBench, MulTaBench Image, MulTaBench Text, RamanBench, STRABLE, TabBench-Bio, TabBioMed y TALENT) y primera posicion en TabArena Full con 2037,1 Elo en la configuracion E8 del informe tecnico. La licencia de pesos, sin embargo, es restrictiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional para datos tabulares; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | expresada en filas de entrenamiento, no en tokens: por defecto todas las filas elegibles (`max_context=None`); configurable con `max_context` (ejemplo de la model card: 200 000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular; no aplica el concepto de idioma) |
| Licencia | pesos: Nums AI Model License; codigo Python y wheel: Apache-2.0 |
| Formato de pesos | safetensors (`classifier/model.safetensors`, `regressor/model.safetensors`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: no se especifica si es un transformer, un modelo basado en atencion sobre filas, un ensemble o un esquema hibrido. Tampoco se detallan el numero de parametros, la composicion del dataset de preentrenamiento, el volumen de datos ni si hubo etapas de ajuste fino supervisado o preferencias. El informe tecnico asociado (arXiv:2612.08668, "Causilo 1.5 Technical Report", Jeong et al., 2026) es la referencia indicada por el autor para obtener esos detalles, pero su contenido no forma parte de la informacion disponible.

Lo que si se documenta es la interfaz de uso y el tratamiento del contexto: el modelo consume conjuntos de entrenamiento completos por defecto, sin muestreo, y permite acotar el numero de filas mediante `max_context`. La variante Light se activa con `mode="light"` y comparte la misma API. La distribucion se organiza en dos artefactos separados por tarea, cada uno con su `config.json` y sus pesos en `safetensors`, lo que permite descargar y cachear unicamente el checkpoint de la tarea requerida en el primer `fit`.

## Capacidades

- Clasificacion tabular supervisada con salida de probabilidades (`predict_proba`).
- Regresion tabular supervisada (`predict`).
- Interfaz compatible con scikit-learn (`fit`, `predict`, `predict_proba`), integrable en pipelines existentes.
- Dos modos de ejecucion: completo y Light, con el mismo codigo y solo cambiando `mode`.
- Control del contexto de entrenamiento mediante `max_context`, con soporte para conjuntos grandes por defecto.
- Uso offline mediante descarga y carga de checkpoints locales.
- Soporte de Python 3.10 a 3.14.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; el modelo es especificamente tabular.

## Casos de uso

- Scoring de credito y riesgo financiero: el clasificador se ajusta sobre el historial de solicitudes y devuelve probabilidades calibradas por solicitud, lo que permite fijar umbrales de decision en un flujo de aprobacion automatizado.
- Prediccion de churn en SaaS: con `CausiloClassifier` sobre variables de uso, facturacion y soporte, se obtiene la probabilidad de baja por cliente para priorizar campanas de retencion.
- Modelado de precios y demanda: `CausiloRegressor` sobre series historicas de ventas y variables exogenas para estimar demanda por SKU o precio optimo, aprovechando el uso por defecto de todas las filas de entrenamiento.
- Triaje clinico sobre datos tabulares: aplicable a conjuntos como los evaluados en TabBioMed y TabBench-Bio, estimando probabilidad de un desenlace a partir de variables clinicas estructuradas (con las cautelas regulatorias correspondientes).
- Deteccion de fraude en transacciones: clasificacion binaria sobre caracteristicas agregadas por cuenta y transaccion, con `predict_proba` para ordenar casos por riesgo antes de la revision manual.
- Mantenimiento predictivo industrial: regresion del tiempo hasta fallo o de la variable de desgaste a partir de lecturas de sensores tabuladas, sustituyendo modelos especificos por un unico `fit` sobre el historico.
- Benchmarking interno de modelos tabulares: al cubrir clasificacion y regresion con una API uniforme, sirve como linea base fuerte frente a gradient boosting en procesos de seleccion de modelo.
- Investigacion academica en aprendizaje tabular: uso permitido para investigacion no comercial, con redistribucion libre de copias originales y derivados bajo la seccion 3 de la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (rango y Elo, con los valores por defecto de Causilo 1.5.1):

| Benchmark | Causilo 1.5 | Causilo 1.5 (Light) |
|---|---:|---:|
| BeyondArena Core2K | #1 · 1454,5 | #3 · 1390,7 |
| ScoringBench | #1 · 2284,0 | #3 · 2205,9 |
| MulTaBench Image | #1 · 1881,5 | #2 · 1840,7 |
| MulTaBench Text | #1 · 1818,9 | #3 · 1786,1 |
| RamanBench | #1 · 1569,7 | #2 · 1540,5 |
| STRABLE | #1 · 1876,1 | #2 · 1825,5 |
| TabBench-Bio | #1 · 1251,0 | #3 · 1229,0 |
| TabBioMed | #1 · 1515,7 | #2 · 1499,3 |
| TALENT | #1 · 1979,0 | #3 · 1931,3 |
| TabArena Full (informe tecnico) | #1 · 2037,1 Elo (E8) | #3 · 1976,8 Elo (E1) |

No se han publicado en la informacion disponible resultados de benchmarks de propósito general como MMLU, HumanEval o GSM8K, que no aplican a un modelo tabular. Los rankings y Elos anteriores proceden de las tablas de clasificacion enlazadas por el autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 2,2 GB e incluye los dos checkpoints (clasificador y regresor); el consumo real depende del checkpoint descargado y del tamano del conjunto de entrenamiento, ya que por defecto se procesan todas las filas elegibles.
- GPU recomendadas: no disponible. La model card no especifica requisitos de GPU ni si la inferencia puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete `causilo` desde PyPI (Python 3.10-3.14), con soporte de checkpoints locales para uso offline. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada no identifica los modelos que ocupan las posiciones segunda y siguientes en los rankings citados, por lo que no es posible construir una comparativa con cifras verificables de competidores concretos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Causilo 1.5 | no disponible | filas de entrenamiento (configurable) | #1 en 9 benchmarks tabulares y TabArena Full (2037,1 Elo) | Nums AI Model License (comercial con licencia aparte) | Hugging Face, PyPI |
| Causilo 1.5 (Light) | no disponible | filas de entrenamiento (configurable) | #2-#3 en los mismos benchmarks; TabArena 1976,8 Elo | Nums AI Model License | Hugging Face, PyPI |
| Causilo 1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como predecesor) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni comportamiento fuera de distribucion; en un modelo tabular el riesgo principal es la extrapolacion a rangos de variables no vistos en entrenamiento.
- No se especifican los idiomas ni la procedencia de los datos de preentrenamiento, lo que impide evaluar sesgos demograficos o geograficos en los conjuntos tabulares.
- El uso comercial o en produccion del modelo, de sus derivados o de sus salidas requiere una licencia separada de Nums AI Inc.; la licencia por defecto solo cubre investigacion no comercial, pruebas, evaluacion y experimentacion.
- Los servicios alojados, gestionados, de API o SaaS requieren licencia separada, sean de pago o gratuitos.
- La redistribucion de copias originales y derivados esta permitida sin permiso previo solo en el marco de investigacion y con las condiciones de la seccion 3 (licencia, avisos e informacion de modificaciones).
- El codigo Python y el wheel son Apache-2.0, pero esa licencia no se extiende a los pesos.
- Al procesar por defecto todas las filas de entrenamiento, el coste de `fit` y el consumo de memoria crecen con el tamano del conjunto; conviene fijar `max_context` en entornos con recursos limitados.
- Los resultados de benchmarks son los declarados por el autor y no se han verificado de forma independiente en la informacion disponible.
- No hay datos publicados sobre latencia, throughput ni requisitos minimos de hardware, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nums-ai/causilo-1.5
- Modelo predecesor (Causilo 1.0): https://huggingface.co/nums-ai/causilo
- Articulo de lanzamiento: https://nums.world/blog/causilo-1-5/
- Informe tecnico (arXiv:2612.08668): https://arxiv.org/abs/2612.08668
- Paquete PyPI: https://pypi.org/project/causilo/
- Repositorio de codigo: https://github.com/nums-ai/causilo
- Documentacion de checkpoints locales: https://github.com/nums-ai/causilo/blob/main/docs/checkpoints.md#download-and-load
- Protocolos de evaluacion detallados: https://huggingface.co/nums-ai/causilo-1.5/blob/main/benchmarks/README.md
- Leaderboard TabArena: https://huggingface.co/nums-ai/causilo-1.5/blob/c2109e225b6cad0e827acf2e454c82fc550f5e7e/benchmarks/tabarena/leaderboard.csv
- Resultados archivados de Causilo 1.5.0 en TabArena: https://huggingface.co/nums-ai/causilo-1.5/tree/4ca2275bae85014a19422e8c18fcf8f24c5c14e1/benchmarks/tabarena
- Contacto del licenciante: contact@nums.world
