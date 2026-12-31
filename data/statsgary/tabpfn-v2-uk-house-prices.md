# StatsGary/TabPFN-v2-uk-house-prices

## Resumen

TabPFN-v2-uk-house-prices es un modelo de regresión tabular desarrollado por StatsGary como parte de la serie tutorial hug-and-tune (cuaderno 28). Consiste en un ajuste fino (*fine-tuning*) de TabPFN v2 regresión, el modelo fundacional tabular de Prior Labs presentado en Nature (Hollmann et al., 2025), especializado en predecir el precio de venta de viviendas en Inglaterra y Gales a partir de variables como tipo de vivienda, tenencia, indicador de obra nueva, distrito postal y fecha de venta.

El modelo se entrenó con 50.000 ventas de 2024 extraídas del conjunto de datos UK Land Registry Price Paid, disponible en Hugging Face, y se evaluó sobre 10.000 ventas posteriores (julio de 2025 a junio de 2026), respetando una división temporal estricta. Es un modelo didáctico, no una herramienta de tasación inmobiliaria: no dispone de variables como superficie, estado de conservación o jardín, por lo que su error típico ronda el 31 % en términos porcentuales.

Su relevancia radica en mostrar cómo un modelo fundacional tabular preentrenado puede adaptarse con muy pocos recursos (12 minutos en una NVIDIA L4) a una tarea concreta y con particiones temporales, además de servir como referencia metodológica para evaluar intervalos de predicción calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TabPFN v2 (modelo fundacional tabular basado en transformer, con ajuste fino) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en TabPFN v2 el contexto corresponde a filas de entrenamiento: bloques de 10.000 ventas, 80 % contexto y 20 % preguntas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico/tabular, sin interfaz de lenguaje natural) |
| Licencia | Prior Labs License 1.1 (`prior-labs-license-1.1`) |
| Formato de pesos | checkpoint `.ckpt` de PyTorch junto con `inference_config.json`, `context.parquet` y `target_encoding.json` |

## Arquitectura y entrenamiento

El modelo parte de Prior-Labs/TabPFN-v2-reg, un modelo fundacional tabular que realiza predicciones *in-context*: recibe un conjunto de filas de contexto (entrenamiento) y filas de consulta, y predice la variable objetivo sin reentrenar los pesos. Sobre esa base se aplicó un ajuste fino supervisado con `tabpfn.finetuning.FinetunedTabPFNRegressor`, optimizando una combinación de pérdida CRPS (para calibrar la distribución predictiva) y error cuadrático, con AdamW y tasa de aprendizaje de 1e-05.

El entrenamiento procesó bloques de 10.000 ventas, reservando el 80 % como contexto y el 20 % como preguntas, con parada temprana sobre 5.000 ventas de validación (enero a junio de 2025). El coste total fue de 12 minutos en una NVIDIA L4. Las características de entrada son el tipo de propiedad, el indicador de obra nueva, el régimen de tenencia (leasehold), los días transcurridos desde el 1 de enero de 2024, el mes y codificaciones *target encoding* fuera de pliegue (*out-of-fold*) para condado, distrito, área postal y distrito postal, con suavizado de 20. La variable objetivo se modela en escala logarítmica (`log_price`).

## Capacidades

- Regresión tabular: predice el precio de venta de viviendas en Inglaterra y Gales a partir de variables categóricas y temporales.
- Predicción probabilística: genera intervalos de predicción calibrados (el 82,6 % de los intervalos del 80 % contienen el precio real, con anchura mediana de ×2,45).
- Generalización temporal: entrenado con ventas de 2024 y evaluado con ventas de 2025-2026, con una partición en la que toda muestra de test es posterior a cualquier muestra de entrenamiento.
- Manejo de variables categóricas de alta cardinalidad mediante *target encoding* fuera de pliegue con suavizado.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agentes ni multilingüismo; es un modelo exclusivamente numérico/tabular.

## Casos de uso

- Evaluación metodológica de modelos fundacionales tabulares: sirve como ejemplo reproducible para comparar TabPFN v2 frente a modelos de árboles (LightGBM, XGBoost, CatBoost) en una tarea real con partición temporal.
- Línea base para modelos de valoración inmobiliaria: proporciona una referencia calibrada de precio por distrito postal y tipo de vivienda que puede compararse con modelos internos más ricos en variables.
- Oferta de intervalos de predicción en herramientas de análisis de mercado: los intervalos del 80 % permiten mostrar rangos de precio plausibles por zona, útiles en cuadros de mando exploratorios.
- Análisis de series por área geográfica: al incluir fecha y codificación de distrito postal, permite estimar la evolución de precios de venta en una zona concreta entre 2024 y 2026.
- Material docente y tutorial: forma parte de la serie hug-and-tune (cuaderno 28) para enseñar ajuste fino de TabPFN v2, *target encoding* fuera de pliegue y evaluación con intervalos de confianza por *bootstrap*.
- Filtrado preliminar de anomalías en registros de ventas: comparar el precio registrado con el rango predicho puede señalar transacciones atípicas antes de su revisión manual.
- Prototipado rápido en entornos con recursos limitados: el ajuste fino completo cabe en una GPU L4 en 12 minutos, lo que facilita experimentos iterativos en entornos de desarrollo modestos.

## Benchmarks y rendimiento

Evaluación sobre 10.000 ventas del periodo 2025-07-01 a 2026-06-30. El error porcentual típico se calcula como `exp(media de |log predicho − log real|) − 1`; los intervalos de confianza al 95 % provienen de un *bootstrap* sobre las ventas.

| Modelo | Error % típico (menor es mejor) | IC 95 % | Error % mediano | Error absoluto medio |
|---|---|---|---|---|
| LightGBM | 30,6 | 29,9 a 31,2 | 20,0 | £101.049 |
| XGBoost | 30,6 | 30,0 a 31,3 | 19,7 | £101.435 |
| CatBoost | 30,7 | 30,1 a 31,3 | 19,9 | £101.286 |
| TabPFN v2 ajustado (este modelo) | 31,0 | 30,4 a 31,7 | 20,4 | £102.916 |
| TabPFN v2 zero-shot (modelo del Hub) | 31,7 | 31,1 a 32,4 | 21,1 | £105.334 |
| Mediana del distrito postal (sin modelo) | 45,0 | 44,1 a 45,9 | 28,4 | £136.558 |
| Regresión Ridge | 49,1 | 48,2 a 49,9 | 29,4 | £134.418 |

Comparaciones adicionales publicadas en la model card:

- Frente al modelo zero-shot del Hub: mejora el error absoluto medio logarítmico en −0,0056 (IC 95 %: −0,0066 a −0,0047).
- Frente al mejor modelo de árboles (LightGBM): empeora en +0,0033 (IC 95 %: +0,0021 a +0,0046), es decir, no lo supera.
- Cobertura del intervalo del 80 %: 79,8 % con anchura mediana ×2,42 (zero-shot) y 82,6 % con anchura mediana ×2,45 (este modelo).
- El 0,1 % de las ventas de test pertenecen a un distrito postal sin ninguna venta en el conjunto de entrenamiento.

## Requisitos de hardware

- El autor reporta un tiempo de ajuste fino de 12 minutos en una NVIDIA L4 para 50.000 ventas.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento); no se indican otras alternativas en la información disponible.
- Viabilidad en GPU de consumo (RTX 4090, etc.): no disponible.
- Opciones de despliegue: librería `tabpfn` en Python, con el checkpoint `.ckpt` y los ficheros auxiliares `inference_config.json`, `context.parquet` y `target_encoding.json` obtenidos con `huggingface_hub.snapshot_download`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo tabular.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Error % típico | Error absoluto medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabPFN v2 ajustado (este modelo) | Fundacional tabular con ajuste fino | 31,0 | £102.916 | Prior Labs License 1.1 | Hugging Face (`StatsGary/TabPFN-v2-uk-house-prices`) |
| TabPFN v2 zero-shot | Fundacional tabular preentrenado | 31,7 | £105.334 | Prior Labs License 1.1 | Hugging Face (`Prior-Labs/TabPFN-v2-reg`) |
| LightGBM | Gradient boosting de árboles | 30,6 | £101.049 | MIT | Librería de código abierto |
| XGBoost | Gradient boosting de árboles | 30,6 | £101.435 | Apache 2.0 | Librería de código abierto |
| CatBoost | Gradient boosting de árboles | 30,7 | £101.286 | Apache 2.0 | Librería de código abierto |
| Ridge | Regresión lineal regularizada | 49,1 | £134.418 | Librería de código abierto | Librería de código abierto |

Los datos de licencia y disponibilidad de LightGBM, XGBoost, CatBoost y Ridge corresponden a sus libros de código público habituales y no constan en la información proporcionada sobre esta ficha. El modelo comparado con mejor error porcentual típico es LightGBM (30,6), seguido de XGBoost (30,6) y CatBoost (30,7), todos por delante de este modelo (31,0).

## Limitaciones y advertencias

- Es un modelo didáctico, no un sistema de valoración profesional: carece de variables fundacionales como superficie construida, número de habitaciones, estado de conservación o jardín.
- Error elevado: el error porcentual típico es del 31,0 % y el error absoluto medio supera los 100.000 £, lo que lo hace inadecuado para decisiones de compraventa o financiación.
- Los modelos de árboles superan a este ajuste fino (LightGBM logra 30,6 % frente a 31,0 %), por lo que TabPFN v2 no es la mejor opción para esta tarea concreta.
- Riesgo de sesgo geográfico: el 0,1 % de las ventas de test pertenece a distritos postales sin datos de entrenamiento, donde las predicciones son menos fiables.
- Las codificaciones *target encoding* deben reproducirse exactamente con `target_encoding.json` para obtener resultados comparables; un uso distinto de los datos de entrada puede degradar el rendimiento.
- Licencia Prior Labs License 1.1: restringe el uso comercial y exige revisar sus términos antes de cualquier despliegue en producción; la licencia se incluye como `LICENSE.txt` en el repositorio.
- Los datos de origen (HM Land Registry) están sujetos a la Open Government Licence v3.0 y contienen copyright de la Corona 2026; no incluyen direcciones postales completas.
- Calibración imperfecta de intervalos: la cobertura del intervalo nominal del 80 % es del 82,6 %, con una anchura mediana que multiplica por 2,45 la predicción puntual.
- Cobertura lingüística y geográfica limitada: solo Inglaterra y Gales, y sin interfaz de lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/TabPFN-v2-uk-house-prices
- Licencia: https://huggingface.co/StatsGary/TabPFN-v2-uk-house-prices/blob/main/LICENSE.txt
- Modelo base: https://huggingface.co/Prior-Labs/TabPFN-v2-reg
- Conjunto de datos: https://huggingface.co/datasets/japan-opendata/uk-land-registry-price-paid
- Serie tutorial hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Artículo de referencia: Hollmann et al., *Accurate predictions on small data with a tabular foundation model*, Nature 2025 (no se proporciona URL directa en la información disponible).
- Enlaces adicionales relevantes: no disponible.
