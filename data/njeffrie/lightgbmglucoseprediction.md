# njeffrie/LightGBMGlucosePrediction

## Resumen

LightGBMGlucosePrediction es un modelo de prediccion de glucosa a multiples horizontes temporales para datos de monitorizacion continua de glucosa (CGM, del ingles continuous glucose monitoring). Lo desarrolla el usuario njeffrie en el contexto del proyecto MetaboNet, un banco de pruebas de forecasting sobre series temporales metabolicas. No es una red neuronal: se trata de un `MultiOutputRegressor(LGBMRegressor)` empaquetado para ser compatible con la libreria `transformers` mediante `trust_remote_code=True`.

El modelo resuelve un problema concreto: dado un historial de 24 muestras CGM (equivalentes a 2 horas con muestreo cada 5 minutos), junto con variables opcionales de insulina y carbohidratos, predecir la glucosa en 12 horizontes consecutivos de 5 minutos hasta 60 minutos. El repositorio contiene cuatro ablaciones de caracteristicas (`cgm`, `insulin`, `carbs`, `all`), cada una con 12 boosters independientes, un total de 48 ficheros de modelo.

Su relevancia es practica para investigacion en diabetes y sistemas de soporte a la decision: ofrece una linea base tabular interpretable y ligera (inferencia solo en CPU) frente a aproximaciones neuronales mas costosas. No dispone de datos publicos de rendimiento ni de adopcion en el Hub (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (LightGBM), envoltorio `MultiOutputRegressor` con 12 boosters (uno por horizonte) |
| Parametros totales | no disponible (modelo de arboles; no aplica el concepto de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 pasos de entrada (history_length=24, muestreo de 5 min); salida de 12 horizontes |
| Tipos de cuantizacion | no aplica (arboles de decision; no se cuantiza) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros de texto de LightGBM (`Booster.save_model`, `.txt`), 48 ficheros en `boosters/<ablacion>/horizon_<NN>.txt` |

## Arquitectura y entrenamiento

El modelo es un ensemble de gradient boosting sobre arboles de decision implementado con LightGBM. Para cada uno de los 12 horizontes de prediccion (5, 10, ..., 60 minutos) se entrena un booster independiente, y el conjunto se envuelve en un `MultiOutputRegressor` de scikit-learn. La entrada se compone de las ultimas 24 muestras de CGM ordenadas de mas antigua a mas reciente (`CGM_t0`..`CGM_t23`), mas dos caracteristicas ciclicas de hora (`hour_sin`, `hour_cos`) derivadas del timestamp mas reciente. Las ablaciones anaden 24 lags de insulina y/o 24 lags de carbohidratos, resultando en 26, 50, 50 y 74 caracteristicas respectivamente para `cgm`, `insulin`, `carbs` y `all`.

El entrenamiento se realizo con `train/train_tabular.py` sobre el split de entrenamiento publico del benchmark MetaboNet. Los boosters originales se entrenaron con arrays de numpy, por lo que los nombres de caracteristica embebidos estan anonimizados (`Column_0..`); los nombres explicitos de `config.json` provienen de artefactos Ridge emparejados con el mismo esquema de preprocesado y orden de columnas. No se documenta en la model card el numero de muestras de entrenamiento, la composicion del dataset ni si hubo ajuste fino posterior. El repositorio del Hub se genera con `scripts/build_other_models_hub.py`, que copia los ficheros de booster textuales y escribe la configuracion.

## Capacidades

- Prediccion de glucosa a 12 horizontes (5 a 60 minutos) a partir de historial CGM.
- Forecasting univariante con la ablacion `cgm` (26 caracteristicas) y multivariante con insulina y/o carbohidratos.
- Extraccion de caracteristicas temporales: la pipeline declarada es `time-series-forecasting` y la libreria expone `feature-extraction` como tag.
- Integracion con la API de `transformers` mediante `AutoConfig`/`AutoModel` y `trust_remote_code=True`.
- Inferencia exclusiva en CPU, sin requisito de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en control de diabetes tipo 1: usar la ablacion `all` para estimar el efecto combinado de insulina y carbohidratos en la glucosa futura y comparar con modelos neuronales en el benchmark MetaboNet.
- Linea base en publicaciones de forecasting CGM: el modelo sirve como referencia tabular interpretable contra la que medir la mejora de arquitecturas profundas.
- Sistemas de alerta temprana de hipoglucemia: con la prediccion a 30-60 minutos y la ablacion `cgm`, un sistema podria disparar avisos cuando la trayectoria predicha cae por debajo de umbrales configurables.
- Simulacion y analisis de sensibilidad: al ser arboles de decision, permite inspeccionar la importancia de lags concretos de CGM, insulina o carbohidratos sin coste de GPU.
- Prototipado rapido en entornos con recursos limitados: la inferencia solo en CPU y el tamano de 0,3 GB permiten desplegarlo en portatiles o contenedores pequenos para validar pipelines de datos antes de invertir en modelos mayores.
- Educacion y docencia: ejemplo reproducible de empaquetado de un modelo no neuronal en el ecosistema `transformers` con `auto_map` y codigo remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (MAE, RMSE, MARD ni similares) sobre el split de test de MetaboNet ni comparaciones con otras lineas base.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- GPU: no necesaria. Cualquier CPU moderna es suficiente para los 12 boosters.
- Memoria RAM: el repositorio ocupa 0,3 GB; la carga en memoria de los 48 ficheros de texto es del orden de cientos de MB.
- Dependencias: `lightgbm>=4.0` instalado localmente y `transformers` con `trust_remote_code=True`.
- Despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama (no es un modelo de lenguaje). El uso previsto es via la API de `transformers` o el wrapper local `models/lightgbm.py` del repositorio MetaboNet-Bench.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de forecasting CGM ni resultados que permitan una comparacion cuantitativa. Como referencia cualitativa, el propio repositorio MetaboNet-Bench incluye otras lineas base (por ejemplo, artefactos Ridge mencionados en la model card) con el mismo esquema de preprocesado, pero no se aportan metricas comparativas.

## Limitaciones y advertencias

- Modelo de investigacion, no validado clinicamente: no debe usarse para decisiones medicas sin evaluacion independiente y regulacion correspondiente.
- Entrada restringida a las ultimas 24 muestras; no aprovecha historiales mas largos aunque se proporcionen.
- Los nombres de caracteristica embebidos en los boosters estan anonimizados (`Column_0..`); la correspondencia con nombres semanticos depende de los artefactos Ridge y del orden de columnas documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar `model.py` antes de usarlo en produccion.
- Sin datos publicados de rendimiento, calibracion ni sesgos poblacionales; se desconoce la composicion demografica del split de entrenamiento de MetaboNet.
- Riesgo de extrapolacion deficiente fuera de la distribucion de entrenamiento (por ejemplo, pacientes con perfiles metabolicos atipicos o sensores con ruido distinto).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no obstante, la ausencia de validacion clinica limita su uso en productos sanitarios.
- Cero descargas y cero likes en el Hub en el momento de la consulta; no hay evidencia de adopcion ni mantenimiento por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/njeffrie/LightGBMGlucosePrediction
- Repositorio MetaboNet-Bench: https://github.com/njeffrie/MetaboNet-Bench
- Wrapper local del modelo: https://github.com/njeffrie/MetaboNet-Bench/blob/main/models/lightgbm.py
- Script de entrenamiento tabular: https://github.com/njeffrie/MetaboNet-Bench/blob/main/train/train_tabular.py
- Script de empaquetado en el Hub: https://github.com/njeffrie/MetaboNet-Bench/blob/main/scripts/build_other_models_hub.py
