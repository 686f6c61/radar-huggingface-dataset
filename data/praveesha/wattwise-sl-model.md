# praveesha/wattwise-sl-model

## Resumen

WattWise SL es un modelo de regresion tabular basado en CatBoost que predice el consumo electrico mensual (en kWh) de un hogar a partir de sus tres lecturas mensuales anteriores. Lo desarrolla el autor de Hugging Face `praveesha` como parte del proyecto WattWise SL, y esta entrenado con datos de contadores no inteligentes de 4.063 hogares de Sri Lanka (areas de servicio de LECO) correspondientes a 25 meses (octubre de 2022 a octubre de 2024).

El modelo resuelve un problema acotado: estimar el consumo del mes siguiente en un contexto residencial, con fines educativos y analiticos. No es un calculador de facturas ni una herramienta de deteccion de fraude. Su interes practico reside en que demuestra un pipeline completo y reproducible (seleccion de hiperparametros con Optuna, validacion cronologica, evaluacion con remuestreo bootstrap) y en que documenta con honestidad sus limites: su MAE no es estadisticamente distinguible del de repetir simplemente el consumo del mes anterior.

No es un modelo de lenguaje ni una red neuronal: es un `CatBoostRegressor` de profundidad 2 y 308 iteraciones, con siete caracteristicas de entrada derivadas de retardos y del mes del objetivo (codificacion seno/coseno). Su relevancia actual es metodologica: sirve como referencia reproducible de prevision de series temporales tabulares con metricas y particiones estrictamente cronologicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arboles de decision con boosting de gradiente (CatBoost, `CatBoostRegressor`) |
| Parametros totales | no disponible (modelo de arboles; no aplica el concepto de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (la ventana de entrada es de tres lecturas mensuales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo numerico/tabular) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.cbm` (formato nativo de CatBoost) |

Detalles adicionales del entrenamiento: funcion de perdida MAE, profundidad 2, tasa de aprendizaje 0,0488, regularizacion L2 de 21,79, 308 iteraciones y semilla 42. Las caracteristicas, en orden exacto segun `feature_schema.json`, son `lag_1`, `lag_2`, `lag_3`, `roll_mean_3`, `roll_std_3`, `month_sin` y `month_cos`. Las predicciones se truncaron a un minimo de 0 kWh.

## Arquitectura y entrenamiento

El modelo es un conjunto de arboles de decision con boosting de gradiente implementado en CatBoost, configurado para regresion con perdida MAE. Los hiperparametros se seleccionaron mediante Optuna (muestreo TPE, 40 ensayos) sobre una ventana de validacion cronologica, y el modelo final se reentreno con los conjuntos de entrenamiento y validacion combinados.

Los datos de entrenamiento proceden del conjunto *Sri Lankan Residential Electricity Consumption* de LIRNEasia, con datos mensuales de contadores no inteligentes de 4.063 hogares a lo largo de 25 meses (octubre de 2022 a octubre de 2024) en areas de servicio de LECO, bajo licencia CC BY 4.0. La particion es cronologica: los objetivos de entrenamiento cubren de enero de 2023 a abril de 2024, la validacion de mayo a julio de 2024 y el conjunto de test de agosto a octubre de 2024, que nunca se uso para ajuste ni para seleccionar hiperparametros. El diseno destaca por evitar la fuga de informacion temporal: solo se emplean valores pasados y el mes calendario del objetivo se codifica de forma ciclica.

## Capacidades

- Prediccion del consumo electrico del mes siguiente de un hogar, en kWh, a partir de tres lecturas mensuales previas.
- Generacion de caracteristicas derivadas de forma determinista: media y desviacion estandar de los tres ultimos meses.
- Codificacion ciclica del mes calendario objetivo (`month_sin`, `month_cos`) para capturar estacionalidad.
- Truncado de predicciones a un minimo de 0 kWh.
- Analisis de importancia de caracteristicas y valores SHAP para explicar el uso de las entradas.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: es un regresor tabular.
- No dispone de capacidades multilingues ni de interfaz conversacional.

## Casos de uso

- Estimacion orientativa de consumo residencial: dado el historial de tres meses de un hogar, obtener una preveo del gasto del mes siguiente para fines analiticos o educativos.
- Sistemas de informacion al cliente en companias electricas: ofrecer una estimacion previa al cierre de mes basada en los ultimos recibos, siempre presentada como aproximacion y no como factura.
- Investigacion academica sobre series temporales: usar el modelo y su evaluacion como linea base reproducible para comparar metodos mas complejos en el mismo conjunto de datos.
- Ensenanza de machine learning tabular: ilustrar un flujo completo de entrenamiento con Optuna, particion cronologica y validacion estadistica con bootstrap por hogar.
- Analisis de sensibilidad y explicabilidad: aplicar SHAP para estudiar que variables (retardos, estacionalidad) dominan la prediccion en distintos segmentos de consumo.
- Dimensionamiento preliminar de programas de eficiencia energetica: agrupar hogares por consumo previsto para priorizar campanas de auditoria, con las cautelas de representatividad descritas abajo.
- Monitorizacion de deriva en produccion: como referencia ligera para detectar hogares cuyo consumo se desvia significativamente de lo previsto, aunque la deteccion de fraude queda expresamente fuera del uso previsto.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test retenido (agosto a octubre de 2024, 12.056 filas):

| Modelo | MAE (kWh) | RMSE (kWh) | R² |
|---|---|---|---|
| Persistencia (ultimo mes) | 18,21 | 49,28 | 0,862 |
| Media de los ultimos 3 meses | 18,90 | 45,66 | 0,881 |
| DecisionTree (linea base) | 19,69 | 47,26 | 0,873 |
| CatBoost (ajustado) | 18,77 | 49,83 | 0,859 |

## Requisitos de hardware

- Inferencia en CPU: el modelo es un conjunto de arboles de profundidad 2 con 308 iteraciones; la carga y la prediccion son ligeras y no requieren GPU.
- VRAM estimada: no disponible; no se necesita aceleracion por GPU.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no es necesaria.
- Opciones de despliegue: libreria CatBoost en Python (`CatBoostRegressor().load_model(...)`), con descarga del artefacto mediante `huggingface_hub.hf_hub_download`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la documentacion del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | MAE (kWh) | RMSE (kWh) | R² | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CatBoost (tuned) | Boosting de gradiente | 18,77 | 49,83 | 0,859 | CC BY 4.0 | Hugging Face (este modelo) |
| Persistencia (ultimo mes) | Heuristica | 18,21 | 49,28 | 0,862 | no aplica | Trivial de implementar |
| Media de los ultimos 3 meses | Heuristica | 18,90 | 45,66 | 0,881 | no aplica | Trivial de implementar |
| DecisionTree (linea base) | Arbol unico | 19,69 | 47,26 | 0,873 | no aplica | No disponible como artefacto |

No se han documentado en la informacion disponible otros modelos comparables especificos para prevision de consumo electrico residencial en Sri Lanka.

## Limitaciones y advertencias

- El MAE del CatBoost mejora al del arbol de decision (IC al 95 % por bootstrap de hogares de la diferencia: -1,43 a -0,23 kWh), pero no es estadisticamente distinguible de repetir el valor del mes anterior (IC: -0,06 a +1,38 kWh). En RMSE y R² no supera a las referencias simples.
- El consumo mensual es altamente autocorrelacionado (correlacion lag-1 de aproximadamente 0,93), lo que explica la dificultad de superar la persistencia.
- La ventana de test abarca solo tres meses y no cubre un ciclo estacional completo.
- Los modelos de arboles no extrapolan: las predicciones se saturan cerca de 1.180 kWh, por lo que se subestima el consumo de hogares de consumo muy alto.
- Entrenado con hogares de contadores no inteligentes supuestamente en areas de servicio de LECO (no verificable a partir del fichero) y no es representativo a nivel nacional. La unidad (kWh) se asume por contexto.
- La importancia de caracteristicas y los valores SHAP describen como usa el modelo las entradas, no las causas del consumo.
- Uso previsto estrictamente educativo y analitico: no es una factura electrica, ni un calculador de tarifas, ni un detector de fraude, ni un predictor de demanda nacional.
- La licencia CC BY 4.0 exige atribucion a LIRNEasia por los datos; los artefactos del modelo se publican bajo la misma licencia.
- El modelo no tiene descargas ni valoraciones registradas en Hugging Face en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/praveesha/wattwise-sl-model
- Conjunto de datos: https://huggingface.co/datasets/praveesha/wattwise-sl-dataset
- Repositorio del proyecto en GitHub: https://github.com/praveesha/WattWiseSL
