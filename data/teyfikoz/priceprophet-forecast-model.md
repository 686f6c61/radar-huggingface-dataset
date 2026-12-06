# teyfikoz/priceprophet-forecast-model

## Resumen

PriceProphet Forecast Model v1.0.0 es un modelo de prediccion de precios basado en gradient boosting (GBM) y distribuido en formato ONNX, desarrollado por el usuario teyfikoz bajo el identificador `teyfikoz/priceprophet-forecast-model`. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un regresor tabular orientado a series temporales que recibe un conjunto fijo de doce caracteristicas derivadas (lags, medias moviles, desviaciones tipicas y componentes de calendario) y devuelve una prediccion puntual junto con un intervalo de confianza. Resuelve el problema concreto de generar pronosticos de precio a corto plazo (por defecto, horizonte de siete dias) a partir de una serie historica de precios.

El modelo se entrena sobre 100 series de precios sinteticas, lo que condiciona fuertemente su utilidad practica: sirve como componente de referencia o demostracion dentro de la libreria `priceprophet`, no como un predictor listo para produccion sobre datos reales. La model card reporta un MAPE medio en validacion cruzada de 0,1598 (aproximadamente un 16 % de error porcentual absoluto medio) y un MAE de entrenamiento de 7,0581.

Es relevante ahora unicamente en el contexto del ecosistema `priceprophet`: su interes es el de un artefacto reproducible y ligero (repositorio de 0,0 GB) que ilustra el pipeline completo de extraccion de caracteristicas, entrenamiento, exportacion a ONNX e inferencia con intervalos de prediccion. No compite con modelos fundacionales de series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting machine (GBM) sobre caracteristicas tabulares; exportado a ONNX |
| Parametros totales | no disponible (no es una red neuronal; el numero de arboles y su profundidad no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de caracteristicas fija de 12 entradas (lags hasta 30 dias) y horizonte de prediccion configurable (7 dias por defecto) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un GBM, es decir, un ensamblado de arboles de decision entrenados de forma secuencial sobre el gradiente del error. La entrada no es la serie de precios en bruto, sino un vector de doce caracteristicas calculadas por la libreria: cuatro retardos (`lag_1`, `lag_7`, `lag_14`, `lag_30`), tres estadisticos de ventana (`rolling_mean_7`, `rolling_std_7`, `rolling_mean_30`), cuatro componentes de calendario (`day_of_week`, `month`, `day_of_month`, `week_of_year`) y una pendiente de tendencia (`trend_slope`). Esta ingenieria de caracteristicas fija el diseno y limita el modelo a series con estacionalidad diaria y semanal razonablemente estable.

El entrenamiento se realizo sobre 100 series de precios sinteticas, sin que la model card detalle el numero de tokens, la composicion del dataset, el numero de arboles, la profundidad maxima, la tasa de aprendizaje ni si hubo ajuste de hiperparametros o validacion temporal. Tampoco se documenta ningun proceso de RLHF, DPO ni similar, algo por otra parte esperable en un regresor. La innovacion tecnica destacable es la envoltura de inferencia: la clase `ForecastModelLoader` devuelve, ademas de la prediccion puntual, un intervalo con cotas inferior y superior, lo que anade incertidumbre cuantificada a la salida.

## Capacidades

- Prediccion de precios a corto plazo a partir de una serie historica de precios y fechas, con horizonte configurable (7 dias por defecto).
- Salida con intervalo de prediccion: cada punto devuelve `predicted`, `lower` y `upper`.
- Extraccion automatica de caracteristicas temporales (lags, medias moviles, desviacion tipica, calendario y tendencia) a partir de la serie de entrada.
- Ejecucion ligera mediante ONNX, apta para entornos sin GPU.
- Integracion con la libreria Python `priceprophet` a traves de `ForecastModelLoader`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un regresor numerico.
- Capacidades multilingues: no aplica; no procesa lenguaje natural.

## Casos de uso

- Prototipado de pipelines de forecasting: usar el modelo como referencia funcional dentro de `priceprophet` para validar la extraccion de caracteristicas y el formato de salida antes de sustituirlo por un modelo entrenado con datos reales.
- Docencia y demostraciones: ilustrar el ciclo completo de un modelo tabular de series temporales (features, entrenamiento GBM, exportacion ONNX, inferencia con intervalos) en un cuaderno o taller.
- Pruebas de integracion y CI: al ser un artefacto ONNX pequeno y con licencia MIT, sirve como fixture ligero para verificar que un servicio de prediccion carga pesos y responde con el esquema esperado.
- Estimacion rapida de tendencia en series con estacionalidad semanal: para series de precios con patrones diarios y semanales marcados, el modelo puede ofrecer una linea base de pronostico a siete dias con su intervalo asociado.
- Generacion de datos sinteticos de prueba: combinado con las 100 series sinteticas de entrenamiento, puede emplearse para poblar entornos de staging con predicciones realistas en formato.
- Comparacion de lineas base: usar su MAPE de validacion cruzada (0,1598) como referencia minima contra la que medir modelos mas complejos en un mismo conjunto de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| MAPE medio en validacion cruzada | 0,1598 | 100 series sinteticas |
| MAE de entrenamiento | 7,0581 | 100 series sinteticas |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las dos metricas anteriores. No hay comparacion con MMLU, HumanEval, GSM8K ni con modelos de forecasting de referencia como Chronos, TimesFM o Prophet.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el repositorio ocupa 0,0 GB y el modelo ONNX es de tamano muy reducido (no se especifica el numero exacto de megabytes).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es mas que suficiente si se desea aceleracion.
- Cabe en cualquier GPU consumer, asi como en entornos sin GPU (portatiles, contenedores, funciones serverless).
- Opciones de despliegue: ONNX Runtime como via principal; la libreria `priceprophet` actua como envoltorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo (arboles sobre 12 caracteristicas) se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PriceProphet Forecast Model v1.0.0 | GBM tabular sobre ONNX | no disponible | 12 caracteristicas, horizonte 7 dias | MIT | Hugging Face (`teyfikoz/priceprophet-forecast-model`) |
| Prophet (Meta) | Modelo aditivo de series temporales | no aplica | serie historica completa | MIT | open source (Python) |
| Chronos (Amazon) | Modelo fundacional de series temporales | no disponible en esta ficha | ventana de contexto propia del modelo | Apache 2.0 | Hugging Face |
| TimesFM (Google) | Modelo fundacional de series temporales | no disponible en esta ficha | ventana de contexto propia del modelo | no disponible en esta ficha | Hugging Face |

La comparacion es orientativa: PriceProphet es un regresor ligero entrenado sobre datos sinteticos, mientras que Prophet, Chronos y TimesFM estan disenados para series reales y con mayor cobertura. No se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 100 series de precios sinteticas: el rendimiento sobre datos reales no esta validado y probablemente difiera del MAPE reportado.
- El MAPE de validacion cruzada de 0,1598 implica un error porcentual absoluto medio de aproximadamente el 16 %, alto para la mayoria de aplicaciones financieras o de pricing en produccion.
- La ingenieria de caracteristicas es fija (12 entradas); no admite variables exogenas como promociones, competencia, tipos de cambio o eventos, lo que limita su aplicabilidad fuera de series puramente autorregresivas.
- No procesa texto ni lenguaje natural: la etiqueta de idioma `en` de la model card es heredada del template y no refleja una capacidad real.
- Riesgo de sobreajuste a los patrones de las series sinteticas y de extrapolacion deficiente ante cambios de regimen o tendencias no vistas en entrenamiento.
- No se documenta calibracion de los intervalos de prediccion (`lower`/`upper`); su cobertura empirica es desconocida.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero al no existir garantias ni validacion sobre datos reales, no debe desplegarse en produccion sin reentrenamiento y evaluacion propias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teyfikoz/priceprophet-forecast-model
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
