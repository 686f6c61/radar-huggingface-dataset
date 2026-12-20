# sorenfyhn/resights_avm

## Resumen

Resights AVM es un modelo de regresión tabular publicado por el usuario sorenfyhn en Hugging Face, orientado a la predicción automática de precios de vivienda (Automated Valuation Model, AVM) para pisos en propiedad ("ejerlejligheder") en Dinamarca. El modelo no es una red neuronal ni un transformer: se trata de un `HistGradientBoostingRegressor` de scikit-learn entrenado sobre datos históricos de ventas proporcionados por la empresa danesa Resights en el marco de un hackathon celebrado en 2024.

El proyecto es una revisión de una participación previa del autor en dicho hackathon, en la que sustituye una red neuronal regresora por un modelo de gradient boosting y corrige errores de implementación. El resultado supera el mejor resultado del top-3 del hackathon en el umbral de ±5 % (38,94 % frente a 42,18 %) y queda ligeramente por debajo en ±10 % y ±20 %.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto reproducible de un caso de uso muy concreto (valoración de inmuebles daneses) que ilustra un flujo completo de ML tabular con ingeniería de características, target encoding y validación temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (`HistGradientBoostingRegressor` de scikit-learn) |
| Parametros totales | No disponible (modelo basado en árboles; el número de parámetros no aplica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (según metadatos); los datos de entrada son códigos y variables numéricas danesas |
| Licencia | MIT |
| Formato de pesos | `joblib` (`models/hgb.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingRegressor` (HGB) de scikit-learn, un algoritmo de boosting sobre árboles de decisión con binning de características, pensado para datos tabulares de tamaño medio. No hay red neuronal, ni atención, ni capas transformer. El objetivo de entrenamiento es el precio de venta y, según la model card, el ajuste de hiperparámetros se realizó optimizando MSLE (error logarítmico cuadrático medio), lo que equivale a trabajar en escala logarítmica de precio.

Los datos provienen del dataset del hackathon de Resights (ventas históricas de ejerlejligheder), disponible en Snowflake Marketplace y como dos CSV descargables (train y test). El pipeline de preparación incluye: normalización de `FLOOR` ("st" a 0, "kl" a -1), creación de `TRADE_YEARS` como días desde 20150101, eliminación de outliers en `CONSTRUCTION_YEAR` (anteriores a 1600) y `NUMBER_ROOMS` (superiores a 15), sustitución de ceros por nulos en `AREA_TINGLYST` y `AREA_RESIDENTIAL`, imputación de `ZIP_CODE` y `STREET_CODE`, y derivación de `AGE_AT_SALE` y `YEARS_SINCE_REBUILDING`. Se descartan `FACILITIES_TOILET`, `FACILITIES_SHOWER` y `FACILITIES_KITCHEN` por desbalanceo extremo. Se aplica target encoding con validación cruzada interna sobre `MUNICIPALITY_CODE`, `ZIP_CODE`, `STREET_CODE` y `BUILDING_ID`, descartando `UNIT_ID` (1,4 ventas por unidad). El autor reconoce que el target encoding introduce un ligero look-ahead en los datos de entrenamiento.

## Capacidades

- Regresión tabular sobre variables numéricas y categóricas codificadas (target encoding, one-hot, escalado, imputación).
- Predicción de precio de venta de pisos en propiedad en Dinamarca a partir de atributos del inmueble y de la transacción.
- Evaluación mediante API de scoring de Resights con umbrales de acierto a ±5 %, ±10 % y ±20 %.
- Ejecución local con `uv` y scripts de estadística descriptiva, visualización, entrenamiento, predicción y envío opcional a la API (`--submit`).
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes: es un estimador tabular puro.

## Casos de uso

- Valoración automática de carteras de pisos daneses: el modelo predice el precio de venta a partir de variables como superficie, año de construcción, planta, código postal y municipio, útil para tasaciones masivas en entidades financieras o aseguradoras.
- Tasación previa a hipoteca: integrado en un flujo de concesión de crédito, sirve como primera estimación del valor de garantía antes de una tasación humana.
- Análisis de mercado inmobiliario: permite generar series de precios estimados por zona (`ZIP_CODE`, `MUNICIPALITY_CODE`) y detectar desviaciones respecto a precios reales de transacción.
- Detección de anomalías en transacciones: comparar el precio real declarado con la predicción del modelo para señalar operaciones atípicas o posible fraude.
- Priorización de revisiones de tasación: ordenar una cartera por discrepancia entre precio estimado y precio pedido para revisar primero los casos más dudosos.
- Reproducción de investigación y benchmarking: el repositorio incluye scripts de EDA, entrenamiento y predicción, lo que permite reproducir el resultado y compararlo con el baseline Ridge y con el top-3 del hackathon.
- Filtrado de anuncios inmobiliarios: estimar un precio de referencia para detectar anuncios claramente sobrevalorados o infravalorados.

## Benchmarks y rendimiento

Predicciones dentro de ±X % del precio real, según la model card:

| Run | ±5 % | ±10 % | ±20 % |
|---|---|---|---|
| Mejor del top-3 del hackathon | 42,18 % | 69,38 % | 91,82 % |
| HGB ajustado en MSLE (resultado del autor) | 38,94 % | 67,02 % | 90,92 % |

El autor indica además que HGB supera claramente a Ridge en el holdout temporal, sin publicar cifras concretas de Ridge.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un `HistGradientBoostingRegressor` en `joblib`, por lo que no requiere GPU.
- VRAM estimada: 0 GB (no aplica).
- GPU recomendadas: ninguna; el entrenamiento y la inferencia se ejecutan en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos; el coste depende del volumen de filas a predecir, no del modelo.
- Opciones de despliegue: scripts Python con `uv` (`src/predict.py`), integración como paso de un pipeline de scikit-learn o serialización con `joblib` para servir desde una API propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (holdout temporal) | Licencia |
|---|---|---|---|---|---|
| Resights AVM (HGB) | Gradient boosting tabular | No aplica | No aplica | 38,94 % / 67,02 % / 90,92 % (±5/±10/±20 %) | MIT |
| Baseline Ridge del proyecto | Regresión lineal | No aplica | No aplica | Inferior a HGB según el autor; cifras no publicadas | No disponible |
| Top-3 del hackathon Resights | No especificado | No disponible | No disponible | 42,18 % / 69,38 % / 91,82 % | No disponible |

No se dispone de comparativas con modelos AVM comerciales ni con otros modelos tabulares de referencia en la información proporcionada.

## Limitaciones y advertencias

- Ámbito geográfico y de producto muy restringido: solo pisos en propiedad daneses (ejerlejligheder); no es extrapolable a otros países ni a otros tipos de inmueble sin reentrenamiento.
- El target encoding sobre `MUNICIPALITY_CODE`, `ZIP_CODE`, `STREET_CODE` y `BUILDING_ID` introduce un ligero look-ahead en entrenamiento, según reconoce el autor, lo que puede inflar ligeramente las métricas.
- El modelo se ajustó en MSLE, por lo que optimiza error relativo en escala logarítmica; las predicciones en precios muy altos o muy bajos pueden estar sesgadas.
- Depende de la disponibilidad y calidad de los datos de Resights (Snowflake o CSV); no se incluyen los datos en el repositorio.
- El repositorio ocupa 0,0 GB y no se especifica el tamaño exacto del artefacto `hgb.joblib`; conviene verificar que los pesos estén realmente publicados antes de usarlo.
- El autor declara no ser programador ni tener fluidez en Python y haber usado IA como apoyo en la codificación, lo que aconseja revisar el código antes de llevarlo a producción.
- Licencia MIT: permite uso comercial, pero sin garantías; el autor no asume responsabilidad sobre el rendimiento en producción.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí riesgo de predicciones erróneas en inmuebles con características atípicas fuera de la distribución de entrenamiento.
- No hay información sobre sesgos por zona, antigüedad o tipo de construcción más allá de los outliers eliminados en el preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/sorenfyhn/resights_avm
- Repositorio del top-3 del hackathon (ValuAItion): https://github.com/simonamtoft/ValuAItion
- Dataset en Snowflake Marketplace: https://app.snowflake.com/marketplace/listing/GZSYZP5GJV/resights-aps-resights-avm
- Datos de entrenamiento (CSV): https://resights-hackathon.s3.eu-central-1.amazonaws.com/avm/ejerlejligheder/Resights_Hackathon_Ejerlejligheder_TRAIN.csv
- Datos de test (CSV): https://resights-hackathon.s3.eu-central-1.amazonaws.com/avm/ejerlejligheder/Resights_Hackathon_Ejerlejligheder_TEST.csv
