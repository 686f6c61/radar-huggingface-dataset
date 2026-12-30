# tablinum/aion-base

## Resumen

AION-Base (`tablinum/aion-base`) es un modelo fundacional de prediccion de series temporales en modo zero-shot desarrollado por Tablinum. Se trata de un ensamblado probabilista que combina varios expertos abiertos (entre ellos Chronos-2, T0-Gamma, Toto-2.0, TiRex-2 y modelos estadisticos como Ridge-Fourier y Damped-Theta) sobre un ancla `amazon/chronos-3-base`, ponderando cada experto de forma estrictamente causal sobre el prefijo retenido de la propia serie del usuario.

Forma parte de una familia de cinco tamanos (`tiny`, `mini`, `small`, `base` y `large`) publicada bajo licencias permisivas (Apache-2.0/MIT). El repositorio `tablinum/aion-base` no almacena pesos de red neuronal: contiene el `config.json` del ensamblado, la model card y los metadatos de evaluacion; los pesos de cada experto se descargan automaticamente desde sus repositorios de Hugging Face al primer uso.

Su relevancia radica en que ofrece pronostico probabilistico zero-shot con cuantiles sobre series nunca vistas, sin entrenamiento adicional, con una mejora declarada frente al ancla Chronos-3 en los tres benchmarks oficiales de la familia (GIFT-Eval, fev-bench y TIME). La libreria de inferencia es `aion-forecast` (tambien en PyPI) y existe integracion con AutoGluon-TimeSeries.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado causal de modelos fundacionales de series temporales sobre ancla Chronos-3 (`base`); no es una red neuronal unica |
| Parametros totales | No disponible (depende de los expertos descargados; el pool `full` ocupa ~14 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (series temporales numericas); idiomas no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Configuracion JSON + descarga automatica de pesos de cada experto desde sus repositorios Apache-2.0; tamano del repo 0.0 GB |

## Arquitectura y entrenamiento

AION no entrena un modelo base propio: opera como un ensemble de modelos fundacionales de forecasting. Cada tamano de la familia se ancla en el modelo correspondiente de `amazon/chronos-3-base`, y sobre el se evaluan expertos abiertos de forma causal sobre el prefijo de la serie de entrada, asignando peso unicamente a aquellos expertos que superan al ancla en ese tramo concreto. El pool por defecto (`clean`, `config.json` v1.1) incluye Chronos-2, T0-Gamma, Toto-2.0, TiRex-2 (`NX-AI/TiRex-2-fevbench`), Ridge-Fourier y Damped-Theta, con `trained_on_datasets = []` y sin solapamiento con el pretraining de fev-bench. El pool opcional `full` anade TimesFM-2.5, FlowState y PatchTST-FM (10 expertos, fase 116 de investigacion).

No se dispone de informacion sobre el volumen de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF/DPO, ya que el sistema no entrena un modelo de lenguaje. La innovacion tecnica principal es el mecanismo de ponderacion causal `S7` (con variantes como `S7_online_fg`, `S7_subdaily` o `S7_online_mod_nop1g_a106` segun el benchmark), que permite adaptar los pesos del ensamblado a cada serie sin fuga de informacion futura.

## Capacidades

- Pronostico probabilistico zero-shot de series temporales, con niveles de cuantil entre 0.1 y 0.9.
- Generacion de predicciones puntuales y probabilisticas (cuantiles, intervalos) mediante `pipeline.predict_df`.
- Evaluacion causal de expertos sobre el prefijo retenido de la serie de entrada, con exposicion de los pesos usados en `pipeline.last_weights`.
- Capacidad multivariante con `cross_learning=True` sobre el ancla Chronos-3 (soportada en `predict_fev`).
- Soporte de covariables futuras conocidas (`known_dynamic_columns`) en `predict_fev`.
- Integracion nativa con el benchmark `autogluon/fev` mediante el adaptador `predict_fev(task)`, que separa el ajuste en validacion del pronostico en test.
- Integracion con AutoGluon-TimeSeries mediante `AionAutoGluonModel`.
- CLI de una linea: `aion-forecast input.csv --horizon 24 --output forecast.csv`.
- No dispone de capacidades de lenguaje natural, vision, audio ni tool calling: es un modelo especifico de forecasting.

## Casos de uso

- **Prediccion de demanda minorista**: el modelo pronostica ventas por tienda o SKU en modo zero-shot sin entrenamiento especifico, generando cuantiles para dimensionar inventario. Es adecuado porque el ensamblado adapta los pesos a cada serie y proporciona intervalos de prediccion utiles para politica de stock.
- **Gestion de energia y carga electrica**: series horarias o subdiarias de consumo pueden pronosticarse con `prediction_length` configurable y cuantiles; el perfil subdiario (`S7_subdaily`) se evalua especificamente en fev-bench, lo que lo hace apto para prevision horaria.
- **Monitorizacion de infraestructura y SRE**: prediccion de metricas (CPU, latencia, trafico) a partir de datos historicos en CSV; la ponderacion causal por prefijo permite detectar cambios de regimen y reajustar pesos sobre la marcha, con aviso de que se recomiendan al menos 6 series relacionadas para que la compuerta causal sea efectiva.
- **Forecasting financiero y de mercado**: series de precios o volumenes con prediccion probabilistica; el uso de cuantiles entre 0.1 y 0.9 permite estimar escenarios de riesgo sin entrenamiento adicional.
- **Planificacion de produccion y cadena de suministro**: pronostico de multiples series relacionadas a traves de `predict_fev` con covariables futuras conocidas (por ejemplo, calendario laboral), aprovechando el soporte de `known_dynamic_columns`.
- **Pipeline MLOps con AutoGluon**: integracion como un modelo mas en `TimeSeriesPredictor` con metrica MASE, de modo que equipos que ya usan AutoGluon pueden anadir AION como hiperparametro sin cambiar su infraestructura.
- **Evaluacion y benchmarking de series temporales**: uso del adaptador nativo `fev` para reproducir resultados sobre tareas `autogluon/fev` con separacion entre tiempo de ajuste y tiempo de inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (`model-index`), no verificados externamente.

| Benchmark (tareas) | Metrica | Valor AION-Base | Referencia Chronos-3 `base` (card) |
|---|---|---|---|
| GIFT-Eval (97 tareas, Phase 116) | MASE Skill (%) | 37.834 | 35.6 |
| GIFT-Eval (97 tareas) | WQL Skill (%) | 57.529 | no disponible |
| fev-bench (100 tareas, Phase 116) | MASE Skill (%) | 44.286 | 42.6 |
| fev-bench (100 tareas) | SQL Skill (%) | 54.272 | no disponible |
| TIME (98 tareas, Phase 116) | MASE Skill (%) | 38.248 | 38.1 |
| TIME (98 tareas) | CRPS Skill (%) | 48.512 | no disponible |

Segun la model card, AION-Base obtiene +6.28 % de skill relativo en MASE en GIFT-Eval frente a la cifra publicada de Chronos-3, +3.96 % en fev-bench y +0.39 % en TIME. La model card tambien declara 15/15 frente a la card publicada y 15/15 frente a Chronos-3 emparejado en las 295 tareas oficiales de Chronos-3. Todos los valores son no verificados (`verified: false`).

## Requisitos de hardware

- Almacenamiento: el repositorio base ocupa 0.0 GB; el pool `full` de expertos descarga aproximadamente 14 GB al primer uso.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al depender del pool de expertos descargados, la huella sera la suma de los expertos cargados simultaneamente.
- GPU recomendadas: no disponibles. Al ser un ensamblado de modelos fundacionales de series temporales, se recomienda GPU con VRAM suficiente para el pool elegido; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU consumer: no disponible; el pool `core` (Chronos-3 anchor + Chronos-2 + dos expertos estadisticos) es la opcion mas ligera y previsiblemente la mas adecuada para GPU consumer, aunque no se ofrecen cifras.
- Opciones de despliegue: paquete `aion-forecast` (PyPI), CLI `aion-forecast`, libreria `aion` con `AionPipeline`, adaptador `aion.integrations.AionAutoGluonModel` para AutoGluon-TimeSeries y Space interactivo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; `predict_fev` devuelve `training_time_s` e `infer_time_s`, pero no se publican valores de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GIFT-Eval MASE Skill) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AION-Base (`tablinum/aion-base`) | No disponible (ensamblado) | No disponible | 37.834 % | Apache-2.0 | Hugging Face, PyPI, Space |
| Amazon Chronos-3 `base` | No disponible | No disponible | 35.6 % (card) | Apache-2.0 | Hugging Face (`amazon/chronos-3-base`) |
| Chronos-2 | No disponible | No disponible | No disponible | Apache-2.0 (segun model card) | Hugging Face |
| TimesFM-2.5 | No disponible | No disponible | No disponible | No disponible | Hugging Face (experto del pool `full`) |
| Toto-2.0 | No disponible | No disponible | No disponible | No disponible | Hugging Face (experto del pool `clean`) |

La comparacion estricta disponible es con Chronos-3 `base`, al ser el ancla de AION-Base; para el resto de expertos y modelos fundacionales de la misma categoria no se han encontrado datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- Requiere al menos 6 series relacionadas en una llamada para que la compuerta causal evalue expertos; con menos, devuelve el pronostico de Chronos-3 sin cambios (`{'C3_base': 1.0}`).
- Los cuantiles deben estar entre 0.1 y 0.9; no se soportan niveles extremos.
- `predict_df` solo admite variable objetivo; las covariables futuras y el modo multivariante requieren `predict_fev`.
- El repositorio no contiene pesos: el primer uso descarga modelos de terceros, lo que implica dependencia de la disponibilidad y licencias de esos repositorios (todos Apache-2.0 segun la model card).
- En AutoGluon-TimeSeries, la integracion ancla en `amazon/chronos-2` (por requisito de `chronos-forecasting` 2.x), de modo que todos los tamanos `tiny`–`large` producen el mismo pronostico dentro de AutoGluon.
- Sesgos conocidos: no disponibles; al operar sobre series numericas, el riesgo de sesgo depende de los datos de entrada y de los expertos subyacentes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de sobreajuste de pesos a regimenes historicos y de extrapolacion incorrecta en cambios estructurales de la serie.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las licencias de cada experto descargado.
- En produccion, la descarga automatica de pesos y la dependencia de multiples expertos incrementan el tiempo de arranque en frio y la complejidad de versionado.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/aion-base
- Space interactivo: https://huggingface.co/spaces/tablinum/aion-forecast
- PyPI: https://pypi.org/project/aion-forecast/
- Ancla Chronos-3: https://huggingface.co/amazon/chronos-3-base
- Experto TiRex-2: https://huggingface.co/NX-AI/TiRex-2-fevbench
- Benchmark GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset fev: https://huggingface.co/datasets/autogluon/fev_datasets
