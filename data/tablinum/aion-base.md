# tablinum/aion-base

## Resumen

AION-Base (`tablinum/aion-base`) es un modelo fundacional de prediccion de series temporales en modo zero-shot, publicado por el autor `tablinum` bajo licencia Apache 2.0. Forma parte de la suite AION, compuesta por cinco tamanos (`tiny`, `mini`, `small`, `base` y `large`), disenada para emitir pronosticos tanto puntuales como probabilisticos sobre series historicas sin necesidad de reentrenamiento. El modelo se distribuye a traves de la libreria `aion-forecast` y se integra como estimador dentro de AutoGluon-TimeSeries.

Su relevancia radica en que el autor declara mejoras sistematicas frente a Amazon Chronos-3 en los tres conjuntos de evaluacion de referencia del ecosistema (GIFT-Eval, fev-bench y TIME, con 295 tareas en total). En concreto, AION-Base reporta un 37,834 % de MASE Skill en GIFT-Eval (97 tareas), un 44,286 % en fev-bench (100 tareas) y un 38,248 % en TIME (98 tareas), con metricas probabilisticas asociadas (WQL, SQL y CRPS). La model card no detalla el numero de parametros ni la longitud de contexto, por lo que estos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (suite causal multi-paradigma con enrutado por regimen de frecuencia y ensamblado bayesiano empirico; no se especifica la arquitectura neuronal concreta del checkpoint) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea numerica de series temporales, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en la informacion proporcionada (la libreria `aion-forecast` menciona soporte opcional de safetensors) |

## Arquitectura y entrenamiento

La model card describe AION como una suite estrictamente causal de prediccion zero-shot. El flujo de inferencia se organiza en etapas: enrutado por regimen de frecuencia (`is_subdaily_freq`), que separa series subdiarias de series con covariables conocidas (diarias, semanales, mensuales y trimestrales); un pool de expertos multi-paradigma con pesos abiertos y licencias permisivas (ancla Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0, lineas base estadisticas y un componente propio denominado AION-Phase-106-Independent); validacion online con ventana expansiva y guarda contra ventanas planas (`min_target_std=1e-6`); y una compuerta de Empirical-Bayes consciente de clusters (`fit_s7_eb_v2`) que contrae los pesos de los expertos challenger hacia el ancla segun el tamano muestral efectivo y la varianza agrupada. La ultima etapa citada en la tarjeta es una proyeccion en el simplejo con log-MASE por rangos de horizonte, cuyo texto queda truncado en la informacion disponible.

No se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni proceso de ajuste (RLHF/DPO no aplica a esta tarea). Tampoco se especifica si el checkpoint contiene pesos neuronales propios o si actua como orquestador de los modelos del pool; la tarjeta menciona backbones neuronales opcionales en GPU dentro del extra `[full]` de la libreria.

## Capacidades

- Prediccion de series temporales en modo zero-shot, sin ajuste especifico por dominio.
- Pronostico puntual mediante MASE y pronostico probabilistico mediante cuantiles configurables (`quantile_levels`) y metricas WQL, SQL y CRPS.
- Soporte de multiples frecuencias: subdiarias y de grano grueso (diaria, semanal, mensual, trimestral).
- Manejo de covariables futuras conocidas en series de grano grueso mediante anclas nativas.
- Inferencia estrictamente causal: cada ventana de prediccion solo ve el prefijo historico anterior al corte `t_w`.
- Entrada tabular con columnas de identificador de serie (`id_column`), marca temporal (`timestamp_column`) y objetivo (`target`), compatible con Pandas.
- Integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel`.
- Interfaz de linea de comandos (`aion-forecast`) para generar ficheros CSV de pronostico.
- No se declaran capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Planificacion de demanda minorista: el pipeline admite multiples series identificadas por `id_column` y devuelve cuantiles (por ejemplo 0,1, 0,5 y 0,9) para dimensionar stock por percentil de riesgo; el comportamiento zero-shot permite aplicarlo a referencias nuevas sin historico de entrenamiento propio.
- Prevision de pasajeros y ocupacion: el ejemplo oficial de la tarjeta predice 36 pasos sobre `AirPassengers` a partir de un CSV, un patron directamente trasladable a ocupacion hotelera o demanda de transporte con series mensuales.
- Gestion de energia y demanda electrica: el enrutado `is_subdaily_freq` separa series horarias o de menor granularidad, adecuado para pronosticos de carga con horizonte corto y cuantiles para reserva de capacidad.
- Monitorizacion de infraestructura y capacidad: series de latencia, trafico o uso de CPU de granularidad subdiaria pueden pronosticarse en modo causal para alimentar alertas o politicas de escalado.
- Integracion en pipelines de AutoGluon-TimeSeries: el estimador `AionAutoGluonModel` permite incluir AION-Base como hiperparametro en un `TimeSeriesPredictor` existente y compararlo con MASE frente a otros modelos del mismo framework.
- Generacion por lotes desde linea de comandos: `aion-forecast input.csv --horizon 24 --output forecast.csv --model base` cubre escenarios de reporting programado donde no se quiere escribir codigo Python.
- Evaluacion comparativa de modelos de forecasting: las metricas de skill sobre los tres benchmarks oficiales permiten usarlo como referencia en estudios internos de seleccion de modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros; `verified: false` en el model-index).

| Benchmark (tareas) | Metrica | AION-Base | Chronos-3 `base` (tarjeta) | Diferencia relativa vs. tarjeta |
|---|---|---|---|---|
| GIFT-Eval (97) | MASE Skill (%) | 37,834 | 35,6 | +6,28 % |
| GIFT-Eval (97) | WQL Skill (%) | 57,529 | No disponible | No disponible |
| fev-bench (100) | MASE Skill (%) | 44,286 | 42,6 | +3,96 % |
| fev-bench (100) | SQL Skill (%) | 54,272 | No disponible | No disponible |
| TIME (98) | MASE Skill (%) | 38,248 | 38,4 | -0,40 % |
| TIME (98) | CRPS Skill (%) | 48,512 | No disponible | No disponible |

La tarjeta indica ademas que, frente al Chronos-3 emparejado, AION-Base obtiene +3,00 % / +2,59 % en GIFT-Eval (MASE / probabilistica), +2,87 % / +2,50 % en fev-bench y +0,23 % / +0,22 % en TIME. El autor declara que 15 de las 15 celdas benchmark x tamano superan a Chronos-3 emparejado.

Resultados del resto de la familia AION (MASE Skill %, GIFT-Eval / fev-bench / TIME), segun la tarjeta:

| Tamano | GIFT-Eval (97) | fev-bench (100) | TIME (98) |
|---|---|---|---|
| tiny | 34,668 | 41,588 | 36,936 |
| mini | 35,486 | 42,595 | 37,267 |
| small | 36,664 | 43,814 | 37,823 |
| base | 37,834 | 44,286 | 38,248 |
| large | 38,205 | 44,656 | 38,555 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la tarjeta no declara numero de parametros ni huella de memoria.
- GPU recomendadas: no disponibles. La libreria menciona backbones neuronales opcionales en GPU dentro del extra `[full]`, pero no especifica modelos de GPU ni requisitos minimos.
- Ejecucion en GPU de consumo: no confirmada en la informacion disponible. La instalacion base (`pip install aion-forecast`) no menciona dependencias GPU obligatorias.
- Opciones de despliegue: libreria Python `aion-forecast` (`AionPipeline`), CLI `aion-forecast` e integracion con AutoGluon-TimeSeries (`AionAutoGluonModel`). No se declaran soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GIFT-Eval MASE Skill | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AION-Base (`tablinum/aion-base`) | No disponible | No disponible | 37,834 % (declarado) | Apache 2.0 | Hugging Face, libreria `aion-forecast` |
| Amazon Chronos-3 `base` | No disponible | No disponible | 35,6 % (cifra de tarjeta citada por AION) | No disponible en esta ficha | Referenciado en la model card de AION |
| AION-Large (`tablinum/aion-large`) | No disponible | No disponible | 38,205 % (declarado) | Apache 2.0 | Hugging Face |
| AION-Tiny (`tablinum/aion-tiny`) | No disponible | No disponible | 34,668 % (declarado) | Apache 2.0 | Hugging Face |

No se dispone de datos de parametros, contexto ni resultados propios de Chronos-3 mas alla de las cifras que cita la tarjeta de AION, por lo que la comparativa de rendimiento queda limitada a esas cifras declaradas por el autor.

## Limitaciones y advertencias

- Todos los resultados de benchmarks tienen `verified: false`: son cifras declaradas por el autor, no reproducidas por un tercero.
- No se especifican parametros, contexto, cuantizaciones ni formato de pesos, lo que impide estimar coste de inferencia a partir de la informacion disponible.
- El repo aparece con 0 descargas y 0 likes y un tamano de 0.0 GB en el momento de la consulta; conviene comprobar la disponibilidad real de los ficheros de pesos antes de integrarlo en produccion.
- El modelo depende de un pool de expertos de terceros (Chronos, TimesFM-2.5, TiRex-2, Toto-2, FlowState, T0): la licencia Apache 2.0 del checkpoint no exime de revisar las condiciones de cada componente del pool en despliegues comerciales.
- No se declaran sesgos conocidos ni tasas de alucinacion, si bien en forecasting el riesgo principal es de calibracion: las ventanas planas o con ceros nocturnos se excluyen explicitamente (`min_target_std=1e-6`), lo que puede degradar la prediccion en series con actividad nula frecuente.
- No se declara soporte multilingue ni de idiomas, ni capacidades fuera de series temporales.
- La tarjeta menciona la fase "Phase 116" como estado de evaluacion; no se documenta la estabilidad de la API de `aion-forecast` ni de la integracion con AutoGluon-TimeSeries.
- Las busquedas web realizadas solo devuelven resultados sobre la palabra "tablinum" en contexto arqueologico y de diccionario, sin informacion adicional sobre el autor ni sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/aion-base
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- AION-Tiny: https://huggingface.co/tablinum/aion-tiny
- AION-Mini: https://huggingface.co/tablinum/aion-mini
- AION-Small: https://huggingface.co/tablinum/aion-small
- AION-Large: https://huggingface.co/tablinum/aion-large
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset de ejemplo (AirPassengers): https://autogluon.s3.us-west-2.amazonaws.com/datasets/timeseries/misc/AirPassengers.csv
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada. Los resultados de busqueda web encontrados versan unicamente sobre el termino arqueologico "tablinum" (https://es.wikipedia.org/wiki/Tablinum, https://en.wikipedia.org/wiki/Tablinum, https://fr.wiktionary.org/wiki/tablinum) y no guardan relacion con el modelo.
