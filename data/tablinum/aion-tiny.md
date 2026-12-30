# tablinum/aion-tiny

## Resumen

AION-Tiny (`tablinum/aion-tiny`) es la variante de menor tamano de AION, una familia de ensembles de forecasting probabilistico zero-shot publicada por tablinum en cinco tamanos (tiny, mini, small, base y large). No se trata de un transformer generativo de texto, sino de un ensemble de modelos de series temporales que ancla su prediccion en `amazon/chronos-3-tiny` y pondera dinamicamente, de forma estrictamente causal, un conjunto de expertos abiertos (Chronos-2, T0-Gamma, Toto-2.0, TX2_fev, Ridge-Fourier y Damped-Theta en el pool `clean` por defecto).

El problema que resuelve es el de obtener predicciones probabilisticas con cuantiles sin reentrenamiento sobre series arbitrarias, evaluando los expertos solo sobre el prefijo observado de cada serie y asignando peso unicamente cuando un experto supera al ancla. En la fase 116 de investigacion, el autor declara mejoras de entre el 3,75 % y el 7,33 % de MASE skill frente a la model card publicada de Chronos-3 tiny en GIFT-Eval, fev-bench y TIME.

Su relevancia actual radica en que toda la pila es Apache-2.0/MIT, con 166 descargas y actualizacion el 29 de diciembre de 2026, y en que el repositorio no almacena pesos: solo contiene el `config.json` del ensemble, la model card y metadatos de evaluacion, descargando los pesos de cada experto desde sus propios repositorios de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de forecasting de series temporales anclado en `amazon/chronos-3-tiny` con ponderacion causal de expertos |
| Parametros totales | no disponible (depende del pool de expertos descargado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea numerica: no aplica idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el repo almacena `config.json`, model card y metadatos (tamano del repo: 0.0 GB) y descarga los pesos de los expertos bajo demanda |

## Arquitectura y entrenamiento

AION-Tiny es un meta-modelo de ensemble, no una red neuronal entrenada de forma end-to-end. Su ancla es `amazon/chronos-3-tiny` (la misma pareja de tamanos que el resto de la familia) y los expertos evaluados son modelos de forecasting preentrenados o componentes estadisticos: Chronos-2, T0-Gamma, Toto-2.0, `NX-AI/TiRex-2-fevbench` (TX2_fev), Ridge-Fourier y Damped-Theta en el pool `clean` v1.1 del `config.json`. El pool opcional `experts="full"` anade TimesFM-2.5, FlowState y PatchTST-FM, hasta 10 expertos, con aproximadamente 14 GB de pesos.

La innovacion tecnica es el esquema de ponderacion: los expertos se evaluan estrictamente de forma causal sobre el prefijo retenido de la serie del usuario, de modo que solo reciben peso cuando baten al ancla en ese prefijo; los pesos exactos quedan expuestos en `pipeline.last_weights`. El pool `clean` declara `trained_on_datasets = []`, es decir, sin solapamiento de preentrenamiento con `fev-bench`. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni detalles del mecanismo de agregacion mas alla de lo descrito.

## Capacidades

- Forecasting univariante y probabilistico zero-shot con cuantiles configurables (`quantile_levels`, restringidos al rango 0,1-0,9).
- Prediccion multivariante y uso de covariables futuras conocidas (`known_dynamic_columns`) mediante `pipeline.predict_fev(task)` y `cross_learning=True` sobre el ancla Chronos-3.
- Evaluacion nativa sobre tareas de `autogluon/fev`, separando el ajuste en el pliegue de validacion (`training_time_s`) del forecasting en la ventana de test (`inference_time_s`).
- Exposicion de los expertos seleccionados y sus pesos causales (`last_weights`) para auditabilidad.
- Integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel`.
- CLI de una linea (`aion-forecast input.csv --horizon 24 --output forecast.csv --model tiny --experts core`).
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es un modelo especializado en series temporales.

## Casos de uso

- Prevision de demanda de corto plazo: `AionPipeline.predict_df` con `prediction_length` de 24 a 48 pasos y cuantiles 0,1/0,5/0,9 devuelve intervalos de prediccion para planificacion de stock sin entrenar con datos propios.
- Planificacion de capacidad en infraestructura: series horarias de CPU, memoria o red pasadas al pipeline en bloque (se recomienda al menos 6 series relacionadas para que el gate causal discrimine expertos) permiten obtener picos con bandas de incertidumbre.
- Prevision financiera o de consumo con covariates conocidas: `predict_fev` admite `known_dynamic_columns` (por ejemplo, calendario o promociones conocidas de antemano), lo que lo hace adecuado para escenarios con regresores futuros.
- Benchmarking interno de modelos de series temporales: el adaptador nativo de fev y la separacion entre validacion y test permiten usar AION-Tiny como referencia reproducible en pipelines de evaluacion.
- Prototipado en notebooks y demos: con `pip install aion-forecast` (nucleo) y `experts="core"` se obtiene un forecast funcional con descarga reducida, adecuado para pruebas exploratorias sobre el subconjunto M4 horario que cita la documentacion.
- Integracion en AutoGluon-TimeSeries: registrando `AionAutoGluonModel` como hiperparametro de `TimeSeriesPredictor`, el ensemble compite contra otros modelos del predictor con metrica MASE.
- Servicio de forecasting por lotes via CLI: el comando `aion-forecast` sobre un CSV con horizonte fijo encaja en tareas programadas de generacion de informes.

## Benchmarks y rendimiento

Resultados declarados por el autor (fase 116, no verificados):

| Benchmark (tareas) | Metrica | Valor AION-Tiny | Referencia Chronos-3 tiny (card) | Delta vs. card |
|---|---|---|---|---|
| GIFT-Eval (97, `fb={}`) | MASE Skill (%) | 34,668 (`S7_online_fg_subd`) | 32,3 | +7,33 % |
| GIFT-Eval (97) | WQL Skill (%) | 55,128 | no disponible en la informacion (comparado con C3 emparejado: +2,87 %) | +2,87 % vs. C3 emparejado |
| fev-bench (100) | MASE Skill (%) | 41,588 (`S7_subdaily`) | 38,8 | +7,19 % |
| fev-bench (100) | SQL Skill (%) | 51,937 | no disponible en la informacion (comparado con C3 emparejado: +4,07 %) | +4,07 % vs. C3 emparejado |
| TIME (98, `fb={}`) | MASE Skill (%) | 36,936 (`S7_online`) | 35,6 | +3,75 % |
| TIME (98) | CRPS Skill (%) | 47,379 | no disponible en la informacion (comparado con C3 emparejado: +2,01 %) | +2,01 % vs. C3 emparejado |

Adicionalmente, el autor declara 15/15 victorias frente a la model card publicada y 15/15 frente a C3 emparejado en skill de MASE sobre las 295 tareas oficiales de Chronos-3, y que las cinco tallas (5/5) superan un +5,0 % relativo de MASE skill en GIFT-Eval. Todas las metricas figuran como no verificadas (`verified: false`).

## Requisitos de hardware

- VRAM: no disponible de forma explicita. El pool `full` de 10 expertos ocupa aproximadamente 14 GB en disco; el pool `core` (ancla Chronos-3, Chronos-2 y dos expertos estadisticos) y el pool `clean` requieren menos, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible. La documentacion no especifica GPU; por el tamano del ancla (variante `tiny`) es plausible ejecucion en GPU de consumo y en CPU, pero no esta confirmado en la informacion proporcionada.
- Despliegue: libreria Python `aion-forecast` (PyPI), CLI `aion-forecast`, adaptador `aion.integrations.AionAutoGluonModel` para AutoGluon-TimeSeries y Space interactivo `tablinum/aion-forecast`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la API `predict_fev` devuelve `train_time_s` e `infer_time_s` por tarea para medirlos.

## Comparativa con modelos similares

| Modelo | Papel / tamano | Contexto | MASE skill GIFT-Eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **AION-Tiny** | Ensemble sobre Chronos-3 tiny con 6-10 expertos | no disponible | 34,668 % | Apache-2.0 | HF `tablinum/aion-tiny`, PyPI `aion-forecast` |
| Amazon Chronos-3 tiny | Ancla del ensemble | no disponible | 32,3 % (card) | Apache-2.0 | HF `amazon/chronos-3-tiny` |
| Chronos-2 | Experto del pool `clean` | no disponible | no disponible | Apache-2.0 | HF `amazon/chronos-2` |
| Toto-2.0 | Experto del pool `clean` | no disponible | no disponible | Apache-2.0 (segun la model card) | HF |
| TimesFM-2.5 | Experto del pool `full` | no disponible | no disponible | Apache-2.0 (segun la model card) | HF |

Nota: la informacion proporcionada no incluye los valores de benchmark de los expertos individuales ni de otros modelos comparables, por lo que la comparativa se limita a parametros de disponibilidad y a la referencia al ancla.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo `config.json`, model card y metadatos. Los pesos de cada experto se descargan de repositorios de terceros, con el coste de almacenamiento y la dependencia de red que ello implica.
- Sesgos: no se documentan sesgos; al operar sobre series numericas, el riesgo principal es el sesgo de dominio de los datos de preentrenamiento de los expertos.
- Riesgo de alucinacion en sentido estadistico: los cuantiles estan restringidos a 0,1-0,9, por lo que no se pueden pedir colas mas extremas; con menos de 6 series relacionadas el gate causal no discrimina y el modelo devuelve el forecast de Chronos-3 sin cambios.
- `predict_df` es solo sobre el target: las covariables futuras y el aprendizaje cruzado multivariante solo estan disponibles via `predict_fev`.
- En AutoGluon-TimeSeries se fija `chronos-2` como ancla por requisito de version de `chronos-forecasting` 2.x, y todas las tallas (`tiny`-`large`) producen el mismo forecast en ese contexto.
- Las metricas declaradas tienen `verified: false`: proceden de la fase 116 de codigo de investigacion del autor y no han sido verificadas de forma independiente.
- Licencia Apache-2.0 en el repo de AION, pero el uso comercial depende tambien de las licencias de cada experto descargado (la model card los presenta como Apache-2.0/MIT; conviene comprobarlo en cada repositorio).
- El contexto, los idiomas y la cuantizacion no estan documentados, lo que limita la planificacion de recursos y la integracion con motores de inferencia estandar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tablinum/aion-tiny
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Paquete PyPI: https://pypi.org/project/aion-forecast/
- Modelo ancla: https://huggingface.co/amazon/chronos-3-tiny
- Experiments del pool `clean` (referenciados en la model card): https://huggingface.co/NX-AI/TiRex-2-fevbench
- Dataset de evaluacion GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset de evaluacion fev-bench: https://hf.co/datasets/autogluon/fev_datasets
