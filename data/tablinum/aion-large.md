# tablinum/aion-large

## Resumen

AION-Large (`tablinum/aion-large`) es un sistema de prediccion probabilistica de series temporales en modo zero-shot publicado por tablinum bajo licencia Apache-2.0. No es un modelo neuronal unico, sino un ensemble que combina un modelo ancla (`amazon/chronos-3-large`) con un conjunto de expertos open source de licencias permisivas (Chronos-2, T0-Gamma, Toto-2.0, TiRex-2, Ridge-Fourier, Damped-Theta y, en modo `full`, TimesFM-2.5, FlowState y PatchTST-FM), ponderados de forma estrictamente causal.

La propuesta relevante es la evaluacion causal sobre el prefijo retenido de cada serie: el sistema pondera a cada experto solo cuando, en datos observados previos, supera al ancla. Requiere al menos 6 series relacionadas en la misma llamada para que la puerta causal pueda decidir; con menos series devuelve la prediccion de Chronos-3 sin cambios.

El modelo se distribuye mediante la libreria propia `aion-forecast` (disponible en PyPI) y un Space interactivo. El repositorio en Hugging Face contiene la configuracion del ensemble, la model card y metadatos de evaluacion: los pesos de cada experto se descargan automaticamente desde sus repositorios originales (el pool `full` ocupa unos 14 GB). El tamano de parametros y la longitud de contexto del ensemble no estan publicados de forma agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble causal de modelos de foundation para series temporales (no disponible la arquitectura individual del ancla Chronos-3-large) |
| Parametros totales | no disponible (agregado; depende del pool de expertos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Configuracion JSON del ensemble + descarga automatica de pesos de cada experto desde sus repositorios en Hugging Face |

## Arquitectura y entrenamiento

AION es un ensemble de prediccion probabilistica zero-shot de series temporales en cinco tamanos (`tiny`, `mini`, `small`, `base`, `large`). Cada tamano usa como ancla el modelo correspondiente de la familia `amazon/chronos-3-*` y anade expertos de codigo abierto evaluados causalmente sobre el prefijo observado de la serie. El pool por defecto (`clean`, config.json v1.1) incluye Chronos-2, T0-Gamma, Toto-2.0, NX-AI/TiRex-2-fevbench (TX2_fev), Ridge-Fourier y Damped-Theta, con `trained_on_datasets = []` y sin solapamiento de preentrenamiento con `fev-bench`. El pool opcional `full` anade TimesFM-2.5, FlowState y PatchTST-FM, configurando el pool de investigacion de 10 expertos de la fase 116.

No se dispone de datos sobre el entrenamiento del ancla ni de los expertos individuales en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica documentada es el mecanismo de ponderacion causal: los pesos se asignan segun el rendimiento de cada experto sobre el prefijo retenido, y `pipeline.last_weights` expone los pesos finales. La prediccion admite cuantiles en el rango 0,1-0,9 y, mediante `predict_fev`, covariables futuras conocidas (`known_dynamic_columns`) y aprendizaje cruzado multivariante (`cross_learning=True`) sobre el ancla Chronos-3.

## Capacidades

- Prediccion probabilistica de series temporales en modo zero-shot, con cuantiles entre 0,1 y 0,9.
- Ensemble adaptativo de expertos con ponderacion causal en funcion del prefijo observado.
- Soporte de covariables futuras conocidas (`known_dynamic_columns`) en la API nativa `predict_fev`.
- Aprendizaje cruzado multivariante (`cross_learning=True`) sobre el ancla Chronos-3.
- Integracion nativa con AutoGluon-TimeSeries mediante `AionAutoGluonModel` (en AutoGluon el ancla pasa a ser `amazon/chronos-2` y todos los tamanos producen la misma prediccion).
- CLI de linea de comandos (`aion-forecast input.csv --horizon 24 --output forecast.csv`).
- No es un modelo de lenguaje: no hay capacidades de generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Prevision de demanda en retail y logistica: `predict_df` con `prediction_length` configurable y cuantiles 0,1/0,5/0,9 permite alimentar planificacion de stock y escenarios pesimista/central/optimista sobre series de ventas agregadas.
- Monitorizacion de infraestructura y capacidad: el ensemble zero-shot predice metricas de carga, latencia o consumo durante un horizonte corto sin entrenamiento especifico, con aprendizaje cruzado multivariante si las series estan correlacionadas.
- Prevision energetica (consumo, generacion renovable): el soporte de covariables futuras conocidas en `predict_fev` permite incorporar calendarios y variables exogenas al pronostico.
- Evaluacion comparativa de modelos de forecasting: el adaptador nativo de `autogluon/fev` y las metricas publicadas (MASE, WQL, SQL, CRPS skill) permiten usar AION como baseline reproducible en pipelines de benchmark.
- Integracion en pipelines de AutoGluon-TimeSeries: como hiperparametro adicional en `TimeSeriesPredictor.fit`, compitiendo con los modelos propios del framework bajo metrica MASE u otra.
- Sistemas de alerta temprana sobre telemetria: pasar un lote de series relacionadas (al menos 6) activa la puerta causal y los cuantiles permiten disparar alertas cuando el intervalo predicho no cubre el valor observado.
- Rellenado y analisis de series en cuadernos o scripts: la CLI permite generar rapidamente un CSV de pronostico a partir de un CSV de entrada sin escribir codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor (categoria `time-series-forecasting`, split `test`, fase 116). No estan verificados de forma independiente segun el model-index (`verified: false`).

| Benchmark (tareas) | Metrica | AION-Large | Chronos-3 large (card) | Variacion vs. card |
|---|---|---|---|---|
| GIFT-Eval (97, `fb={}`) | MASE skill (%) | 38,205 | 36,3 | +5,25% relativo |
| GIFT-Eval (97, `fb={}`) | WQL skill (%) | 57,97 | no disponible en la informacion | +2,48% vs. Chronos-3 emparejado |
| fev-bench (100) | MASE skill (%) | 44,656 | 43,0 | +3,85% relativo |
| fev-bench (100) | SQL skill (%) | 54,656 | no disponible en la informacion | +2,49% vs. Chronos-3 emparejado |
| TIME (98, `fb={}`) | MASE skill (%) | 38,555 | 38,4 | +0,40% relativo |
| TIME (98, `fb={}`) | CRPS skill (%) | 48,65 | no disponible en la informacion | +0,29% vs. Chronos-3 emparejado |

El autor declara ademas un resultado global de 15/15 frente a la model card publicada y 15/15 frente al Chronos-3 emparejado en skill de punto (MASE) sobre el conjunto de 295 tareas oficiales de Chronos-3, y 15/15 frente al emparejado en skill probabilistica (WQL/SQL/CRPS).

## Requisitos de hardware

- VRAM del pool `clean`: no disponible en la informacion (depende de los pesos de cada experto, que se descargan por separado). El pool `full` de 10 expertos ocupa aproximadamente 14 GB en disco.
- GPU recomendadas: no especificadas por el autor; al ser un ensemble de modelos de foundation de series temporales, la VRAM requerida la determinan las variantes de Chronos-3, TimesFM y el resto de expertos descargados.
- Encaje en GPU de consumo: no disponible; depende del pool seleccionado y del tamano (para `large` previsiblemente no en GPU de gama de entrada, pero el dato no esta publicado).
- Opciones de despliegue: libreria Python `aion-forecast` (extras `clean`, `fev`, `full`, `autogluon`), CLI `aion-forecast`, integracion con AutoGluon-TimeSeries y Space interactivo en Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Rendimiento en GIFT-Eval | Notas |
|---|---|---|---|---|---|
| AION-Large | Ensemble causal sobre Chronos-3-large | Apache-2.0 | HF (`tablinum/aion-large`), PyPI | MASE skill 38,205% | Requiere >= 6 series relacionadas para activar ponderacion causal |
| Chronos-3 large | Ancla de foundation | Apache-2.0 (segun la model card de AION) | HF (`amazon/chronos-3-large`) | MASE skill 36,3% (card) | Referencia frente a la que se compara AION |
| Chronos-2 | Foundation de series temporales | Apache-2.0 (segun la model card de AION) | HF / `chronos-forecasting` | no disponible | Tambien se usa como experto en AION y como ancla dentro de AutoGluon |
| TimesFM-2.5 | Foundation de series temporales | Apache-2.0 (segun la model card de AION) | HF | no disponible | Incluido solo en el pool `full` |

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- La ponderacion causal requiere al menos 6 series relacionadas por llamada; con menos, el sistema devuelve la prediccion de Chronos-3 sin adaptacion (los pesos quedan `{'C3_large': 1.0}`).
- Los cuantiles deben estar entre 0,1 y 0,9; fuera de ese rango el comportamiento no esta documentado.
- `predict_df` solo admite la variable objetivo; las covariables futuras y el aprendizaje cruzado multivariante solo estan disponibles en la ruta `predict_fev`.
- Dentro de AutoGluon-TimeSeries, la dependencia `chronos-forecasting` 2.x fuerza el ancla a `amazon/chronos-2`, todos los tamanos (`tiny`-`large`) producen la misma prediccion y se pierde la ventaja de tamano del modelo.
- El repositorio no contiene los pesos: en entornos sin acceso a Hugging Face, o con politicas de descarga restringidas, la inferencia fallara al intentar bajar los expertos en la primera llamada.
- Las licencias de los expertos se documentan como Apache-2.0/MIT, pero conviene verificar cada repositorio individual antes de uso comercial en produccion.
- No se dispone de informacion sobre sesgos, robustez ante series no estacionarias, cambios de regimen, valores atipicos ni comportamiento con series de muy alta frecuencia o longitudes de contexto superiores a las del ancla.
- El modelo no procesa texto ni lenguaje: no debe usarse para tareas de NLP, generacion ni razonamiento simbolico.
- KPI declarados como "skill" comparan frente a un baseline de referencia; no equivalen a errores absolutos y dependen del conjunto de tareas y del `fb` utilizado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tablinum/aion-large
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- Libreria en PyPI: https://pypi.org/project/aion-forecast/
- Modelo ancla: https://huggingface.co/amazon/chronos-3-large
- Modelo ancla usado en AutoGluon: https://huggingface.co/amazon/chronos-2
- Experto TiRex-2-fevbench: https://huggingface.co/NX-AI/TiRex-2-fevbench
- Benchmark GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Benchmark fev-bench: https://huggingface.co/datasets/autogluon/fev_datasets
